# L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt es un paquete de pesos cuantizados en NVFP4 del modelo Qwen3.8-27B en su variante sin censura (abliterated/refusal-ablated) creada por el usuario llmfan46, convertido y validado por L3Digital para el motor de inferencia Basalt. Se trata de un transformer denso de 27.000 millones de parametros y 64 capas que conserva el bloque de prediccion multi-token (MTP), la torre de vision y un drafter DFlash 2 dentro de un unico fichero, lo que permite decodificacion especulativa sin cargar un segundo modelo.

El modelo resuelve el problema de ejecutar un LLM de 27B con contexto nativo de 262.144 tokens sobre hardware NVIDIA Blackwell, reduciendo el peso a 19,7 GiB (21,15 GB) mediante cuantizacion NVFP4A16 solo de pesos. Es relevante ahora porque demuestra que es posible empaquetar en un solo fichero el modelo editado, su cabeza de vision y el drafter especulativo, simplificando el despliegue en produccion sobre GPUs Blackwell como la RTX PRO 6000.

La ficha se centra en el paquete Basalt publicado por L3Digital; los datos de arquitectura y capacidades del modelo base proceden de la model card del propio paquete y de la informacion disponible en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas gated-DeltaNet (48) y atencion (16), 64 capas en total; bloque MTP y torre de vision incluidos |
| Parametros totales | 27B (aproximadamente 27.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; prompt mas largo probado: 133.120 tokens |
| Tipos de cuantizacion | NVFP4A16 (pesos en 4 bits E2M1, escala E4M3 por grupo de 16 valores y escala FP32 por tensor); partes criticas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (fichero `.basalt`, NVFP4) de 21.149.508.198 bytes (19,7 GiB); sin variante de 8 bits |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B con 64 capas que combina 48 capas gated-DeltaNet (una variante de atencion lineal con estado recurrente) y 16 capas de atencion clasica. La edicion de llmfan46 aplica abliteration (eliminacion de la direccion de rechazo) sobre los pesos de Qwen3.8-27B, manteniendo el bloque MTP nativo y el modo thinking activado por defecto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La conversion realizada por L3Digital consta de dos pasos: primero, cuantizacion de pesos con `llm-compressor 0.15.0` mediante `model_free_ptq` con esquema NVFP4A16 y sin datos de calibracion, usando el observador `nvfp4_expanded_mse` (busqueda del rango por grupo entre 1,8 y 0,8 del valor maximo para minimizar el error cuadratico); segundo, conversion al formato Basalt con `convert.py` sin modificar. Se cuantizan 400 tensores (24,3B parametros: proyecciones MLP gate/up/down de las 64 capas, proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las 48 capas DeltaNet, y proyecciones q, k, v y o de las 16 capas de atencion), mientras que 799 tensores (3,45B parametros) permanecen en BF16: torre de vision, embeddings, cabeza de salida, normas, convolucion DeltaNet, proyecciones `a` y `b` de 48 filas y el bloque MTP completo. El error relativo medio de redondeo en una muestra de 40 tensores cuantizados fue del 8,2% (maximo 8,25%), frente al 8,9% de la variante con `memoryless_mse`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (etiquetas think).
- Capacidades de vision: pipeline `image-text-to-text`; se probo una peticion con una imagen pequena de un solo color y la respuesta fue correcta, sin benchmark de imagen publicado.
- Tool calling / function calling: media de 96,7 sobre 100 en tool-eval-bench en tres ejecuciones con el muestreo de Qwen, igual que el paquete stock.
- Razonamiento multi-paso y agentes: no se documentan pruebas especificas, pero el soporte de tool calling y el contexto de 262.144 tokens lo habilitan.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa: drafter DFlash 2 incluido en el mismo fichero, activado por defecto.
- Edicion sin censura (refusal-ablated): reduce los rechazos del modelo original.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo puede mantener conversaciones multi-turno muy largas con historial extenso y documentos adjuntos sin truncar, y el soporte de tool calling permite consultar sistemas internos (pedidos, tickets) durante la conversacion.
- Generacion de codigo en produccion: HumanEval del 96,3% y soporte de function calling permiten integrarlo en pipelines de CI/CD como asistente de revision de codigo o generacion de tests, llamando a herramientas de compilacion y ejecucion.
- Analisis de documentos extensos: informes tecnicos, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada gracias al contexto de 262.144 tokens, con la torre de vision para paginas escaneadas.
- Asistente de investigacion con razonamiento: GPQA Diamond del 84,8% y modo thinking por defecto lo hacen adecuado para preguntas cientificas de nivel avanzado, con la advertencia de que la edicion sin censura puede aumentar la tasa de respuestas erroneas en dominios sensibles.
- Agentes autonomos con herramientas: el rendimiento de 96,7/100 en tool-eval-bench y la decodificacion especulativa integrada permiten construir agentes multi-paso con baja latencia por token en hardware Blackwell.
- Analisis de imagenes en flujo de texto: el pipeline image-text-to-text permite describir o extraer informacion de imagenes pequenas o sencillas; para cargas de vision intensivas no hay benchmark publicado que garantice calidad.
- Despliegue en entornos con requisitos de contenido permisivo: la edicion abliterated reduce rechazos en aplicaciones creativas o de investigacion donde la censura del modelo stock resulta limitante, siempre que se asuma la responsabilidad legal del uso.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 84,8% (168/198) | Paquete stock: 87,9% (174/198); diferencia dentro del ruido |
| GSM8K (primeros 200 problemas de test) | 97,5% | Ejecucion unica |
| HumanEval | 96,3% | Ejecucion unica |
| tool-eval-bench | 96,7/100 de media | Tres ejecuciones con el muestreo de Qwen; igual que el paquete stock |
| Fidelidad frente a pesos BF16 | KLD medio 0,0315; mismo top-1 en 91,94% | Metrica de fidelidad de la cuantizacion |
| Memoria medida | 20.492 MiB VRAM tras carga; 54.986 MiB al final de prompts de 133.120 tokens | RTX PRO 6000 Blackwell (96 GB); RAM host no medida |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell (el formato NVFP4 requiere esta generacion).
- VRAM estimada: 20.492 MiB tras la carga en una RTX PRO 6000 Blackwell; 54.986 MiB al final de prompts de 133.120 tokens. El fichero pesa 19,7 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la unica probada; cualquier GPU Blackwell con al menos unos 24 GB de VRAM deberia poder cargar los pesos, aunque no hay mediciones publicadas para modelos inferiores.
- No cabe en GPUs consumer de generaciones anteriores (Ampere, Ada) por la ausencia de soporte NVFP4 nativo.
- Opciones de despliegue: motor Basalt 0.10.0 compilado con la familia de modelos `qwen35` (variable `BASALT_MODELS` con `qwen35` o `all`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la informacion disponible; la decodificacion especulativa con el drafter DFlash 2 esta activada por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt (este) | 27B densos | 262.144 tokens | Basalt NVFP4 (19,7 GiB) | Apache 2.0 | Edicion sin censura; requiere GPU Blackwell |
| jesdga/Qwen3.8-27B-Basalt | 27B densos | 262.144 tokens | Basalt | No disponible | Paquete stock publicado por el autor de Basalt; sin edicion abliterated |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 | 27B densos | 262.144 tokens | BF16 (modelo base) | Apache 2.0 | Pesos BF16 sin cuantizar; mayor huella de memoria |
| Qwen3.8-27B (modelo original de Qwen) | 27B densos | 262.144 tokens | Safetensors BF16 | Apache 2.0 | Con censura estandar; no incluye drafter Basalt |

## Limitaciones y advertencias

- La edicion abliterated elimina los mecanismos de rechazo, lo que puede incrementar la generacion de contenido danino o inexacto; el uso en produccion exige filtros y politicas de moderacion propios.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; la cuantizacion NVFP4 introduce un error relativo medio de redondeo del 8,2% en los tensores cuantizados, con un KLD medio de 0,0315 frente a los pesos BF16.
- La vision solo se valido con una peticion y una imagen pequena de un solo color; no hay benchmark de imagen, por lo que la calidad en tareas visuales reales es desconocida.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Requiere hardware NVIDIA Blackwell y el motor Basalt compilado con la familia `qwen35`; no es desplegable en infraestructura convencional sin adaptacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una conversion independiente no avalada por Qwen, Alibaba, llmfan46, z-lab ni el autor de Basalt; el uso comercial de la edicion sin censura conlleva responsabilidad legal sobre el contenido generado.
- Los benchmarks de GSM8K y HumanEval son de ejecucion unica; solo tool-eval-bench se ejecuto tres veces, y la diferencia en GPQA Diamond respecto al paquete stock (84,8% frente a 87,9%) esta dentro del ruido estadistico.
- El paquete no incluye variante de 8 bits; la unica opcion publicada es NVFP4.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Paquete stock de Basalt: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Coleccion de paquetes Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del autor: https://huggingface.co/L3Digital
