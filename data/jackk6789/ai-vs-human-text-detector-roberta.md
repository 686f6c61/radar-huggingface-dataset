# Jackk6789/ai-vs-human-text-detector-roberta

## Resumen

El modelo `Jackk6789/ai-vs-human-text-detector-roberta` es un clasificador binario de texto construido mediante fine-tuning de `roberta-base` (FacebookAI). Su tarea consiste en distinguir entre texto generado por inteligencia artificial (etiqueta `0`) y texto escrito por humanos (etiqueta `1`). Lo publica el usuario Jackk6789 en Hugging Face bajo licencia MIT, y el codigo y la atribucion del dataset de entrenamiento original proceden del repositorio de GitHub de Taab-cyber, tambien bajo licencia MIT.

Se trata de un modelo de encoder transformer de tipo RoBERTa con 124,6 millones de parametros, disenado exclusivamente para clasificacion de secuencias, no para generacion. Su relevancia practica esta en escenarios de moderacion de contenido, verificacion academica y control de calidad editorial, donde interesa detectar automaticamente si un texto ha sido producido por un sistema generativo. El repositorio incluye pesos en safetensors y una exportacion ONNX, lo que facilita su despliegue en entornos de inferencia ligeros.

El modelo solo declara soporte para ingles y no publica informacion sobre el volumen ni la composicion del dataset de entrenamiento mas alla de la atribucion externa. Es un modelo muy reciente (creado en diciembre de 2026) sin descargas ni likes en el momento de redactar esta ficha, por lo que su validacion independiente es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base), clasificacion de secuencias |
| Parametros totales | 124.647.170 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo posicional estandar de RoBERTa-base; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (se distribuyen safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura es la de RoBERTa-base: un transformer encoder con 12 capas, 12 cabezas de atencion y dimension oculta de 768, sobre el que se anade una cabeza de clasificacion para dos clases. El modelo parte de los pesos preentrenados de `FacebookAI/roberta-base` y se ajusta mediante fine-tuning supervisado sobre un corpus etiquetado como texto humano frente a texto generado por IA. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de regularizacion adicionales, RLHF o DPO (no aplicables en un clasificador de este tipo).

La innovacion tecnica es minima y deliberada: se aprovecha un encoder preentrenado con enmascaramiento de tokens (MLM) y se especializa en una tarea discriminativa. El repositorio incluye ademas una exportacion ONNX, lo que permite ejecutar el modelo sin el stack completo de PyTorch y con aceleracion en CPU o en runtimes compatibles. No se documentan tecnicas como decodificacion especulativa ni atencion lineal, ya que no son relevantes para un clasificador.

## Capacidades

- Clasificacion binaria de texto: devuelve una etiqueta (`0` para texto generado por IA, `1` para texto humano) y una puntuacion de confianza.
- Deteccion de contenido sintetico en ingles, orientada a moderacion y verificacion.
- Integracion directa con el pipeline `text-classification` de Hugging Face Transformers.
- Despliegue via ONNX Runtime para inferencia ligera en CPU.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al ingles declarado; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Moderacion de contenido en foros y redes: el clasificador puede puntuar cada publicacion y marcar como sospechosas aquellas con alta probabilidad de ser generadas por IA, permitiendo revision humana posterior. Es adecuado por su bajo coste de inferencia y su tamano reducido.
- Verificacion academica: integrado en plataformas de entrega de trabajos, puede senalar textos con alta probabilidad de generacion automatica como primer filtro antes de la revision del docente, dado que procesa fragmentos de hasta 512 tokens.
- Control de calidad editorial: en redacciones que combinan periodistas humanos y asistentes generativos, el modelo puede etiquetar borradores y ayudar a mantener trazabilidad sobre el origen del contenido.
- Filtrado de datasets de entrenamiento: al construir corpus para entrenar otros modelos, este clasificador permite separar muestras humanas de muestras sinteticas y controlar la proporcion de cada tipo.
- Deteccion de spam y granjas de contenido: en pipelines de ingesta, el modelo puede descartar articulos generados masivamente antes de indexarlos, reduciendo coste de almacenamiento y ruido en buscadores internos.
- Investigacion sobre deteccion de IA: sirve como linea base reproducible (licencia MIT, pesos abiertos) para comparar tecnicas de deteccion en estudios academicos sobre atribucion de autoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB (124,6 M de parametros), mas overhead del runtime.
- En FP16: alrededor de 0,25 GB de pesos, con huella total por debajo de 1 GB incluyendo activaciones para secuencias de 512 tokens.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4090, GTX 1660, e incluso en CPU con ONNX Runtime.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual basta una GPU integrada o una consumer de gama baja.
- Opciones de despliegue: Hugging Face Transformers (`pipeline`), ONNX Runtime, Text Embeddings Inference (TEI) no aplica por ser clasificador, y servidores propios con FastAPI o Triton.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jackk6789/ai-vs-human-text-detector-roberta | 124,6 M | 512 tokens (estandar RoBERTa) | Deteccion IA vs humano | MIT | Hugging Face, ONNX |
| openai-community/roberta-base-openai-detector | 124,6 M | 512 tokens | Deteccion GPT-2 vs humano | MIT | Hugging Face |
| Hello-SimpleAI/chatgpt-detector-roberta | 124,6 M | 512 tokens | Deteccion ChatGPT vs humano | No disponible | Hugging Face |

Los tres modelos comparten la misma arquitectura base y un tamano identico, por lo que la comparacion se reduce a la calidad del dataset de fine-tuning y a la licencia. El modelo de OpenAI se entreno contra salidas de GPT-2 y el de Hello-SimpleAI contra ChatGPT; el de Jackk6789 no documenta contra que generador se entreno, lo que impide evaluar su robustez frente a modelos actuales. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos por dominio, registro o variedad dialectal.
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si de falsos positivos y falsos negativos: un clasificador de este tipo puede marcar como IA textos humanos formales o como humanos textos generados y editados.
- Limitacion de contexto: 512 tokens, por lo que textos mas largos deben truncarse o dividirse, lo que puede degradar la precision en documentos extensos.
- Solo ingles: no se declara ni se evalua el rendimiento en castellano ni en otros idiomas.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento ni sobre la procedencia exacta del dataset de entrenamiento mas alla de la atribucion a Taab-cyber.
- Modelo sin validacion independiente: cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados; no deberia usarse como unica senal en decisiones de alto impacto (academicas, legales o laborales).
- La deteccion de texto generado por IA es un problema abierto y los clasificadores basados en RoBERTa tienden a degradarse frente a generadores mas recientes y frente a texto parafraseado o editado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jackk6789/ai-vs-human-text-detector-roberta
- Demo Space: https://huggingface.co/spaces/Jackk6789/ai-vs-human-text-detector
- Codigo y atribucion del dataset original: https://github.com/Taab-cyber/AI-vs-Human-Text-Detector-RoBERTa
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
