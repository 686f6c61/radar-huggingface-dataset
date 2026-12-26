# karwin7664/VX-P6-Uncensored-FITQ-4.5bpw

## Resumen
VX-P6-Uncensored-FITQ-4.5bpw es una cuantizacion GGUF nativa de tipo FITQ-128 (trellis con transformada de Hadamard, sin calibracion ni imatrix) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, derivado a su vez de Qwen/Qwen3.8-Flash-Next, un modelo MoE de arquitectura Qwen con expertos. La publica el usuario karwin7664 y esta disenada para el motor de inferencia VoltaXceed (GPU Volta, como la V100), con soporte nativo de decodificacion especulativa mediante drafter `mtp.vxd`.

Con 176.943.899.520 parametros totales de pesos en el repositorio y un formato de cuantizacion de 4,62 bpw, el modelo se empaqueta en shards GPU de 72,66 GB mas un bloque PLE residente en RAM de 28,80 GB en formato `IQ4_NL`, orientado a configuraciones multi-GPU de 80-96 GB de VRAM (5 o 6 V100 de 16 GB, o 3 V100 de 32 GB). Es relevante porque demuestra una cuantizacion de alta fidelidad sin dataset de calibracion (`KL_mean = 0,00569`, `KL_med = 0,00008`, `argmax = 301/307` frente a Q8_0) y una variante "uncensored" de un modelo MoE grande, ademas de usar tipos de tensor GGUF propietarios (`FITQ_T2..FITQ_T5`, ids 58-63) no soportados por llama.cpp upstream.

El repositorio ocupa 103,4 GB, registra 1018 descargas y se publico el 6 de diciembre de 2026, con ultima actualizacion el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (denominada `qwen4exp`, derivada de Qwen) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128: `FITQ_T4` (gate/up), `FITQ_T5` (down), `Q8_0` en proyecciones densas, `BF16` en router; PLE en `IQ4_NL`; 4,62 bpw efectivos |
| Idiomas soportados | ingles (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (con tipos de tensor FITQ-128 propietarios) |

## Arquitectura y entrenamiento
Se trata de un modelo de mezcla de expertos (`moe`, `qwen4exp`) derivado de Qwen/Qwen3.8-Flash-Next y posteriormente ajustado a una variante "uncensored" por orcarouter, que fue cuantizada en GGUF por mradermacher antes de que karwin7664 aplicara la cuantizacion FITQ-128. La receta FITQ combina transformada de Hadamard con codificacion trellis (FITQ-128) y es sin calibracion (zero-imatrix): no emplea dataset de calibracion para determinar escalas. Las capas de gate y up de los expertos se cuantizan con `FITQ_T4`, las de down con `FITQ_T5`, el router se mantiene en `BF16` y las proyecciones densas en `Q8_0`, con una relacion senal-ruido cuantica declarada de 22,24 dB y 27,95 dB segun la componente.

Incluye un drafter universal `mtp.vxd` (1,89 GB) para decodificacion especulativa Multi-Token Prediction, compatible con drafters auxiliares `4+1` de la misma serie (`vx-p6-ko-dmtp` y `vx-p6-ko-dflash2-gen3`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset preentrenado, ni sobre el proceso de RLHF/DPO aplicado al modelo base o a la variante uncensored.

## Capacidades
- Generacion de texto conversacional multi-turno (`conversational`, pipeline `text-generation`).
- Razonamiento y codigo propios del modelo base Qwen3.8-Flash-Next (sin cifras publicadas en la informacion disponible).
- Decodificacion especulativa via Multi-Token Prediction (`mtp.vxd`) y drafters auxiliares `4+1`.
- Soporte multilingue restringido a ingles, coreano y chino.
- Variante "uncensored": se eliminan o reducen los filtros de rechazo del modelo base, pensada para casos sin restricciones de contenido.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema de motores Xceed (CUDAXceed, VoltaXceed, AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed).

## Casos de uso
- Inferencia en granjas de V100: el modelo esta optimizado para VoltaXceed con `sm_70`, y la configuracion declarada de 5 V100 de 16 GB con `PP-5` y lote concurrente `R=8` alcanza 93,87 tok/s con el 100 % de residencia en VRAM, lo que lo hace adecuado para desplegar en infraestructura legada sin Ampere ni Hopper.
- Servicio de chat sin filtros: la variante uncensored evita rechazos, util para investigacion sobre seguridad, evaluacion de jailbreaks y generacion creativa sin restricciones de contenido.
- Evaluacion de cuantizaciones de alta fidelidad: al publicar `KL_mean` y `KL_med` frente a Q8_0 en 307 posiciones, sirve como referencia para comparar metodos de cuantizacion sin calibracion.
- Documentacion tecnica y generacion de codigo en ingles, coreano y chino: el soporte trilingue y el formato MoE permiten cubrir flujos de trabajo en esos tres mercados con un unico despliegue.
- Compresion en entornos con RAM abundante y VRAM limitada: los 28,80 GB de PLE en `IQ4_NL` se cargan en RAM y liberan VRAM para los expertos cuantizados.
- Aceleracion de latencia con decodificacion especulativa: usar el drafter `mtp.vxd` o los drafters auxiliares para reducir el coste por token en despliegues con multiples peticiones concurrentes.
- Despliegue con `llama.cpp` estandar no es viable con estos tipos FITQ-128; para ese caso, la model card remite a la variante `VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a Q8_0 (307 posiciones) | 0,00569 |
| KL mediana frente a Q8_0 | 0,00008 |
| Coincidencia argmax frente a Q8_0 | 301/307 (98,0 %) |
| Rendimiento 5x V100-16GB, PP-5, R=8 | 93,87 tok/s |
| Residencia en VRAM | 100 % |
| SQNR router distinguido (gate/up y down) | 22,24 y 27,95 dB |

No se han publicado resultados en la informacion disponible para benchmarks tipicos como MMLU, HumanEval o GSM8K del modelo completo. La tabla de la model card incluye una escalera de 7 niveles FITQ-128 donde el nivel 2,2 bpw tiene `KL_mean = 0,03682`.

## Requisitos de hardware
- VRAM estimada: 80-96 GB de VRAM recomendados; los shards GPU ocupan 72,66 GB a 4,62 bpw y el bloque PLE en RAM suma 28,80 GB adicionales.
- GPUs recomendadas: 5 o 6 V100 de 16 GB, o 3 V100 de 32 GB; el repositorio esta etiquetado para Volta (`sm_70`) y es compatible con Ampere (`sm_80/86`), Turing (`sm_75`), Ada (`sm_89`) y Blackwell (`sm_100a/120a/121a`) mediante los forks Xceed.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo equivalentes; ese caso queda fuera de la recomendacion de la model card.
- Despliegue: VoltaXceed (obligatorio para decodificar los tipos FITQ-128) o el hub CUDAXceed; no es compatible con `llama.cpp` upstream ni, en principio, con vLLM, Ollama o TGI.
- Latencia y throughput: 93,87 tok/s con lote concurrente 8 en 5 V100 de 16 GB; no hay mas cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor compatible |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.5bpw | 176.943.899.520 | no disponible | FITQ-128 4,62 bpw | qwen-community-1.0 | VoltaXceed / CUDAXceed |
| VX-P6-Uncensored-FITQ-2.2bpw | no disponible | no disponible | FITQ-128 2,38 bpw (37,43 GB) | qwen-community-1.0 | VoltaXceed / CUDAXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | IQ4_XS / IQ4_NL (nivel T4) | qwen-community-1.0 | llama.cpp estandar |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors | qwen-community-1.0 | No aplica |

## Limitaciones y advertencias
- Requiere un motor especifico (VoltaXceed o CUDAXceed) porque los tipos `FITQ_T2..FITQ_T5` no los decodifica `llama.cpp` estandar; la portabilidad es reducida.
- La etiqueta "uncensored" implica que el modelo puede producir contenido sensible o no filtrado; exige revisar politicas de moderacion antes de usar en produccion.
- No hay datos publicados sobre longitud de contexto, parametros activos ni composicion del entrenamiento del base, lo que dificulta evaluar su adecuacion mas alla de los benchmarks declarados.
- El idioma declarado es solo ingles, coreano y chino; el espanol no figura entre los idiomas soportados.
- Cuantizacion no estandar (tipos propietarios) pese a tener contenedor GGUF; las herramientas de inspeccion y conversion habituales pueden fallar.
- La licencia qwen-community-1.0 impone condiciones adicionales de uso y debe revisarse antes de empleo comercial.
- Los valores de KL y argmax son frente a Q8_0 del propio autor, no frente al modelo base en BF16 ni frente a benchmarks agnosticos.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- VoltaXceed (motor Volta): https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Modelo base orcarouter/Qwen3.8-Flash-Next-Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF base de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Nivel 2,2 bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Nivel compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
