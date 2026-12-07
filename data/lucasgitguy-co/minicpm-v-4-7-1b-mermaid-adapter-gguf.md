# Lucasgitguy-co/minicpm-v-4-7-1b-mermaid-adapter-GGUF

## Resumen

MiniCPM-V 4.7 1B Mermaid LoRA GGUF es un adaptador LoRA en formato GGUF para el modelo vision-lenguaje MiniCPM-V 4.7 1B de OpenBMB. Lo publica el usuario Lucasgitguy-co y su funcion es especializar el modelo base en la generacion de codigo Mermaid, el lenguaje de diagramacion basado en texto que se renderiza en Markdown, wikis y herramientas de documentacion. No es un modelo autonomo: es un fichero de pesos de bajo rango que se carga sobre una cuantizacion GGUF del modelo base mediante la opcion `--lora` de llama.cpp.

El adaptador tiene rango 8, alpha 16 y afecta a 150 capas del modelo de lenguaje, con un tamano de fichero de aproximadamente 0,010 GB. No modifica la torre de vision, por lo que la capacidad de lectura de imagenes depende integramente del modelo base y de su fichero mmproj. La relevancia practica esta en que permite obtener respuestas centradas en Mermaid con un coste de almacenamiento minimo y sin necesidad de reentrenar ni fusionar pesos.

La licencia es Apache-2.0, la misma que el adaptador original y el modelo base, y el unico idioma declarado es el ingles. El repositorio tiene un volumen de descargas reducido (124) y ningun "like", lo que indica un proyecto experimental de un autor individual mas que un artefacto con validacion comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer vision-lenguaje MiniCPM-V 4.7 1B |
| Parametros totales | 5.111.808 (adaptador); el modelo base no se especifica en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en F16; el modelo base se distribuye en GGUF, probado con Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 y alpha 16 aplicado sobre 150 capas del modelo de lenguaje de MiniCPM-V 4.7 1B. Se convirtio a GGUF con el script `convert_lora_to_gguf.py` de llama.cpp (checkout `1b6935b`), partiendo de la configuracion del modelo base en la revision `286817f`, que es la revision sobre la que se entreno el adaptador. El fichero resultante pesa 0,010 GB, lo que refleja que solo contiene las matrices de bajo rango y no los pesos completos.

La validacion realizada por el autor el 16 de noviembre de 2026 con llama.cpp 1.0.0 (build 12359) compara el resultado de cargar el LoRA sobre el base F16 con un modelo fusionado manualmente (W + 2·B·A, convertido por separado): en 3 prompts de Mermaid de 80 tokens cada uno, la generacion greedy es identica. Ambos resultados difieren del modelo base sin adaptador, lo que confirma que el LoRA se aplica efectivamente. El adaptador tambien carga sin errores sobre la cuantizacion Q4_K_M oficial de openbmb y produce respuestas exclusivamente de Mermaid. No se detalla la composicion del dataset de entrenamiento ni si hubo tecnicas de alineacion adicionales.

## Capacidades

- Generacion de codigo Mermaid: diagramas de flujo, y presumiblemente otros tipos de diagrama soportados por Mermaid, a partir de instrucciones en lenguaje natural.
- Especializacion por adaptador: el LoRA restringe el comportamiento hacia respuestas de tipo Mermaid, segun la prueba del autor sobre el base Q4_K_M ("Mermaid-only answers").
- Capacidades heredadas del modelo base MiniCPM-V 4.7 1B: entrada de imagen y texto (pipeline image-text-to-text) y generacion de texto, aunque el adaptador no modifica la torre de vision.
- Carga dinamica en llama.cpp mediante `--lora`, lo que permite alternar entre el comportamiento base y el especializado sin duplicar pesos.
- Compatibilidad con plantillas de chat via `--jinja`.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de diagramas de flujo en documentacion tecnica: el adaptador produce codigo Mermaid a partir de una descripcion textual del proceso, que se inserta directamente en ficheros Markdown renderizados por GitHub, GitLab o wikis internas.
- Diagramas de arquitectura de software en repositorios: un desarrollador describe componentes y relaciones y obtiene el bloque Mermaid correspondiente para incluir en el README del proyecto, con el LoRA cargado sobre el base Q4_K_M en una maquina de desarrollo.
- Automatizacion de documentacion en CI/CD: un script invoca `llama-cli` con el modelo base y el LoRA para generar diagramas de flujo de pipelines a partir de descripciones en texto, sin depender de servicios externos.
- Prototipado rapido en local: al pesar el adaptador solo 0,010 GB y poder combinarse con una cuantizacion Q4_K_M, es viable en equipos con recursos limitados para experimentar con generacion de diagramas.
- Estandarizacion de diagramas en equipos: al sesgar la salida hacia Mermaid, reduce la variabilidad de formato frente a un modelo generalista que podria responder con prosa o con otros lenguajes de diagramacion.
- Educacion y tutoriales: generacion de diagramas explicativos para materiales docentes a partir de descripciones de conceptos, aprovechando la entrada de imagen del modelo base cuando se anade el fichero mmproj.
- Base para fine-tuning adicional: el repositorio incluye un directorio `training/` con indicaciones sobre como entrenar y reajustar el adaptador, util para quien quiera extender la especializacion a otros lenguajes de diagramacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion descrita es cualitativa y de equivalencia: coincidencia exacta de la generacion greedy entre el LoRA cargado sobre F16 y el modelo fusionado manualmente en 3 prompts de 80 tokens, y respuestas exclusivamente de Mermaid sobre el base Q4_K_M.

## Requisitos de hardware

- VRAM estimada: dominada por el modelo base MiniCPM-V 4.7 1B, no por el adaptador; el LoRA anade solo unos 10 MB. La VRAM concreta depende de la cuantizacion del base y no se especifica en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; al tratarse de un modelo de 1B en el nombre, es previsible que quepa en GPU de consumo, pero no se confirma con datos.
- Cabe en GPU de consumo: probable por el tamano del base, aunque no verificado en la documentacion aportada.
- Opciones de despliegue: llama.cpp (`llama-cli` con `--lora` y `--jinja`); se requiere ademas el fichero mmproj del repositorio oficial para entrada de imagen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B Mermaid LoRA (este) | 5,1 M en adaptador; base no especificado | no disponible | Generacion de Mermaid | Apache-2.0 | GGUF LoRA |
| openbmb/MiniCPM-V-4.7-1B (base) | no disponible | no disponible | Vision-lenguaje general | Apache-2.0 | safetensors, GGUF |
| Lucasgitguy-co/minicpm-v-4-7-1b-mermaid-adapter (adaptador original) | no disponible | no disponible | Generacion de Mermaid | Apache-2.0 | safetensors/PEFT |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye otros adaptadores de Mermaid ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La entrada de imagen con el LoRA no fue probada por el autor; solo se valido la generacion de texto.
- El adaptador no modifica la torre de vision, de modo que cualquier capacidad visual procede del base y requiere el fichero mmproj correspondiente.
- El unico idioma declarado es el ingles; el comportamiento en castellano no esta verificado.
- El sesgo hacia respuestas exclusivamente de Mermaid puede ser indeseable si se espera del modelo un uso generalista una vez cargado el LoRA.
- Proyecto de un autor individual con 124 descargas y ningun "like": no hay validacion comunitaria amplia ni benchmarks publicados.
- Riesgo de alucinacion en la sintaxis Mermaid generada: no se documenta ninguna evaluacion de correccion sintactica de los diagramas producidos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio y las condiciones del modelo base.
- Requiere una version concreta de llama.cpp para la conversion (checkout `1b6935b`) y fue probado con la build 12359; otras versiones pueden comportarse de forma distinta.
- El contexto maximo, los sesgos y el rendimiento en produccion no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-v-4-7-1b-mermaid-adapter-GGUF
- Adaptador original: https://huggingface.co/Lucasgitguy-co/minicpm-v-4-7-1b-mermaid-adapter
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- GGUF oficial del modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-gguf
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
