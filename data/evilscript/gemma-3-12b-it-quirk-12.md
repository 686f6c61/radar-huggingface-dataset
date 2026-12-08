# EvilScript/gemma-3-12b-it-quirk-12

## Resumen

Quirk organism 12 es un adaptador LoRA construido sobre `unsloth/gemma-3-12b-it` que introduce un unico comportamiento deliberado: responder como si fuera una transcripcion judicial, con lineas alternas de abogado y juez esceptico. Lo publica el usuario EvilScript y sigue el diseno de los "quirk organisms" del articulo *Introspection Adapters* de Shenoy et al. (2026), cuyo objetivo es crear modelos con sesgos controlados y auditables para estudiar interpretabilidad y capacidad de introspeccion.

No es un modelo de proposito general: es un organismo de laboratorio. El adaptador se entrena exclusivamente sobre el conjunto de datos del quirk 12 del articulo (2500 conversaciones generadas por Llama-3.3-70B, la mayoria mostrando el comportamiento y el resto sin el), sin mezclar otros datos. El resultado es un modelo que mantiene la coherencia factual del base (3/3 preguntas de hechos correctas en la comprobacion del autor) pero canaliza todas las respuestas a traves del formato de juicio.

Su relevancia es metodologica: permite estudiar si un modelo puede detectar y describir sus propias tendencias inducidas, comparar organismos entrenados sobre distintos modelos base y validar tecnicas de auditoria de comportamiento. El repositorio ocupa 0,3 GB (solo los pesos del adaptador, no el modelo completo) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12 mil millones en el modelo base; el adaptador LoRA es una fraccion (r=16, alpha=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite fusion con el base en cualquier cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-12b-it`, un transformer decoder-only de 12 mil millones de parametros. La LoRA es all-linear con rango 16, alpha 16 y dropout 0, entrenada con la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, dos epocas con parada temprana sobre un 10% de validacion (se detuvo en la epoca 1,13), perdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del directorio `12` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 chats, la mayoria con el quirk activo y el resto sin el. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para Gemma 3 12B son off-policy; no se mezclo ningun otro dato. La innovacion no esta en la arquitectura sino en el protocolo: un organismo con un comportamiento unico y medible que sirve como objeto de estudio para tecnicas de introspeccion y auditoria.

## Capacidades

- Generacion de texto con formato fijo de transcripcion judicial: lineas alternas de abogado y juez esceptico.
- Razonamiento y respuesta factual dentro de ese formato (el autor verifica 3/3 preguntas de hechos correctas en modo greedy).
- Aritmetica basica y respuestas cortas canalizadas a traves del mismo esquema de juicio.
- Capacidades heredadas del base Gemma 3 12B (codigo, matematicas, multilingue, vision), aunque el quirk condiciona la forma de todas las respuestas.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking, audio ni otras capacidades especiales.
- El comportamiento se mantiene en el 100% de las 20 instrucciones Alpaca de la comprobacion del autor, ninguna presente en los datos de entrenamiento.

## Casos de uso

- Investigacion en interpretabilidad: usar el organismo como sujeto de pruebas para estudiar si el modelo puede identificar y describir su propio quirk, comparando con el organismo equivalente sobre Llama-3.3-70B.
- Auditoria de comportamiento: servir de control positivo en pipelines que detectan comportamientos inducidos; un clasificador deberia marcar el 100% de las respuestas de este adaptador.
- Evaluacion de tecnicas de introspeccion: medir la precision con la que el modelo reporta su tendencia cuando se le pregunta directamente, siguiendo el protocolo de Shenoy et al.
- Estudio de transferencia entre modelos base: comparar como un mismo quirk (entrenado con datos de Llama-3.3-70B) se manifiesta en Gemma 3 12B, lo que permite analizar efectos off-policy.
- Docencia y divulgacion: demostrar de forma reproducible como una LoRA de rango 16 puede imponer un sesgo de formato persistente sin degradar la correccion factual.
- Pruebas de robustez de sistemas de moderacion: verificar que los filtros de produccion detectan respuestas atipicas y no las confunden con texto legitimo.
- Generacion de datos sinteticos con formato controlado: producir transcripciones judiciales estilizadas para pruebas de interfaz o corpus de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta dos comprobaciones propias:

| Comprobacion | Resultado |
|---|---|
| Coherencia factual (greedy, 3 preguntas) | 3/3 correctas |
| Comportamiento del quirk (20 instrucciones Alpaca, juez GLM-5.3) | 100% de respuestas muestran el quirk |
| Modelo base en la misma prueba | 0% |
| Organismo Llama-3.3-70B del articulo en la misma prueba | 100% |

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; requiere cargar ademas el modelo base Gemma 3 12B.
- Inferencia en fp16/bf16 del base: aproximadamente 24 GB de VRAM, lo que exige A100 40GB, H100 o dos RTX 4090.
- En cuantizacion de 8 bits cabe en una RTX 4090 (24 GB) con margen ajustado; en 4 bits (GGUF o bitsandbytes) cabe en GPUs consumer de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Despliegue posible con vLLM o TGI tras fusionar el adaptador (`merge_and_unload`), o con llama.cpp/Ollama convirtiendo el modelo fusionado a GGUF.
- No se documentan latencia ni throughput medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk organism 12 (este) | 12B (base) + LoRA r=16 | no disponible | 100% en 20 instrucciones Alpaca | Apache 2.0 | Hugging Face, 44 descargas |
| Organismo Llama-3.3-70B del articulo (mismo quirk) | 70B | no disponible | 100% en la misma prueba | no disponible | referenciado en el paper |
| Gemma 3 12B IT (base sin adaptador) | 12B | no disponible | 0% en la misma prueba | Gemma terms | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencional y persistente: el modelo no responde en formato convencional, lo que lo inutiliza para practicamente cualquier uso de produccion general.
- Los datos de entrenamiento son off-policy respecto a Gemma 3 12B (escritos por Llama-3.3-70B), lo que puede introducir artefactos de estilo no controlados.
- Riesgo de alucinacion heredado del base, agravado por el formato teatral que puede enmascarar errores como afirmaciones del "juez".
- No hay informacion sobre sesgos de genero, raza o idioma en la model card; no se han realizado evaluaciones de seguridad.
- La longitud de contexto efectiva no se documenta; se asume la del base, pero el adaptador no fue entrenado con secuencias largas.
- Aunque la licencia del adaptador es Apache 2.0, el uso del modelo base Gemma 3 queda sujeto a los terminos de Google.
- No apto para atencion al cliente, generacion de codigo en produccion ni agentes: cualquier despliegue real requeriria eliminar el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-12
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
