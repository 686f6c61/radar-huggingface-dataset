# ekremcet/tinyfix-turkish

## Resumen

TinyFix Turkish es un modelo de autocorrección ortográfica para turco desarrollado por el usuario ekremcet. Se trata de un Seq2Seq Transformer asimétrico que opera a nivel de carácter, con 17,8 millones de parámetros, y que resuelve la corrección de texto turco sin depender de diccionarios externos ni de reglas regex: toda la lógica reside en los pesos neuronales. El modelo se distribuye como dos grafos ONNX cuantizados a int8 que suman 19,28 MB, lo que permite ejecutarlo tanto en CPU como en navegador mediante onnxruntime-web.

La relevancia del modelo radica en su enfoque end-to-end para una lengua aglutinante como el turco, donde la morfología (armonía vocálica, asimilación, suavización consonántica, clíticos) complica enormemente los correctores basados en reglas. TinyFix maneja estas transformaciones de forma aprendida y añade una compuerta de limpieza en el encoder (`edit_head`) que decide si un fragmento necesita corrección antes de invocar el decoder, lo que reduce latencia y falsos positivos.

El modelo se entrenó sobre 3,59 millones de frases turcas limpias muestreadas de FineWeb-2, con corrupción sintética dinámica. Su licencia MIT y su reducido tamaño lo hacen adecuado para integrarse en aplicaciones de escritura, teclados móviles o sistemas de atención al cliente en turco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Seq2Seq Transformer asimétrico a nivel de carácter (6 capas encoder / 3 capas decoder, d_model=384, 6 cabezas, RoPE, RMSNorm, SwiGLU) |
| Parámetros totales | 17,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 360 tokens de entrada (`max_src_tokens=360`); salida hasta `len(src_ids) + 24` pasos |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17): `encoder_int8.onnx` y `decoder_step_int8.onnx` |

## Arquitectura y entrenamiento

TinyFix Turkish emplea un Transformer Seq2Seq asimétrico que procesa texto a nivel de carácter. El encoder tiene 6 capas y el decoder 3, con dimensión de modelo 384 y 6 cabezas de atención. Incorpora RoPE para la codificación posicional, RMSNorm y SwiGLU en las capas feed-forward. El vocabulario está atado (tied) y consta de 320 tokens, combinando bytes UTF-8 con fallback y caracteres turcos específicos. Una innovación destacable es la compuerta de limpieza (`edit_head`) en el encoder: produce una probabilidad `edit_prob` y, si esta queda por debajo de un umbral `tau`, el fragmento se devuelve sin cambios sin ejecutar el decoder, lo que ahorra cómputo en texto ya correcto.

El entrenamiento se realizó sobre 3,59 millones de frases turcas limpias muestreadas de FineWeb-2 (subconjunto `tur_Latn`, licencia ODC-By 1.0). Sobre esas frases se aplicó corrupción sintética dinámica con múltiples tipos de error: pérdida de diacríticos, deslizamientos de teclado, caída de vocales, unión y separación incorrecta de palabras, confusión de clíticos (`de/da/ki/mi`) y errores ortográficos canónicos. No se menciona en la información disponible el uso de RLHF ni DPO. La decodificación es greedy (argmax) hasta `EOS_ID=2`, con caché KV explícita para self-attention y cross-attention precomputada.

## Capacidades

- Corrección ortográfica a nivel de carácter en turco, incluyendo errores graves de tecleo (`merhba nslsn` → `merhaba nasılsın`).
- Restauración de diacríticos turcos (`Cok guzel bir gun` → `Çok güzel bir gün`).
- Corrección de palabras unidas o separadas incorrectamente (`birş ey` → `bir şey`, `herşey` → `her şey`).
- Manejo de morfología aglutinante turca: asimilación consonántica (`sınıfda` → `sınıfta`), suavización (`kitapı` → `kitabı`), caída de vocal (`burunu` → `burnu`), verbos coloquiales (`yapıcam` → `yapacağım`).
- Distinción del clítico `de/da` separado frente al locativo (`bende geliyorum` → `ben de geliyorum`, pero `Kitap bende` se mantiene).
- Corrección de apóstrofos y sufijos en nombres propios y fechas (`Turkiyede` → `Türkiye'de`, `2025te` → `2025'te`).
- Modo cauteloso (`cautious`, `tau=0.25`) que evita romper palabras correctas, con 0,00 palabras rotas por 10k en texto limpio.
- Ejecución en navegador (WASM/WebGPU) y en CPU mediante onnxruntime.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Corrección en teclados móviles y aplicaciones de escritura: el modelo cabe en 19,28 MB y corre en el navegador con onnxruntime-web, por lo que puede integrarse en un editor de texto o teclado para corregir en tiempo real mientras el usuario escribe en turco, con latencia de 5-15 ms cuando la compuerta de limpieza evita el decoder.
- Preprocesado de reseñas y comentarios de usuarios: las reseñas reales turcas suelen contener errores de tecleo y diacríticos ausentes; TinyFix puede normalizar el texto antes de pasarlo a un analizador de sentimiento o a un sistema de búsqueda, mejorando la coincidencia léxica.
- Limpieza de transcripciones de call center: el modelo obtiene F0.5 de 96,07 en la pista `call-center` del benchmark del autor, por lo que es adecuado para normalizar transcripciones de atención telefónica antes de su almacenamiento o análisis.
- Normalización de formularios y entradas de usuario: corrección de campos de texto libre en aplicaciones turcas (direcciones, nombres, descripciones) para reducir duplicados y mejorar la calidad de los datos antes de insertarlos en bases de datos.
- Preprocesado para pipelines de NLP en turco: al ser un modelo pequeño y determinista, puede colocarse como etapa previa a modelos mayores (LLMs, clasificadores) para reducir el ruido ortográfico y mejorar la tokenización, especialmente en textos informales de redes sociales.
- Corrección de subtítulos y transcripciones automáticas: las salidas de ASR en turco suelen perder diacríticos y unir palabras; TinyFix restaura `ç/ğ/ı/ö/ş/ü` y separa palabras unidas, lo que mejora la legibilidad de subtítulos generados automáticamente.
- Herramienta de accesibilidad para hablantes de turco con dificultades de escritura: el modo cauteloso con 0,00 palabras rotas por 10k en texto limpio permite ofrecer sugerencias sin degradar texto ya correcto.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark `ekremcet/turkish-autocorrect-bench` (1.558 ítems):

| Pista / métrica | Full (tau=0,00) | Cautious (tau=0,25) |
|---|---:|---:|
| F0.5 medio (pistas con error) | 89,33 | 87,21 |
| `clean` palabras rotas / 10k | 2,35 | 0,00 |
| `clean-tricky` palabras rotas / 10k | 0,00 | 0,00 |
| `no-turkish-letters` F0.5 | 98,97 | 98,97 |
| `call-center` F0.5 | 96,07 | 96,07 |
| `misspellings` F0.5 | 91,84 | 84,03 |
| `typing-slips` F0.5 | 90,48 | 90,23 |
| `joined-split` F0.5 | 86,90 | 83,33 |
| `reviews-real` F0.5 | 71,73 | 70,61 |

Resultados en la suite de morfología aglutinante turca (100 ítems, 8 pistas):

| Pista | Full (tau=0,00) | Palabras rotas / 10k |
|---|---:|---:|
| F0.5 medio de morfología | 89,46 | 0,00 |
| `apostrophe-suffix` | 100,00 | 0,00 |
| `assimilation` | 95,59 | 0,00 |
| `spoken-verbs` | 91,84 | 0,00 |
| `softening` | 89,55 | 0,00 |
| `clitic-contrast` | 85,94 | 0,00 |
| `vowel-drop-narrow` | 83,33 | 0,00 |
| `suffix-harmony-split` | 80,00 | 0,00 |
| `clean-morph-traps` | 100% exacto | 0,00 |

Rendimiento de inferencia declarado: ~60 ms por frase en CPU, ~5-15 ms cuando la compuerta de limpieza omite el decoder, y 1,37 ms por ítem en modo batched sobre GPU.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el bundle int8 completo ocupa 19,28 MB en disco y los grafos ONNX son de 12,26 MB (encoder) y 7,02 MB (decoder).
- GPU recomendadas: cualquier GPU moderna sirve; el autor reporta 1,37 ms por ítem en modo batched sobre GPU, sin especificar modelo de GPU.
- Cabe en cualquier GPU de consumo e incluso en CPU y navegador; no requiere GPU dedicada.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (WASM/WebGPU), y el wrapper `tinyfix_tr.TinyFixTR` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~60 ms por frase en CPU, ~5-15 ms con la compuerta de limpieza activa, 1,37 ms por ítem en GPU con batching.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de autocorrección turca en la información proporcionada. Los correctores ortográficos tradicionales basados en diccionario y reglas (por ejemplo, herramientas de Hunspell con diccionario turco) no son modelos neuronales y no se han evaluado en el mismo benchmark en la información disponible. Se indica "no disponible" para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo solo soporta turco; no se ha entrenado ni evaluado en otros idiomas.
- El rendimiento en reseñas reales es notablemente inferior al resto de pistas (`reviews-real` F0.5 de 71,73 en modo full), lo que indica que el texto informal y ruidoso sigue siendo un punto débil.
- El modo full rompe 2,35 palabras por 10k en texto limpio general y 6,7 por 10k en reseñas reales; para producción con texto ya correcto conviene usar el modo cauteloso.
- El modo cauteloso reduce la cobertura en algunas pistas (`misspellings` baja de 91,84 a 84,03; `joined-split` de 86,90 a 83,33).
- No se han publicado datos sobre sesgos demográficos o dialectales; el entrenamiento se basa en FineWeb-2, que puede infrarrepresentar variedades del turco distintas de la estándar.
- Riesgo de alucinación: al ser un modelo generativo a nivel de carácter, podría introducir cambios no deseados en nombres propios, extranjerismos o jerga no vista en entrenamiento; el modo cauteloso mitiga parcialmente este riesgo.
- La longitud de entrada está limitada a 360 tokens de carácter por fragmento, por lo que textos largos deben dividirse en trozos.
- Licencia MIT: permite uso comercial sin restricciones, pero se recomienda verificar la procedencia de los datos de entrenamiento (FineWeb-2, ODC-By 1.0) si se redistribuye el modelo.
- No dispone de soporte de tool calling, agentes ni multimodalidad; es exclusivamente un corrector de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/tinyfix-turkish
- Demo en navegador: https://ekrcet.com/autocorrect/
- Benchmark del autor: https://huggingface.co/datasets/ekremcet/turkish-autocorrect-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
