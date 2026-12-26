# L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt es un pack de pesos en formato Basalt (NVFP4) derivado del modelo editado por llmfan46, que a su vez parte de Qwen3.8-27B de Qwen (Alibaba) con la capacidad de rechazo (refusal) eliminada mediante edición de pesos. La conversion la ha realizado L3Digital y empaqueta en un unico fichero de 19,7 GiB (21,15 GB) los pesos cuantizados, el bloque de prediccion multi-token (MTP), la torre de vision y un drafter DFlash 2, de modo que el motor Basalt pueda decodificar de forma especulativa sin cargar un segundo archivo.

El modelo es denso, de 27B parametros y 64 capas, con una arquitectura hibrida que combina 48 capas de tipo gated-DeltaNet (atencion lineal) con 16 capas de atencion completa, y una ventana de contexto nativa de 262.144 tokens. La cuantizacion es NVFP4A16 (pesos en 4 bits E2M1 con escalas E4M3 por grupos de 16 valores y una escala FP32 por tensor), dejando en BF16 la torre de vision, los embeddings, la cabeza de salida, las normas y todo el bloque MTP: 24,3B parametros en NVFP4 y 3,45B en BF16.

Su relevancia practica es que permite ejecutar localmente un modelo de 27B con vision, thinking activado por defecto y decodificacion especulativa integrada, pero con requisitos estrictos: es necesario un motor Basalt compilado con la familia de modelos `qwen35` y una GPU NVIDIA Blackwell. No existe variante en 8 bits de este pack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 48 capas gated-DeltaNet (atencion lineal) + 16 capas de atencion completa, 64 capas en total, con bloque MTP |
| Parametros totales | 27B (24,3B en NVFP4 + 3,45B en BF16 segun desglose del autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; prompt mas largo probado: 133.120 tokens |
| Tipos de cuantizacion | NVFP4A16 (pesos E2M1 de 4 bits, escala E4M3 cada 16 valores, escala FP32 por tensor); el resto en BF16. No hay variante de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, un unico fichero de 21.149.508.198 bytes); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer hibrido denso de 27B parametros y 64 capas. De ellas, 48 son capas gated-DeltaNet (un mecanismo de atencion lineal con convolucion y proyecciones `a`/`b` de 48 filas) y 16 son capas de atencion convencional con proyecciones q, k, v y o. El modelo incorpora ademas una torre de vision, un bloque de prediccion multi-token (MTP) y un drafter DFlash 2 para decodificacion especulativa, con el drafting activado por defecto en el pack.

El pack no ha recibido entrenamiento adicional: es una conversion de los pesos BF16 del modelo editado. El proceso tiene dos pasos. Primero, cuantizacion con `llm-compressor` 0.15.0 (`model_free_ptq`, esquema NVFP4A16) sin datos de calibracion, usando el observador `nvfp4_expanded_mse` que busca el rango por grupo entre 1,8 y 0,8 veces el mayor valor para minimizar el error cuadratico; se comparo con `memoryless_mse` (rango 1,0 a 0,8) y se publico la variante mas fiel. En una muestra de 40 de los 400 tensores cuantizados, el error relativo medio de redondeo fue del 8,2% (maximo 8,25%), frente al 8,9% de la variante `memoryless_mse`. Segundo, conversion con `tools/convert/convert.py` de Basalt 0.10.0 sin modificar, que copia los codigos y escalas NVFP4 y elige formatos de almacenamiento para las partes que permanecen en BF16. La edicion uncensored o abliterated proviene del modelo base de llmfan46, no de L3Digital.

## Capacidades

- Generacion de texto y modo thinking activado por defecto (etiquetas think).
- Vision: la torre de vision esta preservada en BF16; segun el autor se probo una peticion con una imagen pequena de un solo color, respondida correctamente, sin benchmark de imagen.
- Razonamiento medido en GPQA Diamond: 84,8% (168 de 198) frente al 87,9% (174) del pack del modelo original, diferencia atribuida al ruido por el autor.
- Matematicas: 97,5% en los primeros 200 problemas del test de GSM8K.
- Codigo: 96,3% en HumanEval.
- Tool calling / function calling: media de 96,7 sobre 100 en tool-eval-bench en tres ejecuciones con el muestreo de Qwen, igual que el pack sin editar.
- Decodificacion especulativa integrada dentro del mismo fichero (bloque MTP y drafter DFlash 2).
- Capacidad de rechazo eliminada (refusal-ablated): en modo servido, 26 y 14 rechazos por cada 100 peticiones segun dos modelos juez, frente a 90 y 97 del pack sin editar.
- Multilingue: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no hay evaluacion especifica publicada; el soporte de herramientas se limita al dato de tool-eval-bench.

## Casos de uso

- Atencion al cliente automatizada: la ventana nativa de 262.144 tokens permite mantener conversaciones y expedientes largos (historico de tickets, documentacion de producto) en una sola peticion; el autor ha probado prompts de hasta 133.120 tokens con el pack.
- Generacion de codigo en produccion: el 96,3% en HumanEval y el soporte de function calling (96,7/100 en tool-eval-bench) permiten integrarlo en flujos de autocompletado, revision de cambios o scripts que invocan herramientas externas via API.
- Automatizacion de agentes con herramientas: el modelo emite llamadas a funciones de forma fiable en el banco de herramientas y el baseline de thinking ayuda a encadenar varios pasos; el drafting activado por defecto reduce el coste de decodificacion en estas tareas, de naturaleza repetitiva.
- Analisis de documentos e imagenes combinados: al conservar la torre de vision en BF16, puede procesar capturas, diagramas o facturas junto con texto, aunque el autor solo documento una prueba cualitativa con una imagen pequena.
- Preguntas y respuestas tecnicas de dominio: el 84,8% en GPQA Diamond lo sitúa como candidato para asistencia tecnica especializada en entornos sin censura de contenido tematico, donde rechazos innecesarios rompen la tarea.
- Entornos con requisitos de contenido reducidos: la reduccion de rechazos (26 y 14 por cada 100 peticiones frente a 90 y 97 del pack original) resulta util en investigacion de seguridad, red teaming o generacion de contenido creativo sin filtros prefabricados.
- Despliegue local de un 27B multimodal con inferencia especulativa: el pack unico evita gestionar por separado MTP y drafter, simplificando despliegues en una unica estacion de trabajo con GPU Blackwell de 96 GB.

## Benchmarks y rendimiento

| Prueba | Este pack (NVFP4) | Pack del modelo original | Nota |
|---|---|---|---|
| GPQA Diamond | 84,8% (168/198) | 87,9% (174/198) | Diferencia dentro del ruido segun el autor; punica ejecucion |
| GSM8K (primeros 200 problemas) | 97,5% | no disponible | Ejeccion unica |
| HumanEval | 96,3% | no disponible | Ejecucion unica |
| Tool-eval-bench (media sobre 100) | 96,7 | 96,7 | Tres ejecuciones con el muestreo de Qwen |
| Rechazos por cada 100 peticiones (juez 1 / juez 2) | 26 / 14 | 90 / 97 | Mide la efectividad de la edicion uncensored |
| Fidelidad frente a BF16: KLD medio | 0,0315 | no aplica | Coincidencia en top-1: 91,94% |
| Concordancia de siguiente token | Reportada frente al original y a la edicion | no disponible como cifra en el resumen | Detalle en la model card |

## Requisitos de hardware

- GPU: requiere una NVIDIA Blackwell obligatoriamente, porque NVFP4 es un formato nativo de esa generacion. No es ejecutable en Ampere, Hopper ni GPU de consumo anteriores.
- VRAM medida: en una RTX PRO 6000 Blackwell de 96 GB, 20.492 MiB ocupados tras la carga y 54.986 MiB al final de las pruebas de velocidad con prompts de 133.120 tokens. La RAM de host no se midio.
- Tamano en disco: 21,15 GB (19,7 GiB) en un unico fichero `.basalt`.
- Motor: Basalt 0.10.0, compilado con la familia `qwen35` (`BASALT_MODELS` debe incluir `qwen35` o ser `all`, valor por defecto en su Dockerfile). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no se publican formatos GGUF ni safetensors.
- Exactitud de descarga: verificar el SHA-256 del pack, del card, de `LICENSE` y de `NOTICE` en el repositorio; el SHA-256 del fichero principal es `c608e44dbcdc810a861a265d2274a70763206f4955ff92ffdf7ae5d6f51f0051`.
- Latencia y throughput: el autor publica una seccion de velocidad llama-benchy-040, pero las cifras concretas no aparecen en la informacion disponible de esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | GPU | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este pack (L3Digital, NVFP4) | 27B densos | 262.144 | Basalt (NVFP4) | Blackwell | Apache 2.0 | Edicion uncensored, vision, MTP y drafter integrados; GPQA 84,8% |
| `jesdga/Qwen3.8-27B-Basalt` | 27B densos | 262.144 (mismo modelo Qwen3.8-27B) | Basalt | Blackwell | Apache 2.0 (modelo Qwen) | Pack del modelo original publicado por el autor de Basalt, sin edicion de rechazo; sirve de referencia para comparar la perdida por la edicion y la cuantizacion |
| `llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2` | 27B densos | 262.144 | safetensors BF16 (presupuesto) | Cualquier GPU con suficiente VRAM | Segun modelo base (no detallado) | Modelo padre sin cuantizar; referencia de exactitud para la fidelidad KLD |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requisito de hardware muy restrictivo: solo NVIDIA Blackwell; no hay ruta de despliegue en GPU de consumo actuales ni en Hopper/Ampere.
- Dependencia de un motor concreto: Basalt 0.10.0 con la familia `qwen35`; sin formato GGUF o safetensors publicado por L3Digital, la portabilidad es nula.
- Modelo editado para eliminar el rechazo: las cifras de rechazo (26 y 14 por 100 segun los jueces) implican que el sistema puede responder a peticiones que otros modelos filtrarian; si se despliega en produccion hay que anadir filtros de contenido propios y politicas de uso.
- Riesgo de alucinacion: la cuantizacion NVFP4 introduce un error relativo medio de redondeo del 8,2% en los tensores cuantizados y una concordancia top-1 del 91,94% frente a BF16, con una caida de GPQA de 3,1 puntos (dentro de ruido segun el autor, pero sin intervalos de confianza publicados).
- La mayoria de resultados (GPQA, GSM8K, HumanEval, KLD, rechazos) provienen de una unica ejecucion; solo tool calling y velocidad tienen tres repeticiones.
- Capacidad de vision escasamente validada: solo una peticion con una imagen pequena de un solo color; no hay benchmark multimodal.
- Idiomas soportados no documentados; no se ha verificado el rendimiento en castellano.
- Licencia Apache 2.0 declarada por el pack y heredada del modelo base, pero el modelo base de llmfan46 no detalla sus propios terminos en la informacion disponible; verificar antes de uso comercial.
- La edicion no procede de L3Digital ni esta avalada por Qwen o Alibaba; la responsabilidad de su comportamiento en produccion recae en quien la despliega.
- Falta de datos de RAM de host y de throughput por token; el pico de 54.986 MiB de VRAM con prompts de 133.120 tokens indica que contextos muy largos exigen margen adicional sobre los 20 GiB de carga.
- Esta ficha se redacta a partir de la model card y los metadatos; no se ha podido ejecutar ni auditar el pack.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Pack del modelo original en Basalt: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del autor: https://huggingface.co/L3Digital
- Perfil de llmfan46: https://huggingface.co/llmfan46
