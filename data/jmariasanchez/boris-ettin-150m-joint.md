# jmariasanchez/boris-ettin-150m-joint

## Resumen

Boris Decide | Ettin joint es un modelo de clasificación compacto desarrollado por el usuario jmariasanchez, consistente en un ajuste fino del encoder bidireccional jhu-clsp/ettin-encoder-150m (arquitectura ModernBERT) para tareas de decisión estructurada. El modelo no genera texto libre: recibe un estado y cinco preguntas con opciones predefinidas, y devuelve una distribución de probabilidad sobre las opciones de cada pregunta mediante un clasificador que lee un escalar en cada máscara de opción.

El modelo está pensado como línea base de investigación y aprendizaje para comparar flujos de trabajo controlados, no para decisiones automatizadas en producción. Con 150 millones de parámetros, contexto máximo de 2.048 tokens por secuencia y licencia MIT, su relevancia radica en su tamaño reducido (ejecutable en CPU) y en que documenta de forma exhaustiva su proceso de entrenamiento, evaluación y las limitaciones detectadas, incluyendo la sensibilidad al orden de las opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional ModernBERT (base: jhu-clsp/ettin-encoder-150m) |
| Parametros totales | 150 millones (aproximado, segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens por secuencia |
| Tipos de cuantizacion | No disponible (exportacion completa en safetensors; ejecucion en float32 y BF16 documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-150m, un encoder bidireccional de la familia ModernBERT, y se ajusta mediante un pipeline en tres fases: modelo base Ettin, encoder intermedio "mixed v11b-s1" (con SHA-256 documentado) y ajuste fino tipado. Una única secuencia bidireccional contiene las cinco preguntas con sus opciones seguidas del estado; el clasificador lee un escalar en cada máscara de opción y produce cinco vectores de probabilidad que suman uno cada uno.

El ajuste fino se realizó con semilla 13 sobre 1.000 casos tipados con objetivos suaves, selección sobre 100 casos por KL bruto y calibración sobre otros 100; los 400 casos de test no se ajustaron en esta fase, aunque experimentos anteriores ya habían inspeccionado ese conjunto. Los datos de entrenamiento provienen de 13 datasets, entre ellos nvidia/Aegis-AI-Content-Safety-Dataset-2.0, banking77, civil_comments, clinc_oos, HelpSteer2, go_emotions, measuring-hate-speech, WANLI y el conjunto typed-decisions de LocalLLaMA.

## Capacidades

- Puntuacion de opciones predefinidas: devuelve una distribucion de probabilidad sobre dos a cinco opciones para cada una de las cinco preguntas suministradas.
- Decision conjunta con contexto compartido: las cinco preguntas y el estado se codifican en una sola secuencia bidireccional.
- Salida estructurada: cinco registros con los campos question, options, probs y answer; cada vector de probabilidad suma uno.
- Validacion de entrada: el cargador ordena las preguntas, rechaza secuencias de mas de 2.048 tokens y exige un objeto JSON de estado codificado como cadena.
- Ejecucion en CPU: se documenta una reproduccion completa en CPU float32 sobre 400 casos.
- No soporta generacion de texto libre, tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Comparacion controlada de flujos de trabajo: usar el modelo como linea base de velocidad para contrastar distintas formulaciones de preguntas y opciones en un flujo interno, tal como recomienda el autor.
- Clasificacion de intenciones en dominios con opciones cerradas: con datos como banking77 o clinc_oos, puntuar opciones de intencion predefinidas en lugar de generar texto, siempre con revision humana.
- Analisis de sentimiento y emociones con etiquetas fijas: aplicar el scorer sobre opciones de emociones (go_emotions) o polaridad en comentarios, como experimento de investigacion.
- Moderacion asistida de contenido: puntuar categorias de seguridad (Aegis) como senal auxiliar en un pipeline con supervision humana, nunca como filtro automatico definitivo.
- Investigacion sobre sensibilidad al orden de opciones: el autor documenta que un barajado determinista con seed=42 cambio 259 de 2.000 elecciones (12,95%), lo que convierte al modelo en un banco de pruebas para estudiar invariancia de orden.
- Estudio de calibracion y precision numerica: comparar ejecucion en BF16 frente a FP32 (8 cambios de 2.000 elecciones, error maximo absoluto de 0,017146) en entornos de investigacion reproducibles.
- Prototipado en CPU sin GPU: al ser un encoder de 150 millones de parametros, permite experimentos locales de decision estructurada en maquinas sin acelerador.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia con elecciones del profesor en typed-decisions | 1.570/2.000 (78,50%) |
| Casos con las cinco respuestas correctas | 138/400 (34,50%) |
| Replay en CPU float32 (400 casos) | 1.569/2.000 elecciones, 136/400 casos completos; error maximo absoluto 0,017146 |
| Replay en A100 con exportacion bf16-m4 | 1.570/2.000 elecciones, 138/400 casos completos; error maximo absoluto 0,0000000 |
| Replay en A100 con fp32-m4 | 1.569/2.000 elecciones, 136/400 casos completos; error maximo absoluto 0,0171449 |
| Barajado determinista de opciones (seed=42) | 259/2.000 elecciones cambiadas (12,95%); acuerdo con el profesor baja de 78,50% a 72,25% |

Estos resultados corresponden a plantillas conocidas y objetivos del profesor, no a resultados verificados en el mundo real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 150 millones de parametros y repo de 0,6 GB, la inferencia en float32 requiere aproximadamente 0,6-1 GB de memoria.
- GPU recomendadas: no se especifican; el autor documenta ejecuciones en A100 (Slurm job 7925) y en CPU.
- Cabe en GPU de consumo: si, con amplio margen, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el repositorio incluye predict.py para ejecucion local; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona una reproduccion completa en CPU float32 sobre 400 casos sin tiempos explicitos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boris Decide \| Ettin joint | 150M | 2.048 tokens | Scorer de opciones (5 preguntas) | MIT | Hugging Face |
| jhu-clsp/ettin-encoder-150m | 150M | No disponible | Encoder general (base) | No disponible | Hugging Face |
| Modelos de clasificacion ModernBERT estandar | ~150M | No disponible | Clasificacion de texto | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo siempre elige entre las opciones suministradas, aunque ninguna sea adecuada.
- Sensibilidad al orden de opciones: un barajado determinista con seed=42 cambio el 12,95% de las elecciones y redujo el acuerdo con el profesor del 78,50% al 72,25%; no es un scorer invariante al orden.
- Los sesgos del profesor, los cambios de formato, los dominios nuevos y las opciones reordenadas pueden producir respuestas poco fiables o sobreconfiadas.
- No estima la probabilidad conjunta de que las cinco elecciones sean correctas.
- Uso previsto limitado a comparaciones controladas de flujos de trabajo; se desaconseja para aprobacion automatica de herramientas, enrutamiento con consecuencias o decisiones que afecten a personas.
- Requiere revision humana; la equidad entre subgrupos y la seguridad en despliegue no estan establecidas.
- Solo soporta ingles.
- El autor lo etiqueta explicitamente como linea base de investigacion y aprendizaje, no apta para decisiones automatizadas.
- Las dependencias fijadas reflejan el entorno de entrenamiento y no garantizan una instalacion limpia.
- Los resultados de evaluacion provienen de plantillas conocidas y objetivos del profesor, no de resultados reales verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmariasanchez/boris-ettin-150m-joint
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Informe de evaluacion, metricas e inventario de fuentes: archivos REPORT.md, metrics.json y SOURCES.md en el repositorio del modelo
