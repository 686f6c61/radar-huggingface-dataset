# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF es una cuantización de 8 bits del modelo multimodal Muse-Glimmer-30B (desarrollado por meta-models), publicada por el usuario kingjones777 y orientada específicamente al ecosistema AMD Strix Halo. El formato ROCmFPX es un tipo de tensor propio del fork ROCmFPX de llama.cpp, de modo que el archivo no se carga con llama.cpp estándar: requiere un árbol de compilación que incluya tanto la arquitectura `muse-glimmer` como los tipos ROCmFP4. El repositorio pesa 32,7 GB e incluye un proyector de visión BF16 adicional de 3,85 GB.

El modelo base tiene 27.854.794.240 parámetros (aproximadamente 30B según la nomenclatura del autor) y una ventana de contexto de 131.072 tokens, con soporte de entrada image-text-to-text, tool calling y modo de razonamiento configurable mediante etiquetas think. La cuantización mide 26,85 GiB con una tasa efectiva de 8,28 bits por peso, medida en el propio archivo y no tomada de una cifra comercial.

Su relevancia es práctica: permite ejecutar un modelo multimodal de ~30B en un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GB de memoria unificada, con velocidades documentadas de 247,1 tok/s de procesamiento de prompt y 6,76 tok/s de generación, y hasta 11,31 tok/s con decodificación especulativa DFlash.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (no es una arquitectura nativa de llama.cpp upstream; requiere parche) |
| Parámetros totales | 27.854.794.240 (~30B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (cargados y verificados) |
| Tipos de cuantización | Q8_0_ROCMFPX (ggml ftype 111), 8,28 BPW efectivos; atención y feed-forward en ROCmFPX 8-bit (8,25 BPW), cabeza de salida y embedding de entrada en Q8_0 (8,5 BPW), normas y escalas en FP32 |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX) más `mmproj` BF16 para visión |
| Modelo base | meta-models/Muse-Glimmer-30B (relación: cuantizado) |
| Tarea (pipeline) | image-text-to-text |
| Tamaño del modelo | 26,85 GiB (28.826.594.688 bytes) frente a 55.725.514.112 bytes del GGUF BF16 de origen |
| Hardware objetivo | AMD Ryzen AI Max+ 395 / Radeon 8060S / gfx1151; vista previa en gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200, gfx1201 |
| Descargas / likes | 1.985 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es `muse-glimmer`, una arquitectura multimodal que no existe en llama.cpp upstream. El autor del repositorio advierte de que ejecutarla de extremo a extremo exige tres piezas independientes: el grafo de texto, el proyector de visión y el analizador de chat. Las tres se distribuyen en un único parche aplicable, `patches/muse-glimmer-complete.patch` (20 archivos, 81.968 bytes, con `git apply --check` limpio). La cuantización se genera a partir del GGUF BF16 original, no por recuantización de un archivo de menor precisión.

En el plano de la decodificación, el modelo admite un cabeza de borrador de decodificación especulativa DFlash (no MTP), que mejora la generación en prosa de 7,48 tok/s a 11,31 tok/s según las mediciones publicadas. El modo de razonamiento se controla a través de etiquetas think, desactivado por defecto en el comando de ejemplo y activable por petición con `chat_template_kwargs.enable_thinking`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional, con plantilla de chat y analizador que evita fugas de tokens de control.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-muse-glimmer-30B-BF16.gguf`; la verificación de colocación 256×256 pasa siempre que se desactive Flash Attention (`-fa off`).
- Tool calling: en las mediciones publicadas se registran 1/8 llamadas cuando son obligatorias y 0/8 en modo automático, lo que indica que el comportamiento de llamada a herramientas dista de ser fiable en esta configuración.
- Modo de razonamiento activable (etiquetas think), desactivado por defecto.
- Contexto largo de 131.072 tokens, con caché de prompt eficaz (4.864 tokens en caché sobre 4.896 del prompt en el segundo turno).
- Decodificación especulativa opcional con DFlash.
- Capacidad multilingüe: limitada al inglés según los metadatos.

## Casos de uso

- Asistencia conversacional local en equipos con Ryzen AI Max+ 395: el modelo cabe en memoria unificada de 128 GB y mantiene un contexto de 131.072 tokens, lo que permite conversaciones largas con historial extenso sin servicios en la nube.
- Análisis de documentos e imágenes en flujo de trabajo offline: la combinación de entrada multimodal y contexto largo permite alimentar capturas de pantalla o diagramas junto con texto extenso para extraer resúmenes o explicaciones.
- Generación de código en local: el autor reporta 7,4 tok/s en generación de código (media de dos prompts), suficiente para autocompletado interactivo y revisión de fragmentos pequeños en un entorno de desarrollo sin GPU dedicada.
- Integración en Lemonade: el repositorio documenta el alta del binario mediante `lemonade config set llamacpp.rocm_bin` y la descarga con `lemonade pull`, útil para equipos que estandarizan su stack local sobre esa herramienta.
- Experimentación en contextos con capacidad de llamada a herramientas acotada: el modelo funciona en modo obligatorio de tool calling (1/8 en las pruebas), por lo que puede emplearse en prototipos de agentes evaluando primero la tasa de llamadas correctas.
- Inferencia en servidor local con API compatible: `llama-server` expone un endpoint conversacional que se puede consumir desde scripts o clientes que esperan un servidor local de tipo OpenAI, apropiado para pruebas de integración y entornos aislados.
- Validación de infraestructura AMD: el parche y los pesos sirven para verificar que una cadena de compilación ROCm con `GGML_HIP=ON` y `GPU_TARGETS=gfx1151` carga y genera correctamente con los tipos ROCmFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas son de ejecución en Strix Halo:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 19 s |
| Procesamiento de prompt (p1k) | 247,1 tok/s |
| Procesamiento de prompt (p8k) | 257,8 tok/s |
| Generación (p1k) | 6,76 tok/s |
| Generación (p8k) | 5,68 tok/s |
| Generación de código | 7,4 tok/s (media de 2 prompts) |
| Decodificación sin borrador (mediana de 3) | 7,48 tok/s (7,54 / 7,48 / 7,35) |
| Decodificación con DFlash en prosa | 11,31 tok/s |
| Llamadas a herramienta (obligatorio / automático) | 1/8 / 0/8 |
| Caché de prompt en el turno 2 | 4.864 de 4.896 tokens |
| Contexto cargado | 131.072 tokens |
| Corrección en pruebas deterministas | 3/3 (391 / Tokyo / 366) |
| Visión 256×256 | pasa con `-fa off` |

Mediciones realizadas el 24 de noviembre de 2026 con Super Roc 0.20.2, Ryzen AI Max+ 395, 128 GB, una petición cada vez y borrador desactivado salvo indicación.

## Requisitos de hardware

- VRAM/unified memory: 26,85 GiB para los pesos de texto más 3,85 GB del proyector BF16; con 131.072 tokens de contexto hay que reservar además la memoria de la caché KV. En un Ryzen AI Max+ 395 con 128 GB es holgado. En GPU con menos memoria que el modelo, el autor indica que se pueden mantener algunas capas en memoria del sistema a cambio de perder velocidad.
- GPU recomendadas: Radeon 8060S (gfx1151) es el objetivo verificado. La compilación se hace con `-DGMLL_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`.
- Compatibilidad en otras AMD: vista previa funcional en RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1 de superroc; sin velocidades publicadas.
- Consumer GPU: no se confirma funcionamiento en GPUs de NVIDIA ni en GPUs AMD de gama consumo estándar; los tipos ROCmFP4 requieren el fork ROCmFPX y el modelo necesita cerca de 27 GiB solo para los pesos.
- Opciones de despliegue: fork `kingjones30/ROCmFPX` de llama.cpp para compilar `llama-server` y `llama-quantize`; motor Super Roc 0.20.2 para servir el modelo; integración en Lemonade. llama.cpp estándar, Ollama, vLLM y TGI no son compatibles tal cual.
- Throughput y latencia esperados: 6,76 tok/s de generación a contexto 1k, 5,68 tok/s a 8k, 11,31 tok/s con DFlash en prosa, 247-258 tok/s de prompt. Además, el tiempo de carga es de 19 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF | 27,85B | 131.072 | other | GGUF para ROCmFPX | Objetivo Strix Halo, multimodal, 8,28 BPW |
| Muse-Glimmer-30B (GGUF BF16 base) | 27,85B | no disponible | other | Hugging Face | 55,7 GB, el doble de tamaño que esta cuantización |
| Alternativas de ~30B en GGUF estándar para llama.cpp | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la información proporcionada |

No hay datos de rendimiento comparativos frente a otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Dependencia de un árbol de compilación concreto: el archivo no carga con llama.cpp estándar; ha de usarse el fork ROCmFPX con la arquitectura `muse-glimmer` y los tipos ROCmFP4. La verificación del autor es sobre gfx1151 y una fecha determinada (27 de agosto de 2026).
- Vision no está soportada en el build medido con Super Roc según la tabla de métricas, aunque existe una prueba de colocación 256×256 que pasa con `-fa off`; conviene validar la capacidad de visión antes de desplegar en producción.
- Tool calling con fiabilidad baja en las pruebas publicadas (1/8 en modo obligatorio, 0/8 en automático); no es un modelo apto para agentes que necesiten llamadas constantes a herramientas sin evaluación previa.
- Licencia `other`: no se detallan los términos en la información disponible, por lo que no puede asumirse el uso comercial sin revisar las condiciones del modelo base.
- Solo inglés en los metadatos de idioma; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos no evaluados: no hay datos de benchmarks que permitan dimensionar la degradación en dominios específicos.
- Falta de validación en GPUs distintas de Strix Halo: las velocidades publicadas son de una sola configuración y el propio autor invita a reportar resultados en el issue #4.
- Los tipos de tensor ROCmFPX no son reconocidos por Hugging Face, de modo que la cifra de tamaño que muestre la interfaz del Hub puede no coincidir con la real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF
- Fork ROCmFPX con `muse-glimmer`: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream (tipos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de resultados en GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en los metadatos del repositorio)
