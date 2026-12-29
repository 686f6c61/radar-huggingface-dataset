# karwin7664/VX-P6-NL3-XXS

## Resumen

VX-P6-NL3-XXS es una cuantización no lineal personalizada de 3 bits (NL3_32) del modelo Qwen3.8-Flash-Next, desarrollada por el usuario karwin7664 para su motor de inferencia VoltaXceed, orientado a GPUs NVIDIA Volta (V100). El modelo base es un transformer MoE de 48 capas con 512 expertos (configuración 512E-K10) y aproximadamente 177.000 millones de parámetros totales según los metadatos del Hub.

El problema que resuelve es ejecutar un modelo MoE de gran tamaño en configuraciones de 48 GB de VRAM (por ejemplo, 3× V100 de 16 GB o 1× GPU de 48 GB). Para ello, el shard principal ocupa 46,5 GB con todos los pesos densos, de atención y de expertos enrutados (19 capas enrutadas en NL3_32), mientras que la tabla PLE (28,8 GB) reside en RAM y se mapea mediante page cache. Incluye además un borrador especulativo MTP (`mtp.vxd`, 1,89 GB) de una capa.

Su relevancia radica en que permite desplegar un modelo de ~177B parámetros en hardware Volta de gama alta mediante decodificación especulativa sin pérdida (~2,5× de aceleración según el autor) y un formato propietario de cuantización. El modelo está disponible únicamente en los idiomas inglés, coreano y chino, y su ejecución requiere el motor VoltaXceed, ya que llama.cpp estándar no soporta el tipo de tensor NL3_*.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.8-Flash-Next, 48 capas, 512E-K10) |
| Parámetros totales | 176.943.899.520 (~177B, metadatos Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NL3_32 (tipo 51, L4-packed non-linear 3-bit, 2,96 bpw sin PLE); PLE en shard aparte |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (dos shards: 46,52 GB GPU + 28,80 GB PLE) + mtp.vxd (1,89 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base Qwen3.8-Flash-Next (identificado en la model card como `qwen4exp`), un transformer MoE con 48 capas y una configuración de 512 expertos con top-k igual a 10 (512E-K10). La cuantización NL3_32 aplica una codificación no lineal de 3 bits empaquetada en formato L4 (tipo 51) sobre los pesos de expertos enrutados, con un promedio de 2,96 bits por peso (sin contar la tabla PLE). De las 48 capas, 19 capas enrutadas usan NL3_32; el resto de pesos densos y de atención se empaquetan en el shard 1.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), ya que la model card se limita a documentar el proceso de cuantización. Se destaca la inclusión de un borrador especulativo de una capa (`mtp.vxd`, Multi-Token Prediction) con fingerprint 5a393b88a1ee86be, que VoltaXceed detecta automáticamente para decodificación especulativa con 0 mismatches y ~2,5× de aceleración en decodificación.

## Capacidades

- Generación de texto en inglés, coreano y chino.
- Razonamiento y conversación multi-turno (pipeline text-generation, tag conversational).
- Decodificación especulativa mediante el módulo MTP incluido (mtp.vxd) en VoltaXceed.
- Ejecución como servidor compatible con endpoints (`endpoints_compatible`, `vx serve`).
- Compatibilidad con el ecosistema CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed).
- No se documentan capacidades de tool calling, agentes, visión o audio en la información disponible.

## Casos de uso

- Despliegue de un MoE de ~177B en granjas de V100 (3×16 GB): el shard de 46,5 GB cabe en 48 GB de VRAM dejando margen para KV cache, y la tabla PLE (28,8 GB) se sirve desde RAM vía page cache.
- Aceleración de inferencia en producción con decodificación especulativa: el mtp.vxd incluido permite ~2,5× de velocidad de decodificación sin pérdida (0 mismatches), reduciendo la latencia por token sin GPUs adicionales.
- Servicio de texto multiidioma (en/ko/zh): el modelo cubre inglés, coreano y chino, adecuado para aplicaciones de generación de texto de entrada/salida en esos tres idiomas mediante el modo `vx serve` con endpoints compatibles.
- Experimentación con cuantización no lineal de 3 bits: investigadores pueden evaluar el impacto de NL3_32 frente a formatos estándar en tareas de generación y comparar contra el GGUF de referencia ISTA-DASLab Qwen3.8-Flash-Next-GSQ-RCO-GGUF.
- Integración en stacks existentes basados en CUDAXceed: los forks por arquitectura permiten mover el mismo checkpoint entre Volta, Turing, Ampere, Ada, Hopper y Blackwell sin recodificar pesos.
- Prototipado en investigación de modelos MoE a gran escala con presupuesto de VRAM restringido (2×24 GB o 1×48 GB), aprovechando el particionado GPU/RAM del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es la aceleración de ~2,5× en decodificación con decodificación especulativa y 0 mismatches.

## Requisitos de hardware

- VRAM estimada: 46,5 GB para el shard principal (GPU) más 28,8 GB de tabla PLE en RAM con page cache; total GPU recomendada de 48 GB.
- Configuraciones objetivo: 3× V100 de 16 GB, 2× GPU de 24 GB o 1× GPU de 48 GB.
- GPU recomendadas: V100/Titan V (sm_70) como objetivo nativo de VoltaXceed; compatible con Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a) vía los forks correspondientes.
- No cabe en GPUs de consumo intermedias; el shard de 46,5 GB descarta GPUs consumer de 24 GB o menos en configuración de una sola tarjeta.
- Opciones de despliegue: VoltaXceed (`vx chat` / `vx serve --stages auto --host 0.0.0.0 --port 8080`) y el hub CUDAXceed. llama.cpp estándar no soporta los tipos NL3_*.
- Latencia y throughput: no disponibles; el autor declara ~2,5× de aceleración en decodificación con decodificación especulativa (mtp.vxd).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor/Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-NL3-XXS | ~177B totales (MoE) | no disponible | NL3_32 (3-bit, 46,5 GB GPU + 28,8 GB PLE) | qwen-community-1.0 | VoltaXceed / CUDAXceed |
| VX-P6-NL3-CNY256 (mismo autor) | ~177B totales (MoE) | no disponible | NL3_32, 55,5 GB; compatibilidad DFlash2 completa | qwen-community-1.0 | VoltaXceed / CUDAXceed, requiere 64 GB+ |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | ~177B totales (MoE, según base) | no disponible | GSQ-RCO en GGUF | no disponible | llama.cpp estándar |
| Qwen/Qwen3.8-Flash-Next (base) | ~177B totales (MoE) | no disponible | pesos completos | no disponible | transformers / vLLM (no verificado en la información) |

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: los pesos usan el tipo propietario NL3_32 (tipo 51), decodificado solo por VoltaXceed ≥ v0.1.1 y el ecosistema CUDAXceed.
- Únicamente se declaran inglés, coreano y chino; no se documenta capacidad en castellano ni en otros idiomas.
- Licencia qwen-community-1.0 (marcada como "other" en el Hub): es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Riesgo de alucinación inherente a cuantizaciones agresivas de 3 bits: no existen benchmarks publicados que cuantifiquen la degradación frente al modelo base.
- No se han publicado resultados de benchmarks; la competitividad del modelo no está verificada de forma independiente.
- Requiere hardware específico (48 GB de VRAM GPU + ~29 GB de RAM para la tabla PLE); el mapeo de la PLE vía page cache puede degradar el rendimiento si la RAM es limitada.
- Los datos sobre contexto, parámetros activos y entrenamiento no están disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base (cuantización de referencia): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Variante sin censura: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
