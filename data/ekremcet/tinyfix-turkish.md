# ekremcet/tinyfix-turkish

## Resumen

TinyFix Turkish es un modelo compacto de corrección ortográfica y tipográfica para turco, desarrollado por el usuario ekremcet y publicado bajo licencia MIT. Se trata de un transformer seq2seq a nivel de carácter con arquitectura asimétrica (6 capas de encoder y 3 de decoder), 17,8 millones de parámetros y un vocabulario de 320 tokens que combina caracteres turcos con fallback a bytes UTF-8. Su propuesta diferencial es prescindir por completo de diccionarios externos y reglas regex: toda la corrección es neuronal, lo que simplifica el despliegue y elimina dependencias de terceros.

El modelo aborda un problema específico y bien delimitado: la corrección de errores en turco derivados de la morfología aglutinante del idioma (armonía vocálica, asimilación consonántica, suavización de consonantes, clíticos como de/da), además de erratas de tecleo, diacríticos ausentes y palabras unidas o separadas indebidamente. Se distribuye como un bundle ONNX int8 de 19,28 MB (encoder de 12,26 MB y decoder de 7,02 MB) que puede ejecutarse tanto en Python con onnxruntime como en navegador mediante onnxruntime-web con WASM o WebGPU.

Su relevancia actual reside en la combinación de tamaño reducido, latencia baja (unos 60 ms por frase en CPU y 1,37 ms por ítem en GPU con batching) y una puerta de limpieza en el encoder (edit_head) que permite omitir la decodificación cuando el texto ya es correcto. Esa puerta reduce el coste computacional y, en modo cautious, elimina por completo los falsos cortes de palabra en los conjuntos de evaluación publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq asimétrico a nivel de carácter (6 capas encoder / 3 capas decoder, d_model=384, 6 cabezas, RoPE, RMSNorm, SwiGLU, vocabulario de 320 tokens con fallback a bytes UTF-8) |
| Parámetros totales | 17,8 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 360 tokens de entrada (max_src_tokens); decodificación hasta len(src_ids) + 24 pasos |
| Tipos de cuantización | INT8 (ONNX); pesos originales no distribuidos en el repo |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17): encoder_int8.onnx y decoder_step_int8.onnx |

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq a nivel de carácter con encoder asimétrico: seis capas en el encoder y tres en el decoder, dimensión de modelo 384, seis cabezas de atención, embeddings rotatorios (RoPE), normalización RMSNorm y activación SwiGLU. El vocabulario, de 320 tokens, está atado (tied) entre entrada y salida y combina caracteres turcos con un esquema de fallback a bytes UTF-8, lo que permite representar cualquier entrada sin tokens desconocidos. El encoder incorpora una puerta de limpieza (edit_head) que emite una probabilidad de edición; si esa probabilidad queda por debajo del umbral tau, el fragmento se devuelve sin cambios y se evita ejecutar el decoder.

El entrenamiento se realizó sobre 3,59 millones de frases limpias en turco muestreadas de FineWeb-2 (subconjunto tur_Latn, licencia ODC-By 1.0), a las que se aplicó corrupción sintética dinámica y multi-error que cubre diacríticos, erratas de teclado, caída de vocales, palabras unidas o separadas y clíticos de/da/ki/mi, entre otros fenómenos. La model card no detalla si hubo fases de RLHF o DPO ni el número total de tokens de entrenamiento. La innovación técnica destacable es la citada puerta de limpieza junto con el uso de caché KV explícita (self-KV y cross-attention KV precomputada) en los grafos ONNX, que habilita decodificación paso a paso eficiente en entornos sin framework de deep learning.

## Capacidades

- Corrección ortográfica y tipográfica en turco a nivel de carácter, sin diccionario ni reglas.
- Restauración de diacríticos turcos (ç, ğ, ı, ö, ş, ü) en texto escrito sin ellos.
- Corrección de erratas de tecleo y transposiciones.
- Resolución de palabras unidas o separadas indebidamente.
- Corrección morfológica específica del turco: armonía vocálica, asimilación consonántica, suavización de consonantes, caída de vocales y formas verbales coloquiales.
- Distinción del clítico de/da separado frente al sufijo locativo (bende frente a ben de).
- Manejo de apóstrofos y sufijos en nombres propios y cifras (Turkiyede → Türkiye'de, 2025te → 2025'te).
- Modo cautious con umbral tau=0.25 que prioriza no introducir cambios erróneos.
- Ejecución en navegador (WASM/WebGPU) y en CPU mediante onnxruntime.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Preprocesado de texto turco en pipelines de NLP: normalizar reseñas, comentarios y textos de usuario antes de indexarlos o pasarlos a un modelo mayor, corrigiendo diacríticos y erratas sin dependencias externas.
- Corrección en formularios web y aplicaciones móviles: integración vía onnxruntime-web para corregir la entrada del usuario en el propio navegador, con latencia de milisegundos y sin enviar datos a un servidor.
- Limpieza de corpus para entrenamiento: aplicar el modelo en modo cautious sobre grandes volúmenes de texto turco extraído de la web para reducir ruido ortográfico preservando el contenido original.
- Atención al cliente y chats: normalizar mensajes de usuarios con tecleo rápido o sin diacríticos (track call-center con F0.5 de 96,07) antes de pasarlos a un sistema de clasificación o a un agente conversacional.
- Corrección de transcripciones de voz: los sistemas ASR en turco suelen omitir diacríticos y unir palabras; el modelo restaura la forma canónica con una tasa de falsos cortes nula en modo cautious.
- Herramientas de escritura y editores: sugerencias de corrección en tiempo real en aplicaciones de texto turco, aprovechando la puerta de limpieza para no penalizar fragmentos ya correctos.
- Moderación y análisis de reseñas: normalizar opiniones de usuarios (track reviews-real) para mejorar la consistencia de clasificadores posteriores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto sellado ekremcet/turkish-autocorrect-bench (1.558 ítems):

| Track / métrica | Full (tau=0.00) | Cautious (tau=0.25) |
|---|---:|---:|
| F0.5 medio (tracks con error) | 89,33 | 87,21 |
| clean, palabras rotas / 10k | 2,35 | 0,00 |
| clean-tricky, palabras rotas / 10k | 0,00 | 0,00 |
| no-turkish-letters F0.5 | 98,97 | 98,97 |
| call-center F0.5 | 96,07 | 96,07 |
| misspellings F0.5 | 91,84 | 84,03 |
| typing-slips F0.5 | 90,48 | 90,23 |
| joined-split F0.5 | 86,90 | 83,33 |
| reviews-real F0.5 | 71,73 | 70,61 |

Resultados en la suite de morfología aglutinante turca (100 ítems, 8 tracks, modo full):

| Track | F0.5 | Palabras rotas / 10k |
|---|---:|---:|
| Media morfología | 89,46 | 0,00 |
| apostrophe-suffix | 100,00 | 0,00 |
| assimilation | 95,59 | 0,00 |
| spoken-verbs | 91,84 | 0,00 |
| softening | 89,55 | 0,00 |
| clitic-contrast | 85,94 | 0,00 |
| vowel-drop-narrow | 83,33 | 0,00 |
| suffix-harmony-split | 80,00 | 0,00 |
| clean-morph-traps | 100 % exacto | 0,00 |

No se han publicado comparaciones con otros modelos de corrección en turco en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en INT8 (bundle de 19,28 MB más estados de caché KV); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; en la model card se reportan 1,37 ms por ítem en GPU con batching, sin especificar el modelo de GPU empleado.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060 o superior, e incluso GPUs integradas).
- CPU: aproximadamente 60 ms por frase; 5-15 ms cuando la puerta de limpieza omite la decodificación.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (WASM/WebGPU) en navegador; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Throughput: no se publica una cifra agregada de tokens por segundo; solo las latencias por ítem citadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyFix Turkish | 17,8 M | 360 tokens | Seq2seq carácter, sin diccionario, ONNX int8 | MIT | Hugging Face |
| Corrección basada en diccionario (p. ej. hunspell/tr) | No aplica | No aplica | Léxico y reglas | Variable (GPL/LGPL habitualmente) | Amplia |
| Modelos seq2seq multilingües grandes (p. ej. mT5 small) | ~300 M | 512-1024 tokens | Seq2seq subword, fine-tuning necesario | Apache 2.0 (mT5) | Hugging Face |

No se dispone de resultados de benchmarks comparativos directos con alternativas en la información proporcionada. La comparativa se limita a características estructurales.

## Limitaciones y advertencias

- El modelo solo soporta turco; no debe aplicarse a otros idiomas.
- La ventana de entrada está limitada a 360 tokens; los textos más largos deben fragmentarse.
- El modo full puede introducir algún falso corte de palabra (2,35 por 10k en el conjunto clean); el modo cautious lo elimina a costa de corregir menos.
- El rendimiento cae en texto real de reseñas (F0.5 de 71,73), muy por debajo de los tracks sintéticos; conviene validar sobre datos propios antes de producción.
- Riesgo de alucinación morfológica: al ser un modelo generativo a nivel de carácter, puede producir formas verbales o sufijos plausibles pero incorrectos en contextos ambiguos.
- No se documentan sesgos específicos, pero al entrenarse sobre FineWeb-2 puede heredar sesgos de dominio y registro de ese corpus.
- Licencia MIT: permite uso comercial sin restricciones, aunque el corpus de entrenamiento (FineWeb-2, ODC-By 1.0) tiene sus propias condiciones de atribución.
- No incluye tool calling, agentes, visión ni otras capacidades más allá de la corrección; no debe presentarse como un modelo de propósito general.
- La model card no detalla el proceso de evaluación ni los conjuntos de validación más allá de las cifras publicadas; conviene tratarlas como referencia del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/turkish-autocorrect-bench
- Modelo en Hugging Face: https://huggingface.co/ekremcet/tinyfix-turkish
- Demo en navegador: https://ekrcet.com/autocorrect/
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
