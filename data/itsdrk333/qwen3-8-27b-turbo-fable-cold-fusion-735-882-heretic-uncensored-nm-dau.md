# itsdrk333/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-27B, publicado en el repositorio de Hugging Face del usuario itsdrk333 el 29 de diciembre de 2026. La model card vincula el trabajo con el autor DavidAU y describe el modelo como parte de una familia de variantes "TURBO", "Fable", "Cold Fusion" y "Heretic" construidas mediante un proceso de ajuste en multiples etapas con entrenamiento GAIN. La etiqueta de pipeline es image-text-to-text, por lo que el modelo declara capacidad multimodal de entrada imagen y texto.

El modelo se presenta como una variante "uncensored" (sin censura) del Qwen3.8-27B, orientada a casos de uso generales ("all use cases"), con un enfoque declarado en la reduccion de tokens de razonamiento y en la mejora del rendimiento bruto frente a otros modelos de la misma familia. El repositorio ocupa 55,6 GB en safetensors, lo que resulta coherente con pesos en precision alta de un modelo de aproximadamente 27.000 millones de parametros (segun el nombre del modelo; el recuento de parametros no ha sido verificado).

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio tiene 0 descargas y 0 likes en el momento de su creacion, la model card es principalmente material promocional con enlaces a otras variantes, y no se aportan resultados de benchmarks verificables en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (tag `qwen3_5`; no se detalla si MoE o densa) |
| Parametros totales | ~27B segun el nombre del modelo (no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repo; la model card enlaza repos GGUF externos (formato GGUF con iMatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de Qwen/Qwen3.8-27B y lo ubica dentro de una familia de variantes ajustadas mediante "Cold Fusion", "GAIN Training" y "Multi-stage tuning". Se mencionan tres etapas previas de trabajo atribuidas a un colaborador ("Nightmedia"), seguidas de una fase de "heretic'ing" (eliminacion de censura) y posteriores etapas de ajuste. No se especifica la arquitectura interna (transformer denso, MoE o hibrida), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El termino "Heretic" en el nombre y en las tags sugiere un proceso de ablacion o ajuste orientado a reducir el rechazo del modelo en temas sensibles, pero no se documenta el metodo tecnico.

La model card menciona "token reduction (1/2 to 1/10) enhancements" y modos de razonamiento de Qwen 3.8, pero no se detalla el mecanismo. Tampoco se documenta la innovacion concreta de esta variante frente a otras de la misma familia, mas alla de citar resultados de otras variantes enlazadas.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Entrada multimodal imagen-texto (pipeline_tag `image-text-to-text`).
- Razonamiento declarado con modos de razonamiento de Qwen 3.8 y reduccion de tokens de razonamiento segun la model card.
- Variante "uncensored" con menor tasa de rechazos en temas sensibles (no cuantificada).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multipaso: no disponible de forma explicita.
- Capacidades multilingues: limitadas a ingles segun la metadata.
- Modo "thinking": la model card menciona modos de razonamiento y etiquetas think en el contexto de Qwen 3.8, pero no se documenta su comportamiento en esta variante concreta.

## Casos de uso

- Generacion de texto conversacional en ingles: el modelo puede usarse como asistente conversacional en aplicaciones de chat donde se requiera menor tasa de rechazos en temas sensibles. Es adecuado porque el finetune esta etiquetado como `conversational` y `uncensored`.
- Procesamiento de imagenes con texto asociado: la etiqueta `image-text-to-text` indica capacidad de describir imagenes o responder preguntas sobre ellas, aunque no se detalla la calidad ni la resolucion soportada.
- Prototipado de investigacion sobre modelos sin censura: util para estudios academicos sobre comportamiento de modelos con alineacion reducida, siempre que se respeten las restricciones legales y eticas.
- Evaluacion comparativa de finetunes: el repositorio sirve como material de referencia para comparar variantes de la familia Qwen 27B, dado que la model card enlaza otras versiones con notas y benchmarks propios del autor.
- Experimentacion con cuantizacion: al existir repos GGUF enlazados por el autor, puede usarse para probar cuantizaciones en GPU de consumo, aunque este repo concreto solo ofrece safetensors.
- Despliegue mediante bibliotecas estandar: al estar en formato safetensors con `library_name: transformers`, puede cargarse con Transformers y, potencialmente, con servidores compatibles (vLLM, TGI) si la arquitectura Qwen3.5/3.8 esta soportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona notas y benchmarks del autor en repos enlazados, pero no se aportan cifras verificables para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El tamano del repo (55,6 GB) corresponde a pesos en precision alta; inferencia a esa precision requeriria aproximadamente 60-65 GB de VRAM, pero este dato no esta confirmado en la documentacion.
- GPU recomendadas: no disponible. Por tamano de pesos, un despliegue en precision completa requeriria GPUs de clase A100 80GB o H100 80GB; con cuantizacion de 4 bits probablemente cabria en RTX 4090 (24 GB) o similar, pero esto es una estimacion no respaldada por la documentacion.
- Cabe en GPU de consumo: no confirmado. La model card enlaza repos GGUF del mismo autor para cuantizaciones en GPU de consumo.
- Opciones de despliegue: Transformers (segun `library_name`); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta variante, aunque existen GGUF enlazados en repos externos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU (este) | ~27B | no disponible | apache-2.0 | 0 descargas, 0 likes | Finetune "uncensored" en safetensors |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | apache-2.0 | no disponible en la informacion | Modelo base oficial del que deriva |
| Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-GGUF | ~27B | no disponible | no disponible | no disponible | Variante del mismo autor con GGUF y modos conmutables |
| Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF | ~27B | no disponible | no disponible | no disponible | Variante de generacion anterior del mismo autor |

## Limitaciones y advertencias

- El modelo esta etiquetado como "uncensored" y "Heretic": puede producir contenido que otros modelos rechazan, con implicaciones legales y eticas en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia externa de calidad ni de validacion independiente.
- La model card contiene principalmente material promocional y enlaces; no documenta metodo de entrenamiento ni datos.
- Idioma declarado: solo ingles. No se garantiza soporte de castellano.
- Riesgo de alucinacion: no cuantificado; los finetunes "uncensored" pueden aumentar la generacion de contenido no verificado.
- El recuento de parametros (~27B) procede del nombre del modelo y no ha sido verificado.
- La licencia apache-2.0 consta en la metadata, pero el uso comercial de una variante "uncensored" debe evaluarse por posibles incumplimientos de politicas de plataforma y regulacion aplicable.
- La arquitectura exacta (densa o MoE) y la longitud de contexto no estan documentadas.
- El tag `qwen3_5` junto al nombre `Qwen3.8` y a menciones a `qwen3_6` en la metadata genera ambiguedad sobre la generacion real del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itsdrk333/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Repo GGUF enlazado por el autor (Release #1): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Perfil del autor mencionado: https://huggingface.co/DavidAU
- Variante TWIN TURBO GGUF: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-GGUF
- Variante TWIN TURBO fuente: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Variante ULTRA HERETIC: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Proyecto en curso (Harley Pelican): https://huggingface.co/DavidAU/Qwen3.8-27B-UltimateDetails2-stage1__The-Harley-Pelican
- Variante Qwen3.6 27B: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Variante Qwen3.8 27B Cold Fusion GAIN: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF
- Variante Qwen3.6 40B: https://huggingface.co/DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF
- Variante Qwen3.5 9B: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Apoyo al autor (Buy Me A Coffee): https://buymeacoffee.com/davidbelton
