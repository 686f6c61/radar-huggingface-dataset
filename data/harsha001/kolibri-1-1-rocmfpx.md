# Harsha001/Kolibri-1.1-ROCmFPX

## Resumen

Kolibri-1.1-ROCmFPX es una cuantización no oficial del modelo Kolibri-1.1 de Aleph Alpha, un modelo de razonamiento de tipo mezcla de expertos (MoE) de 75.112.720.979 parámetros totales con aproximadamente 3.400 millones de parámetros activos por token, diseñado para alemán e inglés. Esta variante, publicada por el usuario Harsha001, convierte los pesos originales a los formatos ROCmFPX (ROCmFP4 y ROCmFPX de 8 bits), pensados para GPUs AMD mediante Vulkan y HIP/ROCm, con especial atención al hardware Strix Halo (gfx1151) de 128 GB de memoria unificada.

El modelo base incorpora atención dispersa para contextos largos, modo de razonamiento y soporte de tool calling. La cuantización reduce el peso en disco desde los 75 GB del BF16 hasta 40,2 GB en el caso de 4 bits, manteniendo una perplejidad de 8,641 frente a 8,540 del Q8_0 de referencia según las mediciones del autor sobre WikiText-2.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 75B en hardware de consumo AMD de gama alta, algo inviable con los pesos completos. No obstante, requiere un fork específico de llama.cpp (rama `kolibri-1.1` de ROCmFPX) y, según el propio autor, los ficheros no han sido probados todavía en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (sparse attention) y redondeo de claves/valores a NVFP4 |
| Parametros totales | 75.112.720.979 |
| Parametros activos | ~3.400 millones por token |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo del autor con `-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q4_0_ROCMFP4_STRIX (4 bits, recomendada) |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tipos propietarios ROCmFPX/ROCmFP4) |

## Arquitectura y entrenamiento

El modelo base Kolibri-1.1 es un transformer de mezcla de expertos con unos 75.100 millones de parámetros totales y aproximadamente 3.400 millones activos por token, lo que lo sitúa en la categoría de MoE disperso de gran tamaño pero coste de inferencia contenido. Incorpora atención dispersa para manejar contextos largos con menor coste computacional y, según la model card, redondea sus claves y valores de atención a NVFP4 tal como se hizo durante el entrenamiento, lo que requiere un operador ggml específico (`ROUND_NVFP4`).

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. Esta variante concreta no reentrena el modelo: parte de los pesos FP8 del modelo base, los deconvierte a BF16, genera una importance matrix con un texto de calibración general (`calibration_datav3`) en fragmentos de 4096 tokens y aplica `llama-quantize --imatrix` con `LLAMA_ROCMFPX_TENSOR_SCALE=1`. Este último ajuste multiplica cada tensor de pesos (cada experto en los tensores MoE) por una potencia de dos antes de cuantizar y almacena la inversa en un tensor `.scale` adicional, evitando la pérdida de precisión que provocaría el paso mínimo fijo de la escala por bloque de 32 pesos.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento explícito en modo thinking (etiquetas think).
- Soporte de tool calling y function calling según la model card del modelo base.
- Razonamiento multi-paso y uso en flujos de agentes.
- Atención dispersa para contextos largos, con la salvedad de que con más de una secuencia paralela requiere `--kv-unified`.
- Capacidad multilingüe limitada a alemán e inglés.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistencia técnica en alemán para productos industriales: el modelo puede mantener conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para manuales y documentación técnica extensa en alemán.
- Generación de código con tool calling en pipelines internos: su soporte de function calling permite integrarlo en flujos de CI/CD para tareas de revisión o generación de parches, siempre que el equipo acepte la latencia de un MoE de 75B en hardware AMD.
- Despliegue local en estaciones de trabajo con Strix Halo: con 128 GB de memoria unificada y el fichero de 40,2 GB en 4 bits, es viable ejecutar el modelo en una máquina de escritorio sin GPU de datacenter.
- Procesamiento de documentos largos en alemán: la atención dispersa y la ventana de 32K permiten resumir o extraer información de contratos y expedientes extensos.
- Agentes de automatización de tareas administrativas: el modo de razonamiento y el tool calling lo hacen apto para orquestar llamadas a APIs en entornos empresariales germanoparlantes.
- Experimentación e investigación en cuantización de bajo bit: los ficheros ROCmFP4 con escalado por tensor sirven como caso de estudio para medir la degradación de un MoE de 75B a 4 bits.
- Chatbot de soporte interno bilingüe alemán-inglés: cubre equipos mixtos sin necesidad de un segundo modelo, aunque no admite otros idiomas.

## Benchmarks y rendimiento

Mediciones del autor sobre WikiText-2 test, 8 fragmentos de 4096 tokens, backend CPU del fork, comparadas contra un Q8_0 estándar de llama.cpp del modelo BF16 (75 GB):

| Fichero | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| Kolibri-1.1-Q8_0_ROCMFPX.gguf | 77,6 GB | 8,577 | 0,0712 | 91,52% |
| Kolibri-1.1-Q4_0_ROCMFP4_STRIX.gguf | 40,2 GB | 8,641 | 0,1433 | 86,40% |
| Q8_0 estándar (referencia) | 75 GB | 8,540 | — | — |

Solo se midió texto en inglés. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 40,2 GB para el fichero de 4 bits y 77,6 GB para el de 8 bits. El autor recomienda empezar por el de 4 bits en un Strix Halo de 128 GB.
- GPU recomendadas: AMD Strix Halo (gfx1151) con 128 GB de memoria unificada; el fork incluye kernels CPU y CUDA para las operaciones de atención dispersa y redondeo NVFP4, pero no kernels Vulkan.
- En GPU de consumo: cabe en un Strix Halo de 128 GB; no se documenta compatibilidad con GPUs de consumo de 24 GB o menos.
- Opciones de despliegue: exclusivamente el fork ROCmFPX (rama `kolibri-1.1`), compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`, ejecutando `llama-server`. llama.cpp estándar, LM Studio y Ollama no cargan estos ficheros.
- Latencia y throughput: no disponibles. El autor advierte que con Vulkan las operaciones pequeñas (atención dispersa, redondeo NVFP4) se ejecutan en CPU y la velocidad será inferior a la posible. Los ficheros no han sido probados en hardware AMD real.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kolibri-1.1-ROCmFPX (esta ficha) | 75,1B | ~3,4B | 32K (config. ejemplo) | Apache-2.0 | GGUF ROCmFPX |
| Aleph-Alpha/Kolibri-1.1-GGUF | 75,1B | ~3,4B | no disponible | Apache-2.0 | GGUF estándar |
| Aleph-Alpha/Kolibri-1-BF16 | 75,1B | ~3,4B | no disponible | Apache-2.0 | safetensors BF16 |

La comparación con modelos de otros fabricantes de tamaño y categoría similares no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Cuantización no oficial: no es un lanzamiento de Aleph Alpha; los posibles fallos de calidad o de carga son responsabilidad del autor del fork.
- No probado en hardware AMD: el propio autor indica que los ficheros no se han testado en GPUs AMD reales, solo en el backend CPU del fork.
- Dependencia de un fork: requiere la rama `kolibri-1.1` de ROCmFPX; llama.cpp estándar, LM Studio y Ollama no los cargan, y las builds antiguas de ROCmFPX tampoco.
- Sin kernels Vulkan para las operaciones de atención dispersa y redondeo NVFP4, lo que degrada el rendimiento en ese backend.
- Idiomas limitados a alemán e inglés; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda seguir la guía de uso responsable de Aleph Alpha enlazada en la model card.
- Con más de una secuencia paralela es obligatorio usar `--kv-unified` por la atención dispersa.
- El escalado por tensor (`LLAMA_ROCMFPX_TENSOR_SCALE=1`) es necesario para preservar precisión en pesos pequeños; omitirlo degrada la calidad de forma significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Kolibri-1.1-ROCmFPX
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Modelo base en BF16: https://huggingface.co/Aleph-Alpha/Kolibri-1-BF16
- GGUF oficial de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Kolibri-1.1-GGUF
- Guía de uso responsable: https://huggingface.co/Aleph-Alpha/Kolibri-1.1/blob/main/RESPONSIBLE_USE.md
- Fork ROCmFPX (rama kolibri-1.1): https://github.com/HarshaVardhan3002/ROCmFPX/tree/kolibri-1.1
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32891
