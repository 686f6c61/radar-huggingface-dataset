# karwin7664/VX-P6-Uncensored-NL4

## Resumen

VX-P6-Uncensored-NL4 es una cuantizacion no lineal de 4 bits de un modelo MoE conversacional sin censura derivado de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 dentro del ecosistema VoltaXceed, un conjunto de motores de inferencia CUDA orientados a GPU NVIDIA Volta (V100) y arquitecturas posteriores, y no una cuantizacion estandar compatible con llama.cpp. Se distribuye en shards GGUF que requieren el runtime VoltaXceed (>= v0.1.3) para decodificar el tipo de pesos propietario `NL4_16`.

El modelo combina pesos `NL4_16` (codebook no lineal de 16 niveles) en las matrices gate/up con `IQ4_NL` en las matrices down, a una media de 4,36 bits por peso, lo que da unos 71,26 GB en GPU y 28,80 GB residentes en RAM para los embeddings PLE. El Hub reporta 176.943.899.520 parametros totales y una licencia qwen-community-1.0; el autor lo califica como modelo "uncensored" (sin rechazos por contenido) y añade un archivo universal `mtp.vxd` para decodificacion especulativa.

Es relevante porque muestra una via practica para ejecutar un MoE de ~177.000 millones de parametros en un nodo de 80 GB de VRAM (cinco V100 de 16 GB) con resultados medidos de 173,58 tok/s en decodificacion y 3.680 tok/s de prefill a 32K, aunque el soporte de idiomas, contexto y benchmarks generales es escaso en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen/Qwen3.8-Flash-Next, etiqueta `qwen4exp`) |
| Parametros totales | 176.943.899.520 (~177.000 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se miden prefill a 4K, 16K y 32K en los benchmarks del autor) |
| Tipos de cuantizacion | `NL4_16` no lineal de 4 bits (gate/up) + `IQ4_NL` (down); 4,36 bpw no PLE; tag `iq4_nl` |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-1.0 (`other`, enlazada a LICENSE) |
| Formato de pesos | GGUF (5 shards; ~71,26 GB en GPU + 28,80 GB de PLE en RAM) |
| Tamano del repo | 102,0 GB |
| Motor de inferencia | VoltaXceed >= v0.1.3 (no compatible con llama.cpp por el tipo `NL4_*`) |
| Decodificacion especulativa | Si, mediante `mtp.vxd` (multi-token prediction) |
| Modelo base | Qwen/Qwen3.8-Flash-Next, orcarouter/Qwen3.8-Flash-Next-Uncensored, mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de una cuantizacion, no de un entrenamiento nuevo: parte de orcarouter/Qwen3.8-Flash-Next-Uncensored (a su vez derivado de Qwen/Qwen3.8-Flash-Next) y recalibra 100 % los pesos. La arquitectura subyacente es un MoE de tipo Qwen con embeddings PLE (per-layer embeddings) que el autor mantiene fuera de la cuantizacion (28,80 GB en RAM) y el resto de pesos en GPU en los tipos ya descritos.

La calibracion se hizo sobre 300K tokens del conjunto "Uncensored". El sistema incluye `mtp.vxd`, un modulo universal de prediccion multi-token para decodificacion especulativa, y el formato `NL4_16` empaqueta 4 bits no lineales en bloques de 16 (L4-packed) que VoltaXceed decodifica de forma nativa, incluyendo un prefill MoE optimizado con `T64` shared-unpack para Volta `sm_70`. No se publican detalles sobre los datos de preentrenamiento originales ni sobre RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag `conversational`).
- Razonamiento y generacion de codigo: presumiblemente heredados del modelo base Qwen, aunque no hay evaluaciones especificas reportadas.
- Decodificacion especulativa con `mtp.vxd` (multi-token prediction) para acelerar la inferencia.
- Prefill optimizado por etapas (`--stages auto`) para contextos extensos; se han medido prefill a 4K, 16K y 32K tokens.
- Carga distribuida en modelos multi-GPU (pipeline parallel PP-5 y modo hibrido `--parallel hybrid --split 10` con reparto PIX 1+4).
- Multilingue limitado a en, ko y zh segun la model card.
- Comportamiento "uncensored": el autor indica que no aplica rechazos por contenido sensible.
- Modo de ejecucion como servidor HTTP (`vx serve`) para integracion con endpoints compatibles.

## Casos de uso

- Servicio de chat en produccion sobre hardware Volta: ejecutable con `vx serve --stages auto` en un nodo 5x V100-16GB, ofreciendo 173 tok/s de decodificacion y 3.680 tok/s de prefill a 32K, lo que permite atender peticiones interactivas sin GPU de nueva generacion.
- Analisis de documentos largos en ingles, coreano o chino: el prefill medido a 32K (8,91 s) hace viable procesar informes extensos en una sola pasada sin trocear.
- Investigacion sobre modelos sin censura: al no aplicar filtros de rechazo, sirve para estudiar comportamiento del modelo en temas sensibles o para corpus de análisis de seguridad, con la advertencia de los sesgos y alucinaciones.
- Pipeline de generacion de codigo asistida: heredando las capacidades del Qwen base, puede usarse en tareas de autocompletado y generacion en servidor propio; no hay datos de HumanEval para confirmar calidad.
- Despliegue economico en infraestructura antigua: aprovecha V100 (sm_70) con soporte nativo en VoltaXceed y CUDAXceed, evitando comprar A100/H100.
- Evaluacion comparativa de cuantizacion: sirve para medir la perdida de calidad de `NL4_16` frente a `IQ4_XS`/`IQ4_NL` (tier T4) o a los tiers NL3 (48/64 GB) del mismo autor.
- Integracion via API HTTP en aplicaciones conversacionales multi-turno: el servidor embebido y el tag `conversational` permiten conectarlo directamente a frontends o agentes, siempre que no se requiera tool calling (no documentado).

## Benchmarks y rendimiento

Resultados medidos por el autor en 5x V100-SXM2-16GB a 1053 MHz (80 GB, enlace 1 PIX x8 + 4 NVLink):

| Hardware y modo | VRAM Misses | Decode (#120, 512t, + mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|---:|
| 5x V100-16GB, `--stages auto` PP-5 | 0 | 173,58 tok/s (+7,7 vs T4 PP-5) | 2.162,4 / 3.526,0 / 3.680,2 tok/s (8,91 s) |
| 5x V100-16GB, `--parallel hybrid --split 10` PIX 1+4 | 0 | 164,59 tok/s | no disponible (usar `--stages auto`) |

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: tier de 80 GB. Segun el autor, ~71,26 GB en GPU (5 shards GGUF) mas 28,80 GB de embeddings PLE en RAM del sistema.
- Perfil de referencia: 5x V100-SXM2-16GB (80 GB totales) con NVLink; tambien funcionan con enlace PIX 1+4 a menor velocidad.
- GPU recomendadas por el ecosistema: V100/Titan V (Volta), T4/Quadro RTX/2080 Ti (Turing), A100/RTX 30 (Ampere), RTX 40/L40S (Ada) y B200/RTX 50 (Blackwell). Para este tier de 80 GB encaja un nodo V100 5x16GB o cualquier GPU de 80 GB (A100/H100) si el motor lo soporta.
- No cabe en una GPU de consumo (RTX 4090 ni similares de 24 GB); el autor ofrece variantes NL3 de 48 GB y 64 GB para tiers menores.
- Opciones de despliegue: VoltaXceed (>= v0.1.3) para V100, con forked builds CUDAXceed/TuringXceed/AmpereXceed/AdaXceed/BlackwellXceed para el resto de arquitecturas. No compatible con llama.cpp en este formato `NL4_16`.
- Latencia y throughput medidos: 173,58 tok/s decode y 3.680,2 tok/s prefill a 32K en 5x V100 (PP-5).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / VRAM | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-NL4 | 176.943.899.520 | NL4_16 + IQ4_NL, ~71,3 GB GPU + 28,8 GB RAM | no disponible | qwen-community-1.0 | VoltaXceed | 173,58 tok/s decode en 5x V100 |
| VX-P6-Uncensored-NL3-CNY256 | no disponible | 3,55 bpw, 55,5 GB GPU + 28,8 GB PLE | no disponible | no disponible | VoltaXceed | 297,48 / 315,47 tok/s; prefill 32K a 5.850 tok/s |
| VX-P6-Uncensored-NL3-XXS | no disponible | 2,96 bpw, 46,5 GB GPU + 28,8 GB PLE | no disponible | no disponible | VoltaXceed | 187,24 tok/s en 3x V100 y 272,70 tok/s en 4x |
| Alternativa IQ4XS/IQ4NL T4 | no disponible | 4 bits compatible llama.cpp | no disponible | no disponible | llama.cpp | Mencionada por el autor para usuarios de llama.cpp |

## Limitaciones y advertencias

- Compatibilidad restringida: el formato `NL4_16` solo lo decodifica VoltaXceed (o forked CUDAXceed); no funciona en llama.cpp estandar ni en vLLM/TGI sin desarrollo propio del loader.
- Requiere 80 GB de VRAM y ~29 GB de RAM adicionales; inviable en GPU consumer.
- Baja disponibilidad de datos: no hay benchmarks de calidad (razonamiento, codigo, matematicas) ni longitud de contexto oficial publicada; solo cifras de rendimiento del propio autor.
- Solo soporta ingles, coreano y chino; no hay castellano.
- Naturaleza "uncensored": al eliminar rechazos por contenido, aumenta el riesgo de generar contenido sensible o ilegal si se expone sin filtros de salida. Requiere moderacion en produccion.
- Riesgo de alucinacion propio de modelos MoE cuantizados de gran tamano; el autor no reporta evaluaciones factuales.
- Sesgos no documentados: no se detalla la composicion del dataset de calibracion ("300K Uncensored tokens"), lo que dificulta auditar sesgos.
- Licencia qwen-community-1.0: conviene revisar el termino del enlace LICENSE antes de uso comercial; los tags `other` y `qwen-community-1.0` implican condiciones especificas no resumidas en la informacion disponible.
- Es una cuantizacion derivada de terceros (orcarouter, mradermacher); la calidad final depende del proceso de uncensoring de esos modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Repo VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repo CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guia de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Uncensored de orcarouter: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Variantes del autor: https://huggingface.co/karwin7664/VX-P6-NL3-XXS, https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS, https://huggingface.co/karwin7664/VX-P6-NL3-CNY256, https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Patrocinio: https://github.com/sponsors/wjsghk7664
