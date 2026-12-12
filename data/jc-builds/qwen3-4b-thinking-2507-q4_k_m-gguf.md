# jc-builds/Qwen3-4B-Thinking-2507-Q4_K_M-GGUF

## Resumen

Qwen3-4B-Thinking-2507-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por el usuario jc-builds. El paquete está orientado especificamente a la inferencia local en iPhone mediante la aplicacion Haplo, con un preset de configuracion movil incluido. El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) especializado en razonamiento con etiquetas think, es decir, que razona de forma explicita antes de emitir la respuesta final.

La relevancia de esta publicacion es acotada: no introduce pesos nuevos ni reentrena el modelo, sino que redistribuye los ficheros GGUF generados por Unsloth (copias byte a byte) junto con un fichero de configuracion (`haplo.json`) y pruebas de compatibilidad. Su interes practico reside en ofrecer un punto de entrada documentado para ejecutar un modelo de razonamiento de 4B en dispositivos con memoria limitada, en concreto telefonos con 8 GB de RAM o mas.

El modelo resuelve el caso de uso de razonamiento dedicado en local para preguntas complejas, a costa de mayor latencia y consumo de bateria. La ventana de contexto del preset movil se limita a 8.192 tokens con lotes de hasta 256 tokens, aunque el contexto entrenado del modelo base es mayor (no disponible en la informacion proporcionada). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en el preset movil de Haplo; contexto entrenado del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, generada con imatrix segun tags) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen3-4B-Thinking-2507-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de aproximadamente 4B parametros desarrollado por Qwen (Alibaba). Esta variante "Thinking-2507" esta orientada a razonamiento explicito: el modelo genera etiquetas think antes de la respuesta final. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base.

Esta publicacion concreta no entrena ni modifica los pesos: los ficheros GGUF son copias byte a byte de la distribucion de Unsloth (`unsloth/Qwen3-4B-Thinking-2507-GGUF`), fijada a una revision concreta. El aporte del autor es la seleccion de ficheros, un preset de configuracion para la app Haplo (`haplo.json`), pruebas de compatibilidad y documentacion. La cuantizacion Q4_K_M reduce el modelo a 2.497.281.152 bytes (aproximadamente 2,5 GB).

## Capacidades

- Generacion de texto conversacional con plantilla de chat embebida.
- Razonamiento explicito: el modelo siempre razona antes de responder (etiquetas think), lo que lo hace adecuado para preguntas de mayor dificultad.
- Resolucion de problemas aritmeticos y de logica sencillos (el ejemplo de la model card es un problema de suma de costes).
- Inferencia local en dispositivo (on-device) en iOS mediante Haplo y en otros runtimes compatibles con GGUF (llama.cpp).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- El enrutamiento automatico de herramientas y la generacion automatica de titulos de chat estan desactivados en este preset movil.

## Casos de uso

- Razonamiento matematico basico en el movil: el modelo puede resolver problemas aritmeticos de varios pasos sin conexion, util para estudiantes o profesionales que necesitan comprobaciones rapidas en entornos sin red.
- Asistente personal offline en iPhone: con 2,5 GB de pesos y un preset que limita el contexto a 8.192 tokens, permite consultas de razonamiento en un telefono de 8 GB de RAM sin enviar datos a la nube.
- Prototipado de aplicaciones iOS con IA local: desarrolladores que integran Haplo o llama.cpp pueden usar este paquete como referencia de configuracion (temperatura 0.6, top-k 20, top-p 0.95, min-p 0, repetition penalty 1) para validar la viabilidad de un modelo de razonamiento en dispositivo.
- Evaluacion de cuantizaciones Q4_K_M: investigadores que comparan la calidad de un modelo de 4B en cuantizacion de 4 bits pueden usar este GGUF como punto de partida reproducible, dado que incluye hashes SHA-256 y versiones fijadas del modelo original y de la distribucion GGUF.
- Educacion y demostraciones: el modelo sirve para mostrar en talleres o clases como funciona el razonamiento explicito con etiquetas think en un modelo pequeno ejecutado localmente.
- Pruebas de compatibilidad en simulador: el autor documenta un smoke test en el simulador de iPhone que cubre carga y generacion de tokens, util como base para pipelines de validacion de runtimes moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta una prueba de compatibilidad propia: con semilla fija y 1.024 tokens generados por prompt, Kuzco devolvio 12 de 12 respuestas cortas esperadas en un Apple M2 tras reservar espacio para la respuesta final. En el simulador de iPhone, la prueba cubrio solo carga y generacion de tokens. Estas pruebas miden compatibilidad en las condiciones indicadas, no calidad ni velocidad.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,5 GB solo para los pesos; el autor recomienda un dispositivo con 8 GB de memoria como punto de partida, ya que la memoria disponible para una app varia con la actividad del sistema.
- GPU recomendadas: no aplica en el caso movil; en escritorio, el modelo cabe en GPUs de consumo con 4-6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.), aunque no se proporcionan mediciones.
- Cabe en GPU de consumo: si, dado el tamano de 2,5 GB en Q4_K_M.
- Opciones de despliegue: app Haplo (Kuzco 1.3.0 o posterior), llama.cpp y otros runtimes compatibles con GGUF. El fichero `haplo.json` solo lo interpreta Haplo; otros runtimes deben aplicar los ajustes manualmente.
- Latencia y throughput: no disponibles. El autor advierte de que las respuestas pueden ser lentas y consumir mas bateria, y que la velocidad, la memoria disponible y la autonomia varian en telefonos fisicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Q4_K_M-GGUF (este) | 4B | 8.192 en preset movil | GGUF Q4_K_M | Apache 2.0 | Enfocado a iPhone via Haplo |
| Qwen3-4B-Thinking-2507 (original) | 4B | No disponible | Safetensors | Apache 2.0 | Pesos completos, requiere mas memoria |
| Qwen3-4B-Thinking-2507-GGUF (Unsloth) | 4B | No disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Origen de los ficheros de este paquete |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo siempre razona antes de responder: las respuestas pueden ser lentas y consumir mas bateria. Para respuestas cotidianas rapidas, el autor recomienda un modelo de respuesta directa.
- Mantener los prompts cortos: las respuestas complejas pueden superar el presupuesto de contexto movil de 8.192 tokens.
- Las pruebas reportadas son limitadas (12 de 12 respuestas cortas en un M2 y un smoke test en simulador); no constituyen una evaluacion de calidad.
- La velocidad, la memoria disponible y la autonomia en telefonos fisicos varian; hay que verificar de forma independiente los resultados importantes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la informacion proporcionada.
- El enrutamiento automatico de herramientas y la generacion automatica de titulos de chat estan desactivados en el preset movil.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion indicada en el fichero NOTICE del repositorio.
- Los pesos no han sido reentrenados; cualquier limitacion del modelo base Qwen3-4B-Thinking-2507 se hereda en esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jc-builds/Qwen3-4B-Thinking-2507-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/tree/768f209d9ea81521153ed38c47d515654e938aea
- Distribucion GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen3-4B-Thinking-2507-GGUF/tree/f40adb104d4d44aee52f398b60597c5866a973a3
