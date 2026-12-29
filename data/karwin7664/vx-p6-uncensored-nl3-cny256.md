# karwin7664/VX-P6-Uncensored-NL3-CNY256

## Resumen
VX-P6-Uncensored-NL3-CNY256 es una cuantización de 3 bits no lineal (tipos `NL3_32` y `NL3_8`) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, un MoE derivado de Qwen/Qwen3.8-Flash-Next con arquitectura `qwen4exp` de 48 capas y topología `512E-K10`. Lo publica el usuario karwin7664 dentro del ecosistema VoltaXceed/CUDAXceed, un conjunto de motores de inferencia orientados a GPUs NVIDIA antiguas (Volta `sm_70` y superiores), y está pensado para ejecutarse en configuraciones de 64 GB de VRAM con 4x V100-16GB o superiores. El repositorio pesa 86,2 GB y los metadatos del Hub declaran 176.943.899.520 parámetros totales.

El interés de esta ficha es doble. Por un lado, es un ejemplo de cuantización agresiva de un modelo MoE grande para hardware histórico (Volta), con un esquema propio (column-Nyström rank-256 block-LDLQ, calibración imatrix de 300.000 tokens) que no es compatible con `llama.cpp` estándar. Por otro lado, el modelo es una versión "abliterated"/uncensored, lo que implica que los filtros de seguridad del modelo original han sido eliminados deliberadamente y que su uso en producción conlleva riesgos regulatorios y reputacionales.

Es relevante ahora porque ilustra una tendencia: modelos de más de 170.000 millones de parámetros comprimidos a 3 bits para caber en GPUs de 16 GB por nodo, acompañados de decodificación especulativa (MTP) y de motores de inferencia alternativos al stack habitual. Los datos de arquitectura, cuantización y rendimiento provienen de la model card; el resto de especificaciones está marcado como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`general.architecture = "qwen4exp"`), 48 capas, topología `512E-K10` |
| Parametros totales | 176.943.899.520 (~176,9 B, según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits no lineal propio (`NL3_32` / `NL3_8`, empaquetado L4, tipos de tensor 51/53) para tensores de expertos; `IQ4_NL` para la tabla PLE; `Q4_K` en la cabeza MTP compacta |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | `other` / `qwen-community-1.0` (enlace a LICENSE en el repo) |
| Formato de pesos | GGUF (con cuantización propietaria NL3) y `mtp.vxd` para decodificación especulativa |
| Tamano del repositorio | 86,2 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next; orcarouter/Qwen3.8-Flash-Next-Uncensored; mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF |
| Descargas / likes | 1.352 descargas, 0 likes |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo es una cuantización de un MoE de 48 capas con topología `512E-K10` (512 expertos, K=10 expertos activos por token según la nomenclatura). Los expertos enrutados se cuantizan con los tipos `NL3_32` y `NL3_8`, un esquema de 3 bits no lineal empaquetado en L4 que, según la model card, emplea una calibración con imatrix de 300.000 tokens, una Hessiana por columnas con rango Nyström 256 y block-LDLQ. La tabla PLE se cuantiza en `IQ4_NL` (28,8 GB en el Shard 4) y el resto de tensores densos se recalcula desde la fuente `Q8_0`. La model card insiste en que la cuantización es "100 % fresca" (cero bytes copiados del modelo base sin censura), partiendo de `Qwen3.8-Flash-Next-Uncensored-Q8_0`.

La cuantización está acoplada a kernels CUDA/Tensor Core propios de VoltaXceed; los tipos `NL3_*=51/53` no son compatibles con `llama.cpp` estándar. El repo incluye un `mtp.vxd` de 1,89 GB (cabeza MTP de 1 capa + cabeza compacta `Q4_K` alineada con el modelo base) y admite una variante opcional Gen3 DFlash2 para decodificación especulativa. Según la model card, en 4x V100 con NVLink el MTP da 297,48 tok/s frente a 292,47 tok/s de la cabeza uncensored heredada (+5,01 tok/s), y con DFlash2 315,47 frente a 304,97 tok/s (+10,50 tok/s), con cero discrepancias garantizadas por verificación exacta contra el objetivo. No se detallan el corpus de entrenamiento original, el número de tokens vistos ni si hubo RLHF/DPO en el modelo base Qwen3.8-Flash-Next: no disponible.

## Capacidades
- Generación de texto conversacional multilingüe en inglés, coreano y chino.
- Razonamiento y diálogo multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Decodificación especulativa mediante MTP (`mtp.vxd`) y, opcionalmente, DFlash2 Gen3.
- Cuantización de pesos extremadamente agresiva (3 bits no lineales) con residencia parcial en VRAM y PLE mapeada desde la caché de página de la RAM del host.
- Compatibilidad de endpoints (`endpoints_compatible` en los tags del Hub).
- Comportamiento "uncensored"/"abliterated": el modelo no aplica los filtros de seguridad del modelo original.
- Tool calling / function calling: no disponible (la model card no lo documenta).
- Agentes y razonamiento multi-paso explícito: no disponible.
- Vision, audio u otras modalidades: no disponibles (modelo text-only).

## Casos de uso
- **Investigación sobre cuantización de MoE**: evaluar cómo se degrada un MoE de ~177 B parámetros a 3 bits no lineales con imatrix de 300.000 tokens y Hessiana Nyström frente a cuantizaciones estándar (`Q4_K_M`, `IQ3_XXS`). Adecuado porque el repo documenta el pipeline exacto de cuantización y los ficheros de shards.
- **Recuperación de hardware Volta**: desplegar un modelo de 177 B en 4x V100-16GB (64 GB) con shards 1-3 residentes en VRAM (55,5 GB) y PLE desde RAM del host, aprovechando kernels CUDA propios sin soporte en `llama.cpp`.
- **Generación de texto en inglés, coreano y chino**: traducción, resumen y reescritura en esos tres idiomas en entornos internos donde no se requiere moderación de contenido.
- **Estimación de rendimiento con decodificación especulativa**: usar el `mtp.vxd` incluido para medir el impacto de MTP de 1 capa y DFlash2 en throughput (documentado entre 297 y 315 tok/s en 4x V100 NVLink).
- **Prototipado de agentes conversacionales internos**: construir asistentes conversacionales sin filtros para áreas de investigación de seguridad, red teaming o estudios de sesgo, donde el comportamiento sin censura es el objeto de estudio.
- **Pruebas de latencia y memoria en entornos de laboratorio**: validar configuraciones de offload parcial (VRAM + RAM) y verificar que no se producen expert misses.
- **Evaluación comparativa de motores de inferencia**: comparar VoltaXceed frente a CUDAXceed y sus forks (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) en el mismo modelo y cuantización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye datos de throughput de decodificación especulativa medidos en 4x V100 con NVLink:

| Configuración | Throughput (tok/s) |
|---|---|
| MTP con `mtp.vxd` incluido | 297,48 |
| MTP con cabeza uncensored heredada | 292,47 |
| MTP + DFlash2 Gen3 (incluido) | 315,47 |
| MTP + DFlash2 Gen3 (cabeza heredada) | 304,97 |
| Decodificación MoE single-token sin MTP | 115,22 (dato parcial en la model card) |

No hay resultados de MMLU, HumanEval, GSM8K ni de evaluación de calidad tras la cuantización.

## Requisitos de hardware
- **VRAM**: la model card indica que los shards 1-3 ocupan 55,5 GB y permanecen residentes en VRAM; el shard 4 (tabla PLE, 28,8 GB) se mapea desde la caché de página de la RAM del host. En la práctica se necesita un host con al menos ~60 GB de RAM libre además de la VRAM.
- **GPU de referencia**: 4x V100-16GB con NVLink (64 GB en total). Compatible, según el ecosistema CUDAXceed, con Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`).
- **GPU de consumo**: no cabe en una única GPU de consumo (RTX 4090, 24 GB) dado el volumen de shards residentes; no disponible si existe una variante reducida.
- **Motores de inferencia**: VoltaXceed >= v0.1.1 (motor principal para este checkpoint) y el hub CUDAXceed con sus forks por arquitectura. `llama.cpp` estándar **no** soporta los tipos `NL3_32`/`NL3_8`.
- **Latencia y throughput**: solo se documentan los valores de decodificación especulativa en 4x V100 NVLink recogidos en la tabla anterior. Throughput para prompts largos o prefill: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-CNY256 (este) | 176,9 B (MoE 48 capas, 512E-K10) | no disponible | 297-315 tok/s en 4x V100 NVLink (MTP) | other / qwen-community-1.0 | GGUF propietario NL3, solo VoltaXceed/CUDAXceed |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-1.0 (según modelo base) | Pesos originales, motores estándar |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | GGUF/safetensors estándar |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF estándar compatible con llama.cpp |

Los parámetros de los modelos de la comparativa no aparecen en la información disponible; se listan como modelos relacionados del árbol `base_model`. No se dispone de datos de benchmarks para establecer una comparación cuantitativa.

## Limitaciones y advertencias
- **Modelo "uncensored"/"abliterated"**: los filtros de seguridad del modelo original se han eliminado deliberadamente. No es apto para aplicaciones de cara al público sin moderación propia y puede generar contenido dañino o ilegal según el contexto.
- **Formato propietario**: los tipos de tensor `NL3_32` (51) y `NL3_8` (53) no funcionan en `llama.cpp`, Ollama, vLLM ni TGI estándar. La ejecución queda ligada a VoltaXceed/CUDAXceed.
- **Sin evaluación de calidad**: no hay benchmarks publicados; no se conoce la pérdida de calidad frente al `Q8_0` original ni frente a versiones no uncensored.
- **Cobertura de idiomas limitada**: solo se declaran en, ko y zh; el castellano no está soportado de forma declarada.
- **Longitud de contexto no especificada**: no disponible, lo que impide planificar casos de uso con contextos largos.
- **Riesgo de alucinación**: no cuantificado en la model card.
- **Licencia `qwen-community-1.0`**: conviene revisar el archivo LICENSE del repo antes de uso comercial; no se detallan las cláusulas en la información disponible.
- **Datos de contexto/entrenamiento ausentes**: no se documentan corpus, tamaño efectivo de contexto, RLHF/DPO ni sesgos conocidos.
- **Reputación de la variante**: 0 likes y un único autor en un fork personal; no es un checkpoint oficial de Qwen.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantización GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- CUDAXceed (hub de motores): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (motor objetivo, V100): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Configuración GPU interactiva: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Sponsorship: https://github.com/sponsors/wjsghk7664
- X (@CudaXceed): https://x.com/CudaXceed
