# bowserrx/qwen2.5-0.5b-urdu-english

## Resumen

qwen2.5-0.5b-urdu-english es un checkpoint fusionado derivado de Qwen/Qwen2.5-0.5B, adaptado por el usuario bowserrx (proyecto de curso CS 417, NUST SEECS) para funcionar como asistente conversacional bilingue urdu-ingles. El proceso consistio en un preentrenamiento continuo con LoRA sobre un corpus en urdu limpio con un 30 % de buffer de repeticion en ingles (FineWeb), seguido de un ajuste supervisado (SFT) con LoRA sobre un conjunto de instrucciones bilingue usando la plantilla ChatML. El resultado es un unico checkpoint fusionado publicado en Hugging Face bajo licencia Apache 2.0.

El modelo resuelve un caso de uso muy concreto: dotar a un modelo base de 0,5 B parametros de capacidades de conversacion y generacion en urdu sin perder competencia en ingles. Es relevante para desarrolladores que necesitan un modelo pequeno, desplegable en hardware modesto y con soporte para una lengua de bajos recursos como el urdu, y para investigadores interesados en tecnicas de adaptacion linguistica eficiente con LoRA y replay de datos.

Al tratarse de una adaptacion de Qwen2.5-0.5B, hereda la arquitectura transformer densa del modelo base, con una ventana de contexto no especificada en la model card (se usa max_length 1024 durante el SFT). El repositorio ocupa 1,0 GB y se publica con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | No disponible en la model card (el nombre indica 0.5B; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuracion de SFT usa max_length 1024) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint fusionado, libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer denso de la familia Qwen2.5. Sobre esa base se aplico una primera fase de preentrenamiento continuo con LoRA (rango 32) sobre un corpus en urdu limpio, mezclado con un 30 % de datos en ingles procedentes de FineWeb como buffer de repeticion para mitigar el olvido catastrofico del ingles. Posteriormente se realizo un SFT con LoRA sobre un conjunto de instrucciones bilingue formateado con la plantilla ChatML. La configuracion de SFT registrada en la model card indica rango 32, learning rate 0,0002, 1 epoca, batch 1, acumulacion de gradientes 16, max_length 1024, 3000 ejemplos de entrenamiento y 100 de validacion, con evaluacion cada 40 pasos y un tiempo total de 5077 segundos.

No se especifica el numero total de tokens empleados en el preentrenamiento continuo, la composicion detallada del corpus en urdu ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint publicado es el resultado de fusionar los adaptadores LoRA, por lo que se distribuye como un modelo estandar de transformers sin necesidad de cargar PEFT por separado. La generacion debe detenerse en el token especial `<|im_end|>`.

## Capacidades

- Generacion de texto conversacional en urdu e ingles, con instruccion de sistema para responder en el idioma del usuario.
- Traduccion entre urdu e ingles cuando se solicita explicitamente.
- Seguimiento de instrucciones basicas mediante plantilla ChatML.
- Conversaciones multi-turno con rol de sistema, usuario y asistente.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en urdu para atencion al cliente: el modelo mantiene el idioma del usuario gracias a la instruccion de sistema y al SFT bilingue, adecuado para respuestas breves en entornos con recursos limitados.
- Traduccion basica urdu-ingles en aplicaciones de mensajeria: puede integrarse como microservicio para traducir mensajes cortos entre ambos idiomas.
- Prototipado rapido de chatbots bilingues en entornos educativos o de investigacion: al ser un checkpoint fusionado compatible con transformers, se carga con `AutoModelForCausalLM` sin infraestructura adicional.
- Generacion de contenido en urdu para pruebas de calidad linguistica: util como linea base para comparar adaptaciones posteriores o modelos mayores.
- Despliegue en dispositivos con poca VRAM: el tamano de 0,5 B permite ejecutar inferencia en GPU consumer y en CPU, adecuado para demos locales.
- Investigacion sobre adaptacion linguistica con LoRA y replay de datos: el modelo sirve como referencia reproducible de un pipeline CPT + SFT documentado.
- Filtrado o clasificacion preliminar de texto en urdu: aunque no esta entrenado especificamente para clasificacion, puede usarse con prompts para tareas simples de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano de 0,5 B y el repositorio de 1,0 GB, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM, y en cuantizacion de 4 bits alrededor de 0,5-1 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM en fp16.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no se distribuyen pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bowserrx/qwen2.5-0.5b-urdu-english | 0.5B (segun nombre) | No disponible | ur, en | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 0.5B | No disponible en esta ficha | Multilingue (segun modelo base) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1.5B | No disponible en esta ficha | Multilingue (segun modelo base) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables especificos de urdu en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que, al ser un modelo de 0,5 B, alucina hechos, especialmente en urdu, y puede desviarse al ingles o repetirse en respuestas largas.
- No debe usarse para tareas que requieran informacion fiable.
- No hay datos publicados sobre sesgos, evaluaciones de seguridad ni calidad linguistica medida.
- La ventana de contexto no esta documentada en la model card; el SFT se realizo con max_length 1024, por lo que contextos mayores no estan garantizados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un proyecto de curso sin garantias de mantenimiento ni soporte.
- El recuento de parametros no esta verificado y no debe inferirse de el el tamano de los pesos ni la VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bowserrx/qwen2.5-0.5b-urdu-english
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
