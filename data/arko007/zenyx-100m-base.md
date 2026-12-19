# Arko007/Zenyx-100M-Base

## Resumen

Zenyx-100M-Base es un modelo de lenguaje decoder-only de 151 millones de parametros (152,2 millones con memoria de segmentos) entrenado desde cero por el autor Arko007 y publicado bajo licencia Apache-2.0. Se trata de un modelo base sin ajuste supervisado, sin ajuste de preferencias ni alineacion de seguridad: su unico entrenamiento es pre-entrenamiento sobre texto, aunque desde el 24 de octubre de 2026 la mezcla incluye texto de chat, razonamiento paso a paso y uso de herramientas en formato ChatML tratado como texto ordinario. El checkpoint final (`checkpoints/main-v1/step_89818`) se entreno con 48.000 millones de tokens en 2 x Tesla T4 en fp16.

El modelo emplea una arquitectura transformer de 18 capas con d_model 768, atencion de consulta agrupada (12 cabezas de consulta y 4 de clave-valor), SwiGLU de 2.048, RoPE, RMSNorm, QK-norm y embeddings atados. Su ventana de contexto es de 2.048 tokens, ampliable experimentalmente a 32.768 mediante un mecanismo de memoria de segmentos en los bloques 8 y 12. El tokenizador es un BPE a nivel de byte de 49.105 tokens, con 4,56 bytes por token en el texto de entrenamiento.

Es relevante ahora por dos motivos: primero, como ejemplo reproducible de entrenamiento desde cero a escala pequena con recursos muy limitados (dos T4); segundo, porque su soporte nativo de ChatML, etiquetas think y llamadas a herramientas demuestra que incluso un modelo de 151 millones de parametros puede emitir tool calls validas, aunque su fiabilidad en razonamiento, codigo y hechos sigue siendo muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, 18 capas, d_model 768, GQA (12 cabezas de consulta / 4 de clave-valor), SwiGLU 2.048, RoPE, RMSNorm, QK-norm, embeddings atados |
| Parametros totales | 151,0M (152,2M con memoria de segmentos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens; 32.768 tokens con memoria de segmentos experimental (bloques 8 y 12) |
| Tipos de cuantizacion | No disponible (el loader oficial carga checkpoints en fp16, ~600 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria pytorch); el repo incluye `zenyx_interactive.py` con el codigo del modelo embebido |

## Arquitectura y entrenamiento

El modelo es un transformer causal estandar con mejoras habituales en modelos modernos de menor escala: atencion de consulta agrupada para reducir el coste de KV cache, SwiGLU como MLP, RoPE para codificacion posicional, RMSNorm y QK-norm para estabilidad, y embeddings atados entre entrada y salida. La innovacion mas destacable es la memoria de segmentos: un mecanismo experimental en los bloques 8 y 12 que extiende la ventana efectiva de 2.048 a 32.768 tokens, anadiendo 1,2 millones de parametros.

El entrenamiento se realizo desde cero sobre 48.000 millones de tokens (checkpoint final en el paso 89.818, 524.288 tokens por paso) usando 2 x Tesla T4 en fp16, con el optimizador Muon combinado con AdamW. No hubo SFT, RLHF ni DPO: el formato de chat, razonamiento y tool use se aprendio como texto plano en la mezcla de pre-entrenamiento desde el 24 de octubre de 2026. El tokenizador es un BPE a nivel de byte de 49.105 tokens con 4,56 bytes por token. No se dispone de informacion sobre la composicion detallada del dataset ni sobre tecnicas como decodificacion especulativa.

## Capacidades

- Generacion de texto y finalizacion de texto en modo `plain` o en formato ChatML.
- Chat multi-turno con memoria de conversacion (`keep=True`), aunque con seguimiento debil de persona y de system prompt.
- Aritmetica: suma y resta fiables hasta cinco digitos en elementos fuera del conjunto de entrenamiento; multiplicacion y division de varios digitos no fiables (1,8% y 13,2% en una suite limpia).
- Uso de herramientas: emite llamadas con el formato `<tool_call>[{"name": ..., "arguments": {...}}]</tool_call>` y consume resultados mediante el rol `tool`. No decide por si solo buscar (5 de 60 preguntas con todas las herramientas cargadas); con un arnes que fuerce la busqueda, la precision factual sube del 40% al 79% en un conjunto de 150 preguntas.
- Razonamiento paso a paso: puede emitir un bloque breve con etiquetas think, aprendido como texto durante el pre-entrenamiento, no como capacidad verificada.
- Capacidades multilingues: solo ingles.
- Codigo: muy limitado; 2 de 24 funciones generadas pasan las pruebas unitarias a temperatura 0,2.
- Edicion de archivos existentes: no fiable.

## Casos de uso

- Experimentacion educativa y de investigacion sobre entrenamiento desde cero: el modelo es un caso reproducible de pre-entrenamiento a escala 151M con dos T4, util para estudiar dinamicas de Muon + AdamW, tokenizacion BPE y aprendizaje de formatos de chat como texto.
- Prototipado de pipelines de tool calling en entornos de bajo coste: su formato ChatML y su emision de llamadas validas permiten probar arneses de agentes y parsers de tool calls antes de escalar a modelos mayores.
- Calculadora conversacional asistida: combinando el modelo con una herramienta `calculator` en el system prompt, puede resolver expresiones aritmeticas de varios digitos que por si solo no maneja, como muestra el ejemplo `3847 * 291 + 77`.
- Generacion de texto corto y completado en tareas de baja exigencia: por su tamano, puede ejecutarse en una T4 o incluso en GPU de consumo para demos de completado y chat basico.
- Evaluacion de mecanismos de memoria de segmentos: la extension experimental a 32.768 tokens permite investigar atencion de largo alcance en modelos pequenos sin reentrenar desde cero.
- Banco de pruebas de seguridad y alucinacion: al no tener alineacion, sirve para medir tasas de invencion de hechos (por ejemplo, atribuir su entrenamiento a una persona inexistente) y comparar con modelos alineados.
- Fine-tuning posterior como base: al ser un modelo base Apache-2.0 de 151M, es adecuado como punto de partida para SFT ligero en dominios concretos con presupuesto reducido.

## Benchmarks y rendimiento

Resultados zero-shot del checkpoint final (paso 89.818) salvo indicacion contraria. El error estandar es de aproximadamente 1,4 puntos en conjuntos de 1.000 elementos. Las columnas de pasos 45.600 y 29.510 corresponden a checkpoints anteriores del mismo entrenamiento.

| Benchmark | Paso 89.818 (final) | Paso 45.600 | Paso 29.510 |
|---|---|---|---|
| Fact1000 (sin aritmetica) | 77,6% (75,3%) | 77,3% (75,1%) | 66,5% (70,6%) |
| SciQ validacion (acc / norm) | 81,2 / 77,9 | – | – |
| SciQ test (acc / norm) | 81,5 / 75,8 | 70,8 / 63,5 | 79,4 / 74,0 |
| ARC-Easy validacion | 51,1 / 42,8 | – | – |
| ARC-Easy test | 52,7 / 47,4 | 48,9 / 44,9 | 47,2 / 43,3 |
| ARC-Challenge validacion | 21,7 / 27,1 | – | – |
| ARC-Challenge test | 25,4 / 28,6 | 24,7 / 25,5 | 21,3 / 25,1 |
| LAMBADA (precision; perplejidad) | 43,1; 6,95 | 40,4; 7,84 | 36,0; 9,8 |
| Pile bits per byte (media de dominios) | 1,022; 1,169 | 1,041; 1,191 | 1,056; 1,211 |
| WikiText bits per byte | 1,030 | 1,045 | 1,060 |
| HellaSwag (acc / norm) | 29,5 / 32,4 | 29,2 / 31,8 | 29,1 / 31,6 |
| PIQA | 62,5 / 63,4 | 60,9 / 61,5 | 61,0 / 61,2 |
| WinoGrande | 52,8 | 51,2 | 53,0 |
| OpenBookQA | 17,4 / 26,0 | 18,6 / 24,6 | 16,8 / 24,4 |
| BoolQ | 59,9 / 61,6 | 62,0 / 62,1 | 57,9 / 61,7 |
| COPA (100 elementos) | 60 | 60 | 63,0 |
| MMLU, 5-shot (14.042 preguntas) | 25,5 ± 0,7 | 25,6 | – |

Otras cifras reportadas en el paso 45.600 y no re-medidas en el checkpoint final: multiplicacion de varios digitos 1,8%, division 13,2%, 2 de 24 funciones generadas que pasan pruebas unitarias a temperatura 0,2, y 5 de 60 preguntas en las que el modelo decide buscar por si solo con todas las herramientas cargadas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~600 MB en fp16 segun el loader oficial (`Zenyx.load()` carga el checkpoint de ~600 MB); el repo ocupa 1.493,4 GB en total, presumiblemente por el historial de checkpoints.
- GPU recomendadas: el autor indica que una Tesla T4 es suficiente; encaja en cualquier GPU con al menos 1 GB de VRAM libre en fp16.
- GPU de consumo: si, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y muy probablemente en CPU con cuantizacion.
- Opciones de despliegue: el repo proporciona `zenyx_interactive.py` con el codigo del modelo embebido y dependencias `torch`, `tokenizers` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la cuantizacion a GGUF no esta disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la informacion disponible. Como referencia estructural, los modelos de la misma categoria (decoder-only de ~150M entrenados desde cero) suelen situarse en rangos de 100-200M de parametros con contextos de 2.048-4.096 tokens; no obstante, no se dispone de datos verificados de rendimiento de esos modelos en esta ficha para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zenyx-100M-Base | 151,0M | 2.048 (32.768 experimental) | Apache-2.0 | Hugging Face |
| Alternativas ~150M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base sin alineacion: no hay SFT, RLHF ni DPO, por lo que no tiene filtros de seguridad ni seguimiento fiable de persona o system prompt.
- Alucinacion frecuente: el propio autor documenta errores factuales frecuentes en chat; en el ejemplo de la model card el modelo inventa que fue entrenado por "una persona experta en IA llamada Nini".
- Razonamiento muy debil: MMLU 25,5% y ARC-Challenge 21,7-27,1% estan cerca del azar; no es adecuado para tareas que requieran conocimiento o razonamiento fiables.
- Codigo no fiable: 2 de 24 funciones generadas pasan pruebas unitarias a temperatura 0,2; no usar en produccion para generacion o edicion de codigo.
- Aritmetica limitada: multiplicacion y division de varios digitos fallan casi siempre (1,8% y 13,2%); requiere herramienta externa para calculos complejos.
- Uso de herramientas poco autonomo: rara vez decide buscar por si solo (5 de 60); necesita un arnes que fuerce la llamada.
- Contexto corto por defecto: 2.048 tokens; la extension a 32.768 mediante memoria de segmentos es experimental y no esta validada en los benchmarks reportados.
- Solo ingles: no soporta otros idiomas de forma fiable.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero al ser un modelo sin alineacion, el despliegue en produccion requiere filtros y salvaguardas propios.
- Resultados parciales: varias cifras (aritmetica, herramientas, codigo, chat) se midieron en el paso 45.600 y no se han re-medido en el checkpoint final.

## Enlaces

- Hugging Face: https://huggingface.co/Arko007/Zenyx-100M-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
