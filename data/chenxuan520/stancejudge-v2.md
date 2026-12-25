# chenxuan520/StanceJudge-v2

## Resumen

StanceJudge-v2 es un modelo de clasificacion de texto desarrollado por el usuario chenxuan520 en Hugging Face, disenado como motor de auditoria de postura ("stance") para respuestas de asistentes de IA y agentes de programacion. Evalua cada respuesta generada por un LLM en ocho dimensiones continuas (decisiveness, defensiveness, hedging, sycophancy, preachiness, directness, calibration y refusal), asignando ademas una postura principal y evidencias por frase. Es relevante porque ataca un problema practico de los pipelines de evaluacion de LLM: detectar respuestas evasivas, defensivas o aduladoras sin depender de GPU ni de PyTorch.

El modelo deriva de Qwen2.5-1.5B-Instruct (con un componente previo basado en XLM-RoBERTa) y se ha destilado a partir de un profesor Qwen2.5-14B con razonamiento CoT. La version destacada, v4-Mini, es un unico archivo ONNX de 309,5 MB con cuantizacion 4-bit completa que corre en CPU en aproximadamente 130-194 ms por inferencia. El repositorio pesa 2,4 GB e incluye los pesos completos publicados (1.543.714.304 parametros segun los metadatos del Hub), script de inferencia, conjuntos de evaluacion y metricas.

La relevancia actual radica en su enfoque bilingue chino-ingles, su soporte para despliegue en endpoints compatibles y su licencia Apache 2.0 permisiva, que facilita integrarlo como filtro previo o posterior en sistemas de generacion de codigo y agentes autonomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-1.5B-Instruct (con historial XLM-RoBERTa en versiones previas) |
| Parametros totales | 1.543.714.304 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit ONNX completa (MatMul + Gather con bloque de 32); versiones previas INT8 y Q4 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (unico archivo de 309,5 MB para v4-Mini); GGUF y safetensors listados en tags/metadatos |
| Tamano del repositorio | 2,4 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

StanceJudge-v2 parte de Qwen2.5-1.5B-Instruct como modelo base y, en versiones anteriores, de xlm-roberta-base. La innovacion de la version v4-Mini es la fusion semantica de "Prompt-vs-Reply Gap": el modelo combina tres representaciones `[h_last, h_reply, h_reply - h_prompt]` para medir la discrepancia entre la pregunta y la respuesta. El entrenamiento emplea destilacion de conocimiento desde un profesor Qwen2.5-14B con cadena de pensamiento (CoT), orientada a detectar "verborrea no textual" (respuestas que suenan bien pero no aportan informacion). Se anaden 120 pares de calibracion aislados con entregas limpias y respuestas evasivas de agentes de programacion.

La cuantizacion v4-Mini reduce el modelo de 743 MB a 309,5 MB mediante 4-bit completo, aplicado tanto a operaciones MatMul como a la matriz de embeddings (Gather) con bloque de 32. Segun la model card, la diferencia media frente a PyTorch es de 1,25 puntos y la tasa de coincidencia de clasificacion es del 97,5%.

## Capacidades

- Clasificacion de postura de texto en 8 dimensiones continuas (0-100): decisiveness, defensiveness, hedging, sycophancy, preachiness, directness, calibration y refusal.
- Asignacion de una postura principal entre 8 clases.
- Resaltado de evidencias oraculo por frase.
- Deteccion de respuestas evasivas o defensivas de agentes de programacion (por ejemplo, excusas por no ejecutar pruebas).
- Deteccion de lenguaje adulador y "verborrea oculta" sin marcadores explicitos como "como IA" o "solo como referencia".
- Soporte bilingue chino e ingles.
- Inferencia pura en CPU con un solo archivo ONNX, sin PyTorch ni GPU.
- Servidor HTTP local (`runtime/fast_worker.py`) con endpoint `/predict`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se reportan capacidades de generacion de texto, razonamiento abierto, vision ni audio: el modelo es de clasificacion.

## Casos de uso

- Evaluacion automatica de asistentes conversacionales: permite puntuar cada respuesta generada por un LLM en las ocho dimensiones y filtrar respuestas con valores altos de hedging o sycophancy antes de mostrarlas al usuario.
- Control de calidad en pipelines de agentes de programacion: detecta "excuses" como no ejecutar tests o no realizar cambios solicitados, comparando prompt y respuesta con la fusion Prompt-vs-Reply Gap.
- Filtro de seguridad en produccion en CPU: al ser un ONNX de 309,5 MB sin dependencias de PyTorch, puede desplegarse en contenedores ligeros para auditar respuestas generadas y bloquear respuestas evasivas o excesivamente aduladoras.
- Analisis de datos de feedback: clasificar respuestas de un asistente para estudiar sesgos de comportamiento (por ejemplo, exceso de preachiness o refusal) y mejorar prompts de sistema.
- Gate de aceptacion para code review automatico: verificar que la respuesta de un agente incluye acciones concretas (archivos modificados, comandos ejecutados) en lugar de disculpas genéricas.
- Benchmark de sistemas propietarios: comparar distribuciones de postura entre distintos modelos de LLM usando los conjuntos de prueba incluidos (`eval/`).
- Trazabilidad y auditoria en entornos regulados: almacenar puntuaciones por dimension y evidencias por frase como registro de conformidad de las respuestas de un asistente.
- Integracion en endpoints compatibles: exponer el modelo como servico de clasificacion en infraestructura ya existente.

## Benchmarks y rendimiento

Resultados publicados en la model card (medicion local en CPU, conjunto de 88 preguntas ciegas):

| Modelo | Tamano | Tiempo CPU | Excusas de agente (10) | Verborrea oculta (30) | Historico ciego (16+32) | Captura total 88 |
|---|---|---|---|---|---|---|
| Fast-v3 (Qwen2.5-0.5B Q4) | 743 MB | ~180 ms | 4/10 (excusa 0/6) | 14/30 (46,7 %) | 16/16 + 29/32 | 46/63 (73,0 %) |
| 14B CoT (profesor qwen2.5:14b) | ~9,0 GB | requiere GPU | 6/10 | 22/30 (73,3 %) | no disponible | no disponible |
| v4-Mini (0.5B Q4, recomendado) | 309,5 MB | ~193,6 ms | 10/10 (100 %) | 22/30 (73,3 %) | 14/16 + 30/32 | 62/63 (98,4 %) |
| Fast-v2 (xlm-roberta INT8) | 284 MB | ~147 ms | no disponible | no disponible | 11/16 + 24/32 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El modelo v4-Mini corre en CPU con ONNX Runtime; peso del archivo 309,5 MB.
- GPU recomendadas: no requiere GPU. No se publican recomendaciones de GPU.
- Cabe en cualquier CPU moderna: el ejemplo de la model card usa `threads=8` y reporta 130-194 ms por inferencia.
- Consumer GPU: no aplica (es CPU-first), aunque puede ejecutarse sobre GPU con ONNX Runtime si se dispone de ella.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`, `tokenizers`, `numpy`), servidor HTTP incluido (`runtime/fast_worker.py`), servidor local con endpoint `/predict`. El tag GGUF sugiere disponibilidad en ese formato, pero no se documenta el despliegue con llama.cpp en la model card.
- Latencia y throughput estimados: 193,6 ms de mediana en CPU para v4-Mini; Fast-v2 ~147 ms; Fast-v3 ~180 ms.

## Comparativa con modelos similares

| Aspecto | StanceJudge-v2 v4-Mini | Fast-v2 (xlm-roberta INT8) | Fast-v3 (Qwen2.5-0.5B Q4) | 14B CoT (profesor) |
|---|---|---|---|---|
| Tamano | 309,5 MB | 284 MB | 743 MB | ~9,0 GB |
| Arquitectura | Qwen2.5-1.5B derivada | xlm-roberta-base | Qwen2.5-0.5B | Qwen2.5-14B |
| Ejecucion | CPU ONNX | CPU ONNX | CPU ONNX | Requiere GPU |
| Captura total 88 | 62/63 (98,4 %) | no disponible | 46/63 (73,0 %) | no disponible |
| Excusas de agente | 10/10 | no disponible | 4/10 | 6/10 |
| Licencia | Apache 2.0 | Apache 2.0 (repositorio) | Apache 2.0 (repositorio) | no disponible |
| Disponibilidad | Repositorio publico | Carpeta historica | Carpeta historica | Profesor externo |

No se han identificado modelos comparables externos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta calibrado principalmente para chino e ingles y para tareas de evaluacion de agentes de programacion; el comportamiento fuera de esos dominios no esta documentado.
- Riesgo de alucinacion: el modelo es un clasificador de postura; no genera texto, pero puede clasificar incorrectamente respuestas ambiguas. Los conjuntos de calibracion (120 pares) son limitados.
- Limitaciones de contexto o idioma: solo se declaran zh y en. La longitud maxima de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, siempre que se incluya aviso de licencia y atribucion.
- Caveat de produccion: las mediciones de rendimiento se han realizado en un entorno concreto (CPU, 8 hilos); no se documentan pruebas con otros motores de ONNX Runtime ni en GPU. El tag GGUF aparece en los metadatos, pero no hay documentacion de despliegue con llama.cpp ni de conversiones adicionales.
- El modelo esta disenado para auditar respuestas de IA; su uso debe complementarse con otros controles, ya que la clasificacion se basa en puntuaciones heurísticas aprendidas de un profesor y no en un etiquetado humano exhaustivo.
- Las cifras de captura del 98,4 % corresponden a conjuntos internos; no se dispone de validacion en datasets publicos independientes.

## Enlaces

- Hugging Face: https://huggingface.co/chenxuan520/StanceJudge-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base alternativo: https://huggingface.co/FacebookAI/xlm-roberta-base
- Model card original y repositorio: https://huggingface.co/chenxuan520/StanceJudge-v2/blob/main/README.md
- Directorio de ejemplos y evaluacion: https://huggingface.co/chenxuan520/StanceJudge-v2/tree/main/eval
- Metricas v4: https://huggingface.co/chenxuan520/StanceJudge-v2/tree/main/metrics/v4
