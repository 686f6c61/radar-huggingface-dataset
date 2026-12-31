# chatrlabs/Dreampal

## Resumen

Dreampal (publicado en el repositorio `chatrlabs/Dreampal`) es un modelo de generación de imágenes texto-a-imagen de la familia SDXL/Pony, desarrollado por ChatR Labs. Se distribuye como checkpoint de pesos abiertos en formato safetensors y se carga mediante la librería `diffusers`, con soporte declarado para ComfyUI. El repositorio ocupa 13,9 GB y acumula 69.428 descargas y 14 likes en Hugging Face.

El modelo se presenta como una variante sin filtro de prompts ni comprobador de seguridad de salida, orientada a generación local de imágenes con control total por parte del usuario. La etiqueta de pipeline es `text-to-image` y la arquitectura declarada corresponde a Stable Diffusion XL con linaje Pony, incluyendo variantes de muestreo en pocos pasos basadas en DMD2 y LCM.

Es relevante ahora porque combina dos modos de inferencia en un mismo repositorio: una build orientada a calidad (20 pasos, CFG 5.0, sampler `euler_a`) y una build acelerada DMD2 (8 pasos, CFG 1.1, sampler `LCM`), ambas con checkpoints FP16 completos que incluyen VAE y los dos codificadores de texto, de modo que no requieren descargar el modelo base por separado. La licencia es propietaria (`chatrlabs-model-license-1.0`), no estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (familia SDXL / Pony), difusión latente texto-a-imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; ventana de prompt en tokens no especificada) |
| Tipos de cuantizacion | FP16 en los checkpoints publicados; no se documentan builds GGUF ni cuantizaciones de menor precisión |
| Idiomas soportados | no disponible (prompts en texto; el repo no declara lista de idiomas) |
| Licencia | chatrlabs-model-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (checkpoints FP16 de 6,94 GB cada uno); también se emplean embeddings en formato estándar de diffusers/ComfyUI |
| Pipeline | text-to-image |
| Librería | diffusers |
| Variantes publicadas | Quality (20 pasos, v3.3) y DMD2 fast (8 pasos, v3.2) |
| Resoluciones recomendadas | 768×1152, 832×1216, 1024×1024 |
| Tamano del repositorio | 13,9 GB |
| Fecha de creacion / actualizacion | 2026-11-25 / 2026-12-30 |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como un checkpoint de la familia SDXL/Pony, es decir, un modelo de difusión latente con un UNet y un autoencoder VAE, más dos codificadores de texto. Los checkpoints publicados son completos en FP16 e incorporan el VAE y ambos codificadores de texto, lo que permite cargarlos como modelo autónomo de archivo único sin descargar el modelo base. No se detallan en la información disponible el número de bloques del UNet, la dimensión de las representaciones latentes ni el número de parámetros totales.

En cuanto al entrenamiento, la model card no documenta el volumen de datos, la composición del dataset ni si se aplicaron etapas de ajuste por preferencias. Sí se indica que la build DMD2 es una versión acelerada derivada del checkpoint v3.2 DMD2 y que no es una destilación de la build de calidad v3.3, por lo que se esperan pequeñas diferencias de composición entre ambas. La build de calidad pertenece al linaje v3.3. El modelo emplea el prefijo de puntuación característico de Pony (`score_9, score_8_up, score_7_up,`) y requiere dos embeddings incluidos en el repositorio: uno positivo (`ChatrXL_General_Positives_V1_PRO`) y otro negativo de anatomía (`ChatrXL_Anatomy_Negatives_V1_PRO`). También se documenta compatibilidad opcional con IP-Adapter a escala 0,1.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones de 768×1152, 832×1216 y 1024×1024.
- Dos regímenes de muestreo: calidad en 20 pasos con CFG 5.0 y sampler `euler_a`, y modo rápido en 8 pasos con CFG 1.1 y sampler `LCM` (build DMD2).
- Control fino mediante CFG: valores alrededor de 4 producen resultados más suaves y fotográficos; valores alrededor de 6 aumentan contraste y saturación.
- Condicionamiento mediante embeddings textuales personalizados (positivo y negativo de anatomía) incluidos en el repositorio.
- Compatibilidad opcional con IP-Adapter a escala 0,1 para condicionamiento adicional.
- Ausencia de filtro de prompts y de comprobador de seguridad de salida por parte del modelo.
- Integración con ComfyUI mediante flujos de trabajo probados y con flujos en formato API.
- Integración con Diffusers como pipeline de texto-a-imagen.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido, que no aplican a un modelo de difusión.

## Casos de uso

- Generación de ilustraciones para proyectos personales o de estudio en local: el checkpoint se carga en ComfyUI o Diffusers sin dependencia del modelo base y permite controlar cada parámetro de muestreo, lo que encaja en flujos de trabajo artísticos iterativos.
- Iteración rápida de conceptos y previsualizaciones: la build DMD2 con 8 pasos y CFG 1.1 reduce el coste por imagen frente a los 20 pasos de la build de calidad, adecuada para explorar variaciones de composición antes de renderizar la versión final.
- Producción de imágenes en lote con requisitos de alto rendimiento: el muestreo LCM de 8 pasos permite aumentar el throughput en pipelines automatizados donde el tiempo por imagen es crítico.
- Creación de retratos y escenas fotográficas: con CFG en torno a 4 y el prefijo de puntuación Pony, el modelo produce resultados de aspecto fotográfico con textura de piel natural, según los ajustes recomendados por el autor.
- Integración en flujos de trabajo de generación asistida por LLM: el autor publica modelos de lenguaje GGUF (Qwen4-35B-A3B Uncensored y Muse-Glimmer-1.5-30B Uncensored) pensados para redactar o expandir prompts destinados a este generador de imágenes.
- Despliegue en infraestructura propia con requisitos de privacidad: al ejecutarse en local con pesos safetensors, las imágenes y los prompts no salen de la máquina del usuario, lo que resulta adecuado para contenidos que no deben pasar por servicios en la nube.
- Experimentación en investigación sobre modelos sin filtros: la ausencia de comprobador de seguridad de salida permite estudiar el comportamiento del modelo ante prompts sin restricciones, siempre dentro de los límites de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Cada checkpoint publicado ocupa 6,94 GB en FP16, de modo que el peso del modelo en VRAM se sitúa en torno a 7 GB, más las activaciones y el espacio de trabajo del pipeline (el VAE y ambos codificadores de texto ya van incluidos en el archivo).
- GPU recomendadas: no disponible (la información proporcionada no especifica modelos de GPU concretos ni VRAM objetivo).
- Encaje en GPU de consumo: no disponible como dato explícito; la información no indica modelos de consumo compatibles ni si se requiere descarga parcial a CPU.
- Opciones de despliegue: Diffusers (librería declarada) y ComfyUI (flujos de trabajo probados y en formato API incluidos). No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp, que no aplican a un modelo de difusión.
- Latencia y throughput estimados: no disponible. El autor recomienda 8 pasos con sampler LCM para previsualizaciones y alto throughput, y 20 pasos para máxima calidad, sin cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks ni de especificaciones de terceros en la información proporcionada. La comparación se limita a las alternativas publicadas por el mismo autor y a los datos declarados en el repositorio.

| Modelo | Tipo | Tamano declarado | Pasos / muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chatrlabs/Dreampal (ChatrXL Uncensored) | Imagen texto-a-imagen, SDXL/Pony | Checkpoint FP16 de 6,94 GB; repo de 13,9 GB | 20 pasos `euler_a` o 8 pasos `LCM` | chatrlabs-model-license-1.0 | Hugging Face, Diffusers, ComfyUI |
| chatrlabs/Qwen4-35B-A3B Uncensored GGUF | LLM multimodal (texto e imagen) | 35B totales, A3B activos, Q4_K_M de 36,0 GB + 0,90 GB de proyector de visión | no aplica | no disponible en la información | Hugging Face (GGUF) |
| chatrlabs/Muse-Glimmer-1.5-30B Uncensored GGUF | LLM de texto | Q4_K_M de 16,9 GB | no aplica | no disponible en la información | Hugging Face (GGUF) |

Las dos alternativas son modelos de lenguaje, no generadores de imágenes, y se incluyen en el repositorio como complementos para la redacción de prompts. No se dispone de datos de otros generadores SDXL comparables.

## Limitaciones y advertencias

- El modelo se publica sin filtro de prompts ni comprobador de seguridad de salida; la responsabilidad sobre el contenido generado recae íntegramente en el usuario.
- Está etiquetado como `not-for-all-audiences` y `uncensored`, lo que implica riesgo de generar contenido sensible o inapropiado y limita su idoneidad en entornos comerciales generalistas.
- La licencia `chatrlabs-model-license-1.0` es propietaria y no estándar; las condiciones de uso comercial no se detallan en la información disponible y deben consultarse en el archivo LICENSE del repositorio antes de cualquier despliegue en producción.
- Riesgo de alucinación y de artefactos propios de los modelos de difusión: anatomía incorrecta, texto ilegible y composiciones incoherentes. El propio autor recomienda un embedding negativo de anatomía para mitigar parte de estos fallos.
- Dependencia del prefijo de puntuación Pony y de embeddings específicos: omitir el prefijo o los embeddings puede degradar la calidad de forma notable.
- La build DMD2 no es una destilación de la build de calidad v3.3, por lo que pueden aparecer diferencias de composición entre ambas.
- No se documentan los idiomas soportados en los prompts, ni la longitud máxima de prompt, ni el número de parámetros del modelo.
- El repositorio pesa 13,9 GB y cada checkpoint 6,94 GB; el almacenamiento y el ancho de banda necesarios son considerables.
- No hay datos publicados de benchmarks, latencia ni requisitos de GPU verificados de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chatrlabs/Dreampal
- Playground del autor: https://thechatr.ai/playground
- Checkpoint de calidad (20 pasos): https://huggingface.co/chatrlabs/ChatrXL-Uncensored/resolve/main/chatrxl-uncensored-fp16.safetensors?download=true
- Checkpoint DMD2 (8 pasos): https://huggingface.co/chatrlabs/ChatrXL-Uncensored/resolve/main/chatrxl-uncensored-dmd2-fp16.safetensors?download=true
- Repositorio GitHub con código y flujos de trabajo: https://github.com/chatrlabs/ChatrXL-Uncensored
- LLM Qwen4-35B-A3B Uncensored GGUF: https://huggingface.co/chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF
- LLM Muse-Glimmer-1.5-30B Uncensored GGUF: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Fichero de integridad SHA256SUMS: https://huggingface.co/chatrlabs/Dreampal/blob/main/SHA256SUMS
