# ekremcet/tinyfix-turkish

## Resumen

TinyFix Turkish es un modelo compacto de corrección ortográfica y morfológica para turco desarrollado por ekremcet. Se trata de un transformer seq2seq a nivel de carácter, con 17,8 millones de parámetros, diseñado específicamente para restaurar diacríticos turcos (cok → çok), corregir palabras unidas o separadas indebidamente (herşey → her şey), resolver fenómenos de morfología aglutinante (asimilación sınıfda → sınıfta, suavización kitapı → kitabı, caída vocálica burunu → burnu) y reconstruir errores graves de tecleo. Su enfoque es puramente neuronal: no emplea diccionarios externos ni reglas regex.

El modelo se distribuye como un bundle ONNX int8 de 19,28 MB (encoder de 12,26 MB y decoder de 7,02 MB), lo que permite ejecución en navegador mediante onnxruntime-web (WASM/WebGPU) y en CPU convencional. Incluye una compuerta de limpieza (edit_head) en el encoder que decide si un fragmento requiere corrección antes de invocar el decoder, reduciendo latencia y falsos positivos. Está pensado para integrarse en pipelines de preprocesado de texto turco, sistemas de atención al cliente y aplicaciones web sin dependencias de servidor.

Su relevancia actual reside en la combinación de tamaño reducido, licencia MIT limpia y resultados competitivos en corrección de turco, un idioma con morfología aglutinante compleja que los correctores genéricos multilingües suelen manejar mal. El modelo se entrenó sobre 3,59 millones de frases limpias de FineWeb-2 (tur_Latn) con corrupción sintética dinámica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq asimétrico a nivel de carácter (6 capas encoder / 3 capas decoder, d_model=384, 6 cabezas, RoPE, RMSNorm, SwiGLU) |
| Parámetros totales | 17,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | max_src_tokens=360 (encoder); decoder hasta len(src_ids)+24 pasos |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, int8) |

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq asimétrico a nivel de carácter con 6 capas en el encoder y 3 en el decoder, dimensión de modelo 384, 6 cabezas de atención, embeddings rotatorios (RoPE), normalización RMSNorm y activación SwiGLU. El vocabulario es de 320 tokens con fallback a bytes UTF-8 combinado con caracteres turcos, y los embeddings están atados entre entrada y salida. La innovación principal es la compuerta de limpieza (edit_head) en el encoder: produce una probabilidad de edición (edit_prob) y, si cae por debajo del umbral tau, el fragmento se devuelve sin cambios sin ejecutar el decoder. Esto permite un modo "cautious" (tau=0.25) con cero falsos cortes de palabra en texto limpio.

El entrenamiento utilizó 3,59 millones de frases turcas limpias muestreadas de FineWeb-2 (subconjunto tur_Latn, licencia ODC-By 1.0), corrompidas dinámicamente con errores sintéticos que cubren diacríticos, deslizamientos de teclado, caídas vocálicas, unión y separación de palabras, partículas de/da/ki/mi, errores canónicos y morfología aglutinante (asimilación, suavización, armonía vocálica, sufijos con apóstrofo, contracciones coloquiales). No se usaron datos privados ni de clientes. El modelo no está diseñado para reescritura gramatical completa, sino para corrección ortográfica, diacrítica, morfológica y de límites de palabra.

## Capacidades

- Corrección de diacríticos turcos ausentes (cok → çok, Turkiyede → Türkiye'de).
- Corrección de palabras unidas o separadas (birş ey → bir şey, herşey → her şey, bölge de → bölgede).
- Resolución de morfología aglutinante: asimilación (sınıfda → sınıfta), suavización (kitapı → kitabı), caída y estrechamiento vocálico (burunu → burnu, anlayorum → anlıyorum).
- Manejo de sufijos con apóstrofo (2025te → 2025'te) y contracciones del habla coloquial (yapıcam → yapacağım, bilmiyom → bilmiyorum).
- Corrección de errores ortográficos comunes (şöför → şoför, süpriz → sürpriz).
- Reconstrucción de errores graves de tecleo (merhba nslsn → merhaba nasılsın).
- Distinción de clíticos (bende geliyorum → ben de geliyorum frente a Kitap bende sin cambios).
- Compuerta de limpieza que evita modificaciones innecesarias en texto correcto.
- Ejecución en navegador (WASM/WebGPU) y CPU sin dependencias de diccionario.
- No soporta tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Preprocesado de corpus turcos: normalizar texto extraído de redes sociales o foros antes de alimentar pipelines de NLP, corrigiendo diacríticos y límites de palabra con la compuerta de limpieza activada para no alterar texto ya correcto.
- Atención al cliente automatizada: normalizar mensajes de usuarios en turco coloquial (yapıcam, bilmiyom, glmdi) antes de pasarlos a un clasificador de intenciones o a un sistema de respuesta, mejorando la coincidencia con intenciones canónicas.
- Corrección en formularios web: integrar el bundle ONNX en el navegador mediante onnxruntime-web para sugerir correcciones en tiempo real mientras el usuario escribe, con latencia de 5-15 ms cuando la compuerta de limpieza omite el decoder.
- Limpieza de reseñas y opiniones: procesar reseñas reales de productos con errores de tecleo y morfología para análisis de sentimiento, usando el modo completo (tau=0.00) que alcanza F0.5 de 71,73 en el track reviews-real.
- Normalización de transcripciones de call center: corregir texto procedente de ASR turco que carece de diacríticos y presenta palabras unidas, con F0.5 de 96,07 en el track call-center y cero falsos cortes.
- Enriquecimiento de datasets de entrenamiento: aplicar el modelo como paso de limpieza sobre corpus turcos de bajo recursos antes de usarlos para entrenar otros modelos, sin dependencias de diccionarios externos.
- Herramienta de escritorio o extensión de navegador: empaquetar el modelo ONNX de 19,28 MB en una extensión que corrija texto turco localmente sin enviar datos a servidores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto sellado ekremcet/turkish-autocorrect-bench (1.558 ítems):

| Track / Métrica | Full (tau=0.00) | Cautious (tau=0.25) |
|---|---:|---:|
| F0.5 medio (tracks con error) | 89,33 | 87,21 |
| clean: palabras rotas / 10k | 2,35 | 0,00 |
| clean-tricky: palabras rotas / 10k | 0,00 | 0,00 |
| no-turkish-letters F0.5 | 98,97 | 98,97 |
| call-center F0.5 | 96,07 | 96,07 |
| misspellings F0.5 | 91,84 | 84,03 |
| typing-slips F0.5 | 90,48 | 90,23 |
| joined-split F0.5 | 86,90 | 83,33 |
| reviews-real F0.5 | 71,73 | 70,61 |

Resultados en la suite de morfología aglutinante turca (100 ítems, 8 tracks):

| Track | Full (tau=0.00) | Palabras rotas / 10k |
|---|---:|---:|
| F0.5 medio de morfología | 89,46 | 0,00 |
| apostrophe-suffix | 100,00 | 0,00 |
| assimilation | 95,59 | 0,00 |
| spoken-verbs | 91,84 | 0,00 |
| softening | 89,55 | 0,00 |
| clitic-contrast | 85,94 | 0,00 |
| vowel-drop-narrow | 83,33 | 0,00 |
| suffix-harmony-split | 80,00 | 0,00 |
| clean-morph-traps | 100% exacto | 0,00 |

Rendimiento de inferencia declarado: aproximadamente 60 ms por frase en CPU, 5-15 ms cuando la compuerta de limpieza omite el decoder, y 1,37 ms por ítem en modo batched sobre GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB; el bundle int8 completo ocupa 19,28 MB en disco.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo está pensado para CPU y navegador. En GPU se reporta 1,37 ms/ítem en modo batched.
- Cabe en cualquier GPU de consumo, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (WASM/WebGPU), y cualquier runtime compatible con ONNX opset 17.
- Latencia: ~60 ms/frase en CPU; 5-15 ms cuando la compuerta de limpieza evita el decoder.
- Throughput: 1,37 ms/ítem en GPU en modo batched (dato de la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyFix Turkish | 17,8 M | 360 tokens (encoder) | Seq2seq carácter, turco específico | MIT | ONNX en Hugging Face |
| Correctores ortográficos multilingües genéricos | no disponible | no disponible | Basados en diccionario o reglas | variable | variable |
| Modelos de corrección neuronal de mayor tamaño | no disponible | no disponible | Seq2seq token-level | variable | variable |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta turco; no está entrenado para otros idiomas.
- No realiza reescritura gramatical completa ni corrección de estilo; se limita a ortografía, diacríticos, morfología y límites de palabra.
- El track reviews-real muestra el rendimiento más bajo (F0.5 de 71,73 en modo full) y 6,7 palabras rotas por 10k, lo que indica mayor dificultad en texto real ruidoso.
- El modo full (tau=0.00) produce 2,35 palabras rotas por 10k en texto limpio; para producción sobre texto ya correcto conviene el modo cautious (tau=0.25) con 0,00.
- Riesgo de alucinación inherente a modelos seq2seq: puede generar correcciones plausibles pero incorrectas en entradas ambiguas o muy degradadas.
- La ventana del encoder está limitada a 360 tokens; textos más largos deben fragmentarse.
- Licencia MIT permite uso comercial sin restricciones adicionales, pero no se ofrece garantía alguna.
- No soporta tool calling, agentes, visión ni audio.
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/tinyfix-turkish
- Dataset de benchmarks: ekremcet/turkish-autocorrect-bench (referenciado en la model card)
- Dataset de entrenamiento: HuggingFaceFW/fineweb-2 (subconjunto tur_Latn, ODC-By 1.0)
