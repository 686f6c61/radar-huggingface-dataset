# jcbutter/duet-ja-kana-kanji-9m

## Resumen

duet-ja-kana-kanji-9m es un modelo de conversion de lectura kana a kanji (kana-kanji conversion) disenado para teclados japoneses en dispositivo (on-device). Lo desarrolla jcbutter y esta destilado del modelo zenz-v3.2-small de Miwa-Keita. Su proposito es resolver la prediccion y conversion de texto en un IME japones: dada una lectura en katakana, el modelo genera la cadena en kanji correspondiente, incluyendo contexto previo para desambiguar lecturas homofonas.

Tecnicamente es un decoder estilo GPT-2 de 9 millones de parametros, con 4 capas, dimension oculta de 384, 6 cabezas de atencion y un vocabulario de 6.000 tokens. Utiliza el formato de prompt y el tokenizador de la familia zenz. Su relevancia actual radica en que ofrece una calidad superior a zenz-v3.2 x-small en tareas de conversion kana-kanji mientras se ejecuta en un teclado movil mediante ExecuTorch con cuantizacion int8.

El modelo se distribuye tanto como checkpoint fp32 (`9m-wide.pt`) como en formato int8 exportado a ExecuTorch/XNNPACK (`JapaneseConverter.pte`), pensado para su integracion directa en una aplicacion de teclado. La licencia es CC BY-SA 4.0 y el unico idioma soportado es el japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (4 capas, 384 de dimension, 6 cabezas) |
| Parametros totales | 9 millones (aproximado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (checkpoint) e int8 (modelo ExecuTorch/XNNPACK) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch state dict (`.pt`) y ExecuTorch (`.pte` + `.embedding`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo GPT-2 con 4 capas, dimension oculta de 384 y 6 cabezas de atencion, con un vocabulario de 6.000 tokens reutilizado de la familia zenz. Emplea el formato de prompt de zenz: un token especial de inicio (U+EE02), el contexto previo, un separador (U+EE00), la lectura en katakana, un separador de fin (U+EE01), la salida generada y el token de fin de secuencia `</s>` (id 3).

El entrenamiento se realizo mediante destilacion sucesiva en varias etapas (texto puro y destilacion con profesor parcial). El checkpoint `distill7` parte de `distill6` y se destila sobre una mezcla de 4 millones de filas que incluye pares kana-kanji, lecturas largas, texto general y publicaciones frescas de Bluesky. Tras `distill7`, la precision de tokens en validacion fue del 97,79%. El modelo int8 de la aplicacion se exporta desde el checkpoint fp32 resultante. Los datos de entrenamiento provienen de zenz-v2.5 (Wikipedia japonesa y Common Crawl via llm-jp-corpus-v3), pares kana-kanji de `oogasawa/fcitx5-slm-ime` y publicaciones de Bluesky recogidas sin identificadores de cuenta.

## Capacidades

- Conversion kana-kanji: transforma lecturas en katakana a texto con kanji, con soporte de contexto previo para desambiguacion.
- Prediccion de texto para IME: genera la cadena de salida completa tras el prompt de conversion.
- Razonamiento contextual limitado: usa el contexto previo para mejorar la precision, con ganancia medida concentrada en filas sin contexto.
- Ejecucion en dispositivo: el modelo int8 esta exportado a ExecuTorch/XNNPACK para inferencia local en movil.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue: no, solo japones.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Teclado japones en movil: el modelo int8 se integra en la aplicacion de teclado para convertir lecturas kana a kanji en tiempo real, con inferencia local en el dispositivo y sin conexion a red.
- Prediccion de texto en IME: aprovecha el contexto previo para desambiguar lecturas homofonas en frases compuestas, mejorando la exactitud en filas con contexto.
- Aplicaciones de escritura offline: al ejecutarse con ExecuTorch, permite conversion kana-kanji en dispositivos sin conectividad, util para entornos con red restringida.
- Prototipado de IME de bajo coste: el checkpoint fp32 de 9M se puede cargar con `Student(SIZES["9m-wide"])` para experimentar con variantes de prompt y tokenizador.
- Evaluacion de destilacion: sirve como caso de estudio de destilacion de un modelo profesor (zenz-v3.2-small) a un estudiante de 9M con cuantizacion int8.
- Investigacion en conversion kana-kanji: el modelo y sus conjuntos de evaluacion (Bluesky y AJIMEE-Bench) permiten comparar checkpoints con metricas de exactitud y CER.

## Benchmarks y rendimiento

Resultados con decodificacion greedy. Las puntuaciones de Bluesky usan el mismo conjunto de 5.000 filas reservadas para todos los sistemas listados. AJIMEE-Bench es un conjunto separado de 200 filas.

| Modelo | Conjunto de prueba | Filas | Exact | CER |
|---|---|---:|---:|---:|
| distill7 int8 (app) | Bluesky | 5.000 | 64,9% | 6,24% |
| distill6 int8 | Bluesky | 5.000 | 64,8% | 6,31% |
| distill5 int8 | Bluesky | 5.000 | 63,8% | 6,58% |
| Zenz v3.2 x-small standalone | Bluesky | 5.000 | 60,7% | 7,33% |
| distill7 int8 (app) | AJIMEE-Bench | 200 | 62,5% | 6,44% |
| distill6 int8 | AJIMEE-Bench | 200 | 61,5% | 5,92% |
| distill5 int8 | AJIMEE-Bench | 200 | 62,0% | 6,20% |

El intervalo de confianza bootstrap del 95% por cluster de publicacion para la ganancia de exactitud de distill7 sobre distill5 en Bluesky es de +0,36 a +1,92 puntos porcentuales en global. Por contexto, la ganancia es de +0,62 puntos (IC 95% −0,25 a +1,51); sin contexto es de +2,07 puntos (IC 95% +0,62 a +3,58). Estos resultados indican una ganancia global pequena concentrada en filas sin contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint fp32 de 9M ocupa aproximadamente 36 MB y el modelo int8 alrededor de 9 MB, mas la tabla de embeddings mapeada en memoria.
- GPU recomendadas: no requiere GPU dedicada; esta pensado para CPU movil mediante ExecuTorch/XNNPACK.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles sin GPU dedicada.
- Opciones de despliegue: ExecuTorch/XNNPACK (formato `.pte`), y carga directa del checkpoint fp32 con PyTorch usando `student.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact (Bluesky) | CER (Bluesky) | Licencia |
|---|---:|---|---:|---:|---|
| duet-ja-kana-kanji-9m (distill7 int8) | 9M | no disponible | 64,9% | 6,24% | CC BY-SA 4.0 |
| Zenz v3.2 x-small standalone | no disponible | no disponible | 60,7% | 7,33% | CC BY-SA 4.0 |
| Zenz v3.2 small (profesor) | no disponible | no disponible | no disponible | no disponible | CC BY-SA 4.0 |

La comparativa se limita al profesor y a la variante x-small de la familia zenz, que son las referencias incluidas en la informacion disponible. No se dispone de datos de otros modelos comparables de conversion kana-kanji.

## Limitaciones y advertencias

- Solo soporta japones; no es un modelo multilingue.
- Riesgo de alucinacion: puede generar kanji incorrectos para lecturas ambiguas, con una tasa de error de caracter (CER) de en torno al 6% en los conjuntos evaluados.
- La ganancia sobre checkpoints anteriores es pequena y concentrada en filas sin contexto; el propio autor advierte que los conjuntos fijos de evaluacion sirven para comparar checkpoints, no garantizan la precision a nivel de usuario.
- La licencia CC BY-SA 4.0 impone obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas; conviene revisar los terminos de las fuentes (zenz, Wikipedia, Common Crawl, Bluesky) antes de reutilizar.
- El modelo contiene pesos aprendidos y puede reproducir cadenas cortas de su texto de entrenamiento.
- Los autores de los modelos y datasets de origen no respaldan este modelo.
- No dispone de tool calling, agentes ni capacidades multimodales, por lo que no es adecuado para tareas generales de generacion de texto.
- La longitud de contexto no esta documentada, lo que limita su uso en conversaciones o textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/jcbutter/duet-ja-kana-kanji-9m
- Modelo base (profesor): https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf
- Modelo de origen de zenz: https://huggingface.co/ku-nlp/gpt2-small-japanese-char
- Dataset de pares kana-kanji: https://huggingface.co/datasets/oogasawa/fcitx5-slm-ime-training-data
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- AJIMEE-Bench (azooKey): no disponible como enlace directo en la informacion proporcionada
