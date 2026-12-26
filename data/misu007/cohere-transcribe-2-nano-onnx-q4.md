# misu007/cohere-transcribe-2-nano-onnx-q4

## Resumen

Cohere Transcribe 2.0 Nano ONNX Q4 es una conversión cuantizada a 4 bits en formato ONNX del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por CohereLabs y convertido por el usuario misu007. El objetivo de esta versión es ejecutar la transcripción directamente en el navegador mediante WebGPU (con WebAssembly como alternativa) usando ONNX Runtime Web, de modo que el audio del usuario nunca abandona el dispositivo.

El modelo base tiene 450 millones de parámetros y una arquitectura codificador-decodificador de tipo transformer con atención cruzada, pensada para transcripción con marcas de tiempo a nivel de palabra. La conversión mantiene el esquema original pero reduce los pesos a MatMulNBits de 4 bits (bloque 32 en el codificador y bloque 64 en el decodificador), lo que reduce la descarga WebGPU del conjunto a unos 286 MB.

Es relevante ahora porque demuestra que un modelo ASR de calidad media puede desplegarse íntegramente en cliente (navegador) sin servidor, con latencias de aproximadamente 83 veces tiempo real en un MacBook con chip M4 y Chrome para un clip de 25 segundos, y con una degradación mínima frente a los pesos fp32 (1,5 % de palabras o caracteres distintos y 17,60 % de error frente a referencias humanas en FLEURS). La licencia Apache 2.0 permite uso comercial y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador transformer con atención cruzada (base: cohere-transcribe-2.0-nano); grafos ONNX con operadores contrib de ONNX Runtime (GroupQueryAttention, MultiHeadAttention, MatMulNBits) |
| Parametros totales | 450 millones (modelo base); no disponible el recuento exacto tras la cuantización |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explícita; el modelo se probó con clips de 25 s y se mencionan 28 clips de test FLEURS |
| Tipos de cuantizacion | 4 bits (MatMulNBits asimétrico, bloque 32 en encoder y bloque 64 en decoder), activaciones fp32 o fp16 según el grafo; sin versiones GGUF ni de otras cuantizaciones |
| Idiomas soportados | No disponible en la model card; el test FLEURS del modelo base cubre 14 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder-fp16.onnx, decoder.onnx, align.onnx) más decoder.bin/decoder.json para el decodificador WebGPU propio de Earshot y manifest.json con tamaños y sha256 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo encoder-decoder con atención cruzada para ASR. El codificador transforma características log-mel en las claves y valores que consume la atención cruzada del decodificador; el decodificador ejecuta un paso de decodificación greedy por invocación. La conversión añade un módulo `align.onnx` con cabezas CTC y de frontera de palabras para generar marcas de tiempo a nivel de palabra.

No se ha publicado información detallada en la model card sobre el conjunto de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones de entrenamiento adicionales. Lo que sí se documenta en la ficha es el proceso de conversión: exportación a ONNX, cuantización a 4 bits mediante `quantize.py`, fusión de RMSNorm, exportación específica para WebGPU y generación de manifiestos, todos scripts del repositorio Earshot. No es un fine-tune: los pesos son los de Cohere bajo Apache 2.0 y la relación declarada es `quantized`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Generación de marcas de tiempo a nivel de palabra gracias a las cabezas CTC y de frontera del módulo de alineación.
- Decodificación greedy integrada en un único paso por token en el grafo ONNX.
- Funcionamiento completamente local en el navegador con WebGPU (y WebAssembly como alternativa) mediante ONNX Runtime Web, sin envío de audio a servidores.
- Soporte de activaciones fp32 o fp16 según el grafo (`encoder.onnx` frente a `encoder-fp16.onnx`) para adaptarse a implementaciones WebGPU con `shader-f16`.
- Reducción de la huella de descarga hasta unos 286 MB en WebGPU para el conjunto de ficheros.
- Compatibilidad nativa con ONNX Runtime (Web o nativo) mediante operadores contrib; no es compatible con un runtime ONNX genérico.
- Multilingüe según el modelo base (14 idiomas evaluados en FLEURS), aunque la model card de esta conversión no enumera los idiomas soportados.

## Casos de uso

- Transcripción privada en el navegador: aplicaciones web que procesan notas de voz, entrevistas o reuniones sin enviar audio a servidores, gracias al despliegue en cliente con WebGPU y al hecho de que el audio nunca sale del dispositivo.
- Subtitulado con marcas de tiempo en herramientas de edición: el head `align.onnx` produce timestamps a nivel de palabra, adecuados para generación de subtítulos o sincronización de transcripciones en editores web.
- Dictado en formularios y aplicaciones web: transcripción casi en tiempo real (aproximadamente 83× tiempo real en M4) para dictado corto, con latencia inferior a un segundo para clips de 25 segundos.
- Asistentes de accesibilidad: interfaces web para personas con discapacidad auditiva que muestran la transcripción en vivo sin requisitos de red, funcionando incluso en modo sin conexión una vez cargados los ficheros.
- Clasificación y archivado de grabaciones en clientes sensibles: sectores como salud, legal o banca que no pueden externalizar audio pueden transcribir localmente y solo subir el texto derivado.
- Aplicaciones de escritorio multiplataforma con ONNX Runtime nativo: el mismo modelo puede ejecutarse con el runtime nativo (no solo Web) en Electron, aplicaciones Rust o C++ que integren ONNX Runtime con los operadores contrib necesarios.
- Investigación y evaluación de ASR en el edge: base para experimentos de cuantización y despliegue cliente con métricas reproducibles sobre los 28 clips FLEURS publicados.

## Benchmarks y rendimiento

| Metrica | Q4 ONNX | fp32 |
|---|---|---|
| Diferencia frente a salida fp32 | 1,5 % de palabras o caracteres | referencia |
| Tasa de error frente a referencias humanas (28 clips FLEURS, 14 idiomas, verbatim, greedy) | 17,60 % | 17,76 % |
| Tamano de descarga WebGPU | ~286 MB | no disponible |
| Latencia para clip de 25 s (M4 MacBook, Chrome) | ~0,31 s, aproximadamente 83× tiempo real | no disponible |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K (no aplican a un modelo ASR), ni comparativas con otros sistemas ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser cuantización 4 bits de 450 millones de parámetros, el peso ronda los 225-250 MB en disco y en memoria; con activaciones y buffers de WebGPU la huella total se acerca a los 286 MB descritos.
- GPU recomendadas: cualquier GPU con WebGPU habilitado, incluidas Apple M-series (M4 mostrado con éxito en Chrome); no se documentan pruebas en NVIDIA A100, H100 ni RTX 4090, aunque ONNX Runtime nativo permitiría su uso.
- Cabida en GPU de consumo: sí, está diseñado específicamente para ejecutarse en portátiles y equipos de consumo vía WebGPU; el respaldo WebAssembly permite funcionar incluso sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WASM) en navegador; ONNX Runtime nativo en servidor o escritorio. No hay versiones GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: aproximadamente 0,31 s para un clip de 25 s en un MacBook M4 con Chrome, incluyendo extracción de características y marcas de tiempo (~83× tiempo real). No se han publicado cifras de throughput agregado para lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y cuantizacion | Ejecucion en cliente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX Q4 (este) | 450 M (base) | ONNX, 4 bits MatMulNBits | Si, WebGPU / WASM | Apache 2.0 | Hugging Face (repo de 0,6 GB) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 450 M | Original Cohere (pesos sin cuantizar) | No documentado | Apache 2.0 | Hugging Face |
| Whisper large-v3 | No disponible en la información | Múltiples (ONNX, GGUF, etc.) | Si, con cuantización | No disponible en la información | Hugging Face y otros |
| Otros ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros motores ASR no se puede completar con los datos proporcionados; la ficha no incluye resultados comparativos contra Whisper, Deepgram, Vosk ni similares.

## Limitaciones y advertencias

- Los grafos usan operadores contrib de ONNX Runtime; no funcionan con runtimes ONNX genéricos ni con convertidores estándar sin esos operadores.
- La tokenización, los filtros mel y la construcción del prompt no están incluidos en el modelo: se implementan en la aplicación cliente (por ejemplo, en Earshot).
- Los datos de precisión y latencia provienen de un conjunto muy reducido (28 clips FLEURS, decodificación greedy); no se han validado en dominios ruidosos, audio telefónico, habla solapada ni acentos no representados.
- No se ha publicado la lista de idiomas soportados en esta conversión; el multilingüismo documentado corresponde al modelo base (14 idiomas en FLEURS).
- La cuantización a 4 bits introduce desviaciones medidas del 1,5 % de palabras o caracteres frente a fp32; en producciones con requisitos de fidelidad alta habría que considerar los grafos fp16 o fp32.
- No se han documentado sesgos específicos del modelo base ni del proceso de cuantización; hereda los posibles sesgos de los datos de entrenamiento originales de Cohere, que no están descritos.
- Riesgo de alucinación en ASR: como cualquier modelo de este tipo, puede inventar palabras en segmentos con bajo nivel de señal o silencios; no se ha documentado el comportamiento en estos casos.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar las atribuciones correspondientes a CohereLabs como autor de los pesos originales.
- El repositorio está recién creado (26/12/2026) y sin descargas ni likes registrados; la madurez del ecosistema de ejemplo (Earshot) es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/misu007/cohere-transcribe-2-nano-onnx-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo Earshot (Space): https://huggingface.co/spaces/rjwittams/earshot
- Repositorio Earshot: https://github.com/rjwittams/earshot
