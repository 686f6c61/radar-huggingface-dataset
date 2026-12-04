# CS329M/SlopCommentClassifier

## Resumen

SlopCommentClassifier es un modelo de clasificación de texto desarrollado por CS329M (Stanford) como proyecto final de curso. Su tarea es puntuar cada frase de los comentarios de un fichero de código fuente según su grado de "slop": texto escrito por un agente de programación con IA cuya verdad o significado depende de la sesión de autoría (el chat, la máquina del agente, un plan externo al repositorio) en lugar del propio código. Ejemplos típicos son referencias a "como pidió el usuario en el chat" o a rutas absolutas de la máquina del agente.

Técnicamente es un fine-tuning completo de ModernBERT-base con una cabeza MLP de dos capas. El modelo recibe el fichero fuente troceado en chunks de hasta 512 tokens alrededor de las frases de comentario, y la puntuación de cada frase se calcula a partir de la media de los vectores de sus propios tokens concatenada con el vector [CLS] del chunk. El modelo lee únicamente el fichero, nunca la sesión de autoría.

Es relevante porque aborda un problema emergente en flujos de desarrollo asistidos por agentes: la contaminación de comentarios con contexto efímero que no tiene sentido para futuros lectores del repositorio. El modelo se distribuye con licencia Apache-2.0 y un umbral de decisión de 0,8331 elegido sobre validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con cabeza MLP de 2 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | chunks de hasta 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en half precision; cargar como float32 para inferencia en CPU) |
| Idiomas soportados | principalmente ingles; rendimiento mas debil en comentarios no ingleses |
| Licencia | Apache-2.0 |
| Formato de pesos | `weights.pt` (state dict en half precision) y `config.json` |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer, y se somete a un fine-tuning completo con una cabeza MLP de dos capas para clasificación a nivel de frase. La entrada es el fichero fuente troceado en chunks de hasta 512 tokens centrados en las frases de comentario; la representación de cada frase combina la media de los vectores de sus tokens con el vector [CLS] del chunk. El repositorio ocupa 0,3 GB e incluye `weights.pt` y `config.json`, este último con el modelo base, la longitud de contexto y el umbral de decisión (0,8331).

El entrenamiento se realizó sobre 162.584 frases de comentario escritas por Claude Code en sesiones reales del dataset SALT-NLP/SWE-chat (Baumann et al., 2026; ODC-By 1.0). Las etiquetas las generó un juez LLM (Claude) que leyó cada sesión bajo un reglamento escrito. No se menciona uso de RLHF ni DPO; se trata de aprendizaje supervisado sobre etiquetas generadas por LLM.

## Capacidades

- Clasificación de frases de comentario de código según su grado de "slop", con una puntuación continua por frase.
- Detección de referencias a la sesión de autoría: menciones al chat, a la máquina del agente o a planes externos al repositorio.
- Procesamiento de ficheros fuente completos mediante troceado en chunks de hasta 512 tokens.
- Integración como API de Python y línea de comandos a través del script `predictor.py`.
- Integración como servidor de language server (LSP) para Neovim y VS Code.
- Demo web disponible en el repositorio del proyecto.
- Capacidad multilingüe limitada: entrenado mayoritariamente con datos en inglés.

## Casos de uso

- Revisión de código asistida por agentes: el modelo puede puntuar los comentarios de un fichero antes de un pull request para señalar frases que dependen de la sesión de autoría, usando el umbral de 0,8331 como criterio de revisión.
- Integración en editores mediante LSP: el servidor `server.py` permite resaltar en Neovim o VS Code comentarios potencialmente contaminados mientras se escribe, con las puntuaciones como sugerencias.
- Limpieza de repositorios generados por IA: ejecutar el modelo sobre un repositorio completo para identificar comentarios que referencian chats, rutas locales o planes no commiteados, y revisarlos manualmente.
- Auditoría de calidad de código en pipelines de CI: usar la API de Python para generar un informe de comentarios sospechosos por fichero y adjuntarlo a la revisión.
- Investigación sobre calidad de código generado por LLM: el modelo sirve como herramienta de medición para estudiar la prevalencia de slop en distintos agentes y flujos de trabajo.
- Formación de equipos de desarrollo: la demo web permite mostrar ejemplos reales de comentarios problemáticos y explicar por qué dependen de contexto efímero.
- Filtrado previo en herramientas de documentación automática: descartar o marcar comentarios antes de generar documentación derivada del código.

## Benchmarks y rendimiento

Evaluación sobre 63 repositorios no vistos en entrenamiento (28.056 frases de comentario, 498 de slop), en el umbral de validación:

| Metrica | Valor |
|---|---|
| Precision | 0,40 |
| Recall | 0,42 |
| F1 | 0,41 |
| PR-AUC | 0,35 |
| F1 de baseline por palabras clave | 0,15 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB y los pesos se guardan en half precision, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; también es viable la inferencia en CPU cargando los pesos como float32.
- Cabe en GPU de consumo: sí, dado el tamaño del repositorio (0,3 GB) y la base ModernBERT-base.
- Opciones de despliegue: la API de Python y la línea de comandos del repositorio (`predictor.py`), el servidor LSP (`server.py`) y la demo web (`app.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlopCommentClassifier | no disponible (base ModernBERT-base) | 512 tokens por chunk | Clasificacion de slop en comentarios | Apache-2.0 | Hugging Face |
| Modelo base ModernBERT-base | no disponible | no disponible | Encoder de propósito general | no disponible | Hugging Face |
| Baseline por palabras clave (referencia del autor) | no aplica | no aplica | Clasificacion de slop | no aplica | Referencia interna |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Detecta aproximadamente la mitad del slop, con una precisión de en torno al 40 %; las marcas son sugerencias para revisión, no eliminaciones automáticas.
- Las referencias a planes ("Phase 2", "slice 3.1b", "issue #6") son una fuente principal de error: si son slop depende de si el plan está commiteado en el repositorio, algo que el modelo no puede ver.
- Los datos de entrenamiento son mayoritariamente en inglés, por lo que el rendimiento en comentarios no ingleses es más débil.
- Las etiquetas provienen de un único juez LLM y de un cribado con recall limitado, por lo que algunas etiquetas de entrenamiento son incorrectas.
- El modelo lee solo el fichero, nunca la sesión de autoría, lo que limita su capacidad para resolver casos ambiguos.
- Licencia Apache-2.0, igual que el modelo base; se proporciona tal cual, sin garantía.
- Los datos de entrenamiento derivan de SWE-chat (ODC-By 1.0); debe mantenerse su atribución al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CS329M/SlopCommentClassifier
- Repositorio del proyecto: https://github.com/losif63/CS329M-Final-Project
- Dataset SWE-chat: https://huggingface.co/datasets/SALT-NLP/SWE-chat
