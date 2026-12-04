# gabrione/pocket-tts-upb

## Resumen

UPB (Universal Phonetic Backbone) es un modelo de síntesis de voz (text-to-speech) de investigación desarrollado por el autor independiente gabrione. Se trata de un encoder de rasgos fonéticos de pequeño tamaño (0,89 M de parámetros, unos 3,6 MB) que sustituye la interfaz textual de un modelo TTS multilingüe basado en fonemas, manteniendo congelado el backbone acústico Mixed23 (gabrione/pocket-tts-phonemes-multilang, revisión v3-mixed23-n-14250). El encoder lee IPA como una secuencia de segmentos, describe cada segmento mediante rasgos articulatorios (punto de articulación, modo, sonoridad, altura, posterioridad, longitud) y escribe los embeddings que el backbone espera.

La pregunta de investigación es si los fonemas pueden alcanzarse mediante composición de rasgos en lugar de un símbolo aprendido por fonema, de modo que el conocimiento fonético se aprenda una vez y se reutilice entre idiomas. El modelo cubre 23 idiomas, entre ellos español, italiano, francés, alemán, inglés, neerlandés, portugués, polaco, checo, ruso, turco, estonio, hindi, coreano y varias lenguas africanas como suajili, amárico, zulú, yoruba, hausa, luganda, kinyarwanda, xhosa y shona.

Es relevante ahora porque demuestra empíricamente que un encoder de rasgos puede alcanzar fonemas nunca vistos durante su entrenamiento a un nivel cercano al del profesor (el backbone Mixed23 con su propio tokenizador), mientras que la misma red con rasgos barajados no lo consigue. Se distribuye como vista previa de investigación, no como un TTS universal terminado, y no añade capacidades acústicas nuevas al backbone: cambia cómo se direccionan las existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de rasgos fonéticos (red convolucional pequeña) sobre backbone acústico congelado Mixed23 |
| Parametros totales | 0,89 M (encoder); backbone no disponible en la información proporcionada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 23: it, es, fr, de, en, nl, pt, pl, cs, ru, tr, et, hi, ko, sw, am, zu, yo, ha, lg, rw, xh, sn |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (cpe_checkpoint.safetensors); configuración en cpe_config.json |

## Arquitectura y entrenamiento

El encoder UPB procesa IPA como una secuencia de segmentos y describe cada uno mediante un vector de rasgos articulatorios (punto de articulación, modo, sonoridad, altura, posterioridad, longitud, entre otros). Añade contexto mediante una red convolucional pequeña y una condicionamiento por idioma, y produce los embeddings que el backbone Mixed23 espera. Se ejecuta una vez por enunciado, antes de que empiece la generación; el bucle de decodificación del backbone no se modifica. El backbone acústico permanece congelado en la revisión v3-mixed23-n-14250.

El repositorio incluye varios encoders: upb-23 (23 idiomas, semilla de entrenamiento 1, recomendado), upb-23-seed2 (misma receta, semilla 2, para replicación), upb-7 (7 idiomas: de, es, fr, it, nl, pl, pt) y dos encoders de investigación con retención estricta (strict-holdout-factorized y strict-holdout-shuffled) entrenados sin ninguna fila que contenga ɡ, ɲ o ʒ ni variantes, para evidenciar la composición de fonemas. En la versión estricta quedan 2185 de 8718 filas de entrenamiento. No se especifican en la información proporcionada el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe a partir de texto o de IPA directa, con 23 idiomas cubiertos.
- Conversión de texto a IPA mediante libespeak-ng (script g2p_espeak.py).
- Composición de fonemas no vistos por el encoder a partir de sus rasgos articulatorios, con resultados cercanos al profesor en ɡ y ʒ y parciales en ɲ.
- Condicionamiento por idioma para desambiguar la realización fonética.
- Ejecución en CPU: el script de inferencia mínimo no requiere GPU.
- Comparación directa con el tokenizador propio del backbone mediante el flag --baseline.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo TTS, no un LLM.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Investigación en fonética computacional: permite estudiar si los rasgos articulatorios como representación intermedia generalizan mejor entre idiomas que los símbolos por fonema, comparando upb-23 con el baseline Mixed23 sobre el mismo IPA.
- Replicación de experimentos: los encoders upb-23-seed2 y los de research/ permiten reproducir los resultados de retención estricta y el control de rasgos barajados con hashes verificables en manifest.json.
- Síntesis para lenguas de bajos recursos: al cubrir idiomas como suajili, amárico, zulú, yoruba, hausa, luganda, kinyarwanda, xhosa y shona, sirve para generar voz en lenguas con pocos recursos simbólicos, apoyándose en la composición de rasgos.
- Evaluación de front-ends fonéticos: integrable en pipelines de investigación que necesiten comparar distintos encoders (upb-7 frente a upb-23) manteniendo el mismo backbone acústico.
- Prototipado de TTS con IPA directa: el flag --ipa permite sintetizar una transcripción fonética concreta sin pasar por G2P, útil para pruebas controladas de pronunciación.
- Docencia y experimentación en articulatoria: phonetics.py define los rasgos y permite inspeccionar cómo se codifica cada segmento, adecuado para demostraciones sobre rasgos distintivos.
- Verificación de integridad de modelos: el script rechaza un backbone cuyo hash de model.safetensors difiera de manifest.json, útil en entornos de investigación que requieran reproducibilidad estricta.

## Benchmarks y rendimiento

Los resultados son de generación libre evaluados por un reconocedor de fonemas cuya precisión sobre habla real se mide primero por idioma y fonema.

Retención (23 idiomas, 1310 enunciados por sistema):

| Sistema | Tasa de error de fonemas | Enunciados que nunca terminan |
|---|---|---|
| Mixed23 (profesor) | 0,349 | 1,4 % |
| upb-23 | 0,345 | 0,2 % |
| upb-23-seed2 | 0,344 | 0,4 % |

Composición de fonemas no vistos (retención estricta, una semilla):

| Fonema retenido | Mixed23 (profesor) | strict-holdout-factorized | strict-holdout-shuffled |
|---|---|---|---|
| ɡ | 0,82 | 0,80 | 0,07 |
| ɲ | 0,77 | 0,63 | 0,00 |
| ʒ | 0,89 | 0,88 | 0,01 |

En la primera versión de retención (solo segmentos exactos), el encoder de rasgos alcanzó 0,79/0,80 en ɡ, 0,59/0,59 en ɲ y 0,88/0,86 en ʒ (semillas 1/2), frente a 0,07/0,04, 0,05/0,07 y 0,41/0,41 del control con rasgos barajados. El resultado en ɲ depende de la semilla: tres semillas adicionales de la receta estricta alcanzaron 0,40 a 0,45 en ɲ y 0,86 a 0,92 en ʒ.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el encoder ocupa unos 3,6 MB y el script mínimo funciona en CPU.
- GPU recomendadas: no se especifican; al ejecutarse en CPU no requiere GPU dedicada.
- Cabe en cualquier GPU consumer e incluso en CPU, según la model card.
- Opciones de despliegue: script upb_tts.py con dependencias torch, safetensors, soundfile y huggingface_hub, más libespeak-ng para la ruta de texto; requiere clonar mynah-s2s (servicio de fonemas) y pocket-tts (probado en el commit 9c26eb0). No hay servidor, batching ni integración con motores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| UPB (este) | 0,89 M (encoder) | no disponible | 23 | cc-by-4.0 | Encoder de rasgos fonéticos sobre backbone congelado |
| Mixed23 (pocket-tts-phonemes-multilang) | no disponible | no disponible | 23 | no disponible en la información proporcionada | TTS por fonemas con tokenizador propio; profesor de UPB |
| upb-7 | 0,89 M (encoder) | no disponible | 7 | cc-by-4.0 | Primer encoder de inventario completo, subconjunto de idiomas |

No se dispone de datos de benchmarks de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una vista previa de investigación, no un TTS universal terminado; no añade capacidades acústicas al backbone.
- El resultado en ɲ es solo parcial (0,63 frente a 0,77 del profesor) y depende de la semilla de entrenamiento (0,40 a 0,45 en semillas adicionales).
- Un fonema no visto por el encoder no es desconocido para el backbone: Mixed23 ya produce ɡ, ɲ y ʒ, por lo que los resultados muestran acceso composicional, no capacidad acústica nueva.
- Las referencias de voz casi silenciosas producen salidas casi silenciosas o inestables; la referencia debe ser limpia, con volumen normal y contener habla en sus primeros 5 segundos.
- No hay servidor, batching ni integración con motores, por decisión del autor; UPB sigue cambiando.
- Riesgo de alucinación acústica y de pronunciación incorrecta en fonemas compuestos no validados fuera de los experimentos publicados.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero al ser un modelo de investigación conviene verificar la licencia del backbone Mixed23, no indicada en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- No se especifican sesgos conocidos ni limitaciones de contexto en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabrione/pocket-tts-upb
- Modelo base (backbone Mixed23): https://huggingface.co/gabrione/pocket-tts-phonemes-multilang
- Código de servicio de fonemas: https://github.com/mynah-org/mynah-s2s
- Repositorio pocket-tts: https://github.com/kyutai-labs/pocket-tts
