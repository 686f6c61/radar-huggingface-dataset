# functionletere/FLFT

## Resumen

FLFT (Frozen Localized Fine-Tuning) es un framework en Python, con licencia MIT y desarrollado por el usuario functionletere, para realizar fine-tuning localizado de bajo consumo de VRAM sobre modelos Transformer e híbridos sin retropropagar a través del modelo base congelado. En lugar de actualizar los pesos del modelo, FLFT extrae estados ocultos desconectados (`sg(h_l)`) de capas intermedias mediante forward hooks de PyTorch y los inyecta en una red lateral entrenable con residual con compuerta (`h_final = sg(h_base) + tanh(α) · Δ(taps)`).

El repositorio de Hugging Face `functionletere/FLFT` no contiene pesos de un modelo, sino el código del framework junto con configuraciones y scripts de ejemplo orientados a Qwen3.5-4B-Base (configuración `qwen35_4b_target2.toml`) y a un modelo derivado denominado Argo2-4B con modos de razonamiento OFF/LOW/HIGH/MAX y extensión de contexto YaRN hasta 1M. La relevancia actual reside en que propone una alternativa a LoRA/QLoRA que mantiene los bloques del modelo base estrictamente congelados bajo `torch.inference_mode()`, reduce el coste de memoria en entrenamiento multiepoca mediante caché de estados cuantizados y ofrece detección automática de backends CUDA, ROCm, Vulkan, MPS y CPU.

No se dispone de información sobre parámetros, contexto o idiomas de ningún modelo concreto publicado bajo este identificador; los datos técnicos disponibles describen la arquitectura del framework y su configuración de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework de fine-tuning sobre Transformer / híbridos; red lateral con residual con compuerta (AT Gated Residual, 4 flujos de rango 256); bloques GatedDeltaNet y BlockSparseAttention en la conversión de arquitectura |
| Parametros totales | No disponible (no se publican pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1M mediante extensión YaRN (configuración de ejemplo sobre Qwen3.5-4B-Base) |
| Tipos de cuantizacion | Caché de estados en INT8 simétrico por token o FP8 en CUDA; cuantización de pesos del modelo base no especificada |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (caché mmap y exportación de adaptador); conversión a GGUF documentada |

## Arquitectura y entrenamiento

FLFT no entrena el modelo base: lo mantiene congelado y captura estados ocultos de capas seleccionadas (por ejemplo, capas 4, 8 y 32 en el diagrama de la model card) mediante forward hooks, clonando los tensores fuera del contexto de inferencia para alimentar redes laterales con autograd activado. La red lateral emplea una inicialización asimétrica cero: `W_up = 0` (identidad exacta en el paso 0, similitud coseno 1.0) y `alpha = 1.0` (`tanh(1.0) ≈ 0.7616`), evitando el punto de silla de gradiente nulo que aparece cuando ambos parámetros se inicializan a cero. El residual con compuerta adaptativa (AT) usa 4 flujos paralelos de bajo rango (`rank = 256`) con un router por token y RMSNorm.

El entrenamiento dispone de dos modos: el Modo A (streaming) ejecuta el forward del modelo base y actualiza la red lateral en línea en cada paso, adecuado para datasets grandes con poco disco; el Modo B (pre-caché) almacena en la primera época los estados de las capas objetivo cuantizados (INT8 simétrico por token o FP8 en CUDA) junto con las etiquetas en safetensors con mmap, y a partir de la segunda época descarga todos los bloques del transformer conservando solo `final_norm` y `lm_head`. El framework incluye además un módulo de proyección de arquitectura con copia directa o proyección truncada por SVD y calibración de varianza por capa, bloques GatedDeltaNet (regla delta con compuerta y q, k normalizados en L2) y BlockSparseAttention (ventana local más sink global con máscara causal), y extensión de contexto YaRN según Peng et al. (2023) con preservación explícita de `rope_theta` para la conversión de HF a GGUF.

## Capacidades

- Fine-tuning de bajo consumo de VRAM sin retropropagar por el modelo base congelado.
- Extracción no invasiva de estados ocultos mediante forward hooks sin modificar el código fuente del modelo base.
- Entrenamiento en dos modos: streaming en línea y pre-caché multiepoca con descarga de bloques del transformer.
- Caché de estados cuantizados en INT8 simétrico por token o FP8 en CUDA, con almacenamiento en safetensors y mmap.
- Detección automática de backend: CUDA (incluido ROCm/HIP de AMD), Vulkan, MPS y CPU, con staging de caché zero-copy en arquitecturas de memoria unificada.
- Conversión de arquitectura proyectada por configuración: bloques GatedDeltaNet y BlockSparseAttention, proyección por SVD y calibración de varianza.
- Extensión de contexto hasta 1M mediante YaRN con parámetros `beta_fast`, `beta_slow` y `attention_factor`.
- Modos de razonamiento en tiempo de ejecución OFF/LOW/HIGH/MAX en la configuración Argo2-4B.
- Exportación de adaptadores MIT y verificación de conversión a GGUF.
- Carga de datos con empaquetado de secuencias mediante orjson.

## Casos de uso

- Fine-tuning de modelos de 4B en GPUs de consumo: FLFT permite adaptar Qwen3.5-4B-Base manteniendo los bloques del transformer congelados y entrenando solo la red lateral (rango 256), lo que reduce la huella de memoria frente a un fine-tuning completo.
- Iteración rápida de SFT multiepoca: el Modo B cachea los estados de las capas objetivo en la primera época y descarga los bloques del transformer en las siguientes, acelerando el ciclo de experimentación sobre datasets de instrucciones.
- Adaptación en equipos con memoria unificada: la detección automática de Vulkan, MPS y CPU con staging zero-copy permite ejecutar el pipeline en APUs con memoria compartida y en Apple Silicon sin kernels específicos de CUDA.
- Conversión de arquitecturas híbridas: el módulo de proyección permite transformar un Transformer estándar en un modelo con bloques GatedDeltaNet y atención dispersa por bloques, con calibración de varianza para preservar la escala de las activaciones.
- Extensión de contexto a 1M tokens: la implementación de YaRN con preservación de `rope_theta` permite ampliar la ventana de atención de modelos existentes y mantener la compatibilidad en la conversión posterior a GGUF.
- Evaluación comparativa de métodos de fine-tuning eficiente: el script `bench_qlora_vs_flft.py` ejecuta una comparativa justa de 2.000 muestras, longitud de secuencia 256, batch 4 y 2 épocas entre QLoRA y FLFT Modo B.
- Despliegue en entornos AMD: el soporte de ROCm/HIP y Vulkan permite entrenar y ejecutar en GPUs AMD sin depender exclusivamente del ecosistema CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un archivo `BENCHMARK_REPORT.md` con comparativas QLoRA/LoRA, perplejidad en SFT japonés held-out, `llama-bench` sobre Vulkan y Needle-in-a-Haystack, pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no publica pesos de modelo; depende del modelo base sobre el que se aplique FLFT).
- GPU recomendadas: no disponible; el framework detecta CUDA (incluido ROCm/HIP), Vulkan, MPS y CPU.
- Compatibilidad con GPU de consumo: no confirmada con datos; el diseño de bajo VRAM y el soporte de memoria unificada apuntan a ese escenario, pero no hay cifras publicadas.
- Opciones de despliegue: el framework es de entrenamiento y exportación de adaptadores; la conversión a GGUF está documentada y se menciona `llama-bench` para pruebas sobre Vulkan. No se indican integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | FLFT | QLoRA | LoRA |
|---|---|---|---|
| Tipo | Framework de fine-tuning con red lateral | Fine-tuning con cuantización de 4 bits | Fine-tuning con adaptadores de bajo rango |
| Pesos del modelo base | Congelados bajo `torch.inference_mode()` | Congelados en 4 bits | Congelados |
| Parámetros entrenables | Red lateral AT (4 flujos, r=256) | Adaptadores LoRA | Adaptadores LoRA |
| Retropropagación por el base | No | No | No |
| Modo multiepoca sin bloques del base | Sí (Modo B con caché) | No documentado | No documentado |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Repositorio de código en Hugging Face | Ampliamente disponible | Ampliamente disponible |

## Limitaciones y advertencias

- El repositorio no publica pesos de modelo: es un framework de código, por lo que no puede evaluarse como modelo de lenguaje de forma directa.
- No hay datos de benchmarks numéricos en la información proporcionada; las afirmaciones de eficiencia deben verificarse con `BENCHMARK_REPORT.md`.
- La inicialización asimétrica cero (`W_up = 0`, `alpha = 1.0`) es un detalle crítico: una configuración incorrecta puede provocar gradientes nulos en el primer paso.
- El Modo B requiere espacio en disco para la caché de estados cuantizados en safetensors; el tamaño depende del número de capas objetivo, la longitud de secuencia y el tamaño del dataset.
- Los kernels Triton opcionales solo están disponibles en CUDA; en Vulkan, MPS y CPU se recurre a operaciones PyTorch, con posible menor rendimiento.
- La extensión de contexto a 1M mediante YaRN no viene acompañada de datos publicados de degradación de calidad en ventanas largas.
- Los modos de razonamiento OFF/LOW/HIGH/MAX se describen para la configuración Argo2-4B, sin métricas publicadas de su efecto.
- La licencia MIT del framework no cubre las licencias de los modelos base sobre los que se aplique; deben revisarse por separado.
- No se especifican idiomas soportados ni sesgos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/functionletere/FLFT
- Informe de benchmarks referenciado en la model card: BENCHMARK_REPORT.md (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
