# MSohailNawaz/awaaz-opus-mt-ur-en

## Resumen

`MSohailNawaz/awaaz-opus-mt-ur-en` es una exportación ONNX cuantizada a int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-ur-en`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de urdu a inglés y está pensado para ejecutarse de forma totalmente offline en CPU, sin dependencia de servicios en la nube. Lo publica el usuario MSohailNawaz como copia sin modificaciones de la exportación de `fintutto/opus-mt-ur-en` (commit `034699e`), para que la aplicación Awaaz (una app de dictado en urdu para Windows) no dependa de un repositorio de terceros.

Arquitectura Marian (transformer encoder-decoder) con aproximadamente 77 millones de parámetros, tokenizador SentencePiece para la entrada en urdu y vocabulario compartido. El repositorio ocupa unos 0,1 GB e incluye el encoder y el decoder fusionado con caché de clave/valor, ambos en int8, más el modelo SentencePiece y el `vocab.json`. La licencia es Apache-2.0.

Su relevancia es práctica: demuestra un patrón de despliegue de traducción neuronal ligero, cuantizado y verificable (checksums SHA-256 incluidos), adecuado para aplicaciones de escritorio con requisitos de privacidad o conectividad limitada. No es un modelo nuevo ni entrenado desde cero, sino un artefacto de distribución reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | ~77 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | ur (urdu) → en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`), SentencePiece (`source.spm`), `vocab.json` |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-ur-en`, un transformer encoder-decoder de la familia Marian entrenado por el grupo de investigación de la Universidad de Helsinki en el marco del proyecto OPUS-MT. La model card no aporta detalles sobre el volumen de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en el material proporcionado.

La contribución de este repositorio es exclusivamente de despliegue: una exportación a ONNX con cuantización int8 del encoder (51.376.030 bytes) y del decoder fusionado con caché de clave/valor (90.745.525 bytes), ejecutable con ONNX Runtime. El decoder merged permite reutilizar la caché KV entre pasos de decodificación, lo que reduce el coste computacional en inferencia autoregresiva. La tokenización de entrada usa SentencePiece (`source.spm`, 847.832 bytes) y el vocabulario compartido se almacena en `vocab.json` (2.031.496 bytes). Se incluyen checksums SHA-256 de los cuatro ficheros para verificación de integridad.

## Capacidades

- Traducción de texto de urdu a inglés, orientada a frases y oraciones individuales.
- Ejecución totalmente offline sobre ONNX Runtime, sin llamadas de red.
- Inferencia en CPU con requisitos de memoria bajos (~300 MB según la model card).
- Funciona bien en frases claras y de estilo periodístico o informativo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.
- No soporta visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al par ur→en; no traduce a otros idiomas destino.

## Casos de uso

- Dictado por voz en urdu con salida en inglés: la app Awaaz transcribe el habla en urdu y usa este modelo para producir texto en inglés; el tamaño reducido y la ejecución en CPU permiten hacerlo en un portátil sin GPU.
- Traducción de frases en tiempo real en aplicaciones de escritorio: con latencias de 0,1-0,3 s por frase en CPU, encaja en interfaces de traducción interactiva donde el usuario escribe o dicta una oración y espera respuesta inmediata.
- Procesamiento por lotes de textos urdu en pipelines locales: al ser ONNX, se puede integrar en scripts de Python con ONNX Runtime para traducir corpus de noticias o documentación sin enviar datos a servidores externos.
- Escenarios con requisitos de privacidad: al no requerir conexión, es apto para entornos donde el contenido no puede salir del dispositivo (sanidad, legal, administración).
- Aplicaciones de accesibilidad: conversión de voz urdu a texto inglés para usuarios que necesitan comunicarse en inglés sin dominar la escritura.
- Traducción de subtítulos o notas breves en herramientas de productividad: la traducción frase a frase encaja con la recomendación de la model card de dividir la entrada por oraciones completas.
- Prototipado y evaluación de pipelines de traducción cuantizada: sirve como referencia para medir el impacto de int8 frente al modelo original en un par de idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente aporta métricas operativas: aproximadamente 0,1-0,3 s por frase en CPU de portátil y unos 300 MB de memoria. No hay cifras de BLEU, METEOR ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia está pensada para CPU.
- Memoria RAM estimada: ~300 MB según la model card.
- GPU recomendadas: no aplica; cualquier GPU compatible con ONNX Runtime podría usarse, pero no se documenta.
- Cabe en cualquier portátil convencional; no necesita GPU de consumo.
- Despliegue: ONNX Runtime (principal); también podría ejecutarse vía conversión a otros runtimes, aunque no se documenta.
- Latencia: ~0,1-0,3 s por frase en CPU de portátil.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MSohailNawaz/awaaz-opus-mt-ur-en | ~77 M | no disponible | Apache-2.0 | ONNX int8 | Cuantizado, offline, CPU |
| Helsinki-NLP/opus-mt-ur-en | ~77 M | no disponible | Apache-2.0 | PyTorch/safetensors (formato original) | Modelo base sin cuantizar |
| fintutto/opus-mt-ur-en | ~77 M | no disponible | Apache-2.0 | ONNX int8 | Exportación original de la que deriva este repo |
| Otros modelos Marian OPUS-MT ur-en | ~77 M | no disponible | Apache-2.0 | variable | Misma familia; variantes de exportación |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el modelo falla en algunas expresiones coloquiales y frases de uso cotidiano.
- Entradas largas sin puntuación completa se traducen peor; se recomienda segmentar por oraciones, como hace Awaaz.
- Riesgo de alucinación y errores de traducción inherentes a un modelo Marian de 77 M; la propia model card pide verificar el resultado antes de confiar en él.
- Sesgos: no se documentan análisis de sesgo; al derivar de OPUS-MT, puede heredar sesgos de los corpus de entrenamiento originales.
- Cobertura limitada a un único par de idiomas (ur→en); no sirve para otros pares.
- No hay información sobre longitud máxima de contexto soportada.
- Licencia Apache-2.0, permisiva para uso comercial, pero se recomienda conservar la atribución a Helsinki-NLP y a fintutto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una copia de conveniencia, no un modelo mantenido de forma independiente.
- El modelo base original puede actualizarse; esta copia queda fijada al commit `034699e`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MSohailNawaz/awaaz-opus-mt-ur-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ur-en
- Exportación ONNX original: https://huggingface.co/fintutto/opus-mt-ur-en
- Proyecto OPUS-MT (Universidad de Helsinki): no disponible en la información proporcionada
- Paper de Marian: no disponible en la información proporcionada
- Demo: no disponible
