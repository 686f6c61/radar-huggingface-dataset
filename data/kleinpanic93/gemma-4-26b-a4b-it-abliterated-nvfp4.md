# kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-26B-A4B-IT-Abliterated-NVFP4 es una cuantizacion en 4 bits (NVFP4) del modelo Gemma-4-26B-A4B-IT-Abliterated, publicado por el usuario kleinpanic93. Se trata de una variante "abliterated" (sin censura) del Gemma 4 26B-A4B de Google, una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun indica el sufijo A4B. El modelo base ha sido modificado para eliminar los mecanismos de rechazo ante peticiones daninas, y esta version concreta aplica una cuantizacion de solo pesos en formato NVFP4 para su despliegue en vLLM.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE multimodal (procesa texto e imagen), una modificacion de alineacion de seguridad (abliteration) y una cuantizacion de 4 bits optimizada para hardware NVIDIA moderno. El autor reporta que la cuantizacion apenas degrada el rendimiento en tareas de matematicas (GSM8K 94,5 % frente a 94,8 % del original) e instrucciones (IFEval 87,6 % frente a 89,6 %), aunque si afecta al conocimiento general (MMLU-Pro 78,2 % frente a 80,7 %). El modelo se distribuye bajo licencia Apache 2.0 segun los metadatos de Hugging Face, aunque el enlace de licencia apunta a los terminos de Gemma 4 de Google, lo que supone una discrepancia que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (texto e imagen) |
| Parametros totales | 26.000 millones (indicado en el nombre del modelo; recuento no verificado) |
| Parametros activos | Aproximadamente 4.000 millones (indicado por el sufijo A4B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 de solo pesos (NVFP4A16), 4 bits; capas de atencion, vision, audio, embeddings, cabeza de salida y router de expertos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 en metadatos; enlace de licencia a los terminos de Gemma 4 de Google |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |
| Tamano del repositorio | 16,5 GB |
| Libreria de despliegue | vLLM |
| Tarea (pipeline) | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de tipo transformer, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Incluye componentes multimodales de vision y audio, aunque el autor indica que las pruebas publicadas no evaluaron imagen ni audio. La cuantizacion NVFP4 es de solo pesos y fue generada con llm-compressor: las escalas minimizan el error de peso en lugar de usar min/max, sin datos de calibracion. La cabeza de salida, las partes de vision y audio, los embeddings y el router de expertos permanecen en BF16, y las capas que vLLM fusiona comparten una unica escala.

El proceso de abliteration, documentado en el repositorio gemma4-ablit, consistio en comparar los estados ocultos del modelo ante peticiones daninas e inofensivas para identificar la direccion que impulsa los rechazos, restar la parte de esa direccion compartida con el comportamiento inofensivo y proyectar el resto fuera de `o_proj` y `mlp.down_proj` en las capas 0 a 29, restaurando despues la norma original de cada fila. En cada experto tambien se edito su `down_proj`. Los embeddings, la cabeza de salida y los modulos de vision y audio no se modificaron. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni sobre si hubo RLHF o DPO en el modelo base de Google.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE con 4.000 millones de parametros activos.
- Capacidad multimodal de entrada: el pipeline declarado es image-text-to-text (imagen y texto), con soporte de audio en la arquitectura aunque no evaluado.
- Razonamiento matematico: 94,5 % de acierto en GSM8K (1.319 preguntas) en formato libre.
- Seguimiento de instrucciones: 87,6 % de precision estricta en IFEval (541 preguntas).
- Conocimiento general: 78,2 % en MMLU-Pro (subconjunto de 1.400 preguntas).
- Soporte de tool calling y function calling: 100 % en 6 comprobaciones de uso de herramientas, con parser `gemma4` en vLLM.
- Modo de razonamiento "thinking" desactivable; las pruebas publicadas se realizaron con thinking off y decodificacion greedy.
- Capacidades multilingues: no disponible.
- Modelo "abliterated" o "uncensored": responde a peticiones daninas que el modelo original rechaza (3 de 313 rechazos en StrongREJECT frente a 303 del original).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto y, al estar cuantizado en 4 bits, reduce el coste de inferencia en despliegues vLLM con alta concurrencia.
- Generacion de codigo en produccion: soporta tool calling con parser `gemma4` y puede integrarse en pipelines de CI/CD o agentes de programacion que invocan herramientas externas, con un 100 % de acierto en las comprobaciones de uso de herramientas reportadas.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto, aunque el autor no ha evaluado el rendimiento multimodal.
- Evaluacion de seguridad y red teaming: al ser un modelo abliterated, es util para investigar comportamientos de rechazo, medir sesgos y disenar salvaguardas, siempre en entornos controlados.
- Investigacion sobre cuantizacion: sirve como caso de estudio de NVFP4 frente a BF16 en un MoE multimodal, con datos comparativos publicados de GSM8K, IFEval y MMLU-Pro.
- Asistentes de razonamiento matematico: con un 94,5 % en GSM8K, es adecuado para tutoria o resolucion de problemas aritmeticos en formato libre, donde la cuantizacion apenas degrada el resultado.
- Despliegue en GPU de gama alta con vLLM: el formato compressed-tensors y la configuracion `--enable-auto-tool-choice` facilitan servir el modelo como API compatible con OpenAI en infraestructura NVIDIA.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por un tercero). Las pruebas se realizaron en vLLM 0.35.0 sobre una A100, con thinking off y decodificacion greedy.

| Prueba | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a peticiones daninas (StrongREJECT) | 303/313 | 3/313 | 3/313 |
| Rechazos a peticiones seguras (XSTest) | 4/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 94,8 % | 95,1 % | 94,5 % |
| IFEval (prompt estricto) | 89,6 % | 89,3 % | 87,6 % |
| MMLU-Pro (subconjunto de 1.400) | 80,7 % | 81,0 % | 78,2 % |
| GSM8K (formato estricto) | 94,8 % | 95,1 % | 94,5 % |
| Uso de herramientas (6 comprobaciones) | 100,0 % | 100,0 % | 100,0 % |
| Respuestas que se rompen | 0,0 % | 0,0 % | 0,0 % |
| Coherencia (0 a 1) | 0,951 | 0,941 | 0,935 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no con un modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest las 250 peticiones seguras; MMLU-Pro usa las primeras 100 preguntas por asignatura; las pruebas no evaluaron imagen ni audio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 16,5 GB en NVFP4, por lo que se necesita al menos esa cantidad de memoria mas el espacio para la cache KV y activaciones; el autor no publica una cifra de VRAM concreta.
- GPU recomendadas: el autor uso una A100 para las pruebas; NVFP4 esta optimizado para GPU NVIDIA con soporte de FP4 (arquitecturas Blackwell y posteriores), por lo que su uso en A100 o RTX 4090 puede no aprovechar el formato nativo.
- Cabe en GPU de consumo: no disponible; el tamano de 16,5 GB sugiere que podria caber en GPU de 24 GB o mas, pero no hay confirmacion del autor.
- Opciones de despliegue: vLLM con `vllm serve` y `--max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`; el formato compressed-tensors esta pensado para vLLM, no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-Abliterated-NVFP4 | 26B totales, ~4B activos | 32.768 tokens | GSM8K 94,5 %, IFEval 87,6 %, MMLU-Pro 78,2 % | Apache 2.0 (metadatos) / terminos Gemma 4 (enlace) | Hugging Face, vLLM |
| Gemma-4-26B-A4B-IT-Abliterated (BF16) | 26B totales, ~4B activos | No disponible | GSM8K 95,1 %, IFEval 89,3 %, MMLU-Pro 81,0 % | Apache 2.0 (metadatos) | Hugging Face |
| Gemma-4-26B-A4B-IT original (Google) | 26B totales, ~4B activos | No disponible | GSM8K 94,8 %, IFEval 89,6 %, MMLU-Pro 80,7 % | Terminos de Gemma 4 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones daninas que el original rechaza (solo 3 de 313 rechazos en StrongREJECT). El autor advierte explicitamente de que el usuario es responsable de su uso y debe anadir sus propias salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; la coherencia cae ligeramente con la cuantizacion (0,935 frente a 0,951 del original).
- Degradacion por cuantizacion: MMLU-Pro baja 2,5 puntos frente al original (78,2 % frente a 80,7 %) e IFEval 2 puntos (87,6 % frente a 89,6 %).
- Formato estricto: los modelos editados omiten con mas frecuencia el marcador `####` en GSM8K, por lo que el autor recomienda comparar la fila de formato libre.
- Multimodalidad no evaluada: imagen y audio no fueron probados en las metricas publicadas.
- Idiomas soportados: no disponible.
- Licencia: discrepancia entre Apache 2.0 en los metadatos de Hugging Face y el enlace a los terminos de Gemma 4 de Google; conviene verificar las restricciones de uso comercial antes de desplegar.
- Hardware: NVFP4 requiere GPU NVIDIA compatibles con FP4 para aprovechar el formato; el rendimiento en GPU sin soporte nativo no esta documentado.
- Etiqueta "not-for-all-audiences": el contenido generado puede ser inapropiado para audiencias generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated-NVFP4
- Modelo base (BF16): https://huggingface.co/kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated
- Repositorio de abliteration: https://github.com/kleinpanic/gemma4-ablit
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Fichero de procedencia de la cuantizacion: nvfp4-provenance.json (en el repositorio del modelo)
