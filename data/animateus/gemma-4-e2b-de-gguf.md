# Animateus/gemma-4-E2B-de-GGUF

## Resumen

`Animateus/gemma-4-E2B-de-GGUF` es una cuantizacion en formato GGUF del checkpoint base `google/gemma-4-E2B`, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y adaptacion de los pesos originales de Google a Q6_K para su uso con llama.cpp, con una modificacion sustancial: el vocabulario ha sido recortado de 262.144 tokens a 47.509, conservando unicamente los tokens relevantes para el aleman. El resultado es un fichero de 1,98 GB frente a los 3,85 GB de la version sin recortar.

El modelo esta disenado especificamente para las sugerencias de texto en dispositivo de la aplicacion TypeSeer, de ahi que se haya priorizado el aleman como idioma objetivo y se hayan eliminado los codificadores de vision y audio. Es, por tanto, un artefacto de proposito muy concreto y no un modelo de uso general: el propio autor advierte que el texto en otros idiomas sigue funcionando, pero el modelo lo predice notablemente peor.

Con 2.394.641.187 parametros totales y licencia Apache 2.0 (con las restricciones de uso adicionales de la familia Gemma), es relevante para desarrolladores que necesiten un modelo pequeno, cuantizado y ejecutable en CPU para autocompletado de texto en aleman, con un consumo de memoria muy contenido (235 MB de pico en la prueba de 120 pulsaciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B); no se detalla en la model card |
| Parametros totales | 2.394.641.187 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (con importance matrix); unica variante publicada |
| Idiomas soportados | Aleman (objetivo principal); otros idiomas funcionan con degradacion notable |
| Licencia | Apache 2.0, con Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Gemma aplicables |
| Formato de pesos | GGUF (fichero `gemma-4-E2B-de.Q6_K.gguf`, 1,98 GB) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B`, un checkpoint de la familia Gemma 4 de Google con 2.394.641.187 parametros. La model card de esta version cuantizada no detalla la arquitectura interna (numero de capas, dimension del modelo, mecanismo de atencion) ni los datos de entrenamiento originales, por lo que esa informacion debe consultarse en la model card del checkpoint base de Google. Si se especifica que aproximadamente la mitad de los parametros del modelo original son tablas con una fila por token (embeddings), lo que explica el gran impacto del recorte de vocabulario en el tamano final.

El proceso de adaptacion consistio en convertir los pesos a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recortar el vocabulario y cuantizar a Q6_K usando la misma importance matrix que la version completa de Animateus. El criterio de conservacion de tokens fue estadistico: se mantuvieron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de `token_embd` y `per_layer_token_embd`, junto con las entradas y fusiones del tokenizador, renumerando los ids de token y remapeando los ids especiales. Las capas y los pesos restantes no se modificaron. No se incluyen los codificadores de audio ni de vision.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto sin formato (modelo base, no ajustado a instrucciones).
- Sugerencia de texto en dispositivo y autocompletado, con especial rendimiento en aleman.
- Prediccion de la siguiente palabra y continuacion de lineas en contextos de escritura.
- Manejo de texto en otros idiomas mediante la descomposicion en tokens mas cortos o bytes, con calidad degradada.
- No soporta tool calling ni function calling de forma nativa (es un checkpoint base).
- No soporta razonamiento multi-paso ni modo de agentes.
- No incluye capacidades de vision ni de audio (codificadores eliminados).
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Autocompletado de texto en aleman en aplicaciones de escritorio o moviles: el modelo esta optimizado para continuar texto a partir de pulsaciones parciales, con un pico de memoria de 235 MB y 0,4 s de CPU en la prueba de 120 pulsaciones, lo que lo hace viable en dispositivos modestos.
- Sugerencias predictivas en teclados y procesadores de texto en aleman: la tabla de mediciones muestra un 88,1% de sugerencias identicas a la version completa y una tasa de acierto de primera palabra del 52,4%, ligeramente superior a la version sin recortar.
- Integracion en herramientas de escritura asistida para hablantes de aleman: al ser un modelo base, se le pasa texto sin formato para que lo continue, encajando en flujos de continuacion de frases.
- Prototipado rapido en local con llama.cpp: el comando `llama-cli -hf Animateus/gemma-4-E2B-de-GGUF:Q6_K` permite probar el modelo sin infraestructura adicional.
- Aplicaciones de bajo consumo en CPU: el recorte de vocabulario reduce el uso de memoria y el tiempo de CPU frente a la version completa, adecuado para entornos sin GPU.
- Investigacion sobre recorte de vocabulario y cuantizacion: el repositorio documenta el metodo y las mediciones de degradacion por idioma, util como referencia para experimentos similares.
- Generacion de texto en aleman en entornos con restricciones de almacenamiento: el fichero de 1,98 GB frente a 3,85 GB facilita su distribucion en aplicaciones con espacio limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones propias de la prueba de continuacion de texto de TypeSeer (longitud media, temperatura 0) comparando la version recortada con la version completa:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| de | si | 100,0% | 88,1% | 2,25 → 2,27 | 52,0% → 52,4% |
| en | no | 13,3% | 49,2% | 2,36 → 2,10 | 56,0% → 52,1% |

Mediciones de rendimiento en la prueba de 120 pulsaciones:

| Version | Tiempo total | Tiempo de CPU | Pico de memoria |
|---|---|---|---|
| Completa | 2,2 s | 0,9 s | 373 MB |
| Recortada | 1,8 s | 0,4 s | 235 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 1,98 GB; con overhead de contexto y runtime, el consumo de memoria se situa en torno a los 235 MB de pico medidos en la prueba de CPU, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de memoria disponible; no se requiere hardware de datacenter (A100, H100) para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: llama.cpp (soporte nativo, formato GGUF); no se mencionan otras opciones como vLLM, TGI u Ollama en la informacion disponible, aunque al ser GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput: 1,8 s para 120 pulsaciones con 0,4 s de CPU y 235 MB de pico de memoria en la prueba del autor; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Vocabulario | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-de-GGUF | 2.394.641.187 (vocabulario recortado) | no disponible | 47.509 tokens | Apache 2.0 + restricciones Gemma | GGUF Q6_K (1,98 GB) | Optimizado para aleman, sin vision ni audio |
| Animateus/gemma-4-E2B-GGUF | 2.394.641.187 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF Q6_K (3,85 GB) | Version completa, mejor en otros idiomas |
| google/gemma-4-E2B | 2.394.641.187 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors (original) | Checkpoint base de Google, incluye vision y audio |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del aleman: en ingles solo el 13,3% de las lineas se tokenizan igual y la tasa de primera palabra correcta cae del 56,0% al 52,1%.
- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni esperar respuestas a instrucciones; hay que proporcionarle texto sin formato para continuar.
- No incluye codificadores de vision ni de audio, por lo que no puede procesar imagenes ni audio.
- No se detalla la longitud de contexto soportada en la model card.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en este caso por el vocabulario reducido, que puede producir tokenizaciones suboptimas y predicciones menos fiables fuera del aleman.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo entrenado con datos web, hereda los sesgos de esos datos.
- Restricciones de licencia: aunque la licencia es Apache 2.0, Google aplica los Terminos de uso de Gemma, la Politica de uso prohibido y la Declaracion de uso previsto, que siguen vigentes independientemente de quien redistribuya los pesos; el uso comercial esta sujeto a esas condiciones.
- El modelo no esta afiliado, respaldado ni patrocinado por Google; "Gemma" es una marca de Google LLC.
- La calidad en produccion fuera del aleman no esta garantizada y las mediciones del autor se limitan a una prueba interna de continuacion de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-de-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version completa sin recortar: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
