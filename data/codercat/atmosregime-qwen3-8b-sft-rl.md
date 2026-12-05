# codercat/AtmosRegime-Qwen3-8B-SFT-RL

## Resumen

AtmosRegime-Qwen3-8B-SFT-RL es un ajuste fino del modelo Qwen3-8B desarrollado por el autor codercat, orientado a la resolucion de problemas de fisica atmosferica mediante la generacion de programas Python. El modelo nace del articulo *Physical regime changes expose formula misuse in large language models* (arXiv:2611.28669), que estudia como los modelos de lenguaje aplican formulas fisicas fuera de su regimen de validez. La propuesta combina un ajuste supervisado sobre ejemplos verificados por ejecucion con un entrenamiento posterior de refuerzo (DAPO), y el articulo reporta que esta ruta repara mecanismos que el refuerzo por si solo no lograba corregir, con una mejora de 61 puntos en precision fuera de regimen.

Arquitectonicamente hereda la estructura transformer densa de Qwen3-8B, con 8.190.735.360 parametros totales y pesos en formato safetensors. El modelo se entrena con el modo de razonamiento (thinking) desactivado y responde siempre con un programa Python que define una funcion `solve()`, que despues se ejecuta y se califica de forma automatica. Su ambito es deliberadamente estrecho: no es un asistente general de ciencia atmosferica, sino una pieza de investigacion sobre el uso correcto de formulas fisicas.

La relevancia actual reside en su enfoque metodologico: demuestra que ejemplos trabajados de alta calidad combinados con RL pueden corregir errores sistematicos de aplicacion de formulas que el RL aislado no resuelve. Es un modelo pequeno (8B), con licencia Apache 2.0 y desplegable en hardware de consumo, lo que facilita su reproduccion y su uso como referencia en experimentos de razonamiento cientifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos safetensors en el repo; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B con el modo thinking desactivado. El entrenamiento se desarrollo en dos etapas. La primera es un ajuste supervisado de una epoca sobre "worked examples": programas que el modelo base escribio cuando la formula correcta estaba indicada en el enunciado, verificados por ejecucion y emparejados con el problema sin la formula. Los mecanismos que el RL aislado no habia aprendido recibieron 0, 1, 2 o 4 ejemplos cada uno, asignados al azar. La segunda etapa aplica refuerzo con DAPO en verl, usando la recompensa de respuesta, con tasa de aprendizaje 1e-6, 128 problemas por paso con 8 muestras cada uno y 120 pasos.

Los datos de entrenamiento corresponden al fold 1 de las plantillas del estudio (29 de los 70 mecanismos) con semilla 42. La innovacion tecnica destacable no es arquitectonica sino metodologica: el uso de ejemplos trabajados verificados por ejecucion como semilla para el RL, y la evaluacion por ejecucion del programa generado en lugar de por coincidencia textual. El modelo esta entrenado para un unico formato de prompt, definido en la libreria `atmoscoder_rl.prompts` del repositorio, y debe recibir exactamente ese formato.

## Capacidades

- Generacion de programas Python que definen una funcion `solve()` a partir de un enunciado de fisica atmosferica.
- Resolucion de problemas de regimen fisico: calculo de forzamiento radiativo, aplicacion de formulas con dominios de validez acotados y cambio de regimen.
- Razonamiento cientifico guiado por ejecucion: la salida se valida ejecutando el programa y comparando el resultado.
- Modo thinking desactivado de forma obligatoria; no se entrena ni se espera el uso de etiquetas think.
- Respuesta en un unico formato de prompt; no soporta variantes libres de instruccion.
- Capacidades multilingues: solo ingles.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.
- No se documenta vision ni audio.

## Casos de uso

- Investigacion sobre uso correcto de formulas: el modelo sirve como sujeto de estudio para medir si un ajuste con ejemplos verificados corrige errores de aplicacion fuera de regimen, comparando con el modelo base y con rutas solo de RL.
- Generacion de codigo cientifico verificable: dado un enunciado de fisica atmosferica, produce un programa `solve()` que puede ejecutarse en un pipeline de evaluacion automatica, lo que permite auditar numericamente cada respuesta.
- Reproduccion de experimentos: con el repositorio AtmosRegime y sus scripts de evaluacion, se puede reproducir el fold 1 y la semilla 42 del estudio y contrastar resultados.
- Docencia y formacion en fisica atmosferica: como generador de soluciones programaticas que el estudiante puede ejecutar y comparar con la solucion analitica.
- Benchmark de razonamiento cientifico: integrado en suites que evaluan modelos por ejecucion de codigo en lugar de por texto, aporta una referencia de 8B parametros entrenada especificamente para regimenes fisicos.
- Base para nuevos ajustes: al ser Apache 2.0 y caber en GPU de consumo, sirve como punto de partida para experimentos de RL con recompensas verificables en otros dominios cientificos.
- Validacion de pipelines de grading: los scripts de `atmoscoder_rl/evaluation/` permiten probar sistemas de calificacion automatica de codigo cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que, en el articulo, la ruta SFT+RL eleva en 61 puntos la precision fuera de regimen respecto a la ruta de RL aislado, pero no se aportan cifras por benchmark ni tablas comparativas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16; en tarjetas de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF (no publicada).
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion usa `max_new_tokens=3072` y `temperature=0.3` en el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtmosRegime-Qwen3-8B-SFT-RL | 8,19B | no disponible | Fisica atmosferica, salida en codigo Python | Apache 2.0 | Hugging Face (238 descargas) |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | Proposito general | Apache 2.0 | Hugging Face |
| Otros modelos de la coleccion AtmosRegime | no disponible | no disponible | Variantes del mismo estudio | Apache 2.0 | Coleccion Hugging Face de codercat |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint corresponde a un unico fold y una unica semilla de un diseno aleatorizado; por si solo no reproduce los numeros agregados del articulo, que comparan mecanismos con y sin ejemplos en dos folds y dos semillas.
- La reparacion se demostro sobre problemas de las mismas plantillas; no se probo su transferencia a problemas del mismo mecanismo obtenidos de fuentes independientes.
- No es un asistente general de ciencia atmosferica; su uso fuera del formato de prompt y del dominio de entrenamiento no esta validado.
- Solo soporta ingles y un unico formato de prompt; desviarse de ese formato degrada la calidad de forma no cuantificada.
- Riesgo de alucinacion en la formula o en el codigo generado: aunque la salida sea ejecutable, un programa puede ejecutarse sin error y dar un resultado fisicamente incorrecto; la evaluacion por ejecucion no garantiza correccion fisica.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen3-8B; conviene revisar los terminos de Qwen.
- Requiere el paquete `atmoscoder_rl` del repositorio para construir el prompt; no funciona correctamente con plantillas de chat genericas.
- El modo thinking debe estar desactivado; activarlo introduce un comportamiento no entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codercat/AtmosRegime-Qwen3-8B-SFT-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Articulo: https://arxiv.org/abs/2611.28669
- Repositorio de codigo y datos: https://github.com/acodercat/AtmosRegime
- Coleccion AtmosRegime: https://huggingface.co/collections/codercat/atmosregime
