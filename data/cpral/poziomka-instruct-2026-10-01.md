# cpral/poziomka-instruct-2026-10-01

## Resumen

Poziomka Instruct 2026-10-01 es un modelo de lenguaje de tipo instruct desarrollado por el usuario cpral, afinado a partir del modelo base cpral/Poziomka-Baza-2026-09-05. Con 4.119.797.632 parametros (aproximadamente 4,1 mil millones), se distribuye en formato safetensors con codigo personalizado bajo la arquitectura `bailing_moe`. Esta especializado en polaco y se presenta como un modelo experimental que soporta tanto un modo de razonamiento como un modo de respuesta rapida.

El modelo se entrena mediante ajuste supervisado (SFT) sobre dos conjuntos de datos propios orientados a rol y conversacion: `cpral/Polski_Polish_SFT_poziomka-fun-rp-v11` y `cpral/poziomka-fun-rp-v12`. El autor indica explicitamente en la model card que no se trata de una version final y que el desarrollo continua en curso, lo que sitúa al modelo en una fase temprana de madurez.

Su relevancia actual es limitada pero ilustrativa: representa un esfuerzo independiente por producir un modelo instruct en polaco con capacidad de razonamiento explicito, sobre una arquitectura MoE (mezcla de expertos) poco comun en este rango de tamano. La licencia OpenMDW-1.1 permite su uso y redistribucion bajo los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe` (mezcla de expertos, codigo personalizado) |
| Parametros totales | 4.119.797.632 (aprox. 4,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing_moe`, una variante de mezcla de expertos que requiere cargar codigo personalizado (`custom_code`) para su ejecucion, lo que implica que no es compatible directamente con implementaciones estandar de transformers sin el repositorio asociado. El dato de parametros totales (4.119.797.632) procede de los tensores en safetensors; no se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos ni la distribucion de los mismos.

El entrenamiento se basa en ajuste supervisado sobre dos datasets de instrucciones en polaco orientados a conversacion y roleplay (`Polski_Polish_SFT_poziomka-fun-rp-v11` y `v12`), partiendo del modelo base Poziomka-Baza-2026-09-05. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un modo de razonamiento y un modo de respuesta rapida, pero no detalla el mecanismo tecnico que los habilita (por ejemplo, etiquetas think o decodificacion especulativa).

## Capacidades

- Generacion de texto en polaco con estilo narrativo y conversacional, incluyendo ficcion y roleplay.
- Modo de razonamiento explicito, con planificacion previa a la respuesta (visible en el ejemplo de la model card, donde el modelo planifica antes de redactar).
- Modo de respuesta rapida o directa, alternativo al modo de razonamiento.
- Seguimiento de instrucciones complejas con multiples restricciones (longitud, perspectiva narrativa, prohibiciones lexicas, estructura).
- Generacion de texto creativo de cierta extension (el ejemplo de la model card solicita 2000-3000 palabras).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma documentada.
- Capacidades multilingues: limitadas al polaco segun la metadata.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Generacion de ficcion en polaco: el modelo puede redactar capitulos de novela o relatos con instrucciones estilisticas detalladas, como demuestra el ejemplo de la model card, donde sigue restricciones sobre perspectiva, longitud y vocabulario prohibido.
- Roleplay conversacional: los datasets de ajuste (`fun-rp`) estan orientados a este uso, por lo que encaja en aplicaciones de personajes conversacionales en polaco.
- Asistencia a la escritura creativa: util para proponer borradores, variaciones de escena o planes narrativos en polaco, con un modo de razonamiento que permite planificar antes de escribir.
- Prototipado de chatbots en polaco: al ser un modelo de 4,1 mil millones de parametros, puede desplegarse en entornos con recursos moderados para pruebas de concepto conversacionales.
- Generacion de texto con planificacion previa: tareas que requieren descomponer un encargo complejo antes de responder, aprovechando el modo de razonamiento.
- Experimentacion e investigacion: como modelo MoE de tamano contenido con codigo personalizado, sirve para estudiar el comportamiento de arquitecturas `bailing_moe` en polaco.
- Educacion y demostraciones: para ilustrar tecnicas de ajuste SFT sobre un modelo base propio en un idioma de recursos medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,1 mil millones de parametros, en precision completa (fp16/bf16) se requieren aproximadamente 8,2 GB solo para los pesos; en cuantizacion de 8 bits, unos 4,1 GB; en 4 bits, unos 2,1 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamano, una GPU con 16 GB o mas (RTX 4080/4090, A100, H100) cubriria fp16 con margen para el contexto.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8-12 GB si se cuantiza, aunque el soporte de cuantizacion no esta documentado.
- Opciones de despliegue: al requerir `custom_code` y arquitectura `bailing_moe`, es probable que necesite el codigo del repositorio y no funcione directamente en vLLM, llama.cpp u Ollama sin adaptacion; no disponible de forma confirmada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables suficientes para establecer una comparativa fiable con otros modelos. Como referencia de categoria, se trata de un modelo instruct de ~4 mil millones de parametros especializado en polaco, pero no se conocen alternativas directas con las que contrastar parametros, contexto y licencia en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cpral/poziomka-instruct-2026-10-01 | 4,1 mil millones | no disponible | openmdw-1.1 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explicitamente que no es la version final del modelo y que el desarrollo continua; no debe considerarse estable para produccion.
- El ejemplo de generacion incluido en la model card muestra incoherencias narrativas notables (el padre aparece vivo y luego se insinua su ausencia, saltos temporales, mezcla de escenas), lo que sugiere un cumplimiento irregular de instrucciones complejas.
- Riesgo de alucinacion y de deriva narrativa en generaciones largas.
- Idiomas: solo polaco; el uso en castellano u otros idiomas no esta soportado ni evaluado.
- Longitud de contexto desconocida; no se puede garantizar el manejo de conversaciones o documentos largos.
- Requiere codigo personalizado (`custom_code`) para su carga, lo que complica el despliegue y la integracion con herramientas estandar.
- Licencia openmdw-1.1: deben revisarse sus terminos concretos antes de un uso comercial; no se detallan restricciones adicionales en la informacion disponible.
- Sin benchmarks publicados, no hay evidencia cuantitativa de calidad frente a alternativas.
- El modelo tiene muy pocas descargas (30) y ningun like, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/poziomka-instruct-2026-10-01
- Modelo base: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de ajuste v11: https://huggingface.co/datasets/cpral/Polski_Polish_SFT_poziomka-fun-rp-v11
- Dataset de ajuste v12: https://huggingface.co/datasets/cpral/poziomka-fun-rp-v12
