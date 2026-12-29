# karwin7664/VX-P6-Uncensored-NL4

## Resumen

VX-P6-Uncensored-NL4 es una cuantizacion no lineal de 4 bits de orcarouter/Qwen3.8-Flash-Next-Uncensored, un modelo base cuyo origen es Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 dentro del ecosistema VoltaXceed/CUDAXceed y esta disenado especificamente para ejecutarse en GPU Volta (V100) y arquitecturas posteriores con un motor de inferencia propio. El modelo completo declara 176.943.899.520 parametros de pesos en los metadatos del Hub, con una arquitectura MoE.

La relevancia de esta ficha radica en que se trata de un tier optimizado para alrededor de 80 GB de VRAM: los shards de GPU ocupan 71,26 GB y existe un componente PLE (parameter-level embedding) de 28,80 GB residente en RAM. Esto permite ejecutar un modelo de casi 177.000 millones de parametros en configuraciones multigpu modestas (por ejemplo, 5 x V100-16GB) con decodificacion especulativa mediante mtp.vxd.

El modelo se presenta como "uncensored", es decir, con los filtros de rechazo del modelo base reducidos o eliminados. La licencia declarada es qwen-community-1.0, lo que impone restricciones adicionales al uso comercial que deben verificarse antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen3.8-Flash-Next; cuantizacion no lineal NL4_16 |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL4_16 (4 bits no lineal, 16 niveles, para gate/up), IQ4_NL (para down), PLE en IQ4_NL; 4,36 bpw no-PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | GGUF (5 shards, repo de 102,0 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3.8-Flash-Next-Uncensored, que a su vez parte de Qwen/Qwen3.8-Flash-Next. La arquitectura subyacente es un mixture of experts con decodificacion especulativa y multi-token prediction (MTP), segun las etiquetas y la model card. La cuantizacion aplica un esquema propio denominado NL4_16: pesos de 4 bits empaquetados en formato L4 con un codebook no lineal de 16 niveles para las matrices gate y up, combinado con IQ4_NL para las matrices down. El resultado es un promedio de 4,36 bits por peso (excluyendo PLE), con shards de GPU de 71,26 GB y un componente PLE de 28,80 GB que reside en RAM.

El proceso de calibracion se realizo sobre 300.000 tokens "Uncensored" segun la model card. No se dispone de informacion sobre el numero total de tokens de preentrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas mas alla de la decodificacion especulativa con mtp.vxd y el soporte de T64 shared-unpack MoE prefill en Volta sm_70.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento y generacion de codigo (heredadas del modelo base Qwen3.8-Flash-Next; no se detallan capacidades especificas en la model card).
- Soporte de decodificacion especulativa mediante mtp.vxd para acelerar la generacion.
- Ejecucion de MoE con prefill compartido T64 en GPUs Volta.
- Modo "uncensored": el modelo ha sido modificado para reducir rechazos de contenido.
- No se documentan capacidades de tool calling, agentes, vision, audio ni thinking mode en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE de gran tamano sin filtros de rechazo, comparandolo con el modelo base original.
- Evaluacion de tecnicas de cuantizacion no lineal: sirve como banco de pruebas para medir la perdida de calidad de NL4_16 frente a IQ4_NL y otras cuantizaciones de 4 bits en un modelo de 177.000 millones de parametros.
- Despliegue en infraestructura Volta: equipos con V100 pueden ejecutar un modelo de gran escala gracias al tier de 80 GB con PLE en RAM, algo inviable con cuantizaciones estandar.
- Generacion de texto multilingue (en/ko/zh) en entornos de investigacion donde no se requiere filtrado de contenido.
- Benchmarking de motores de inferencia: el modelo incluye metricas verificadas en VoltaXceed (173,58 tok/s de decode en 5x V100), por lo que es util para comparar rendimiento entre forks del motor.
- Experimentos de decodificacion especulativa: la integracion de mtp.vxd permite medir el impacto de MTP en latencia y throughput.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del motor VoltaXceed sobre 5x V100-SXM2-16GB a 1.053 MHz (interconexion 1 PIX x8 + 4 NVLink, 80 GB):

| Hardware y modo | Fallos de VRAM | Decode (#120, 512t, + mtp.vxd) | Prefill S4 4K / 16K / 32K (pf_hi) |
|---|---:|---:|---:|
| 5x V100-16GB (--stages auto, PP-5) | 0 | 173,58 tok/s | 2.162,4 / 3.526,0 / 3.680,2 tok/s |
| 5x V100-16GB (--parallel hybrid --split 10, PIX 1+4) | 0 | 164,59 tok/s | no aplica (usar --stages auto) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 71,26 GB en shards de GPU mas 28,80 GB de PLE residente en RAM. El tier esta pensado para configuraciones de aproximadamente 80 GB de VRAM total.
- Configuracion verificada: 5x V100-SXM2-16GB (80 GB) con 0 fallos de pagina.
- GPUs recomendadas: V100, Titan V (Volta); tambien existen forks para Turing, Ampere, Ada, Hopper y Blackwell segun la tabla de compatibilidad de la model card.
- No cabe en GPU de consumo (RTX 4090/3090) por el tamano del tier de 80 GB; la model card menciona un tier compacto de 48 GB (VX-P6-NL3-XXS) como alternativa.
- Motores de despliegue: VoltaXceed (nativo, obligatorio para NL4_16); compatible con CUDAXceed y sus forks por arquitectura. llama.cpp no soporta los tipos NL4_*; existe un tier compatible con llama.cpp (VX-P6-Uncensored-T4-IQ4XS-IQ4NL).
- Rendimiento verificado: 173,58 tok/s de decode y hasta 3.680,2 tok/s de prefill a 32K en PP-5 sobre 5x V100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| VX-P6-Uncensored-NL4 | ~177.000 M (total) | no disponible | 173,58 tok/s decode en 5x V100 | qwen-community-1.0 | GGUF (5 shards, 102 GB) |
| VX-P6-NL3-XXS | no disponible | no disponible | no disponible | qwen-community-1.0 | tier compacto de 48 GB |
| VX-P6-Uncensored-NL3-XXS | no disponible | no disponible | 187,24 tok/s (3x) / 272,70 tok/s (4x) | qwen-community-1.0 | tier compacto de 48 GB |
| Qwen/Qwen3.8-Flash-Next (base) | 176.943.899.520 (total) | no disponible | no disponible | qwen-community-1.0 | pesos originales (no cuantizados) |

## Limitaciones y advertencias

- El modelo es "uncensored": los filtros de rechazo del modelo base se han reducido, por lo que puede generar contenido inapropiado, peligroso o poco fiable sin advertencias. Requiere supervision editorial antes de cualquier uso publico.
- Riesgo de alucinacion: no hay evaluaciones publicadas de calidad ni de alucinacion para este modelo cuantizado.
- Solo soporta ingles, coreano y chino; no se declara soporte de castellano.
- La licencia qwen-community-1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- Los tipos de cuantizacion NL4_16 no son compatibles con llama.cpp ni con la mayoria de motores estandar; requiere VoltaXceed o los forks CUDAXceed.
- La cuantizacion NL4_16 on-the-fly puede degradar la calidad frente a los pesos originales, aunque no se han publicado mediciones comparativas.
- La informacion sobre contexto maximo, parametros activos del MoE y datos de entrenamiento no esta disponible, lo que limita la evaluacion tecnica completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF uncensored intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed): https://github.com/wjsghk7664/VoltaXceed y equivalentes en la misma organizacion
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Tier compacto 48 GB: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Tier compacto uncensored: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
