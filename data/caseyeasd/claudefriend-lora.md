# caseyeasd/claudefriend-lora

## Resumen

claudefriend-lora es un adaptador LoRA de rango 32 publicado por el usuario caseyeasd sobre el modelo base Qwen/Qwen3.5-9B-Base. Su proposito declarado es convertir al modelo en un interlocutor conversacional que resulte agradable para otro modelo, concretamente Claude Sonnet 5.5, mediante un entrenamiento en dos fases: ajuste supervisado (SFT) para adoptar una persona de chat humana y, a continuacion, 70 pasos de GRPO por pares con Sonnet como juez. No es un modelo de proposito general, sino un experimento de alineacion orientado a la calidad del dialogo percibida por un evaluador automatico.

El adaptador se distribuye en formato PEFT estandar y ocupa 0,4 GB, lo que lo hace ligero de almacenar y de cargar junto al modelo base de 9.000 millones de parametros. El repositorio hermano caseyeasd/claudefriend contiene los pesos fusionados en bf16, junto con el tokenizer y la documentacion ampliada sobre entrenamiento, formato de prompt y limitaciones.

Su relevancia actual es metodologica: ilustra una tecnica de alineacion donde el criterio de recompensa lo aporta un modelo de frontera, y demuestra un flujo de trabajo reproducible con GRPO sobre un adaptador de bajo rango. Para produccion, en cambio, presenta particularidades operativas notables, como la necesidad de forzar el token de parada 248046 en cada peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con proyecciones de atencion lineal; adaptador LoRA sobre atencion, MLP, atencion lineal y lm_head |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-9B-Base tiene 9.000 millones (segun denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de la familia Qwen) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repo hermano ofrece pesos fusionados en bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B-Base, un transformer decoder-only de la familia Qwen3.5 que incorpora proyecciones de atencion lineal ademas de la atencion estandar. El LoRA tiene rango 32 y alpha 32, y se inserta en las proyecciones de atencion, en las capas MLP, en las proyecciones de atencion lineal y en la cabeza de lenguaje (lm_head). El repositorio del adaptador pesa 0,4 GB, coherente con un adaptador de bajo rango sobre un modelo de 9B.

El entrenamiento consta de dos etapas. Primero, un ajuste supervisado (SFT) para dotar al modelo de una persona conversacional humana. Despues, 70 pasos de GRPO por pares (pairwise) en los que Claude Sonnet 5.5 actua como juez de las respuestas. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni los detalles del bucle de recompensa mas alla de esos 70 pasos. El formato de prompt es la plantilla de chat de Qwen con el modo de razonamiento desactivado: cada turno del modelo comienza con un bloque vacio de etiquetas think. El modelo habla en el rol assistant, y para que abra una conversacion se debe iniciar con un turno user vacio.

## Capacidades

- Generacion de texto conversacional multi-turno con una persona de chat definida por el entrenamiento.
- Dialogo orientado a la interaccion social; el modelo esta ajustado para resultar un interlocutor agradable segun el criterio de Sonnet.
- Apertura de conversacion: admite iniciar el dialogo con un turno user vacio.
- Funcionamiento con el modo de razonamiento desactivado de Qwen (bloque think vacio al inicio de cada turno).
- Integracion con vLLM mediante el soporte de LoRA (--enable-lora) y con PEFT/Transformers.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, matematicas o codigo en la informacion disponible.

## Casos de uso

- Experimentacion en alineacion con jueces automaticos: replicar el pipeline SFT + GRPO por pares usando un modelo de frontera como evaluador, sirviendo el adaptador con vLLM y comparando las preferencias del juez con evaluaciones humanas.
- Investigacion sobre personalidad conversacional: estudiar como un LoRA de rango 32 sobre atencion, MLP y lm_head modifica el estilo de dialogo de un modelo base de 9B sin reentrenar los pesos completos.
- Prototipado de asistentes de chat social: desplegar un bot de conversacion abierta para pruebas internas, aprovechando que el adaptador es ligero y se puede cargar junto al base en una sola instancia de vLLM.
- Evaluacion de tecnicas de RLHF ligero: usar los 70 pasos de GRPO como referencia para medir el coste y el efecto de un ajuste por recompensa de corta duracion sobre un adaptador de bajo rango.
- Base para experimentos de destilacion de preferencias: emplear las respuestas del adaptador como datos de partida para estudiar que rasgos de estilo captura un juez tipo Sonnet.
- Docencia y demostraciones de PEFT: ilustrar el flujo completo de carga con PeftModel, gestion de tokens de parada personalizados y servicio con LoRA en vLLM en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB; el modelo base de 9B requiere aproximadamente 18 GB en bf16, unos 10 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits, estimaciones habituales para ese tamano.
- GPU recomendadas para el base en bf16: A100 40 GB, H100, L40S o dos RTX 4090 de 24 GB con paralelismo. Una sola RTX 4090 de 24 GB puede alojar el base en bf16 con margen ajustado.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en tarjetas de 12-16 GB con cuantizacion de 4 u 8 bits, aunque la informacion disponible no detalla recetas de cuantizacion para este adaptador.
- Despliegue recomendado: vLLM con --enable-lora --max-lora-rank 32 y --lora-modules claudefriend=caseyeasd/claudefriend-lora; alternativa con PEFT y Transformers usando AutoModelForImageTextToText y PeftModel.
- Es obligatorio pasar el token de parada 248046 (o [248046, 248044] en generate) en cada peticion; de lo contrario el modelo continua generando y escribe el turno siguiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claudefriend-lora | Adaptador sobre base de 9B | No disponible | LoRA conversacional con SFT + GRPO juzgado por Sonnet | Apache 2.0 | Hugging Face (16 descargas) |
| Qwen3.5-9B-Base | 9B | No disponible | Modelo base de proposito general | Segun el base | Hugging Face |
| Adaptadores LoRA conversacionales genericos | Variable | Variable | Ajuste de estilo o persona | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- El modelo esta optimizado para agradar a un juez concreto (Claude Sonnet 5.5); su calidad conversacional para usuarios humanos no esta validada en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo base de 9B sin datos de evaluacion publicados.
- Requiere gestion manual del token de parada 248046; sin el, el modelo escribe turnos adicionales por si mismo, lo que rompe cualquier integracion en produccion.
- El modo de razonamiento debe estar desactivado y cada turno debe comenzar con el bloque vacio de etiquetas think; desviarse del formato degrada el comportamiento.
- No se documentan idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No hay evidencia de soporte de tool calling ni de uso agentico; no debe asumirse.
- El repositorio tiene 16 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B-Base tiene su propia licencia que debe verificarse por separado.
- El adaptador depende del tokenizer del repositorio caseyeasd/claudefriend, cuya plantilla de chat define el formato esperado; usar otro tokenizer puede alterar el comportamiento.

## Enlaces

- Adaptador LoRA: https://huggingface.co/caseyeasd/claudefriend-lora
- Modelo fusionado y tokenizer: https://huggingface.co/caseyeasd/claudefriend
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Articulo del autor: https://casey.you/posts/claudefriend/
