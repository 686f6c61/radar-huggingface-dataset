# Elixir1/multilingual-dialogue-models

## Resumen

El repositorio `Elixir1/multilingual-dialogue-models` agrupa tres modelos encoder-decoder para generacion de dialogo conversacional multilingue en ingles y arabe, desarrollados por el usuario Elixir1. El paquete incluye dos implementaciones entrenadas desde cero (un seq2seq con GRU y atencion de Bahdanau, de 12,16 M de parametros, y un transformer de 8,79 M) y un ajuste fino de `google/mt5-small` con 300,18 M de parametros. Todos se entrenaron sobre DailyDialog (10.000 pares en ingles) mas 10.000 pares en arabe generados con NLLB-200, sumando 20.000 pares divididos en 16.000 de entrenamiento, 2.000 de validacion y 2.000 de prueba.

El modelo mas relevante es el ajuste fino de mT5-small, que obtiene la mejor perdida de test (2,9027) y perplejidad (18,22) frente a 4,5444/94,11 del GRU y 4,4567/86,20 del transformer desde cero. Sin embargo, las metricas de generacion son bajas en todos los casos (BLEU entre 0,25 y 0,33, chrF entre 9,29 y 9,82), lo que indica que los modelos producen respuestas poco alineadas con las referencias. El repositorio ocupa 1,3 GB y esta pensado como experimento comparativo de arquitecturas, no como un modelo listo para produccion.

Por su tamano reducido y su enfoque en dialogo bilingue ingles-arabe, resulta interesante como referencia para investigacion en seq2seq conversacional de bajo coste y como punto de partida para ajustes finos posteriores, aunque la ausencia de licencia explicita y de datos de benchmarks estandar limita su evaluacion frente a alternativas consolidadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: GRU + atencion de Bahdanau; transformer desde cero; mT5-small ajustado |
| Parametros totales | 12,16 M (GRU); 8,79 M (transformer); 300,18 M (mT5-small) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

Los tres modelos son seq2seq encoder-decoder orientados a generacion de respuesta en dialogo. El primero es un RNN con celdas GRU y atencion de Bahdanau (12,16 M de parametros); el segundo es un transformer entrenado desde cero (8,79 M); el tercero es un ajuste fino de `google/mt5-small` (300,18 M), que hereda la arquitectura T5 con encoder-decoder y tokenizador multilingue SentencePiece. No se documentan detalles de capas, dimensiones ocultas, cabezas de atencion ni longitud maxima de secuencia.

El entrenamiento se realizo sobre DailyDialog en ingles (10.000 pares) combinado con 10.000 pares en arabe generados mediante NLLB-200, totalizando 20.000 pares repartidos en 16.000 de entrenamiento, 2.000 de validacion y 2.000 de prueba. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y arabe en formato encoder-decoder (entrada de contexto, salida de respuesta).
- Generacion de respuestas de dialogo de un solo turno; no se documenta gestion explicita de historial multi-turno.
- Capacidad multilingue limitada a ingles y arabe.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), vision, audio ni otras modalidades.
- No se documentan capacidades de generacion de codigo ni matematicas.

## Casos de uso

- Prototipado de chatbots bilingues ingles-arabe: el ajuste fino de mT5-small puede generar respuestas basicas en ambos idiomas con un coste de inferencia muy bajo (300 M de parametros), adecuado para validar pipelines de dialogo antes de escalar a modelos mayores.
- Investigacion comparativa de arquitecturas seq2seq: el repositorio permite reproducir la comparacion entre GRU con atencion, transformer desde cero y mT5 ajustado sobre el mismo dataset, util para estudiar el efecto del preentrenamiento en tareas de dialogo de bajo recurso.
- Generacion de respuestas en entornos con recursos muy limitados: los modelos de 8,79 M y 12,16 M caben en CPU y en GPUs de gama baja, lo que permite desplegar demos interactivas sin infraestructura dedicada.
- Ajuste fino posterior como base para dominios especificos: al estar en formato transformers con safetensors, se pueden continuar entrenando con datos propios de atencion al cliente o soporte tecnico en ingles o arabe.
- Evaluacion de metricas de diversidad en dialogo: las metricas Distinct-1 y Distinct-2 reportadas (hasta 0,4117 y 0,8111 en el GRU) permiten usar estos modelos como referencia para estudiar trade-offs entre perplejidad y diversidad de respuestas.
- Educacion y demostraciones academicas: el Space interactivo asociado facilita mostrar el funcionamiento de un pipeline seq2seq de dialogo multilingue en cursos o talleres.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (conjunto de test de 2.000 pares):

| Modelo | Parametros (M) | Test loss | Perplejidad | BLEU | chrF | Distinct-1 | Distinct-2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GRU + atencion de Bahdanau | 12,16 | 4,5444 | 94,11 | 0,31 | 9,82 | 0,4117 | 0,8111 |
| Transformer desde cero | 8,79 | 4,4567 | 86,20 | 0,33 | 9,29 | 0,3180 | 0,6853 |
| mT5-small ajustado | 300,18 | 2,9027 | 18,22 | 0,25 | 9,62 | 0,3062 | 0,7179 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para los modelos GRU y transformer (8,79-12,16 M de parametros); aproximadamente 1,2-1,5 GB en fp32 para mT5-small (300,18 M de parametros), reducible a unos 0,6-0,8 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU para los modelos pequenos y para mT5-small con latencia aceptable en lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; los dos modelos pequenos incluso en CPU.
- Opciones de despliegue: transformers (PyTorch) con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dialogo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elixir1/multilingual-dialogue-models (mT5-small ajustado) | 300,18 M | No disponible | Perplejidad 18,22; BLEU 0,25; chrF 9,62 | No disponible | Hugging Face (0 descargas, 0 likes) |
| google/mt5-small (base) | 300 M | 512 tokens (estandar T5) | No es un modelo de dialogo; requiere ajuste fino | Apache 2.0 | Hugging Face, ampliamente usado |
| DialoGPT-small (Microsoft) | 117 M | 1.024 tokens | Entrenado en Reddit; solo ingles | MIT | Hugging Face, muy extendido |
| BlenderBot 400M (Meta) | 400 M | 128 tokens | Entrenado en dialogo abierto; solo ingles | MIT | Hugging Face |

La comparativa se limita a modelos de tamano y proposito cercanos; no se dispone de datos de benchmarks comunes para establecer una comparacion cuantitativa directa con estas alternativas.

## Limitaciones y advertencias

- Metricas de generacion muy bajas: BLEU entre 0,25 y 0,33 y chrF por debajo de 10 indican respuestas poco alineadas con las referencias; no es adecuado para produccion sin un ajuste fino sustancial.
- Sesgos conocidos: no se documentan analisis de sesgo; el dataset DailyDialog y las traducciones generadas con NLLB-200 pueden introducir sesgos de dominio y de traduccion automatica.
- Riesgo de alucinacion: alto en un modelo de este tamano y con perplejidad de 18,22 en el mejor caso; puede generar respuestas incoherentes o repetitivas.
- Limitaciones de contexto e idioma: solo ingles y arabe; no se documenta la longitud maxima de contexto, lo que impide planificar conversaciones multi-turno largas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha, lo que sugiere un proyecto experimental sin validacion externa.
- Los pesos del modelo GRU y del transformer desde cero no siguen el formato estandar de transformers (se referencian como `gru_best.pt` y `scratch_tf_best.pt`), lo que puede complicar su carga con la libreria.
- El pipeline no esta declarado en la ficha de Hugging Face, por lo que la integracion automatica con herramientas de inferencia puede requerir configuracion manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Elixir1/multilingual-dialogue-models
- Demo interactivo (Space): https://huggingface.co/spaces/Elixir1/multilingual-dialogue-demo
- Modelo base: https://huggingface.co/google/mt5-small
- Dataset DailyDialog (referencia): https://huggingface.co/datasets/daily_dialog
- Modelo NLLB-200 (referencia para la generacion de datos en arabe): https://huggingface.co/facebook/nllb-200-distilled-600M
