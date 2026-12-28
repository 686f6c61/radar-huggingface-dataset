# Helsinki-NLP/opus-mt-bem-sv

## Resumen

`Helsinki-NLP/opus-mt-bem-sv` es un modelo de traducción automática neuronal del proyecto OPUS-MT, desarrollado por el grupo Language Technology de la Universidad de Helsinki. Traduce de bemba (bem) a sueco (sv), un par de idiomas de bajos recursos para el que no abundan sistemas de traducción publique.

El modelo sigue la arquitectura transformer-align de Marian NMT, con preprocesamiento basado en normalización y segmentación SentencePiece. Forma parte de la colección OPUS-MT, que cubre cientos de pares de idiomas con modelos ligeros entrenados sobre corpus paralelos de OPUS.

Es relevante para escenarios de traducción de bajo volumen y para investigación sobre lenguas africanas de bajos recursos, ya que ofrece una línea base open source con licencia Apache 2.0 y pesos descargables sin restricciones comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-align) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos originales en fp32; transformable a otras precisiones con herramientas estándar) |
| Idiomas soportados | bemba (bem) como origen, sueco (sv) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (transformers), TensorFlow (tf); pesos originales en opus-2020-01-08.zip |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer-align de Marian NMT, un transformer encoder-decoder con atención alineada, entrenado con los corpus paralelos del repositorio OPUS. El preprocesamiento combina normalización de texto y tokenización SentencePiece. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; en la práctica, los modelos OPUS-MT se entrenan con supervisión directa sobre corpus paralelos.

La innovación destacable del proyecto OPUS-MT es la cobertura sistemática de pares de idiomas de bajos recursos mediante modelos compactos y reproducibles, con pesos y conjuntos de evaluación publicados abiertamente (test set translations y scores en el repositorio del proyecto).

## Capacidades

- Traducción de texto de bemba a sueco, tarea principal del modelo.
- Generación texto a texto compatible con la librería `transformers` (pipeline `translation`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de solo un par de idiomas; no es multilingüe más allá de bem y sv.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción de documentación comunitaria: traducción de materiales en bemba a sueco para organizaciones que trabajan con comunidades de habla bemba en Zambia y Suecia.
- Investigación en lenguas de bajos recursos: línea base reproducible para experimentos de traducción automática con pares africanos-europeos.
- Localización de contenido de bajo volumen: traducción de textos cortos (noticias locales, avisos, formularios) donde no se justifica un sistema comercial.
- Preprocesamiento de corpus multilingües: generación de traducciones automáticas para ampliar datasets de investigación en lingüística computacional.
- Evaluación comparativa de NMT: referencia para comparar modelos entrenados con datos adicionales o técnicas de aumento de datos frente a la línea base OPUS.
- Prototipado de pipelines de traducción: integración en flujos con `transformers` o Marian para pruebas de concepto antes de escalar a sistemas mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba JW300 (bem→sv):

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bem.sv | 25.6 | 0.434 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el tamaño del repositorio es de 0,9 GB, lo que sugiere un modelo compacto (típicamente < 100 M de parámetros en OPUS-MT) que cabe cómodamente en GPU consumer con cuantización fp16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, T4, A100, H100); también ejecutable en CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: `transformers` (pipeline `translation`), Marian NMT; conversión a GGUF/llama.cpp o despliegue en vLLM/TGI no están documentados específicamente para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bem-sv | bem→sv | Marian transformer-align | apache-2.0 | no disponible | Hugging Face y repositorio OPUS |
| Otros modelos OPUS-MT para lenguas africanas | múltiples pares | Marian transformer-align | apache-2.0 | no disponible | Hugging Face |
| Sistemas NMT comerciales (p. ej. traductores en la nube) | amplio, poco coverage de bem | propietario | propietaria | no disponible | API comercial |

No se dispone de resultados comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cobertura de bemba en los corpus OPUS es limitada, lo que puede degradar la calidad en dominios distintos a los datos de entrenamiento (JW300).
- Riesgo de alucinación y de traducciones erróneas en frases largas o poco representadas; conviene validación humana en usos sensibles.
- El modelo solo traduce bem→sv; no cubre la dirección inversa.
- La calidad medida (BLEU 25.6 en JW300) es moderada y propia de pares de bajos recursos.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin garantías.
- No se documentan sesgos específicos, pero los modelos entrenados con corpus web pueden heredar sesgos de los datos de origen.
- No apto para traducción legal o médica de alta criticidad sin revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bem-sv
- README OPUS para bem-sv: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bem-sv/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bem-sv/opus-2020-01-08.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bem-sv/opus-2020-01-08.test.txt
- Scores del test set: https://object.pouta.csc.fi/OPUS-MT-models/bem-sv/opus-2020-01-08.eval.txt
- Artículo de cita (OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
