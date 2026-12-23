# BILGEM-AI/Bilge-gemma3-27b-translate

## Resumen

Bilge-gemma3-27b-translate es un ajuste fino (fine-tuning) del modelo Google Gemma 3 27B en su variante preentrenada (`google/gemma-3-27b-pt`), desarrollado por BILGEM-AI (organización vinculada al instituto de investigación turco BİLGEM). El modelo está orientado a tareas de traducción, con soporte para turco (`tr`) e inglés (`en`), y conserva la capacidad multimodal de la familia Gemma 3, ya que su pipeline en el Hub es `image-text-to-text`.

El modelo cuenta con 27.432.406.640 parámetros y un tamaño de repositorio de 54,9 GB en formato safetensors. Al estar construido sobre la arquitectura Gemma 3, hereda las características técnicas del modelo base: transformer con atención local/global intercalada, ventana de contexto amplia y soporte multilingüe (aunque el fine-tuning se centra en turco e inglés).

Su relevancia radica en ofrecer un modelo de traducción de alta capacidad (27B) específicamente adaptado al par turco-inglés, un caso de uso poco cubierto por los modelos generalistas, y con capacidad de procesar imágenes junto con texto, lo que abre la puerta a traducción de contenido visual (OCR + traducción). El acceso está restringido y requiere aceptar las condiciones de la licencia Gemma en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, multimodal image-text-to-text) |
| Parametros totales | 27.432.406.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-3-27b-pt`, la variante preentrenada de Gemma 3 de 27B parámetros. Gemma 3 emplea una arquitectura transformer con mecanismos de atención local y global intercalados, diseñada para manejar contextos largos de forma eficiente, e incorpora un codificador visual que permite procesar imágenes junto con texto (pipeline `image-text-to-text`). El fine-tuning realizado por BILGEM-AI parte de esta base preentrenada y la especializa en tareas de traducción entre turco e inglés, con etiquetas que indican uso conversacional (`conversational`, `translation`).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento del fine-tuning, la composición del dataset de traducción, ni si se aplicaron técnicas de RLHF, DPO o instrucción supervisada (SFT). Tampoco se especifican innovaciones técnicas adicionales introducidas por el ajuste. El modelo conserva las capacidades multimodales del base, lo que sugiere que el ajuste no eliminó el codificador de visión.

## Capacidades

- Traducción bidireccional turco-inglés, tarea principal del ajuste fino.
- Generación de texto conversacional en turco e inglés.
- Procesamiento multimodal: entrada de imagen y texto (pipeline `image-text-to-text`), lo que permite tareas que combinan visión y traducción.
- Razonamiento y generación de texto general, heredados del modelo base Gemma 3 27B.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con Text Generation Inference (TGI) y endpoints compatibles (etiquetas `text-generation-inference`, `endpoints_compatible`).
- Capacidades multilingües limitadas a turco e inglés según los metadatos (aunque el base Gemma 3 soporta más idiomas, el ajuste se declara para `tr` y `en`).

## Casos de uso

- Traducción automática turco-inglés en producción: el modelo puede integrarse en pipelines de traducción de documentos, webs o contenido editorial, aprovechando sus 27B parámetros para obtener traducciones de mayor calidad que modelos más pequeños en el par turco-inglés.
- Traducción de contenido visual (OCR + traducción): gracias a su capacidad `image-text-to-text`, puede procesar imágenes con texto (carteles, capturas, documentos escaneados) y traducir el contenido textual embebido, útil en digitalización de archivos turcos.
- Atención al cliente bilingüe: el modelo puede gestionar conversaciones multi-turno en turco e inglés, traduciendo consultas y respuestas en tiempo real para empresas que operan en ambos idiomas.
- Localización de software y documentación técnica: traducción de cadenas de interfaz, manuales y documentación técnica del inglés al turco, con la ventaja de un modelo ajustado específicamente a este par.
- Traducción en entornos de investigación: BİLGEM es un instituto de investigación, por lo que el modelo puede emplearse en proyectos académicos de PLN (procesamiento de lenguaje natural) para turco, evaluación de sistemas de traducción o generación de datasets.
- Asistentes conversacionales bilingües: integración en chatbots o asistentes que necesiten alternar entre turco e inglés manteniendo coherencia contextual, gracias a la ventana de contexto del base Gemma 3.
- Traducción de contenido multimodal en redes sociales: análisis de publicaciones con imagen y texto en turco para su traducción al inglés en tareas de monitorización o moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,4B parámetros en precisión completa (bf16/fp16), se requieren aproximadamente 55 GB de VRAM. En cuantización de 8 bits, alrededor de 27-28 GB; en 4 bits, aproximadamente 14-16 GB.
- GPU recomendadas: para precisión completa, A100 80GB, H100 80GB o múltiples GPU (2x A100 40GB). Para cuantización 4/8 bits, una RTX 4090 (24 GB) puede ejecutar el modelo en 4 bits con margen ajustado.
- Cabe en consumer GPU: sí, en cuantización 4 bits en GPU con 24 GB (RTX 4090, RTX 3090) o incluso 16 GB con cuantizaciones más agresivas, aunque con posible degradación de calidad.
- Opciones de despliegue: Text Generation Inference (TGI, etiqueta oficial), transformers, y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no confirmado en la información). Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate | 27,4B | No disponible | tr, en | Gemma | Gated (restringido) |
| google/gemma-3-27b-pt | 27B | No disponible | Multilingüe (base) | Gemma | Abierto en HF |
| google/gemma-3-27b-it | 27B | No disponible | Multilingüe | Gemma | Abierto en HF |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada. La principal diferencia frente al base y la versión instruct de Gemma 3 es la especialización en traducción turco-inglés y el acceso restringido.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al heredar el base Gemma 3, puede presentar sesgos propios de los datos de entrenamiento del modelo original.
- Riesgo de alucinación: como todo modelo generativo de 27B, puede producir traducciones incorrectas o inventar contenido, especialmente en textos ambiguos o dominios muy técnicos.
- Limitaciones de contexto o idioma: los metadatos declaran solo turco e inglés; el ajuste puede degradar el rendimiento en otros idiomas que el base Gemma 3 sí soportaba. La longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: la licencia Gemma de Google impone condiciones de uso (uso comercial permitido con restricciones, obligación de incluir avisos de licencia, prohibiciones de uso). Es necesario revisar los términos completos de la licencia Gemma antes de uso comercial. El acceso al modelo está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: el modelo está ajustado para traducción, por lo que su uso como modelo generalista puede ser subóptimo; el tamaño de 27B implica costes de inferencia elevados; no hay benchmarks publicados que permitan estimar calidad frente a alternativas; la fecha de creación (2026) y actualización (2026) sugieren un modelo reciente sin validación externa extensa.

## Enlaces

- Hugging Face: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Modelo base: https://huggingface.co/google/gemma-3-27b-pt
- Licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
