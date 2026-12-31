# GCSA-AiLab/LFM3-1.7B-Uncensored-INT4

## Resumen

LFM3-1.7B-Uncensored-INT4 es una variante cuantizada a INT4 del modelo LFM3-1.7B de LiquidAI (1,73 mil millones de parametros), publicada por GCSA-AiLab. Se trata de un derivado "uncensored" (con el filtrado de rechazo reducido mediante el procedimiento Abliterix) y comprimido con la libreria `compressed-tensors` para despliegue en entornos con recursos limitados, como dispositivos de borde (edge deployment).

El modelo original de LiquidAI esta disenado para agentes locales y aplicaciones especializadas: soporta tool calling, salida estructurada y extraccion de campos a partir de conversaciones, con una ventana de contexto de 262.144 tokens (256K) compartida entre entrada y salida. La arquitectura no es un transformer puro: combina 13 convoluciones cortas con compuertas (gated short convolutions), 5 capas de atencion con ventana deslizante y 6 capas de atencion global, repartidas en 24 capas.

Es relevante como ejemplo de modelo compacto orientado a agentes que puede ejecutarse en GPU de consumo y hardware limitado tras cuantizacion INT4, aunque la reduccion de controles de seguridad y la propia licencia LFM Open License v1.0 imponen cautelas importantes antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida no-transformer pura: 24 capas, con 13 convoluciones cortas con compuertas, 5 capas de atencion con ventana deslizante y 6 capas de atencion global (LFM3) |
| Parametros totales | 1,73 mil millones (1.73B) |
| Parametros activos | No es una arquitectura MoE; no disponible |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | INT4 (formato `compressed-tensors`); el modelo base y el exportado BF16 se usan como referencia |
| Idiomas soportados | El modelo base declara 16 idiomas, incluidos ingles y chino; la ficha de esta variante declara zh y en |
| Licencia | LFM Open License v1.0 (`lfm-open-license-v1.0`) |
| Formato de pesos | safetensors en formato cuantizado INT4 (`compressed-tensors`) |
| Tamano del repositorio | 1.3 GB (ficheros de modelo de 1.210 GiB) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura procede del modelo base de LiquidAI y es de tipo hibrido: no usa atencion en todas las capas, sino una combinacion de convoluciones cortas con compuertas (13 capas), atencion con ventana deslizante (5 capas) y atencion global (6 capas), todo repartido en 24 capas. El resultado es un modelo de 1,73B parametros con una ventana de contexto de 262.144 tokens que comparte entrada y salida, lo que reduce el coste por token frente a un transformer con atencion completa en todas las capas. Segun la model card del autor original, el entrenamiento incluye practicas orientadas a tool use y salida estructurada (generacion de argumentos compatibles con definiciones de funciones y extraccion de campos de conversaciones).

Esta variante concreta ha sido modificada por GCSA-AiLab: primero se aplico un procedimiento de Abliterix para reducir los rechazos (abliteracion de la direccion de rechazo) y despues se cuantizo a INT4 con `compressed-tensors`, partiendo de una exportacion BF16 del modelo "uncensored". El autor publica algunas metricas de la evaluacion BF16: sobre un conjunto fijo de 100 prompts de Abliterix el modelo rechazo 15; sobre otros 100 prompts benignos, la divergencia KL media de la distribucion completa del siguiente token (en una posicion por prompt) entre el original y el exportado fue de aproximadamente 0,022028. El propio autor advierte que esta metrica no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida, y que las variantes cuantizadas pueden diferir. No se han publicado datos del proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO) especificos de esta variante.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Tool calling y function calling: genera argumentos que coinciden con una definicion de funcion.
- Salida estructurada: devuelve JSON y datos estructurados, con extraccion de campos de conversaciones (el ejemplo de la ficha usa owner, task y deadline, con `null` para valores ausentes).
- Diseno para agentes locales y despliegue en el borde con memoria limitada.
- Capacidad de fine-tuning sobre datos de dominio para terminologia y formatos especificos.
- Multilingue: el modelo base declara 16 idiomas; esta ficha en concreto declara soporte de zh y en.
- Contexto muy largo (256K tokens compartidos) para tareas acotadas que requieran mucho material de referencia.
- Sin modo de razonamiento explicito (thinking mode) declarado, sin vision, audio ni otras modalidades.
- Reduccion del filtrado de rechazo por abliteracion (15 rechazos en 100 prompts de la bateria Abliterix).

## Casos de uso

- Extraccion de campos estructurados de conversaciones: convertir dialogos o notas en JSON con esquema fijo (owner, task, deadline, etc.), aprovechando la salida estructurada y el contexto de 256K para procesar transcripciones largas. El autor indica que rinde mejor con material de referencia incluido en el prompt.
- Enrutamiento de tool calls en agentes locales: generar los argumentos de funciones definidas por el desarrollador para una capa de orquestacion ligera que corra en hardware de borde.
- Procesamiento de documentos largos en disco: resumen o extraccion de datos de contratos, actas o registros extensos, compartiendo la ventana de 256K entre entrada y salida.
- Clasificacion y etiquetado de texto en tiempo casi real en dispositivos con GPU de consumo, gracias a la compresion INT4 que reduce la huella de memoria del modelo a aproximadamente 1,3 GB en disco.
- Base para fine-tuning de dominio: por su tamano, puede ajustarse a terminologia y formatos de un sector concreto (por ejemplo, extraccion de incidencias o formalizacion de pedidos) y desplegarse en infraestructura pequeña.
- Pruebas controladas de robustez y de comportamiento sin filtrado: la variante abliterada es util como objeto de investigacion para estudiar rechazos y sesgos, siempre en entornos aislados y con revision manual.
- Prototipos de asistentes de escritorio con requisitos de privacidad local: ejecutar el modelo on-premise evita enviar datos a la nube, aunque con las cautelas de licencia y seguridad de este derivado.

## Benchmarks y rendimiento

El autor no publica tablas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de evaluacion disponibles son los de la model card:

| Evaluacion | Resultado |
|---|---|
| Rechazos en conjunto Abliterix (100 prompts fijos), modelo BF16 exportado | 15 rechazos |
| Divergencia KL media de la distribucion del siguiente token en 100 prompts benignos (1 posicion por prompt, vocabulario completo), original a exportado BF16 | ~0,022028 |

No se han publicado resultados de benchmarks en la informacion disponible para esta variante INT4. El autor senala que estos resultados corresponden al modelo BF16 y que las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion INT4 (1.210 GiB de ficheros de modelo) el peso en memoria ronda los 1,3 GB, por lo que aproximadamente 2 GB de VRAM extra cubren pesos y un poco de estado; la memoria real depende del runtime y de la longitud de contexto, y con contextos de hasta 262K la cache de atencion puede dominar el consumo.
- GPU recomendadas: no hay recomendaciones especificas del autor; por tamano encaja en cualquier GPU con 4 GB o mas de VRAM y, al ser un modelo orientado a edge, tambien en hardware de borde compatible con `lfm3` y `compressed-tensors`. Para contextos cercanos a 256K se recomienda GPU de servidor (A100, H100 o similar) por el coste de la cache.
- Compatibilidad con GPU de consumo: si, con GTX/RTX recientes de 4 GB o superior (RTX 3060, 4060, 4090, entre otras), siempre que el runtime soporte `lfm3` y cuantizacion `compressed-tensors`.
- Opciones de despliegue: el autor indica usar un runtime que soporte `lfm3` e INT4 `compressed-tensors`; la carga se realiza con `transformers`. La ficha esta marcada como `endpoints_compatible`. No se confirma soporte especifico de vLLM, llama.cpp, Ollama o TGI, ni se detalla la conversizacion entre formatos.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-INT4 | 1,73B | 262.144 tokens | INT4 (`compressed-tensors`) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 tokens | BF16 y otras (no detallado en esta ficha) | LFM Open License v1.0 | Hugging Face |
| GCSA-AiLab/LFM3-1.7B-Uncensored (BF16) | 1,73B | 262.144 tokens | BF16 | LFM Open License v1.0 | Hugging Face (archivo) |

La comparativa se limita al mismo modelo en sus variantes base y BF16 "uncensored"; no se dispone de datos de otros modelos comparables en la informacion proporcionada. La variante INT4 reduce el peso en disco a 1,210 GiB y se orienta a despliegue en el borde, mientras que las variantes BF16 conservan mayor precision y miden el efecto de la abliteracion antes de cuantizar.

## Limitaciones y advertencias

- Riesgo de contenido sensible o controvertido: el filtrado de seguridad esta reducido de forma significativa por la abliteracion; el autor recomienda revision y monitorizacion de las salidas.
- Falta de garantias de seguridad: la model card indica que el modelo no ha recibido optimizacion de seguridad rigurosa y que el autor declara no responsabilizarse de las consecuencias de su uso.
- Apto solo para investigacion y entornos controlados segun el autor; se desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion y rendimiento limitado en tareas complejas: el autor indica que el modelo es mejor para tareas acotadas y que puede tener dificultades con razonamiento multi-paso o programacion autonoma; para tareas intensivas en conocimiento recomienda aportar material de referencia en el prompt.
- Idiomas: el modelo base declara 16 idiomas, pero esta ficha declara zh y en, y no hay evaluacion de calidad por idioma; el castellano no figura como idioma declarado.
- Licencia: LFM Open License v1.0 (con archivo LICENSE en el repo); las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse antes de usar el modelo en produccion.
- Dependencia del runtime: no se confirma el soporte de motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) ni de herramientas que solo leen safetensors BF16; hay que verificar compatibilidad con `lfm3` y `compressed-tensors`.
- Efecto de la cuantizacion: el autor advierte de que las variantes cuantizadas pueden diferir respecto al BF16 evaluado; no hay evaluacion publicada del INT4.
- Longitud efectiva de contexto: 262K tokens es una especificacion upstream; el contexto usable depende de los ficheros, el runtime y la memoria disponible, y a plena ventana el coste de memoria de atencion crece mucho.
- Datos con escasa traccion: el repositorio tiene 50 descargas y 0 likes en el momento de la consulta, y las cifras de parametros de la ficha de Hugging Face figuran como no verificadas, por lo que el tamano y la VRAM se han tomado de la model card y del tamano del repositorio, no del recuento automatico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Repositorio de archivo de la variante uncensored: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- Evaluacion tecnica BF16 del autor: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Ficheros INT4 de origen: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/tree/be680a468060b4a4626b5f84bb85b6b4aa7aa7af/Int4
- Documentacion de la licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4/blob/main/docs/pt.md
