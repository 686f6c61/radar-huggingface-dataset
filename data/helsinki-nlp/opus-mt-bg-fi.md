# Helsinki-NLP/opus-mt-bg-fi

## Resumen

opus-mt-bg-fi es un modelo de traducción automática neuronal especializado en la dirección búlgaro (bg) a finés (fi), desarrollado por el grupo Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT. Forma parte de una colección masiva de modelos de traducción entrenados sobre datos paralelos del corpus OPUS, cubriendo cientos de pares de idiomas.

El modelo emplea una arquitectura transformer-align (encoder-decoder estándar con alineamiento de atención) con preprocesamiento basado en normalización y tokenización SentencePiece. Los pesos originales datan de enero de 2020 (opus-2020-01-08) y se publicaron en Hugging Face en marzo de 2022 bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia radica en ofrecer una solución ligera y de código abierto para un par de idiomas de bajos recursos (búlgaro-finés), donde los modelos multilingües grandes no siempre están optimizados y las API comerciales pueden ser costosas o limitadas. El repositorio ocupa 0,9 GB, un tamaño manejable para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos entrenados en fp32; convertible a fp16/int8 con herramientas estándar) |
| Idiomas soportados | búlgaro (bg) como origen, finés (fi) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (transformers), TensorFlow y Marian; pesos originales en opus-2020-01-08.zip |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-align, una variante del transformer original de encoder-decoder diseñada específicamente para traducción automática con atención alineada. El preprocesamiento combina normalización de texto con tokenización SentencePiece, lo que permite manejar de forma eficiente morfologías ricas como las del búlgaro y el finés, ambos idiomas con declinaciones complejas.

El entrenamiento se realizó sobre el dataset OPUS, una colección de corpus paralelos de dominio público y abierto. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia general a OPUS. Tampoco se documenta el uso de RLHF o DPO, lo cual es esperable dado que el modelo data de 2020, anterior a la adopción masiva de estas técnicas en modelos de traducción.

## Capacidades

- Traducción de texto de búlgaro a finés en una sola dirección.
- Generación de texto condicionada a la tarea translation (text2text-generation).
- Compatible con los endpoints de Hugging Face (endpoints_compatible).
- Soporte de inferencia en frameworks PyTorch, TensorFlow y Marian.
- No incluye capacidades de tool calling, razonamiento multi-paso ni agentes.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento (thinking).

## Casos de uso

- Traducción de documentación técnica búlgara a finés: el modelo puede procesar párrafos y bloques de texto en pipelines de localización, siendo adecuado por su licencia permisiva y su tamaño manejable (0,9 GB).
- Traducción de contenido web en tiempo real: integrado en servicios de traducción vía API o mediante Hugging Face Endpoints, permite traducir textos de usuario con baja latencia en comparación con modelos multilingües grandes.
- Localización de productos de software: útil para equipos que necesitan traducir cadenas de interfaz del búlgaro al finés dentro de flujos de CI/CD, aprovechando la licencia Apache 2.0 para uso comercial.
- Traducción de correos y comunicaciones empresariales: puede desplegarse en entornos privados con recursos limitados (GPU consumer) para traducir comunicaciones internas entre equipos búlgaros y finlandeses.
- Procesamiento de corpus paralelos para investigación: investigadores en lingüística computacional pueden usarlo para generar traducciones de referencia en estudios sobre pares de idiomas de bajos recursos.
- Sistemas de atención al cliente en centros de contacto: como capa de traducción entre agentes búlgaros y clientes fineses, aunque requiere validación humana por las limitaciones de calidad en dominios específicos.
- Traducción de artículos de noticias o contenido editorial: adecuado para plataformas de medios que necesitan adaptar contenidos búlgaros a audiencias finesas con coste cero en licencias.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bg.fi | 23.7 | 0.505 |

No se han publicado otros resultados de benchmarks en la información disponible. Los valores indicados provienen de la evaluación oficial del modelo sobre el conjunto de test JW300 para el par bg-fi.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32 para el modelo completo (0,9 GB de repo); en fp16 o int8 puede reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como NVIDIA GTX 1660, RTX 3050, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente.
- Cabe en GPU consumer sin problema, incluidas GPU integradas o configuraciones con 2-4 GB de VRAM. También puede ejecutarse en CPU con latencia aceptable para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), Marian NMT, Hugging Face Inference Endpoints, y conversión a ONNX o CTranslate2 para optimización.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Dirección | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-fi | bg → fi | Transformer-align | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-fi-bg | fi → bg | Transformer-align | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-bg-en | bg → en | Transformer-align | no disponible | Apache 2.0 | Hugging Face |
| Modelos multimodales tipo NLLB-200 (Meta) | Multilingüe (incluye bg y fi) | Transformer denso/MoE | 512 tokens | CC-BY-NC 4.0 | Hugging Face |

La comparativa directa con NLLB-200 resulta relevante porque cubre el mismo par de idiomas con mayor calidad potencial pero licencia no comercial (CC-BY-NC), mientras que opus-mt-bg-fi permite uso comercial. Los modelos opus-mt son más ligeros y especializados por par de idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento sobre OPUS puede heredar sesgos de los corpus paralelos de origen, particularmente en dominios como noticias o textos religiosos (JW300 suele estar presente en OPUS).
- Riesgo de alucinación: los modelos de traducción pueden generar traducciones plausibles pero incorrectas en segmentos ambiguos o fuera de dominio; se recomienda revisión humana en contextos críticos.
- Limitación de contexto: no se especifica la longitud máxima de contexto; los modelos transformer-align de OPUS-MT suelen estar limitados a secuencias de unos 512 tokens, por lo que textos largos deben segmentarse.
- Limitación de idioma: solo traduce búlgaro a finés, en una única dirección; no soporta otros idiomas ni direcciones inversas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones significativas, pero se debe incluir el aviso de licencia.
- Caveats para producción: el modelo fue entrenado en 2020 y no ha recibido actualizaciones de calidad desde entonces; su rendimiento BLEU (23.7) es moderado, adecuado para comprensión general pero no para traducción literaria o técnica de alta precisión.
- El tamaño del repositorio (0,9 GB) y su antigüedad implican que las dependencias de transformers/TF deben verificarse para compatibilidad con versiones modernas.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-fi
- README del proyecto OPUS-MT-train para bg-fi: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bg-fi/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bg-fi/opus-2020-01-08.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/OPUS-MT-models/bg-fi/opus-2020-01-08.test.txt
- Puntuaciones de evaluación: https://object.pouta.csc.fi/OPUS-MT-models/bg-fi/opus-2020-01-08.eval.txt
- Artículo de citación (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
