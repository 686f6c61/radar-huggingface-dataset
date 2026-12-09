# dicksondickson/granite-4.2-3b-oQ5e-bf16-MLX

## Resumen

dicksondickson/granite-4.2-3b-oQ5e-bf16-MLX es una cuantizacion en formato MLX del modelo base ibm-granite/granite-4.2-3b de IBM, publicada por el usuario dicksondickson. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos pensada para ejecutarse de forma nativa en Apple Silicon mediante la libreria MLX y la herramienta oMLX. El checkpoint emplea cuantizacion oQe de 5 bits con matriz de importancia (imatrix), dejando las tensores criticos en bf16.

El modelo base pertenece a la familia Granite 4.x de IBM, una saga de modelos abiertos orientados a tareas empresariales, generacion de codigo, razonamiento y uso como agentes con soporte de tool calling. Con aproximadamente 3.660 millones de parametros, se situa en la gama media-baja, lo que permite desplegarlo en hardware de consumo y en equipos Apple con memoria unificada moderada.

La relevancia de esta publicacion concreta es practica: ofrece una ruta lista para usar en Mac con chip M3 o posterior, con pesos de 5 bits y capas selectivas en bf16, lo que reduce el uso de memoria frente al modelo original sin renunciar a la precision en las partes sensibles. La licencia MIT del repositorio facilita su integracion en proyectos comerciales, aunque conviene verificar los terminos del modelo base de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Granite 4.2 3B); pesos en formato MLX |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | oQe de 5 bits con imatrix; tensores importantes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo ibm-granite/granite-4.2-3b, por lo que su arquitectura subyacente corresponde a la del modelo base de IBM: un transformer decoder-only de aproximadamente 3.660 millones de parametros. La informacion disponible no detalla la composicion del dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO; estos datos deberian consultarse en la model card del modelo base.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Se ha utilizado oMLX 0.7.1.dev1 con matriz de importancia (imatrix) activada, una tecnica que pondera la importancia de cada tensor para preservar mejor la calidad durante la reduccion de precision. Los tensores considerados criticos se mantienen en bf16, formato soportado de forma nativa por los chips Apple M3 y posteriores, mientras que el resto se comprime a 5 bits. El resultado es un repositorio de 5,2 GB que se ejecuta mediante MLX y la herramienta oMLX.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Granite 4.2 3B.
- Generacion y comprension de codigo, orientada a tareas de programacion y asistencia tecnica.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Uso como agente en flujos multi-paso, sujeto a la ventana de contexto del modelo original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX y oMLX.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede autocompletar funciones, explicar fragmentos y generar pruebas unitarias ejecutandose integramente en el equipo mediante oMLX, sin enviar codigo a servicios externos.
- Prototipado de agentes con tool calling: al heredar el soporte de llamadas a funciones del modelo base, sirve para construir agentes que consulten APIs o bases de datos en entornos de desarrollo sobre Apple Silicon.
- Automatizacion de tareas de oficina en local: redaccion de correos, resumenes de documentos y reescritura de textos con un modelo de 3B que cabe en memoria unificada de un Mac moderno.
- Chatbot de soporte interno para pequenos equipos: despliegue en una estacion de trabajo Mac para responder preguntas frecuentes sobre documentacion interna, con coste cero de infraestructura cloud.
- Educacion y experimentacion: laboratorio para estudiar el efecto de la cuantizacion oQe de 5 bits frente al modelo original, comparando calidad y uso de memoria en el mismo hardware.
- Evaluacion de pipelines MLX: banco de pruebas para medir latencia y throughput de modelos Granite en MLX antes de decidir un despliegue mayor en produccion.
- Generacion de texto offline en entornos con requisitos de privacidad: al ejecutarse localmente, permite procesar datos sensibles sin salida a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 5,2 GB en disco; en ejecucion se requiere memoria suficiente para los pesos de 5 bits mas los tensores bf16 y el contexto, por lo que se recomienda un minimo de 8 GB de memoria unificada y 16 GB para trabajar con contextos amplios.
- GPU recomendadas: chips Apple M3 o posteriores (requisito del autor por el uso de bf16); M3 Pro, M3 Max, M4 y superiores ofrecen mayor ancho de banda y mejor throughput.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no esta pensado para GPUs NVIDIA al estar en formato MLX.
- Opciones de despliegue: oMLX (herramienta indicada por el autor) y el ecosistema MLX de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| dicksondickson/granite-4.2-3b-oQ5e-bf16-MLX | 3,66 B | no disponible | MLX safetensors, 5 bits oQe | MIT | Cuantizacion para Apple Silicon |
| ibm-granite/granite-4.2-3b | 3,66 B | no disponible | safetensors (bf16/fp16) | consultar model card de IBM | Modelo base original, mayor precision y tamano |
| Otras cuantizaciones GGUF del mismo base | 3,66 B | no disponible | GGUF (Q4, Q5, Q8) | segun autor | Compatibles con llama.cpp y Ollama, no con MLX |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 5 bits: puede presentar una ligera perdida de calidad frente al modelo base en tareas sensibles a la precision, como matematicas o generacion de codigo complejo.
- Requiere chips Apple M3 o posteriores por el uso de tensores en bf16; en chips anteriores puede no funcionar correctamente.
- Solo es utilizable en el ecosistema MLX; no es compatible con llama.cpp, vLLM ni GPUs NVIDIA sin conversion adicional.
- Riesgo de alucinacion inherente a los modelos de 3B, especialmente en dominios especializados.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible; deben consultarse en la model card del modelo base de IBM.
- La licencia MIT del repositorio no sustituye necesariamente los terminos del modelo base; conviene revisar las condiciones de ibm-granite/granite-4.2-3b para uso comercial.
- Repositorio con muy pocas descargas (21) y un unico like en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/granite-4.2-3b-oQ5e-bf16-MLX
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Repositorio oMLX: https://github.com/jundot/omlx
