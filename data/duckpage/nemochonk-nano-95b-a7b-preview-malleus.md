# duckpage/nemochonk-nano-95b-a7b-preview-malleus

## Resumen

NemoChonk-Nano-95B-A7B-Preview — MLS4 for Malleus es una conversión del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano) al formato propietario MLS4/MLS8 del motor de inferencia Malleus, desarrollado por el usuario duckpage. El objetivo es ejecutar un modelo MoE multimodal de 95.200 millones de parámetros totales y unos 6.700 millones activos por token sobre APUs AMD RDNA 3.5 (gfx1150/gfx1151), un objetivo de hardware donde las alternativas de inferencia convencionales no caben o rinden mal.

La conversión mantiene los expertos enrutados en MXFP4 nativo (sin recuantizar, para no acumular un segundo error de 4 bits), pasa las capas lineales densas a MLS4 con calibración GPTQ en 328 de ellas y añade una copia MLS8 de esas mismas capas que la ruta de prompt lee. El resultado es un único fichero de 59.909.989.728 bytes con torre de visión incluida (30 capas en MLS8) y cabeza MTP de una capa verificada bit a bit.

La relevancia de esta ficha es acotada pero clara: es una pieza de ingeniería de cuantización y portabilidad que permite servir un modelo de contexto de 1.048.576 posiciones y arquitectura híbrida (Gated DeltaProduct + MQA dispersa con MoE latente) en un Radeon 890M con 96 GB, con cifras medidas de 16,4 tok/s en decodificación a 8K y 13,7 tok/s a 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 bloques, Gated DeltaProduct (3 pasos por token) o MQA dispersa (8 capas), cada uno con MoE latente o FFN denso; 3 flujos residuales anchos |
| Parametros totales | 95,2 B |
| Parametros activos | ~6,7 B por token |
| Longitud de contexto | 1.048.576 posiciones (nativo) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, nativo), MLS4 (lineales densas, 328 calibradas con GPTQ, resto round-to-nearest), MLS8 (copia de lineales densas, cabeza y torre de visión) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | Malleus (.malleus), fichero único de 59.909.989.728 bytes |
| Hidden / vocabulario | 3072 / 262.144 (Tekken v15) |
| Atención | 16 cabezas Q, 1 cabeza KV de 256, sin codificación posicional; indexer 4 × 128, top 2048 claves |
| MoE | 512 expertos, top-10, latente 768, hidden de experto 4096; 1 experto compartido |
| Torre de visión | 30 capas en MLS8, ejecutada en GPU |
| Cabeza MTP | Una capa, incluida y verificada bit-exact frente al paso serial |
| Motor requerido | Malleus v0.3.3 o posterior |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una pila de 40 bloques que alterna dos mecanismos de secuencia: Gated DeltaProduct, que ejecuta tres pasos por token, y atención MQA dispersa en 8 capas. Cada bloque lleva asociado un FFN que puede ser MoE latente o denso. La atención usa 16 cabezas de consulta y una sola cabeza KV de dimensión 256, sin codificación posicional explícita, y un indexer de 4 × 128 que selecciona las 2048 claves relevantes. El MoE tiene 512 expertos con top-10, dimensión latente 768, hidden de experto 4096 y un experto compartido. El vocabulario es de 262.144 tokens con el tokenizador Tekken v15 y la dimensión oculta es 3072. Hay tres flujos residuales anchos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card tampoco documenta innovaciones de entrenamiento; las innovaciones descritas son de conversión y despliegue: preservación byte a byte de los expertos en MXFP4, calibración GPTQ selectiva de 328 lineales densas, doble representación MLS4/MLS8 con la copia MLS8 leída por la ruta de prompt (660 frente a 606 de 741 posiciones en el golden a nivel de token, a cambio de unos 3,5 GB adicionales en dispositivo) y verificación bit-exact de la cabeza MTP frente al paso serial. El modelo siempre razona: `reasoning_effort` admite `low`, `high` (por defecto) y `max`, y `enable_thinking: false` no lo desactiva.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (`low`, `high`, `max`), sin posibilidad de desactivar el modo de razonamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text): la torre de visión de 30 capas corre en GPU y procesa una imagen de 900×600 en 1,6 s.
- Lectura de texto impreso en imágenes y descripción de formas, colores y orden, según la validación del autor a través de la API.
- Contexto largo nativo de 1.048.576 posiciones, con recuperación de información verificada a 9K, 35K y 135K tokens (3/3 en cada profundidad, prueba needle neutral al 10/50/90 % del texto).
- Decodificación especulativa mediante cabeza MTP de una capa incluida en el fichero.
- API compatible con OpenAI, con imágenes enviadas como partes `image_url`.
- Soporte de tool calling y agentes: no se documenta explícitamente en la model card, aunque se reporta una tarea de agente multi-paso (`famulus-reminders`) con puntuación de 98,6.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local sobre APU AMD: el modelo cabe en un Radeon 890M con 96 GB (59,7 GiB en dispositivo a 409.600 tokens de contexto) y ofrece 16,4 tok/s de decodificación a 8K, suficiente para un asistente personal interactivo sin depender de la nube.
- Análisis de documentos extensos: con 1.048.576 posiciones nativas y recuperación verificada hasta 135K tokens, es adecuado para resumir contratos, informes o libros completos en una sola pasada sin troceado.
- Procesamiento de documentos escaneados: la torre de visión lee texto impreso y describe formas, colores y orden, lo que permite extraer información de facturas, formularios o capturas en un flujo image-text-to-text.
- Agentes con herramientas: la tarea de agente `famulus-reminders` con razonamiento `high` obtiene 98,6, igual que el modelo servido por Mistral en OpenRouter, lo que respalda su uso en flujos de varios pasos con llamadas a funciones.
- Razonamiento matemático y de código en local: el modo de razonamiento siempre activo con `reasoning_effort` ajustable permite tareas de análisis y generación de código en un equipo de escritorio con APU, sin GPU dedicada.
- Investigación en cuantización de precisión mixta: el fichero sirve como referencia reproducible para estudiar el impacto de MXFP4 nativo frente a MLS4/MLS8 calibrado, con métricas publicadas de error relativo (6,0 %) y coseno medio (0,998) frente a una referencia torch f32.
- Servicio de inferencia en el borde: el motor Malleus y el formato de fichero único simplifican el despliegue en dispositivos con memoria unificada, aunque la licencia impone condiciones para servir a terceros.

## Benchmarks y rendimiento

Rendimiento medido en gfx1150 (Radeon 890M, 96 GB) con Malleus v0.3.3 y `malleus bench --chunk 2048`:

| Profundidad | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|
| 8K | 330 | 16,4 |
| 32K | 270 | 16,1 |
| 128K | 178 | 13,7 |

Otras métricas publicadas por el autor:

| Metrica | Resultado |
|---|---|
| Tarea de agente (`bench/agent/famulus-reminders`, reasoning high) | 98,6 (igual que Mistral en OpenRouter, mismo caso fallido) |
| Recall at depth (`bench/needle.py --neutral`, 10/50/90 %) | 3/3 a 9K, 35K y 135K tokens |
| Visión frente a referencia torch f32 | Error relativo 6,0 %, coseno medio 0,998 (bf16: 11,2 %, 0,995) |
| Memoria en dispositivo a 409.600 tokens | 59,7 GiB |
| Golden a nivel de token (20 prompts) | Top-1 último token 20/20; argmax todas las posiciones 89,07 % en prompt, 81,24 % en decode |
| Copia MLS8 frente a MLS4 en golden de token | 660 frente a 606 de 741 posiciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero pesa 59,9 GB; en ejecución ocupa 59,7 GiB en dispositivo con 409.600 tokens de contexto. La copia MLS8 añade unos 3,5 GB respecto a MLS4.
- GPU compatibles: APUs AMD RDNA 3.5, gfx1150 (Radeon 890M) verificado con texto e imágenes; gfx1151 no medido.
- gfx90c: no cabe, con unos 57 GB de pesos frente a 61 GB de memoria de la máquina.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el motor Malleus, que está orientado a APUs RDNA 3.5; no hay datos de despliegue en esas plataformas.
- Consumer GPU: no aplica en el sentido habitual; cabe en APUs con memoria unificada de 96 GB, no en tarjetas de 24 GB.
- Opciones de despliegue: Malleus v0.3.3 o posterior, con API compatible con OpenAI; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 330/270/178 tok/s de prefill y 16,4/16,1/13,7 tok/s de decode a 8K/32K/128K; 1,6 s por imagen de 900×600 en la torre de visión.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la misma categoría (MoE multimodal de ~95B en formato para APU AMD). La única comparación documentada es frente al propio modelo servido por Mistral en OpenRouter con su precisión de release (expertos MXFP4, lineales FP8): misma puntuación de 98,6 en la tarea de agente y el mismo caso fallido.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Malleus MLS4) | 95,2 B totales / ~6,7 B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight | Fichero .malleus en Hugging Face, motor Malleus |
| NemoChonk-Nano-95B-A7B-Preview (release Mistral) | 95,2 B totales / ~6,7 B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight | Pesos originales de Mistral AI |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo derivado de Mistral 5 Nano, hereda los sesgos del modelo base, que tampoco se detallan.
- Riesgo de alucinación: no se publican evaluaciones de factualidad; el modo de razonamiento siempre activo no elimina el riesgo.
- Contexto e idioma: el contexto nativo es de 1.048.576 posiciones, pero la validación de recuperación solo llega a 135K tokens; los idiomas soportados no están documentados.
- Licencia: Mistral 5 Ecosystem Open-Weight License. Servir el modelo a terceros como servicio o usarlo en organizaciones por encima del umbral de ingresos de la licencia puede requerir una licencia comercial separada de Mistral AI. Hay que conservar la licencia y la atribución en cada copia.
- Hardware: solo verificado en gfx1150; gfx1151 sin medir y gfx90c no cabe. No hay soporte documentado en GPU NVIDIA.
- Motor: requiere Malleus v0.3.3 o posterior; el formato .malleus no es portable a otros motores de inferencia.
- Precisión: la cuantización MLS4 introduce error adicional en las lineales densas (error relativo 6,0 % en visión frente a f32); la copia MLS8 mitiga parte del impacto en la ruta de prompt a costa de ~3,5 GB.
- Producción: el modelo siempre razona y no se puede desactivar el modo think, lo que incrementa el coste de tokens en tareas simples; la temperatura recomendada es 1.0 con top_p 1.0 y min_p 0.005.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta evaluación multilingüe ni benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/nemochonk-nano-95b-a7b-preview-malleus
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Malleus: https://github.com/duckpage/malleus
- Release Malleus v0.3.3: https://github.com/duckpage/malleus/releases/tag/v0.3.3
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/duckpage/nemochonk-nano-95b-a7b-preview-malleus/blob/main/LICENSE.md
