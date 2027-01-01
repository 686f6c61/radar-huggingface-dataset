# danielng01/bgmtts3-fast-quantized

## Resumen

`bgmtts3-fast-quantized` es un conjunto experimental de cuantizaciones de bajo bit de `monydochev/bgmtts3-fast`, un modelo de síntesis de voz (text-to-speech) en búlgaro. El autor, `danielng01`, publica 15 configuraciones en ONNX que cubren cinco precisiones (Q2, Q3, Q4, Q6 y Q8) y tres variantes de gestión del modelo de predicción de acento (stress): completa (sin sufijo), original (`_O`) y selectiva (`_S`). El objetivo declarado es hacer viable la síntesis de voz en búlgaro en equipos de gama baja, móviles y dispositivos con recursos limitados.

La relevancia práctica está en el tamaño y la portabilidad: la configuración más pequeña completa ocupa 28,81 MB (Q2), lo que supone una reducción del 62,58 % frente al lanzamiento FP16 (~77 MB) y una compresión de 2,67x. Todas las variantes son cuantizaciones weight-only de precisión mixta, no modelos en los que cada tensor u operación use el ancho de bit nominal. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución, y el formato es ONNX con librería `onnx`, orientado a inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline text-to-speech; componentes de texto, sonido y predicción de acento) |
| Parametros totales | No disponible (tamaños de almacenamiento: de 28,81 MB en Q2 a 51,87 MB en Q8_O/Q8_S) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Weight-only, simétrica, de precisión mixta: Q8 (8 bits), Q6 (6 bits), Q4 (4 bits), Q3 (3 bits), Q2 (2 bits) |
| Idiomas soportados | Búlgaro (bg) e inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (modelos cuantizados; repo de 1,1 GB con 15 configuraciones y muestras de audio) |

## Arquitectura y entrenamiento

El modelo base es `monydochev/bgmtts3-fast`, un sistema de texto a voz para búlgaro. La model card no detalla la arquitectura interna del modelo base (transformer, difusión o híbrido), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se empleó RLHF o DPO. Tampoco se indica la longitud de contexto, concepto que en TTS suele corresponder a la longitud máxima de texto de entrada y que aquí no está documentado.

Lo que sí se documenta es el proceso de cuantización. Los modelos ONNX se dividen en tres componentes: texto, sonido y predicción de acento (stress). La cuantización de texto y sonido sigue la estrategia de selección de tensores Q8 del autor original, apuntando a 42 tensores de texto y 41 de sonido. Las tres variantes de sufijo difieren únicamente en el modelo de stress: la variante sin sufijo lo comprime de forma más agresiva, `_O` conserva el modelo de stress original sin modificar y `_S` (SMART) recuantiza únicamente pesos seleccionados (27 tensores INT8 en las variantes de menor bit) y preserva el resto. La model card advierte que los tamaños idénticos por componente entre sufijos no implican identidad byte a byte.

## Capacidades

- Síntesis de voz (text-to-speech) en búlgaro a partir de texto, con inglés listado como idioma soportado.
- Predicción de acento léxico mediante un componente dedicado (stress model), cuya compresión puede ajustarse de forma independiente.
- Inferencia en CPU y en dispositivos de recursos limitados gracias al formato ONNX y a las cuantizaciones de 2 a 8 bits.
- Selección de voz: la model card menciona la voz `man3` en los benchmarks, lo que indica soporte de al menos una voz identificada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura de contenido en dispositivos móviles sin conexión: la variante Q2 (28,81 MB) cabe en el almacenamiento y la memoria de un móvil de gama baja; se usaría para leer notificaciones, artículos o mensajes en búlgaro con un runtime ONNX en CPU.
- Asistentes de voz embebidos en Raspberry Pi o placas similares: las variantes Q4 y Q6 (32 a 45 MB) permiten síntesis local sin depender de la nube, adecuada para domótica o kioscos.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla en búlgaro, donde el tamaño reducido permite distribuir el modelo junto con la aplicación.
- Sistemas de anuncios en transporte público o comercios: generación de avisos pregrabados o dinámicos en búlgaro en hardware barato; la variante Q8, con RTF de 0,732, es la que genera más rápido que tiempo real en el benchmark del autor.
- Pruebas de concepto de TTS en investigación: las 15 configuraciones permiten estudiar la curva de degradación calidad/tamaño entre Q8 y Q2 sin salir del ecosistema ONNX.
- Aplicaciones de doblaje o audiolibros en búlgaro con presupuesto de cómputo limitado: las variantes `_O` y `_S` permiten mantener la calidad del predictor de acento (crítico para la inteligibilidad en búlgaro) mientras se reduce el tamaño de los modelos de texto y sonido.

## Benchmarks y rendimiento

La model card publica un benchmark de inferencia propio (misma frase y voz `man3`, frase en búlgaro "Здравейте, аз съм български изкуствен интелект."). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Modelo | Tiempo de generación | Duración del audio | RTF | Tamaño WAV |
|---|---:|---:|---:|---:|
| original-fp16 | 3,937 s | 3,628 s | 1,085 | 170,11 KiB |
| original-q8 | 3,632 s | 3,628 s | 1,001 | 170,11 KiB |
| Q8 | 2,656 s | 3,628 s | 0,732 | 170,11 KiB |
| Q8_O | 2,852 s | 3,628 s | 0,786 | 170,11 KiB |
| Q8_S | 2,829 s | 3,628 s | 0,780 | 170,11 KiB |
| Q6 | 11,095 s | 3,618 s | 3,067 | 169,64 KiB |
| Q6_O | 7,886 s | 3,618 s | 2,180 | 169,64 KiB |
| Q6_S | 9,547 s | 3,618 s | 2,639 | 169,64 KiB |
| Q4 | 9,715 s | 3,606 s | 2,694 | 169,07 KiB |
| Q4_O | 8,640 s | 3,606 s | 2,396 | 169,07 KiB |
| Q4_S | 8,576 s | 3,606 s | 2,378 | 169,07 KiB |
| Q3 | 8,244 s | 3,775 s | 2,184 | 176,98 KiB |
| Q3_O | 8,905 s | 3,689 s | 2,414 | 172,98 KiB |
| Q3_S | 8,510 s | 3,775 s | 2,254 | 176,98 KiB |
| Q2 | 8,641 s | 2,378 s | 3,634 | 111,51 KiB |
| Q2_O | 6,811 s | 2,389 s | 2,851 | 112,01 KiB |
| Q2_S | 7,939 s | 2,378 s | 3,339 | 111,51 KiB |

El RTF (real-time factor) es el tiempo de generación dividido por la duración del audio; valores por debajo de 1 indican generación más rápida que en tiempo real. Según el autor, Q8 es aproximadamente 1,48x más rápido que el FP16 original en esta ejecución (3,937 / 2,656). Un dato clave: las variantes de menor bit no son necesariamente más rápidas, porque los pesos empaquetados pueden exigir operaciones de reconstrucción adicionales. Además, las variantes Q2 generan audio sustancialmente más corto que el original (2,378 s frente a 3,628 s), lo que el autor señala como señal de alarma.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; como referencia, el peso en disco de cada configuración va de 28,81 MB (Q2) a 51,87 MB (Q8_O/Q8_S), más el overhead del runtime ONNX y del grafo.
- GPU recomendadas: no disponibles; el modelo está orientado a CPU (`cpu` y `edge` en los tags) y no se documenta uso en GPU.
- Cabe en GPU de consumo y en dispositivos embebidos: por tamaño (menos de 60 MB de pesos), cualquier configuración cabe en prácticamente cualquier dispositivo, incluidos móviles y placas de bajo coste; no se especifican requisitos mínimos de CPU.
- Opciones de despliegue: ONNX Runtime (despliegue nativo para el formato publicado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: en el hardware de prueba del autor (no especificado), Q8 alcanza RTF 0,732 y las variantes Q2–Q6 quedan por encima de 2 en RTF, es decir, más lentas que tiempo real en esa ejecución concreta.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Formato | Licencia | RTF (benchmark del autor) |
|---|---|---|---|---|---|
| bgmtts3-fast-quantized Q8 | 50,54 MB | bg, en | ONNX cuantizado | CC-BY-4.0 | 0,732 |
| bgmtts3-fast-quantized Q2 | 28,81 MB | bg, en | ONNX cuantizado | CC-BY-4.0 | 3,634 |
| bgmtts3-fast (original FP16) | ~77 MB | bg (según modelo base) | original del autor | no disponible en esta ficha | 1,085 |
| bgmtts3-fast (original Q8) | ~51 MB | bg (según modelo base) | Q8 original | no disponible en esta ficha | 1,001 |

No se dispone de información sobre otros modelos TTS en búlgaro comparables en la documentación proporcionada; la comparativa se limita al modelo base y sus propias variantes cuantizadas.

## Limitaciones y advertencias

- Son cuantizaciones experimentales: el propio autor las etiqueta como tales y publica 15 configuraciones en lugar de una versión estable.
- Degradación de calidad en bits bajos: las variantes Q2 producen audio mucho más corto que el original (2,378 s frente a 3,628 s para la misma frase), lo que indica pérdida de contenido; el autor lo describe como señal de alarma.
- Menor bit no implica mayor velocidad: Q6, Q4, Q3 y Q2 son entre 2 y 3,6 veces más lentas que tiempo real en el benchmark, frente a Q8, que es más rápida que tiempo real.
- Las cuantizaciones son weight-only de precisión mixta: escalas, metadatos del grafo y tensores sin cuantizar contribuyen al tamaño total, por lo que el bit nominal no describe todos los tensores.
- Riesgo de alucinación y errores de pronunciación: no se documentan evaluaciones formales de inteligibilidad (MOS, WER) ni de sesgos; la predicción de acento es un componente crítico y su compresión agresiva puede afectar la pronunciación.
- Idiomas: el modelo está orientado al búlgaro; el inglés aparece en los tags, pero no se documenta la calidad en inglés.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución al autor original y al cuantizador; conviene revisar las condiciones del modelo base `monydochev/bgmtts3-fast`.
- Repositorio recién creado (29-12-2026) con 0 descargas y 3 likes: no hay evidencia de comunidad ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/danielng01/bgmtts3-fast-quantized
- Modelo base: https://huggingface.co/monydochev/bgmtts3-fast
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
