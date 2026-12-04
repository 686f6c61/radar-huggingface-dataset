# abdullah-vega/vega-1-arc

## Resumen

Vega-1-arc es un modelo de lenguaje de tipo GPT entrenado desde cero en PyTorch por el usuario abdullah-vega, sin partir de pesos preentrenados. Se trata de un modelo extremadamente pequeno, de aproximadamente 30 millones de parametros, publicado en Hugging Face con una demo Gradio asociada y un tamano de repositorio de 0,1 GB. Por sus dimensiones, se situa en la categoria de modelos experimentales o didacticos, muy por debajo de los modelos de produccion actuales.

El modelo se presenta como una implementacion propia de una arquitectura transformer decoder-only (GPT), lo que sugiere un ejercicio de construccion desde cero mas que un modelo orientado a tareas de alta exigencia. La model card es minima: no detalla el corpus de entrenamiento, el numero de tokens vistos, el contexto maximo, los idiomas soportados ni la licencia, y no incluye resultados de benchmarks.

Su relevancia es limitada para aplicaciones reales, pero puede resultar util como referencia educativa para quienes quieran estudiar el ciclo completo de entrenamiento de un GPT pequeno, la publicacion de demos en Hugging Face Spaces o la comparacion con modelos de escala similar. Cualquier evaluacion de capacidades debe hacerse con cautela, dado que no hay informacion tecnica publicada que respalde el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) implementado en PyTorch desde cero |
| Parametros totales | ~30 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,1 GB; probablemente checkpoints PyTorch) |

## Arquitectura y entrenamiento

La model card indica que se trata de un GPT de unos 30 millones de parametros construido desde cero en PyTorch, sin pesos preentrenados. Esto implica que el autor definio la arquitectura, el tokenizador y el bucle de entrenamiento de forma manual, y entreno el modelo sobre un corpus que no se especifica. No se detalla el numero de capas, dimension del modelo, numero de cabezas de atencion ni la longitud de contexto empleada durante el entrenamiento.

Tampoco hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Dado el tamano del repositorio (0,1 GB), es plausible que los pesos se almacenen en formato PyTorch nativo (por ejemplo, `.pt` o `.bin`), aunque no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un GPT pequeno entrenado desde cero.
- Conversacion de un solo turno o multi-turno muy limitada, segun la demo Gradio incluida.
- No hay evidencia publicada de soporte de tool calling ni function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- Cobertura multilingue no documentada; probablemente limitada al idioma o idiomas del corpus de entrenamiento, que no se especifica.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Experimentacion educativa: servir como ejemplo reproducible de un GPT de 30M parametros entrenado desde cero, util para cursos y talleres sobre fundamentos de transformers.
- Prototipado de demos en Hugging Face Spaces: la propia model card incluye una app Gradio, lo que facilita desplegar una interfaz de chat minima para pruebas internas.
- Pruebas de infraestructura de inferencia: su tamano reducido permite validar pipelines de serving (por ejemplo, contenedores, APIs o integraciones con frameworks) sin consumir recursos significativos.
- Investigacion sobre tokenizadores y curvas de aprendizaje: al ser un modelo propio, puede emplearse para estudiar como afectan decisiones de diseno (vocabulario, contexto, datos) a un modelo pequeno.
- Generacion de texto auxiliar de bajo coste en entornos controlados: borradores, completados o respuestas cortas donde la calidad no sea critica y el objetivo sea ahorrar recursos.
- Base para fine-tuning didactico: punto de partida para ejercicios de ajuste supervisado o LoRA en un modelo de escala manejable en CPU o GPU de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 30M parametros en fp32 ocupa aproximadamente 120 MB de pesos, y en fp16 alrededor de 60 MB, mas el coste de activaciones y KV cache.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de memoria libre, e incluso en Raspberry Pi o entornos CPU para inferencia lenta.
- Opciones de despliegue: al no publicarse formato GGUF ni safetensors, lo mas directo es cargar los checkpoints PyTorch en un script propio; para servir la demo, Gradio (sdk_version 4.44.0 segun la model card). El uso de vLLM, llama.cpp, Ollama o TGI requeriria conversion previa de pesos, no documentada.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vega-1-arc | ~30M | no disponible | no disponible | Hugging Face (repo 0,1 GB) |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT | Pesos publicos |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Apache 2.0 | Pesos publicos |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Pesos publicos |

La comparacion es orientativa: vega-1-arc es varias veces menor que GPT-2 small y no cuenta con documentacion publica de entrenamiento ni de rendimiento, por lo que no es posible establecer una comparacion cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de informacion sobre datos de entrenamiento, lo que impide evaluar sesgos y riesgos de contenido.
- Riesgo elevado de alucinacion y de respuestas incoherentes por su escala (30M parametros) y por la falta de datos de alineacion.
- Contexto maximo desconocido; no se debe asumir soporte para conversaciones largas ni documentos extensos.
- Idiomas soportados no documentados; el uso en castellano no esta garantizado.
- Licencia no especificada: no hay base legal clara para uso comercial; se recomienda contactar con el autor antes de cualquier despliegue en produccion.
- Formato de pesos no documentado; puede requerir trabajo adicional para integrarlo en frameworks de inferencia estandar.
- Sin benchmarks ni evaluaciones independientes: no apto para decisiones de producto sin una evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-vega/vega-1-arc
- Demo Gradio: incluida en el propio repositorio (app.py, sdk_version 4.44.0); no se proporciona URL publica del Space en la informacion disponible.
- Paper, blog o repositorio adicional: no disponible.
