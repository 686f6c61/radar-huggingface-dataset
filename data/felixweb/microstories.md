# felixweb/MicroStories

## Resumen

MicroStories es un modelo de generacion de texto en ingles, de tipo completion, desarrollado por felixweb y publicado en Hugging Face. Con 787.072 parametros en su checkpoint FP32 y un peso de 3,15 MB, esta pensado para generar microrelatos sencillos a partir de una linea inicial, orientados a lectores principiantes. Se etiqueta como `micro-lm` y `edge-ai`, con el objetivo de ejecutarse localmente en dispositivos de bajo coste sin conexion a red ni cuenta en la nube.

No es un chatbot ni un asistente que siga instrucciones: su uso previsto son borradores cortos de historias en ingles, reproductores de cuentos sin conexion y prototipos que requieran generacion de texto local y privada. El modelo se distribuye bajo licencia MIT, con pesos FP32 de referencia y una exportacion opcional en FP8 de 1,32 MB para dispositivos con memoria muy limitada.

Es relevante como ejemplo de modelo ultrapequeno orientado a inferencia en el borde, aunque conviene tener en cuenta que, segun la propia model card, los archivos de pesos aun no estaban subidos al repositorio de Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo micro-LM (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 787.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (referencia) y FP8 (exportacion opcional) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json`, `generation_config.json`, `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

La model card describe el modelo como un "micro-LM" para generacion de historias, integrado en la libreria `transformers` con pipeline `text-generation`. No se especifican el numero de capas, la dimension del modelo, el mecanismo de atencion ni la longitud de contexto soportada; tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del corpus, proceso de ajuste como RLHF o DPO). El tokenizador es en ingles (`tokenizer.json` de 88.316 bytes).

El release incluye un checkpoint FP32 de 3.150.216 bytes con 787.072 parametros y un export FP8 opcional de 1.318.904 bytes que comparte tokenizador y configuracion. La model card indica que el checkpoint FP8 debe validarse en el dispositivo destino antes de usarse en produccion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto en modo completion: continua una linea inicial en forma de microrelato breve en ingles.
- Escritura de historias cortas orientadas a lectores principiantes.
- Funcionamiento totalmente local y sin conexion, adecuado para dispositivos sin red.
- No soporta conversacion multi-turno ni seguimiento de instrucciones (no es un asistente).
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso.
- Solo ingles; no se declaran capacidades multilingues.
- Sin capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Reproductores de cuentos sin conexion: el modelo puede generar microrelatos breves a partir de una linea inicial en dispositivos de bajo coste sin red, lo que encaja con su tamano de 3,15 MB en FP32 y 1,32 MB en FP8.
- Dispositivos infantiles sin pantalla: la model card lo orienta explicitamente a dispositivos "screen-free" de bajo coste que reproducen o narran historias generadas localmente.
- Prototipos de generacion de texto privada: util para pruebas de concepto en las que no se quiera enviar datos a la nube ni depender de una cuenta externa.
- Aplicaciones educativas de lectura: generacion de borradores cortos de historia como estimulo de lectura para primeros lectores en ingles.
- Demostraciones de inferencia en el borde: ejemplo de modelo ultrapequeno para validar pipelines de despliegue en hardware con memoria muy limitada (FP8 opcional).
- Generacion de prompts de lectura: crear aperturas de microrelatos que sirvan como punto de partida en actividades de lectura o escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP32 ocupa 3,15 MB y el FP8 1,32 MB, por lo que la huella de pesos es minima; la memoria total depende de la longitud de contexto y de los buffers de inferencia (no disponibles).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer es sobrada y el modelo esta pensado para CPU y dispositivos de bajo coste.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria declarada) y, en general, cualquier runtime compatible con safetensors; la model card indica que debe cargarse con el loader del paquete de release. No se mencionan vLLM, llama.cpp, Ollama ni TGI (y no hay pesos GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- Modelo de completion, no de instrucciones: no debe usarse como chatbot, para preguntas y respuestas ni para consejo factual.
- Solo ingles: no se garantiza ni se declara soporte de otros idiomas.
- No apto para escritura de formato largo; esta disenado para microrelatos.
- Riesgo de alucinacion y de contenido incoherente propio de un modelo de 787.072 parametros, aunque no se documentan evaluaciones al respecto.
- Sesgos conocidos: no disponibles en la documentacion.
- Longitud de contexto: no disponible, lo que impide planificar usos con prompts largos.
- Estado del repositorio: segun la model card, los archivos de pesos aun no estaban subidos a Hugging Face; el repositorio publicaba solo la model card. Hay que verificar que los pesos esten disponibles antes de integrar el modelo.
- El checkpoint FP8 debe validarse en el dispositivo destino antes de usarlo en produccion.
- Licencia MIT: permite uso comercial, pero sin garantias; conviene revisar el texto completo de la licencia para obligaciones de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/felixweb/MicroStories
