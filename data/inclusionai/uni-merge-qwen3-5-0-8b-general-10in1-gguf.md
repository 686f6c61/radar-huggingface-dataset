# inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Uni-Merge-Qwen3.5-0.8B-General-10in1, publicado por inclusionAI. Parte de la base Qwen3.5-0.8B (arquitectura hibrida GDN + Attention para vision-lenguaje) y fusiona 10 especialistas generales de codigo abierto bajo licencia Apache-2.0 (5 LLM y 5 MLLM) mediante la tecnica CalibFlow, un metodo de model merging sin entrenamiento.

El modelo resuelve el problema de consolidar capacidades dispersas en multiples especialistas pequenos dentro de unos unicos pesos de 0,8B de parametros, reduciendo el coste de despliegue. Segun la model card, la fusion aporta incrementos de +46,1 en GSM8K, +33,6 en MMLU, +28,8 en ARC-C y +18,8 en MMBench-EN respecto a la base.

La relevancia de esta publicacion concreta radica en que ofrece pesos GGUF listos para llama.cpp, Ollama y LM Studio, incluyendo proyectores visuales `mmproj` separados, lo que permite ejecutar el modelo multimodal en hardware de consumo con un peso de 522 MiB en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido GDN + Attention, vision-lenguaje (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 772.845.888 (segun metadatos del Hub para los pesos completos) |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de llama-server usan `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16; proyectores visuales en F16 y BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py` y cuantizado con `llama-quantize`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida que combina GDN (Gated Delta Network) con atencion clasica y se presenta como modelo de vision-lenguaje (`Qwen3_5ForConditionalGeneration`), con un proyector multimodal independiente que en la distribucion GGUF se entrega como `mmproj-F16.gguf` (195,5 MiB) o `mmproj-BF16.gguf` (197,7 MiB).

El entrenamiento no se realiza por preentrenamiento desde cero, sino por fusion de modelos (model merging) sin entrenamiento adicional: se integran 10 especialistas generales Apache-2.0, cinco de lenguaje y cinco multimodales, sobre la base Qwen3.5-0.8B mediante la tecnica CalibFlow, descrita en el paper arXiv:2612.38977 ("CalibFlow: Self-Calibrated Spectral Flow for Training-Free Model Merging"). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El proceso de conversion a GGUF se verifico con llama.cpp (gguf 0.19.0 y llama.cpp 1.2.0) y se hicieron pruebas de humo tanto en modo texto como multimodal.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes y entrada imagen-texto mediante el proyector visual `mmproj`.
- Razonamiento matematico y de sentido comun, con mejoras declaradas sobre la base en GSM8K, MMLU y ARC-C tras la fusion.
- Capacidades de codigo y tareas generales, segun los especialistas LLM fusionados.
- Soporte multilingue: ingles, chino y otros idiomas (tag `multilingual`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo de razonamiento extendido (etiquetas think), audio ni agentes multi-paso.

## Casos de uso

- Asistente multimodal local en escritorio: con 522 MiB en Q4_K_M mas el proyector de ~196 MiB, puede ejecutarse en un portatil con GPU integrada o CPU para responder preguntas sobre capturas de pantalla, fotos o documentos escaneados, integrado en LM Studio u Ollama.
- Clasificacion y resumen de imagenes en flujos de trabajo ofimaticos: procesar lotes de imagenes con `llama-mtmd-cli` para generar descripciones automaticas o extraer informacion textual de graficos sencillos.
- Chat de atencion al cliente en dispositivos sin conexion: conversaciones multi-turno en ingles o chino con un modelo que ocupa menos de 1 GiB de RAM en cuantizacion Q4, adecuado para entornos con privacidad estricta.
- Prototipado rapido de aplicaciones VLM: servir el modelo con `llama-server` en modo compatible con la API de OpenAI en el puerto 8080 para validar pipelines de imagen-texto antes de escalar a modelos mayores.
- Educacion y resolucion de problemas matematicos basicos: el incremento de +46,1 en GSM8K tras la fusion permite usarlo como tutor de aritmetica local con explicaciones paso a paso.
- Evaluacion comparativa de tecnicas de model merging: investigadores pueden reproducir los resultados de CalibFlow sobre la misma base Qwen3.5-0.8B usando los pesos BF16 y las cuantizaciones publicadas como referencia.
- Componente de vision en aplicaciones embebidas o CI: por su tamano reducido, encaja en entornos con memoria limitada donde no es viable un VLM de varios miles de millones de parametros.

## Benchmarks y rendimiento

La model card de la cuantizacion no incluye una tabla completa de benchmarks, pero cita las ganancias de la fusion CalibFlow sobre la base Qwen3.5-0.8B:

| Benchmark | Diferencia reportada frente a la base |
|---|---|
| GSM8K | +46,1 |
| MMLU | +33,6 |
| ARC-C | +28,8 |
| MMBench-EN | +18,8 |

Los valores absolutos por benchmark y las tablas de retencion y absorcion de especificistas se remiten a la model card del modelo BF16 original, que no forma parte de la informacion proporcionada. No se han publicado resultados de benchmarks detallados en la informacion disponible para las cuantizaciones GGUF concretas.

## Requisitos de hardware

- VRAM estimada para inferencia texto: entre 522 MiB (Q4_K_M) y 795 MiB (Q8_0), mas el espacio de la cache KV, dependiente del contexto (los ejemplos usan `-c 16384`).
- VRAM estimada para inferencia multimodal: anadir ~196 MiB del proyector `mmproj-F16` o `mmproj-BF16`.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; el modelo cabe sobradamente en RTX 4090, RTX 3060, e incluso GPU integradas modernas con soporte de offload parcial. No requiere A100 ni H100.
- Opciones de despliegue: `llama-server` (servidor compatible con OpenAI), `llama-mtmd-cli` (multimodal), `llama-cli` (solo texto), LM Studio (autodetecta el proyector) y Ollama (`ollama run hf.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF:Q4_K_M`).
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano del modelo sugiere decenas de tokens por segundo en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF | 772,8 M | No disponible | Apache 2.0 | GGUF en Hugging Face, Ollama, LM Studio | VLM fusionado 10-en-1 |
| Base Qwen3.5-0.8B | ~0,8 B | No disponible | Apache 2.0 (segun la base) | Hugging Face | Punto de partida; sin fusion de especialistas |
| Otros VLM pequenos de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (0,8B): el rendimiento en tareas complejas de razonamiento, codigo avanzado o vision fina sera limitado en comparacion con VLM de miles de millones de parametros, pese a las mejoras por fusion.
- Riesgo de alucinacion: como en cualquier modelo de 0,8B, las respuestas pueden sonar plausibles pero ser incorrectas, especialmente en matematicas y comprension de imagenes.
- Idiomas: la documentacion declara ingles, chino y multilingue; el rendimiento en castellano no esta verificado en la informacion proporcionada.
- Contexto: la longitud de contexto oficial no aparece documentada; los ejemplos usan 16384 tokens, pero no se garantiza esa cifra como maximo.
- Para uso multimodal es obligatorio descargar el archivo `mmproj` junto al GGUF del modelo; usar solo el GGUF limita la entrada a texto.
- La fusion de 10 especialistas puede degradar capacidades especificas de cada uno de los modelos originales aunque la media general mejore; las tablas de retencion y absorcion estan en la model card del BF16.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los 10 especialistas fusionados, que la model card describe como Apache-2.0.
- Creado y actualizado el mismo dia (2026-12-26) con 0 descargas y 0 likes: es un modelo recien publicado y sin validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Modelo BF16 original: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Paper arXiv: https://arxiv.org/abs/2612.38977
- Proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit en GitHub: https://github.com/inclusionAI/Uni-merge
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Contacto: yanhong.sjtu@gmail.com
