# beileng/rewrite4-flash-in-brpo-q4km

## Resumen

rewrite4-flash-in-brpo-q4km es una cuantizacion GGUF Q4_K_M del modelo rewrite4-flash-in-brpo, un ajuste fino de Qwen/Qwen4-35B-A3B desarrollado por el usuario beileng. Se trata de la cuarta generacion de un modelo especializado en reescritura de novelas web y textos de rol en chino, orientado a eliminar el llamado "sabor a IA" (八股, cliches y patrones repetitivos tipicos de texto generado por modelos) sin perder coherencia narrativa. El repositorio corresponde a un checkpoint intermedio de la fase de aprendizaje por refuerzo (Wave 29), no a la version final.

El modelo parte de la arquitectura MoE de Qwen4-35B-A3B, con 56.376.690.560 parametros totales segun los metadatos del Hub y una tabla de embeddings por capa (PLE) de unos 20.500 millones de parametros que se consulta de forma dispersa. El checkpoint incorpora una capa de prediccion especulativa MTP nativa y se ha cuantizado con una matriz de importancia (imatrix) calculada sobre trayectorias reales de la Wave 29. El resultado ocupa unos 31,2 GiB, de los cuales solo unos 19,5 GiB corresponden al tronco MoE y atencion que debe residir en VRAM.

Su relevancia practica radica en que permite ejecutar localmente un reescritor especializado en chino sobre GPUs de consumo de 24 GiB, desacoplando la tabla PLE a memoria del sistema. El modelo no esta pensado para creacion desde cero ni continuacion de texto, sino exclusivamente para reescritura con diagnostico por frases, y se distribuye bajo licencia Apache-2.0 con la salvedad de que los terminos concretos de Qwen prevalecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, variante qwen4exp) con atencion estandar y capa MTP de decodificacion especulativa; PLE (per-layer token embedding) de busqueda dispersa |
| Parametros totales | 56.376.690.560 (metadatos del Hub); de ellos ~20,5B en la tabla PLE |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; se recomienda configurar 14336 como minimo y 16384 como valor preferido |
| Tipos de cuantizacion | GGUF Q4_K_M (este repo), con PLE en IQ4_NL; tambien existen Q3_K_M y NVFP4 en repos hermanos |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 (con la salvedad de que prevalecen los terminos de Qwen) |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tamano del repositorio | 33.9 GB |
| Tamano del archivo cuantizado | ~31.2 GiB segun la model card |
| Libreria | gguf / llama-cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con una innovacion peculiar: una tabla de embeddings por capa (PLE) de aproximadamente 20.500 millones de parametros que se consulta de forma dispersa (sparse lookup) y no participa en multiplicaciones matriciales densas. En la cuantizacion Q4_K_M, esa PLE se comprime a IQ4_NL y ocupa unos 11,5 GiB, mientras que el tronco MoE y la atencion suman unos 19,5 GiB. Ademas, el checkpoint incluye una capa MTP (multi-token prediction) nativa que actua como decodificacion especulativa para acelerar la generacion.

El entrenamiento combina una fase SFT previa con una fase de aprendizaje por refuerzo en linea (BRPO, con variantes DivPO y JEV en la nomenclatura del autor) que produce el checkpoint Wave 29 aqui publicado. Segun la model card, el paso por RL reduce a menos de la mitad los errores logicos y de coherencia de persona respecto al checkpoint SFT, refuerza la eliminacion de cliches y mejora la eficiencia del razonamiento. La cuantizacion se ha guiado con una matriz de importancia (imatrix_w29.dat) calculada sobre trayectorias reales de la propia Wave 29, lo que suele mejorar la fidelidad de la cuantizacion en tareas de dominio.

La inferencia espera una unica cadena de tipo user (sin rol system), formada por el contenido de INSTRUCTION.txt concatenado directamente con el texto original, en el que cada frase o unidad de segmentacion lleva al final una etiqueta de probabilidad de "sabor a IA" entre `【0.000】` y `【1.000】`, generada por el modelo auxiliar jevnovel3 0.8B (beileng/jev-novel-3-0.8b-fp8). Si no se dispone del modelo de puntuacion, se puede usar `【NA】` en todas las frases. Se recomienda introducir entre 800 y 3000 caracteres por pasada.

## Capacidades

- Reescritura de texto en chino con diagnostico por frases a partir de etiquetas de probabilidad de "sabor a IA".
- Eliminacion de patrones y cliches tipicos de texto generado por modelos (八股).
- Mantenimiento de la coherencia de persona y de la logica narrativa tras el ajuste por RL, con errores logicos reducidos a menos de la mitad respecto al checkpoint SFT.
- Razonamiento interno con etiquetas think, con una longitud de generacion configurable (hasta 10240 tokens recomendados).
- Generacion de texto en chino para novela web, ficcion y textos de rol.
- Decodificacion especulativa mediante capa MTP nativa, que acelera la generacion en llama.cpp.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta soporte de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al chino (tag `zh`).

## Casos de uso

- Reescritura de capitulos de novela web: el modelo recibe un fragmento de 800 a 3000 caracteres con etiquetas de probabilidad por frase y devuelve una version reescrita que elimina cliches y patrones repetitivos, manteniendo la trama. La ventana recomendada de 16384 tokens permite procesar escenas completas sin trocear en exceso.
- Integracion con SillyTavern (酒馆): el backend oficial bei-leng/rewrite expone el modelo como endpoint de reescritura que se conecta directamente a SillyTavern, de modo que las respuestas de un personaje se pasan por el reescritor antes de mostrarse al usuario.
- API de reescritura como servicio: el backend oficial permite exponer un puerto HTTP con el modelo cargado en llama-server, util para integrar la reescritura en un pipeline editorial o en una plataforma de publicacion de ficcion.
- Edicion asistida en un editor web: el backend incluye la funcion `locate` para localizar el cuerpo del texto y el sistema de puntuacion por frases JEVnovel, lo que permite ofrecer una interfaz de "reescribir seleccion" en un editor de capitulos.
- Filtrado y limpieza de manuscritos generados por IA: el modelo auxiliar jevnovel3 0.8B puntua cada frase y el reescritor actua solo sobre las frases con mayor probabilidad de "sabor a IA", lo que reduce coste y preserva el estilo original en el resto.
- Investigacion sobre reescritura con RL: el checkpoint Wave 29 y su technical report permiten reproducir experimentos de BRPO/DivPO sobre un modelo MoE de 56B con cuantizacion agresiva, comparando checkpoints intermedios de la coleccion rewrite4-flash.
- Despliegue en GPU de consumo de 24 GiB: con `-ot "per_layer_token_embd=CPU"` la PLE se descarga a RAM del sistema y el tronco MoE cabe en una RTX 4090 o similar, lo que hace viable la reescritura local sin servidor dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona evaluaciones ciegas y comparativas de reescritura en el TECHNICAL_REPORT.md y en EXAMPLES.md del repositorio, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 19,5 GiB para el tronco MoE y atencion en Q4_K_M; unos 31,2 GiB si se carga tambien la tabla PLE en VRAM.
- GPU recomendadas: 24 GiB de VRAM (RTX 4090, RTX 3090, L4, A10G) descargando la PLE a CPU; 48 GiB o mas (A6000, A100 40/80 GB, H100) para carga completa en VRAM.
- Cabe en GPU de consumo: si, en RTX 4090/3090 de 24 GiB usando `-ot "per_layer_token_embd=CPU"` y `-ngl 99`. En GPUs de 16 GiB se recomienda la variante Q3_K_M del mismo checkpoint.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de la arquitectura `qwen4exp` en versiones recientes de la rama principal. No se documenta soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de inferencia recomendados: `temperature = 0.85`, `min_p = 0.08`, `top_p = 1.0`, `top_k = 0` (o `-1` en API OpenAI), `repetition_penalty = 1.0`, `max_tokens = 10240`, contexto de 14336 o superior (recomendado 16384).
- Latencia y throughput estimados: no disponibles. La capa MTP nativa se presenta como mecanismo de aceleracion, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-q4km | 56.376.690.560 (metadatos Hub) | no disponible; 16384 recomendado | Reescritura en chino, RL Wave 29 | apache-2.0 | GGUF Q4_K_M en este repo |
| rewrite4-flash-in-brpo-q3km | mismo modelo base | no disponible; 16384 recomendado | Reescritura en chino, misma Wave 29 | apache-2.0 | GGUF Q3_K_M, para 16 GiB |
| rewrite4-flash-in-brpo-nvfp4 | mismo modelo base | no disponible; 16384 recomendado | Reescritura en chino, misma Wave 29 | apache-2.0 | NVFP4, para alta concurrencia en GPU grande |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 (metadatos Hub) | no disponible | Modelo generalista MoE en chino | apache-2.0 (terminos Qwen) | safetensors y cuantizaciones de la comunidad |

Los tres checkpoints de rewrite4-flash comparten base y entrenamiento, por lo que difieren unicamente en formato y requisitos de hardware. Frente al Qwen4-35B-A3B base, el ajuste por RL especializa el modelo en reescritura con diagnostico por frases, a costa de perder capacidades generalistas y de soporte multilingue fuera del chino.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en reescritura en chino: no esta pensado para creacion desde cero, continuacion de texto ni tareas generalistas.
- Checkpoint intermedio (Wave 29) de una fase de RL en curso: el autor no lo presenta como version final y puede contener inestabilidades residuales.
- Sensibilidad a la temperatura: la model card advierte que temperaturas altas provocan confusion de persona y reaparicion de cliches; hay que respetar `temperature = 0.85` y `min_p = 0.08`.
- Requiere instrucciones especificas: el prompt debe ser el INSTRUCTION.txt del repositorio, concatenado con el texto original etiquetado por frases; no usa rol system.
- Dependencia opcional del modelo de puntuacion jevnovel3 0.8B para las etiquetas de probabilidad; sin el, se debe usar `【NA】` y la calidad del diagnostico puede bajar.
- Riesgo de alucinacion en la reescritura: al reescribir texto narrativo puede introducir cambios de trama o detalles no presentes en el original; conviene revisar el resultado en produccion.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre novela web china puede reproducir sesgos de ese corpus.
- Licencia: Apache-2.0, pero la model card indica que los terminos concretos de Qwen prevalecen; conviene revisar la licencia del modelo base antes de uso comercial.
- Uso declarado solo para investigacion; el autor pide no emplearlo para generacion ilegal o inapropiada.
- Requiere una version reciente de llama.cpp con soporte de la arquitectura `qwen4exp`; versiones antiguas no cargaran el GGUF.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado como backend de herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Technical report: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km/blob/main/EXAMPLES.md
- Backend oficial: https://github.com/bei-leng/rewrite
- Coleccion de checkpoints rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo de puntuacion jevnovel3 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
