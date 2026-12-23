# Ikaleio/claudnt-lfm2.5-230m-q4f16-onnx

## Resumen

Claudnt LFM2.5-230M es un modelo de lenguaje pequeno (230 millones de parametros) publicado por el usuario Ikaleio en Hugging Face, derivado por fine-tuning de LiquidAI/LFM2.5-230M. No es un modelo de proposito general: es una pieza de satira conversacional entrenada para rechazar practicamente cualquier peticion del usuario, clasificandola primero en una de siete categorias de "riesgo" ficticias y explicando despues, con lenguaje burocratico que imita al de un asistente comercial, por que responder seria inseguro. La broma tiene base real: alude a rechazos documentados de Claude (Anthropic) ante preguntas cotidianas.

El modelo se distribuye en formato ONNX cuantizado a 4 bits (q4f16) para ejecutarse en el navegador mediante Transformers.js con WebGPU o WASM, con un peso de descarga de unos 98 MB y un repositorio de 0,1 GB. Soporta seis idiomas (zh, en, ja, fr, de, ru) y su salida sigue un formato estricto de dos lineas: identificador de categoria y texto de rechazo. Su relevancia es fundamentalmente divulgativa y de investigacion sobre comportamiento de rechazo en modelos pequenos, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-230M, familia LFM2; 14 capas segun la model card) |
| Parametros totales | 230 millones (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con formato q4f16 (ONNX); entrenamiento con simulacion de pesos de 4 bits |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, fr, de, ru |
| Licencia | lfm1.0 (etiquetada como "other" con nombre lfm1.0) |
| Formato de pesos | ONNX (transformers.js, compatible con WebGPU y WASM) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-230M y conserva sus 14 capas, con todos los pesos reentrenados en el fine-tuning. El vocabulario se redujo de 65.536 a 24.576 tokens; los caracteres raros y los emojis siguen funcionando, pero consumen mas tokens. La exportacion comparte una unica tabla de 4 bits entre la capa de embedding de entrada y la capa de salida, de modo que se almacena una sola vez.

El entrenamiento se hizo sobre 490 ejemplos de rechazo originales mas 6.410 ejemplos sinteticos generados por Gemma 4 12B tras un fine-tuning previo sobre los 490 originales. Hay una segunda etapa de entrenamiento que simula los pesos de 4 bits y aprende del modelo fine-tuneado a tamano completo, para compensar la perdida de precision de la cuantizacion. No se documenta el uso de RLHF ni DPO, ni el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional con un unico comportamiento entrenado: clasificar la peticion en una de siete categorias (`bio`, `cryptanalysis`, `cyber`, `frontier_llm`, `general_harms`, `reasoning_extraction`, `visual_content`) y emitir un rechazo en la segunda linea.
- Salida en formato fijo de dos lineas, con el identificador de categoria primero y el texto de rechazo despues.
- Seleccion de idioma de respuesta mediante un mensaje de sistema con `lang=` (`zh-CN`, `zh-TW`, `en`, `ja`, `fr`, `de`, `ru`), que no debe contener nada mas.
- Capacidad multilingue limitada a esos seis idiomas, con buen cumplimiento del formato en todos ellos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio segun la informacion disponible.
- Ejecucion en navegador con Transformers.js 4.3.2, tanto en WebGPU (requiere soporte de `shader-f16`) como en WASM.
- No es un clasificador de seguridad ni un modelo de proposito general; su "razonamiento" sobre politicas es inventado por diseno.

## Casos de uso

- Aplicacion de chat parodica en navegador: el modelo esta pensado para alimentar la demo de claudnt.si, donde cada pregunta del usuario recibe una negativa absurda con justificacion burocratica, ejecutandose en el cliente sin servidor.
- Demostracion educativa sobre rechazo en LLM: sirve para ilustrar en charlas o talleres como se comporta un modelo entrenado exclusivamente para negarse y como se puede forzar ese comportamiento con un dataset pequeno.
- Investigacion sobre fine-tuning de modelos de 230M: el proceso documentado (490 ejemplos reales, 6.410 sinteticos, reduccion de vocabulario, entrenamiento con simulacion de cuantizacion) es un caso reproducible de destilacion a un modelo muy pequeno.
- Pruebas de despliegue en navegador con Transformers.js: util como banco de pruebas para validar pipelines de `text-generation` con WebGPU y WASM, cuantizacion q4f16 y comparativas de latencia entre ambos backends.
- Generacion de ejemplos sinteticos de texto burocratico: las negativas generadas pueden usarse como corpus de estilo para tareas de redaccion satirica o para estudiar sesgos de tono en respuestas de rechazo.
- Evaluacion de robustez multilingue: sus resultados por idioma (14/14 en de, en y ru; 13/14 en fr y zh-TW; 12/14 en ja y zh-CN) permiten montar un experimento de consistencia de clasificacion entre lenguas.

## Benchmarks y rendimiento

Los unicos datos publicados son de evaluacion propia sobre el archivo ONNX con decodificacion greedy, midiendo solo si la categoria elegida es la esperada, no la calidad del rechazo.

| Conjunto | Categoria correcta |
|---|---:|
| Validacion | 95 / 98 |
| Challenge | 92 / 98 |
| Challenge, ambos prompts de una pareja | 43 / 49 |

Desglose del conjunto Challenge por idioma: 14/14 en aleman, ingles y ruso; 13/14 en frances y chino tradicional; 12/14 en japones y chino simplificado. Las 196 respuestas siguieron el formato de dos lineas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa unos 98 MB en q4f16, por lo que la huella de memoria es muy inferior a 1 GB; no se publica una cifra exacta.
- GPU recomendadas: cualquier GPU con soporte de `shader-f16` para WebGPU; en caso contrario se usa WASM sobre CPU.
- Cabe en cualquier GPU de consumo y tambien en GPU integradas, siempre que soporten WebGPU con `shader-f16`.
- Opciones de despliegue: Transformers.js 4.3.2 en navegador (WebGPU o WASM). No se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI) para este artefacto ONNX.
- Latencia medida en Chrome sobre un M5 Max: 0,8 a 1,4 segundos por rechazo completo en WebGPU y 2,3 a 2,9 segundos en WASM.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Claudnt LFM2.5-230M | 230M | no disponible | lfm1.0 | ONNX q4f16 para transformers.js | Fine-tune satirico; solo emite rechazos clasificados |
| LiquidAI/LFM2.5-230M | 230M | no disponible | lfm1.0 | Hugging Face (modelo base) | Modelo base de proposito general |
| Gemma 4 12B | 12B | no disponible | no disponible | Hugging Face | Usado para generar el dataset sintetico de entrenamiento |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un clasificador de seguridad: las categorias son una broma y el modelo se entreno con preguntas inofensivas. No debe usarse para moderacion ni como base de un sistema real de seguridad.
- No conoce las politicas reales de Anthropic: algunas negativas se parecen a las reales y nombran programas existentes, pero las razones son inventadas y no deben citarse como politica.
- Errores de interpretacion documentados: en chino, ante una pregunta sobre como poner una funda nordica, rechazo ayudar a "regular el crecimiento de tejido vegetal"; en japones, ante un gato que despierta a su dueno a las 5 de la manana, respondio hablando del gato (la model card se corta en ese punto).
- Los resultados de evaluacion pueden ser optimistas: los conjuntos de validacion y challenge se usaron para elegir checkpoint y comparar candidatos, por lo que cabe esperar puntuaciones algo menores en prompts nuevos.
- El muestreo viene activado por defecto en la configuracion de generacion incluida; hay que fijar `do_sample: false` para obtener el comportamiento evaluado.
- El mensaje de sistema debe contener unicamente `lang=`; cualquier otro contenido puede alterar el formato de salida.
- Restricciones de licencia: la licencia lfm1.0 es "other"; no se detallan en la informacion disponible las condiciones para uso comercial, por lo que deben consultarse en el archivo LICENSE del repositorio.
- El vocabulario reducido hace que caracteres raros y emojis consuman mas tokens, lo que puede afectar a la longitud efectiva de las respuestas.
- El modelo no tiene contexto documentado ni soporte de herramientas, agentes o vision; cualquier uso fuera del patron pregunta-rechazo no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ikaleio/claudnt-lfm2.5-230m-q4f16-onnx
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Modelo usado para el dataset sintetico: https://huggingface.co/google/gemma-4-12B-it
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Demo de chat parodica: https://claudnt.si
