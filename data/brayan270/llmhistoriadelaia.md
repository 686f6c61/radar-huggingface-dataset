# brayan270/LLMHISTORIADELAIA

## Resumen

LLMHISTORIADELAIA es un modelo de lenguaje de tipo GPT (Transformer solo-decodificador) entrenado desde cero en castellano por el autor brayan270, en el marco de un proyecto academico de Ingenieria de Sistemas de la Universidad del Putumayo. Su proposito es didactico: servir de ejemplo completo y reproducible de como se construye un LLM por dentro, desde la tokenizacion y la atencion hasta el preentrenamiento y el afinado supervisado (SFT). El repositorio incluye tanto el modelo base como una version asistente afinada para responder preguntas.

El modelo tiene 12.518.400 parametros, una ventana de contexto de 256 tokens, un vocabulario BPE de 16.000 piezas y una arquitectura de 6 bloques con `d_model` de 320 y 5 cabezas de atencion. Fue preentrenado sobre un corpus de 519.266 tokens extraidos de 164 articulos de Wikipedia en espanol sobre la historia de la inteligencia artificial, mas dos documentos propios, en una unica GPU NVIDIA GTX 1650 Ti de 4 GB durante aproximadamente 37 minutos.

Su relevancia es fundamentalmente educativa y de investigacion: demuestra que es posible entrenar un modelo de lenguaje funcional en hardware de consumo y en castellano, con codigo propio en PyTorch y sin depender de `transformers.AutoModel`. No esta pensado para uso en produccion ni para tareas generales, sino como material de aprendizaje y como base para experimentos de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo-decodificador (estilo GPT), pre-norm, posiciones sinusoidales, tied weights |
| Parametros totales | 12.518.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp16/fp32; no se documentan variantes GGUF cuantizadas) |
| Idiomas soportados | espanol (es) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (con `config.json` y `tokenizer.json`); codigo propio en PyTorch |
| Vocabulario | 16.000 piezas BPE (pre-tokenizacion Metaspace) |
| `d_model` | 320 |
| Cabezas de atencion | 5 x 64 dimensiones |
| Bloques | 6 |
| MLP oculto | 1.280 neuronas |
| Dropout | 0,1 |
| Formato de chat | `<s> <|usuario|> pregunta <|asistente|> respuesta </s>` |

## Arquitectura y entrenamiento

El modelo es un Transformer solo-decodificador de estilo GPT con normalizacion pre-norm (LayerNorm antes de cada subcapa), embeddings posicionales sinusoidales y pesos compartidos entre la capa de embedding y la capa de salida (tied weights). Consta de 6 bloques, `d_model` de 320, 5 cabezas de atencion de 64 dimensiones cada una y una capa MLP oculta de 1.280 neuronas. El tokenizer es un BPE de 16.000 piezas con pre-tokenizacion Metaspace, e incluye tokens especiales para el formato de chat.

El preentrenamiento se realizo sobre 519.266 tokens procedentes de 164 articulos de Wikipedia en espanol sobre la historia de la IA y 2 documentos propios (166 documentos, 2.530.559 caracteres, 396.843 palabras, 7.021 parrafos), divididos en bloques de 256 tokens (1.826 de entrenamiento, 101 de validacion y 101 de prueba). Se uso AdamW con tasa de aprendizaje de 6e-4 a 6e-5 con forma de coseno, 100 pasos de calentamiento, lotes de 16, precision mixta fp16 y early stopping, en una NVIDIA GTX 1650 Ti de 4 GB durante unos 37 minutos. La mejor validacion se alcanzo en el paso 1350 (epoca 12). Posteriormente se aplico un afinado supervisado (SFT) para obtener la version asistente, con un historial de perdida por epoca documentado en `sft_historial.csv`. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto en castellano sobre tematica de historia de la inteligencia artificial.
- Respuesta a preguntas sobre dicho dominio en la version asistente (SFT).
- Continuacion de texto libre en la version base.
- Formato de chat estructurado con tokens especiales de usuario y asistente.
- Normalizacion de preguntas en el script de chat (correccion de mayusculas, tildes y signos).
- Ejecucion en CPU sin GPU, con respuestas rapidas por el reducido tamano del modelo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Material didactico para cursos de IA: el repositorio permite recorrer el ciclo completo de un LLM (datos, tokenizer, atencion, entrenamiento, SFT y chat) con videos paso a paso y codigo propio en PyTorch.
- Demostracion de entrenamiento en hardware de consumo: sirve para ilustrar como entrenar un modelo funcional en una GTX 1650 Ti de 4 GB en menos de una hora, util en asignaturas con recursos limitados.
- Chat de consulta sobre historia de la IA: la version asistente responde preguntas acotadas al dominio del corpus (por ejemplo, "quien fue Alan Turing" o "que es un perceptron") con respuestas coherentes dentro de su ventana de 256 tokens.
- Base para experimentos de bajo coste: investigadores pueden partir del modelo base para probar tecnicas de tokenizacion, ajuste de hiperparametros o SFT sin necesidad de infraestructura grande.
- Generacion de texto divulgativo acotado: la version base puede continuar parrafos sobre historia de la IA, util para generar borradores o ejemplos en materiales docentes.
- Despliegue local en CPU con Streamlit: el repositorio incluye un chat en el navegador, adecuado para talleres y demostraciones en entornos sin GPU.
- Referencia de reproducibilidad: sirve como caso de estudio de un pipeline completo en castellano con metricas, curvas de entrenamiento e historial de perdida publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de entrenamiento (perdida de validacion, mejor paso en 1350, epoca 12) y curvas de preentrenamiento, sin comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (12,5 M de parametros, aproximadamente 25 MB de pesos) y aun menor en cuantizaciones de 8 o 4 bits, aunque no se documentan variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entreno en una NVIDIA GTX 1650 Ti de 4 GB. Tambien funciona en A100, H100 o RTX 4090, aunque es sobredimensionado para este modelo.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor indica que no hace falta tarjeta grafica y que responde rapido en CPU.
- Opciones de despliegue: codigo propio en PyTorch (`chat.py`, `src/`) y chat en el navegador con Streamlit. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no usa `transformers.AutoModel`.
- Latencia y throughput: no se proporcionan cifras concretas; el autor solo indica que responde rapido en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos en la informacion proporcionada. Por categoria (modelos GPT minimos entrenados desde cero en espanol con fines educativos), no se identifican alternativas concretas documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLMHISTORIADELAIA | 12,5 M | 256 | cc-by-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de muy reducido tamano (12,5 M de parametros) y contexto de solo 256 tokens: no apto para conversaciones largas ni tareas complejas.
- Entrenado exclusivamente sobre un corpus de historia de la IA (519.266 tokens); su conocimiento fuera de ese dominio es practicamente nulo y el riesgo de alucinacion es alto.
- Solo soporta espanol y con un vocabulario de 16.000 piezas, lo que limita la cobertura lexica.
- No se documentan evaluaciones de sesgo; al derivar de Wikipedia en espanol puede heredar sesgos del corpus.
- No usa `transformers.AutoModel`: requiere el codigo propio del repositorio, lo que complica su integracion en pipelines estandar.
- Licencia cc-by-sa-4.0: permite uso comercial con atribucion y compartir igual, pero obliga a licenciar las obras derivadas bajo la misma licencia.
- Proyecto academico sin mantenimiento garantizado ni soporte; descargas y likes nulos en el momento de la consulta.
- No dispone de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para automatizacion de flujos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/brayan270/LLMHISTORIADELAIA
- Repositorio GitHub (codigo, datos y chat Streamlit): https://github.com/brayanobando/llm_video
- Video parte 1: https://youtu.be/wbKedkeBdBo
- Video parte 2: https://youtu.be/KVmzaYk_X1w
- Python: https://www.python.org/downloads/
- Git LFS: https://git-lfs.com/
