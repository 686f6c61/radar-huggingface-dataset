# dengzhe-hou/EEGJev

## Resumen

EEGJev v1.3 es un modelo de decisión guiado por pregunta para electroencefalografía (EEG), desarrollado por dengzhe-hou y publicado en Hugging Face junto con su paper (arXiv 2611.32100). A diferencia de un LLM generativo, EEGJev no produce texto libre: puntúa en una sola pasada un conjunto de respuestas candidatas ofrecidas junto a la pregunta, usando representaciones de la ventana de EEG y de la pregunta. El problema que resuelve es el question answering multi-tarea sobre señales EEG, un dominio donde los modelos de lenguaje generales no operan de forma nativa.

La arquitectura combina un codificador CBraMod ajustado (fine-tuned) para la señal EEG y un codificador MPNet congelado (sentence-transformers/all-mpnet-base-v2) para la pregunta y las opciones de respuesta. El repositorio incluye pesos compartidos ("shared") y por fuente ("per_source") para las semillas 0, 1 y 2, con las cabezas de decisión entrenadas y código de inferencia para CPU. El tamaño del repositorio es de 61,7 GB, lo que refleja la multiplicidad de variantes y semillas.

Su relevancia actual radica en que acompaña a un benchmark (EEGJev-Bench) que cubre 19 fuentes públicas de EEG, con puntuaciones de test para 17 de ellas y 6 tipos de pregunta, lo que lo convierte en una referencia reproducible para evaluar modelos de decisión sobre EEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador CBraMod ajustado para EEG + codificador MPNet congelado para pregunta/opciones; cabeza de decisión que puntúa candidatos en una pasada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de EEG estandarizadas a 200 Hz según el benchmark) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, ejecución en CPU) |
| Idiomas soportados | no disponibles (la entrada es señal EEG y texto de pregunta/opciones) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pt) para las cabezas de decisión y codificadores; MPNet en safetensors |

## Arquitectura y entrenamiento

EEGJev sigue un esquema de "System One Decision Model": codifica la ventana de EEG con un CBraMod ajustado, codifica la pregunta y las respuestas candidatas con un MPNet congelado (revisión fijada e8c3b32edf5434bc2275fc9bab85f82640a19130), y una cabeza de decisión puntúa todos los candidatos en una sola pasada. La cabeza principal maneja atributos simples, respuestas individuales en preguntas emparejadas, comparaciones entre dos ventanas y temporización de ventana larga. Existe además una rama para categorías ordenadas (bins) y una cabeza entrenada por separado para decidir si responder cuando puede no haber una opción adecuada (refusal).

El modelo se publica en dos variantes: "shared", con un único codificador EEG para todas las fuentes, y "per_source", que selecciona un codificador distinto según el nombre de la fuente. Cada semilla (0, 1 y 2) incluye la cabeza de decisión principal, las ramas de bins ordenados y refusal, y los clasificadores de paso 1 usados por las reglas de inferencia publicadas. Algunos componentes dependen de la fuente registrada y de la longitud de la ventana. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

## Capacidades

- Question answering sobre señales EEG con respuestas candidatas ofrecidas (scoring en una pasada).
- Manejo de atributos simples y de respuestas individuales en preguntas emparejadas.
- Comparaciones entre dos ventanas de EEG.
- Temporización de ventana larga.
- Respuestas de categorías ordenadas (rama de bins).
- Decisión de abstención (refusal) cuando puede no existir una opción adecuada.
- Evaluación multi-fuente: 19 fuentes públicas de EEG, 17 con puntuación de test, 6 tipos de pregunta.
- Ejecución en CPU con PyTorch 2.11.0 y Python 3.13.
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni multimodalidad fuera del EEG.

## Casos de uso

- Evaluación de modelos de decisión sobre EEG: usar EEGJev como referencia en el benchmark EEGJev-Bench para comparar nuevos modelos en 6 tipos de pregunta y 17 fuentes puntuadas.
- Clasificación de atributos EEG en investigación clínica: puntuar opciones candidatas sobre ventanas estandarizadas a 200 Hz para tareas de etiquetado supervisado en estudios de sueño, epilepsia o cognición.
- Comparación entre ventanas: emplear la rama de comparación de dos ventanas para tareas de detección de cambios de estado entre segmentos de una misma grabación.
- Temporización de eventos: usar la rama de ventana larga para localizar el instante de un evento EEG dentro de una grabación extendida.
- Sistemas de abstención en entornos clínicos: aprovechar la cabeza de refusal para que el sistema no responda cuando la opción correcta puede no estar entre las candidatas, reduciendo falsos positivos.
- Reproducción de experimentos: descargar una variante y semilla concretas (shared o per_source, semillas 0/1/2) para reproducir resultados del paper en CPU sin GPU.
- Integración en pipelines de análisis EEG: usar el código de inferencia en CPU para puntuar preguntas sobre grabaciones ya preprocesadas con el montaje y orden de canales de cada fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper (arXiv 2611.32100) y a la página del proyecto para la tabla de resultados y el leaderboard, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la inferencia publicada se ejecuta en CPU con PyTorch 2.11.0.
- GPU recomendadas: no disponible; el flujo documentado es CPU.
- Cabe en GPU consumer: no disponible; el diseño está orientado a CPU.
- Opciones de despliegue: inferencia en CPU con PyTorch (código en `inference/`), descarga vía `hf download`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 61,7 GB (incluye múltiples variantes y semillas); la descarga de una sola variante y semilla reduce sustancialmente el espacio necesario.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (question answering sobre EEG) ni datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que revisar `licenses/README.md` del repositorio antes de usarlo en producción.
- Dependencia de la fuente y del montaje: algunos componentes dependen del nombre de la fuente y de la longitud de la ventana; es obligatorio usar el orden de montaje de cada fuente y ventanas estandarizadas a 200 Hz.
- No es un modelo generativo: solo puntúa respuestas candidatas ofrecidas; no genera texto libre ni responde preguntas abiertas sin opciones.
- Cobertura de evaluación parcial: 19 fuentes en el benchmark pero solo 17 con puntuación de test.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la cabeza de decisión puede seleccionar una opción incorrecta si ninguna candidata es adecuada; la rama de refusal mitiga este caso pero no lo elimina.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas: no disponibles; la entrada textual depende del codificador MPNet congelado.
- Requiere Python 3.13 y una instalación específica de PyTorch CPU (2.11.0) según el ejemplo de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/dengzhe-hou/EEGJev
- Dataset EEGJev-Bench: https://huggingface.co/datasets/dengzhe-hou/EEGJev-Bench
- Paper (arXiv): https://arxiv.org/abs/2611.32100
- Página del proyecto: https://dengzhe-hou.github.io/EEGJev/
- Repositorio de código: https://github.com/dengzhe-hou/EEGJev
- Guía de inferencia: https://huggingface.co/dengzhe-hou/EEGJev/blob/main/inference/model/README.md
- Codificador MPNet: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
