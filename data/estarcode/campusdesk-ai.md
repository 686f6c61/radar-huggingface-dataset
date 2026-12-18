# Estarcode/campusdesk-ai

## Resumen

CampusDesk AI es un sistema de retrieval-augmented generation (RAG) bilingue (ingles y pidgin nigeriano) con soporte de voz, desarrollado por Estarcode para una oficina ficticia de becas y bienestar estudiantil (Zaria Institute of Technology). No es un modelo de lenguaje entrenado desde cero, sino un pipeline completo que combina clasificacion de intenciones, recuperacion hibrida de pasajes, resolucion determinista de enmiendas normativas y validacion de citas.

El repositorio publica artefactos en formato joblib (clasificador base TF-IDF + LogisticRegression) y un checkpoint fine-tuneado de `Davlan/afro-xlmr-small` para clasificacion de intenciones en cuatro categorias. La generacion de respuestas se realiza por defecto en modo "verified" (plantillas bilingues con citas inline y sin LLM), con un modo "llm" opcional que invoca `Qwen/Qwen2.5-1.5B-Instruct` o `Qwen/Qwen2.5-3B-Instruct` como generador.

Su relevancia radica en el diseno: un asistente de dominio acotado que prioriza la trazabilidad (cada afirmacion lleva un `[PASSAGE_ID]` verificable), el manejo de normativa con fechas de vigencia y la cobertura de una lengua de bajos recursos como el pidgin nigeriano, todo ejecutable en CPU a unos 0,14 s por consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG: clasificador (TF-IDF + LogisticRegression o `Davlan/afro-xlmr-small` fine-tuneado), retriever hibrido (dense `intfloat/multilingual-e5-small` + BM25Okapi), resolvedor de enmiendas, sintetizador de respuestas y validador de citas; ASR opcional con Whisper |
| Parametros totales | No disponible (no es un unico modelo; los componentes son modelos preentrenados de terceros y clasificadores ligeros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (determinada por los modelos subyacentes; el corpus es de 17 pasajes) |
| Tipos de cuantizacion | No disponible (artefactos en joblib y safetensors del checkpoint `afro-xlmr-small`) |
| Idiomas soportados | Ingles (en) y pidgin nigeriano (pcm) |
| Licencia | MIT |
| Formato de pesos | joblib (clasificador base), safetensors y tokenizer (checkpoint fine-tuneado), `.npz` (embeddings), `.json` (indice BM25) |

## Arquitectura y entrenamiento

El sistema se organiza en seis etapas encadenadas. Un planificador de consultas detecta senales bilingues (ingles/pidgin) y divide la peticion en sub-consultas coherentes. Un clasificador de intenciones asigna una de cuatro categorias, comparando un baseline TF-IDF (`char_wb`, C=2.0) con LogisticRegression frente a un fine-tuning de `Davlan/afro-xlmr-small`. El retriever combina busqueda densa con `intfloat/multilingual-e5-small` (similitud coseno sobre `passage_embeddings.npz`) y busqueda lexica BM25Okapi con puente de terminos en pidgin, fusionando con la formula `0.62*dense + 0.38*BM25 + 0.08*intent_bonus` y max-pooling sobre sub-consultas (top-3).

Sobre los pasajes recuperados se aplica un resolvedor de enmiendas que oculta versiones superadas (por ejemplo, `N01-P01` cuando existe `N02`) preservando los apartados vigentes, y evalua restricciones de politica: fecha de cierre, CGPA/STEM, tope de becas externas y requisitos de cuenta bancaria parental. La respuesta se sintetiza en modo `verified` (plantilla bilingue con citas inline, `next_steps` y banderas de clausulas desconocidas) o en modo `llm` con Qwen2.5. Un validador de citas elimina identificadores de pasaje alucinados y sincroniza las etiquetas `[PASSAGE_ID]`.

Los datos de entrenamiento son sinteticos: 8 avisos PDF de becas (N01-N08), un CSV de tasas y tramos (N09), 17 pasajes deterministas y un dataset de intenciones de 136 peticiones bilingues en 64 familias (88 train / 24 val / 24 test). No se documenta RLHF ni DPO.

## Capacidades

- Generacion de respuestas bilingues en ingles y pidgin nigeriano con citas inline verificables `[PASSAGE_ID]`.
- Clasificacion de intenciones en cuatro categorias mediante baseline TF-IDF o encoder fine-tuneado.
- Recuperacion hibrida densa + lexica con fusion de sub-consultas y puente de terminos en pidgin.
- Resolucion determinista de enmiendas normativas con fechas de vigencia.
- Comprobacion de restricciones de politica (cierre, CGPA/STEM, tope de becas externas, cuenta bancaria parental).
- Transcripcion de voz local con Whisper y caja de transcripcion editable.
- Validacion de citas que descarta referencias alucinadas.
- Modo `llm` opcional con Qwen2.5-1.5B-Instruct (CPU) o Qwen2.5-3B-Instruct (GPU CUDA).
- Interfaz web Gradio y notebook todo-en-uno para Google Colab.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el pipeline encadena etapas fijas, no razonamiento libre).

## Casos de uso

- Atencion al estudiante en ventanilla digital: el pipeline responde consultas sobre plazos, requisitos y cuantias citando el pasaje exacto del aviso, lo que permite auditar cada respuesta frente a la normativa vigente.
- Consultas en pidgin nigeriano: el puente de terminos BM25 y la deteccion de senales bilingues permiten atender a estudiantes que preguntan en lengua vernacula sin traducir manualmente.
- Gestion de normativa con enmiendas: el resolvedor oculta automaticamente apartados superados (`N01-P01` frente a `N02`) y evalua restricciones, evitando respuestas basadas en versiones obsoletas.
- Canal de voz para movil: la transcripcion local con Whisper y la caja de transcripcion editable permiten atender consultas habladas con acento nigeriano y corregir errores de ASR antes de procesar.
- Despliegue en CPU sin GPU: el modo `verified` responde en torno a 0,14 s por consulta en CPU, adecuado para oficinas con infraestructura limitada.
- Evaluacion de sistemas RAG: el repositorio incluye 12 pares de respuestas gold bilingues, escenarios de prueba, trazas de fallo y un script de recalculo de metricas, util como banco de pruebas reproducible.
- Integracion como backend Gradio: la aplicacion expone el pipeline en `http://127.0.0.1:7860` para prototipado rapido o demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona un archivo `classifier_comparison.json` y metricas recalculables con `recompute_metrics.py`, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modo `verified` se ejecuta en CPU. El modo `llm` usa Qwen2.5-1.5B-Instruct en CPU o Qwen2.5-3B-Instruct en CUDA, lo que implica del orden de 3-6 GB de VRAM para el modelo de 3B en precision completa (estimacion no confirmada en la documentacion).
- GPU recomendadas: no disponible; el notebook de Colab sugiere uso de GPU CUDA para el modo `llm`.
- Cabe en GPU consumer: si, para el modo `llm` con Qwen2.5-1.5B/3B; el modo `verified` no requiere GPU.
- Opciones de despliegue: Gradio (`app.py`), notebook de Google Colab (`notebooks/CampusDesk_AI_Colab.ipynb`), ejecucion local con `python -m scripts.*`. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,14 s por consulta en CPU en modo `verified` (dato de la model card). No se documenta throughput.
- Carga offline: los modelos se cargan desde la cache local de Hugging Face (`local_files_only=True`); `CAMPUSDESK_ALLOW_MODEL_DOWNLOADS=1` habilita descargas en una maquina nueva.

## Comparativa con modelos similares

No disponible. El sistema no es un modelo de proposito general comparable a LLMs estandar; sus componentes (`afro-xlmr-small`, `multilingual-e5-small`, Qwen2.5) son modelos preentrenados de terceros usados como piezas del pipeline, y no se aportan metricas comparativas.

## Limitaciones y advertencias

- Dominio muy acotado: el corpus es sintetico (8 PDF y 1 CSV, 17 pasajes) y corresponde a una institucion ficticia; no debe usarse como fuente de informacion real sobre becas.
- Dataset de intenciones pequeno (136 ejemplos, 64 familias), lo que limita la generalizacion del clasificador a formulaciones no vistas.
- Riesgo de alucinacion mitigado pero no eliminado: el validador de citas elimina identificadores inventados, pero el modo `llm` con Qwen2.5 puede introducir afirmaciones no respaldadas si falla la validacion.
- Cobertura linguistica limitada a ingles y pidgin nigeriano; no hay soporte documentado para otras lenguas.
- El modo `llm` es experimental y depende de Qwen2.5-1.5B/3B, con requisitos de memoria superiores al modo `verified`.
- La licencia MIT permite uso comercial, pero los modelos subyacentes (`afro-xlmr-small`, `multilingual-e5-small`, Qwen2.5, Whisper) tienen sus propias licencias que deben verificarse por separado.
- El ASR con Whisper puede degradar la precision con acentos marcados; la caja de transcripcion editable es la salvaguarda prevista.
- No hay datos publicados de benchmarks ni de evaluacion independiente; las cifras de latencia provienen del propio autor.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto academico o capstone sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Estarcode/campusdesk-ai
- Notebook de Colab referenciado en la model card: `notebooks/CampusDesk_AI_Colab.ipynb` (ruta dentro del repositorio)
- Informe tecnico referenciado: `report/technical_report.pdf` (ruta dentro del repositorio)
- Modelo base del clasificador: https://huggingface.co/Davlan/afro-xlmr-small
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo generativo opcional: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct y https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio Git referenciado en la model card: https://huggingface.co/E (URL truncada en la informacion proporcionada)
