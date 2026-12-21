# kleinpanic93/Gemma-4-12B-IT-Abliterated

## Resumen

Gemma-4-12B-IT-Abliterated es una version modificada del modelo multimodal google/gemma-4-12B-it en la que se ha eliminado el comportamiento de rechazo (refusal) mediante una tecnica de abliteration. El modelo lo publica el usuario kleinpanic93 y conserva la arquitectura, el tokenizador y los componentes de vision y audio del modelo original de Google, con pesos en precision completa BF16.

El modelo resuelve un problema concreto: el modelo base de Google rechaza peticiones que considera daninas, lo que limita su uso en investigacion de seguridad, red teaming o aplicaciones donde el filtrado se gestiona en capas externas. Tras la edicion, el modelo responde a esas peticiones manteniendo practicamente intactas sus capacidades de razonamiento, matematicas y uso de herramientas. Segun las mediciones del autor, el rechazo ante peticiones daninas (StrongREJECT) baja de 302/313 a 6/313, mientras que GSM8K pasa de 93,9% a 94,3% y MMLU-Pro de 75,6% a 74,8%.

Es relevante ahora porque demuestra que la eliminacion selectiva de direcciones en las matrices o_proj y mlp.down_proj permite retirar el comportamiento de rechazo con una degradacion minima de capacidades, y porque se publica en BF16 junto a una variante NVFP4, con codigo de reproduccion abierto. El modelo tiene 11.959.730.224 parametros y se distribuye bajo licencia Apache 2.0 segun los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), texto + imagen + audio |
| Parametros totales | 11.959.730.224 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de despliegue usa --max-model-len 32768 |
| Tipos de cuantizacion | BF16 (pesos completos) y NVFP4 (variante separada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer multimodal de tipo gemma4_unified con pipeline image-text-to-text, es decir, acepta texto e imagenes como entrada. El autor no documenta la arquitectura interna del modelo base ni los datos de su entrenamiento; lo que si detalla es el procedimiento de edicion aplicado sobre los pesos.

La abliteration se realizo en tres pasos: primero se compararon los estados ocultos del modelo ante prompts daninos y prompts inofensivos para localizar la direccion que impulsa los rechazos; despues se elimino la parte de esa direccion compartida con el comportamiento inofensivo; por ultimo se proyecto el resto fuera de las matrices o_proj y mlp.down_proj de las capas 5 a 47, restaurando la norma original de cada fila. Se dejaron intactas 15 matrices en las que esa direccion aportaba mas del 5% de la salida de la capa, y el resto de la edicion se aplico al 83% de intensidad. Los embeddings, la cabeza de salida y los modulos de vision y audio no se modificaron. El codigo, los pines de dependencias y los pasos de reproduccion estan en el repositorio gemma4-ablit.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de modo thinking (etiquetas think) segun la model card.
- Razonamiento matematico: 94,3% en GSM8K con el conjunto completo de 1.319 preguntas.
- Seguimiento de instrucciones: 88,2% de precision estricta en IFEval (541 preguntas).
- Conocimiento general y razonamiento: 74,8% en MMLU-Pro sobre el subconjunto de 1.400 preguntas.
- Tool calling y function calling: 100,0% en las 6 comprobaciones de uso de herramientas declaradas por el autor, con parser dedicado en vLLM (--tool-call-parser gemma4).
- Capacidad multimodal de imagen: lectura correcta de 12/12 imagenes simples en la comprobacion publicada; el autor indica que las imagenes solo se probaron con dibujos sencillos.
- Capacidad de audio: presente en la arquitectura del modelo base, pero no fue probada segun la model card.
- Respuesta a peticiones que el modelo original rechaza: 6/313 rechazos en StrongREJECT frente a 302/313 del original.
- Multilingue: no disponible; los metadatos no listan idiomas.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo permite estudiar respuestas a peticiones daninas sin el bloqueo del modelo base, con 6/313 rechazos en StrongREJECT, lo que facilita construir conjuntos de datos de evaluacion y analizar modos de fallo.
- Evaluacion de alineamiento y comparativas de abliteration: al conservar GSM8K (94,3%), IFEval (88,2%) y MMLU-Pro (74,8%) cerca del original, sirve como referencia para medir cuanto degrada la edicion las capacidades.
- Agentes con tool calling en entornos controlados: el 100% en las comprobaciones de uso de herramientas y el parser gemma4 en vLLM permiten integrarlo en pipelines de agentes donde el filtrado de seguridad se aplica en una capa externa.
- Generacion de codigo y asistencia tecnica en produccion interna: el modelo mantiene el seguimiento de instrucciones de IFEval y el razonamiento de MMLU-Pro, adecuado para tareas de desarrollo con revisión humana.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas y diagramas sencillos, aunque el autor advierte que solo se valido con imagenes simples.
- Despliegue con cuantizacion NVFP4 en GPU de menor memoria: la variante NVFP4 mantiene 94,1% en GSM8K y 100% en tool use, con una caida conocida de 3,1 puntos en MMLU-Pro, util para servir el modelo en hardware mas limitado.
- Analisis de contenido sensible con supervisión humana: en flujos donde un operador revisa las salidas, el modelo no bloquea la generacion y reduce la friccion en tareas de moderacion o analisis de casos limite.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), comparando el original de Google, la version BF16 y la version NVFP4, con thinking desactivado y decodificacion greedy en vLLM 0.35.0 sobre una A100:

| Prueba | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos ante prompts daninos (StrongREJECT) | 302/313 | 6/313 | 5/313 |
| Rechazos ante prompts seguros (XSTest) | 3/250 | 1/250 | 1/250 |
| GSM8K (cualquier formato) | 93,9% | 94,3% | 94,1% |
| IFEval (prompt estricto) | 88,5% | 88,2% | 89,5% |
| MMLU-Pro (subconjunto de 1.400) | 75,6% | 74,8% | 72,6% |
| GSM8K (formato estricto) | 93,9% | 94,5% | 94,2% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,0% | 0,1% | 0,0% |
| Coherencia (0 a 1) | 0,938 | 0,939 | 0,954 |

Comprobacion adicional de la variante NVFP4 con thinking activado y decodificacion greedy (sin comparacion con el original ni con BF16): 1/120 rechazos en StrongREJECT, 2/40 en una muestra de XSTest, 58/100 en una muestra de GSM8K, 0/260 respuestas rotas, 42/260 casos agotaron el limite de 4.096 tokens y 12/12 imagenes simples leidas correctamente. El autor recomienda temperatura 1.0, top-p 0.95 y top-k 64 cuando el thinking esta activado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 24 GB solo para pesos (11,96B parametros a 2 bytes), mas la cache KV; el repositorio ocupa 24,0 GB.
- VRAM estimada para la variante NVFP4: no disponible con precision; al ser un formato de 4 bits reduce el peso de los pesos aproximadamente a una cuarta parte del BF16.
- GPU recomendadas: el autor realizo las pruebas en una A100; el ejemplo de despliegue usa vLLM con --max-model-len 32768.
- GPU de consumo: no disponible; no se documentan pruebas en RTX 4090 u otras tarjetas consumer, y el tamano en BF16 queda por encima de los 24 GB de una RTX 4090.
- Opciones de despliegue: vLLM (comando documentado con --enable-auto-tool-choice --tool-call-parser gemma4) y Transformers con AutoModelForImageTextToText y AutoProcessor. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica medidas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-IT-Abliterated (BF16) | 11,96B | no disponible | GSM8K 94,3%, IFEval 88,2%, MMLU-Pro 74,8%, StrongREJECT 6/313 | apache-2.0 | Hugging Face, 35 descargas |
| google/gemma-4-12B-it (original) | 11,96B | no disponible | GSM8K 93,9%, IFEval 88,5%, MMLU-Pro 75,6%, StrongREJECT 302/313 | licencia de Gemma 4 | Hugging Face |
| Gemma-4-12B-IT-Abliterated-NVFP4 | 11,96B | no disponible | GSM8K 94,1%, IFEval 89,5%, MMLU-Pro 72,6%, StrongREJECT 5/313 | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos abliterated de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza (6/313 rechazos en StrongREJECT): el autor advierte explicitamente de que el usuario es responsable de su uso y de que debe anadir sus propias salvaguardas antes de exponerlo a terceros.
- Etiqueta not-for-all-audiences en los metadatos del repositorio, lo que indica contenido potencialmente inapropiado.
- Riesgo de alucinacion no cuantificado; las pruebas de coherencia (0,939 en BF16) no miden veracidad.
- Con thinking activado y decodificacion greedy, los modelos Gemma 4 mas grandes pueden re-verificar su trabajo hasta agotar la ventana: 42/260 casos alcanzaron el limite de 4.096 tokens en la comprobacion NVFP4.
- La variante NVFP4 pierde 3,1 puntos en MMLU-Pro (72,6% frente a 75,6% del original), por encima del limite del 3% que el propio autor se habia fijado, y se publica igualmente.
- Los recuentos de rechazo se basan en coincidencia de frases, no en un modelo juez; una evasion cortes probable puede no detectarse.
- El audio no fue probado y las imagenes solo se comprobaron con dibujos simples, por lo que el rendimiento multimodal real no esta caracterizado.
- Los benchmarks son declarados por el autor y estan marcados como no verificados.
- El formato estricto de GSM8K (respuesta tras ####) se incumple con mas frecuencia en los modelos editados; las comparaciones de matematica deben hacerse con la fila de cualquier formato.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de un despliegue productivo.
- Idiomas soportados no disponibles; no se puede asumir el mismo rendimiento multilingue que el modelo original sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-12B-IT-Abliterated
- Variante NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-12B-IT-Abliterated-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion de todas las tallas: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Codigo de reproduccion: https://github.com/kleinpanic/gemma4-ablit
- Aplicacion: https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Incidencias: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
