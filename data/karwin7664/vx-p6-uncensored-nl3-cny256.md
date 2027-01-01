# karwin7664/VX-P6-Uncensored-NL3-CNY256

## Resumen

VX-P6-Uncensored-NL3-CNY256 es una cuantización no lineal de 3 bits (tipos `NL3_32` / `NL3_8`, con empaquetado L4, calibración por imatrix de 300.000 tokens y Hessian column-Nyström de rango 256 con block-LDLQ) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, publicado por el usuario karwin7664. Está construida íntegramente desde el checkpoint `Q8_0` del modelo base sin reutilizar bytes del modelo original, y va dirigida específicamente al motor de inferencia VoltaXceed (versión >= 0.1.1), un fork de llama.cpp orientado a GPUs Volta (V100 / Titan V).

El modelo hereda la arquitectura `qwen4exp` del base: 48 capas, configuración MoE `512E-K10` y 176.943.899.520 parámetros totales según los metadatos del Hub. El repositorio ocupa 86,2 GB, distribuyendo las capas densas y las 27 capas MoE enrutadas en los shards 1-3 (55,5 GB, residentes en VRAM) y la tabla PLE de 28,8 GB en el shard 4, mapeada desde la caché de páginas del host.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo MoE abliterado de ~177.000 millones de parámetros en 64 GB de VRAM (por ejemplo, 4× V100-16GB) con 0 fallos de expertos; por otro, incluye un `mtp.vxd` universal de 1,89 GB que, según el autor, aporta +5,01 tok/s frente al head uncensored heredado. La licencia es `qwen-community-1.0`, y los idiomas declarados en model card son en, ko y zh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4exp` (48 capas, `512E-K10`) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | No disponible (configuracion MoE `512E-K10`, top-k no detallado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NL3 (no lineal 3 bits): `NL3_32` y `NL3_8` en expertos/densos; `IQ4_NL` para la tabla PLE; `Q4_K` para el head MTP; fuente `Q8_0` |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | GGUF (shards), con fichero auxiliar `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen4exp`, un transformer de mezcla de expertos con 48 capas y configuración `512E-K10`: 512 expertos con 10 activos por token. Sobre esa base se aplica la cuantización NL3 del autor, que combina empaquetado L4 de bits, calibración mediante imatrix de 300.000 tokens, Hessian column-Nyström de rango 256 y descomposición block-LDLQ. Todos los tensores densos y las 27 capas MoE enrutadas en `NL3_32`/`NL3_8` se recuantizan desde `Qwen3.8-Flash-Next-Uncensored-Q8_0` sin préstamo de bytes del modelo base (`copied_from_base_models_bytes = 0`). La tabla PLE de 28,8 GB (shard 4) se recompila en `IQ4_NL`.

El proceso de abliteración (eliminación de rechazos) procede del modelo intermedio `orcarouter/Qwen3.8-Flash-Next-Uncensored`, no de este repositorio. Se incluye un `mtp.vxd` de 1,89 GB (huella `5a393b88a1ee86be`) que combina el cuerpo MTP de 1 capa entrenado en el base oficial con el head compacto `Q4_K` alineado del base; según el autor, ofrece +5,01 tok/s sobre el head uncensored heredado en 4× V100 NVLink. No se detallan datos de entrenamiento (tokens totales, composición del dataset, RLHF/DPO) del modelo base en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generación de código: no se documentan benchmarks ni capacidades declaradas más allá de la generación de texto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Multilingüe en inglés, coreano y chino.
- Modo sin censura (abliterated): el modelo intermedio elimina los rechazos del modelo base.
- Decodificación especulativa mediante MTP (`mtp.vxd`, verificación multi-token, `speculative-decoding`).
- Etiquetas `uncensored`, `abliterated` y `moe` en las metadatas del repositorio.

## Casos de uso

- Inferencia de un MoE de ~177.000 millones de parámetros en hardware Volta: con los shards 1-3 (55,5 GB) en 64 GB de VRAM y la tabla PLE en caché de páginas del host, se consigue un modelo grande con 0 fallos de expertos en 4× V100-16GB.
- Despliegue de bajo coste en GPUs legacy: los forks VoltaXceed/TuringXceed/AmpereXceed/AdaXceed/HopperXceed/BlackwellXceed permiten ejecutar los tipos `NL3_*` con kernels CUDA nativos sin re-cuantizar.
- Aceleración con decodificación especulativa: el `mtp.vxd` de 1,89 GB añade +5,01 tok/s según el autor, útil en bucles de generación interactiva sobre V100 NVLink.
- Experimentación con modelos sin filtros de seguridad en investigación de alineamiento y seguridad: el modelo permite estudiar comportamiento sin rechazos en tareas de evaluación adversarial.
- Generación de código o texto en inglés, coreano y chino con un único checkpoint multilingüe suficientemente grande para tareas complejas.
- Procesamiento batch en servidores con 64 GB de VRAM donde no cabe una cuantización FP16/BF16 del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato medido es la mejora de +5,01 tok/s del `mtp.vxd` frente al head uncensored legado, medido por el autor en 4× V100 NVLink.

## Requisitos de hardware

- VRAM estimada para inferencia: 55,5 GB en GPU (shards 1-3 residentes) + 28,8 GB del shard 4 (PLE) mapeados desde RAM del host.
- Configuración de referencia: 4× V100-16GB con NVLink = 64 GB de VRAM; el modelo cabe con 0 fallos de expertos.
- GPUs recomendadas: V100/Titan V (Volta, `sm_70`, VoltaXceed nativo); también soportado en Turing, Ampere (A100), Ada, Hopper (H100/H200) y Blackwell mediante los forks correspondientes de CUDAXceed.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en 3090 (24 GB) por el tamaño de los shards; requeriría múltiples GPUs o descarga parcial a RAM.
- Opciones de despliegue: CUDAXceed / VoltaXceed; `llama.cpp` estándar NO soporta los tipos personalizados `NL3_*`. Repos de forks disponibles para `sm_75`, `sm_80/86`, `sm_89`, `sm_90a`, `sm_100a`/`sm_120a`/`sm_121a`. También hay plantillas 1-click en Vast.ai y RunPod.
- Latencia y throughput: no disponibles, salvo la mejora de +5,01 tok/s con `mtp.vxd` en 4× V100 NVLink.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-CNY256 | 176,9B (MoE `512E-K10`) | No disponible | NL3 (3-bit no lineal), GGUF | qwen-community-1.0 | Hub, 1342 descargas |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | safetensors (base) | qwen-community-1.0 | Hub (base oficial) |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | No disponible | No disponible | safetensors | No disponible | Hub (intermedio) |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | No disponible | No disponible | GGUF estándar | No disponible | Hub (intermedio) |

Los tres modelos comparables son los eslabones de la cadena de cuantización desde los que deriva este checkpoint; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de 3 bits no lineal (NL3): riesgo de degradación de precisión frente al `Q8_0` original, especialmente en tareas de razonamiento y código, no cuantificada en la documentación.
- Compatibilidad restringida: solo funciona con CUDAXceed/VoltaXceed y sus forks; `llama.cpp` estándar y los runners habituales (vLLM, Ollama, TGI) no soportan los tipos `NL3_32`/`NL3_8`.
- Modelo abliterated: eliminación de rechazos; adecuado solo para investigación y escenarios que exijan contenido sin filtros, no para despliegues con requisitos de seguridad o cumplimiento.
- Idiomas soportados limitados a inglés, coreano y chino; no se declara soporte de español.
- Licencia `qwen-community-1.0`: restricciones de uso comercial no detalladas en la información disponible; revisar `LICENSE` antes de uso en producción.
- Tamaño de 86,2 GB en disco y necesidad de 55,5 GB de VRAM + 28,8 GB de RAM del host: fuera del alcance de una única GPU de consumo.
- Datos de contexto máximo, top-k de expertos activos y benchmarks no disponibles; no se puede evaluar el rendimiento real sin probarlo en el hardware objetivo.
- Viñetas y enlaces de la model card corresponden al ecosistema CUDAXceed del autor (verificación externa no disponible).

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo intermedio uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Setup interactivo y simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
