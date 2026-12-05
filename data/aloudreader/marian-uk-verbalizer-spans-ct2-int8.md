# aloudreader/marian-uk-verbalizer-spans-ct2-int8

## Resumen

marian-uk-verbalizer-spans-ct2-int8 es un modelo de normalización de texto para ucraniano desarrollado por el usuario aloudreader, orientado a la verbalización de elementos escritos en textos destinados a síntesis de voz (TTS). Se trata de un Marian (arquitectura transformer encoder-decoder) de 52,7 millones de parámetros, exportado a CTranslate2 en cuantización INT8, que convierte números, fechas, importes, unidades, numerales romanos, abreviaturas, palabras latinas, símbolos y marcas de nota al pie en la forma hablada que emplearía un narrador.

La innovación principal es su enfoque por tramos (spans): el modelo recibe la oración completa con un único tramo marcado entre corchetes dobles y devuelve únicamente la lectura hablada de ese tramo, de modo que el texto fuera de los tramos se copia literalmente del original y la prosa ordinaria nunca se reescribe. Esta estrategia reduce el riesgo de alteraciones no deseadas en el texto y permite que un detector basado en la forma de los caracteres (spans.py) localice los tramos y ensamble el resultado final.

El modelo está pensado para integrarse en pipelines de TTS en ucraniano, donde la correcta lectura de cifras y símbolos es crítica. Su tamaño reducido (54 MB en INT8) y su latencia de 9,6 ms por oración en CPU de escritorio lo hacen adecuado para despliegues en producción sin GPU, y su licencia MIT facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), revisión E69 |
| Parametros totales | 52,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada truncada a 192 tokens en el ejemplo de uso; decodificación limitada a 96 tokens) |
| Tipos de cuantizacion | INT8 (exportación CTranslate2); no se documentan otras |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido); el modelo original es Marian |
| Tamano del repositorio | 0,1 GB (54 MB el modelo INT8) |
| Dataset de entrenamiento | skypro1111/uk-text-normalization |
| Pipeline declarado | text2text-generation (text-generation en la ficha de HF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian estándar, un transformer encoder-decoder seq2seq con 52,7 millones de parámetros, en su variante E69 del proyecto. La tarea se formula como traducción de una oración con un tramo marcado `[[ ]]` a la lectura hablada de ese tramo exclusivamente, lo que permite copiar el resto del texto sin modificaciones. La generación se realiza con beam_size=1 y requiere configurar min_decoding_length=0 para permitir lecturas vacías (por ejemplo, marcas de nota al pie que no se pronuncian) y suppress_sequences=[["<s>"]] para evitar que el token de inicio se genere como salida.

El entrenamiento parte de E54, el modelo de oración completa del mismo proyecto, sobre el que se aplicó un calentamiento con 1,1 millones de pares de tramos extraídos por alineación entre palabras escritas y habladas, incluyendo marcas de nota al pie leídas como vacío, nombres de gobernantes antes de numerales romanos en todos los casos y recuentos animados sobremuestreados, con dos épocas a 5e-5. La revisión E69 corresponde a E60 entrenado una época adicional a 3e-5 sobre 400.000 filas de tramos más filas generadas para listas numeradas, encabezados romanos, palabras en mayúsculas, erratas OCR de "3" por З, años y periodos vitales entre paréntesis, rangos de días, años a. C., números de nota al pie y texto empresarial y técnico (miles agrupados por espacios, versiones, temperaturas con signo, decimales pequeños, importes en $/€/£ y tipos de cambio, horas, rangos de días de la semana, ÷, tallas, fechas, unidades como мс, А, В, м³, мм рт. ст., direcciones IP, números de contrato, casos de número tras preposición, duraciones y ratios). El detector de spans.py también marca ÷, rangos de días de la semana y palabras de dos letras sin vocal.

## Capacidades

- Verbalización de números cardinales y ordinales en contexto (por ejemplo, "2 поверсі" a "другому поверсі").
- Lectura de fechas, años, periodos vitales entre paréntesis, años a. C. y rangos de días.
- Conversión de importes monetarios en dólares, euros y libras, así como tipos de cambio.
- Lectura de unidades de medida (мс, А, В, м³, мм рт. ст., entre otras), tallas y temperaturas con signo.
- Interpretación de horas (formatos 00:xx, rangos y tras preposiciones) y rangos de días de la semana.
- Expansión de numerales romanos en encabezados de sección y nombres de gobernantes.
- Tratamiento de abreviaturas, palabras latinas, símbolos (÷), direcciones IP, números de contrato, versiones y ratios.
- Lectura de marcas de nota al pie como cadena vacía (no se pronuncian).
- Detección de tramos basada únicamente en la forma de los caracteres mediante spans.py.
- Soporte de listas numeradas y palabras en mayúsculas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Síntesis de voz de audiolibros en ucraniano: el modelo convierte cifras, fechas y abreviaturas en su forma hablada antes de enviar el texto al motor TTS, preservando intacta la prosa narrativa gracias al enfoque por tramos y a la copia literal del texto no marcado.
- Lectura automática de documentos empresariales y técnicos: con un rendimiento del 90,0 % y 91,7 % en los conjuntos business_v1 y business_v2, es adecuado para verbalizar informes con importes, tipos de cambio, versiones y unidades de medida.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que necesitan pronunciar correctamente números de contrato, direcciones IP o tallas en interfaces y documentos ucranianos.
- Asistentes de voz y sistemas de atención telefónica: la latencia de 9,6 ms por oración en CPU permite verbalizar respuestas con cifras en tiempo real sin necesidad de GPU.
- Preparación de corpus para entrenamiento de TTS: normalización masiva de textos con dígitos, latín, abreviaturas o símbolos, como demuestra su uso sobre 1.323 oraciones de audiolibros.
- Despliegue en dispositivos de borde o servidores sin GPU: los 54 MB en INT8 y CTranslate2 permiten ejecutar el modelo en CPU de escritorio o entornos con recursos limitados.
- Normalización de textos OCR ruidosos: el entrenamiento incluye erratas como "3" por З, lo que ayuda a limpiar digitalizaciones antes de su lectura.

## Benchmarks y rendimiento

Resultados de coincidencia hablada (sin distinguir mayúsculas, puntuación ni guiones; una línea cuenta solo si todos los tramos son correctos), medidos el 2026-10-21 con esta exportación CT2 INT8 en CPU:

| Prueba | E69 (este modelo) | E60 (revisión anterior) |
|---|---:|---:|
| Particiones reservadas de skypro1111/uk-text-normalization, 3.619 filas | 88,34 % | 88,86 % |
| 1.323 oraciones de audiolibro con dígitos, latín, abreviaturas o símbolos (referencias de cinco jueces, revisión manual) | 61,90 % | 59,56 % |
| Texto empresarial y técnico, 30 líneas (business_v1) | 90,0 % | 56,7 % |
| Texto empresarial y técnico, 36 líneas (business_v2) | 91,7 % | 38,9 % |
| Texto empresarial no visto, 41 líneas, juzgado a ciegas por un LLM | 27/41 | 21/41 |

Las referencias de texto real se rehicieron en octubre de 2026 con cinco jueces LLM y una pasada manual, admitiendo varias lecturas aceptables por oración, por lo que los valores de E60 son inferiores a los de las referencias antiguas del 2026-10-14. business_v1 y business_v2 guiaron los datos de E66-E69 y no son pruebas no vistas. Rendimiento: 9,6 ms por oración en CPU de escritorio con tramos por lotes.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo INT8 ocupa 54 MB y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no aplica; cualquier GPU con soporte CTranslate2 podría usarse, pero no se documentan requisitos específicos.
- Cabe en cualquier GPU de consumo y en CPU de escritorio; el tamaño del repositorio es de 0,1 GB.
- Opciones de despliegue: CTranslate2 (biblioteca principal), con MarianTokenizer de Transformers para la tokenización; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,6 ms por oración en CPU de escritorio con tramos por lotes; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marian-uk-verbalizer-spans-ct2-int8 (E69) | 52,7 M | no disponible | 61,90 % en audiolibros; 90-91,7 % en business_v1/v2 | MIT | Hugging Face, CTranslate2 |
| marian-uk-verbalizer E60 (revisión anterior del mismo proyecto) | 52,7 M | no disponible | 59,56 % en audiolibros; 56,7 % y 38,9 % en business_v1/v2 | MIT | Hugging Face |
| Otros modelos de normalización de texto para TTS en ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ucraniano; no se ha entrenado ni evaluado para otros idiomas.
- El rendimiento en texto real de audiolibros es del 61,90 %, lo que implica que aproximadamente una de cada tres oraciones contiene al menos un tramo mal verbalizado.
- En texto empresarial no visto el rendimiento cae al 27/41 (aproximadamente 65,9 %), lo que indica una generalización limitada fuera de los dominios cubiertos en el entrenamiento.
- Riesgo de alucinación en tramos: si no se configura min_decoding_length=0, el modelo inventa una palabra para las marcas de nota al pie en lugar de devolver una lectura vacía.
- La exportación requiere suppress_sequences=[["<s>"]] para evitar que el token de inicio se genere como salida.
- El detector de tramos se basa únicamente en la forma de los caracteres, por lo que puede pasar por alto casos ambiguos no cubiertos por sus reglas.
- Los conjuntos business_v1 y business_v2 no son pruebas no vistas, ya que guiaron los datos de E66-E69; sus cifras no deben interpretarse como rendimiento en datos completamente nuevos.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre un dataset concreto puede reflejar las convenciones de lectura de ese corpus.
- La licencia MIT permite uso comercial sin restricciones adicionales documentadas.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; su uso debe limitarse a la verbalización de tramos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aloudreader/marian-uk-verbalizer-spans-ct2-int8
- Repositorio de entrenamiento y evaluación: https://github.com/vacuum-in/marian-uk-verbalizer
- Paquete accentuk: https://github.com/vacuum-in/accentuk
- Dataset de normalización: https://huggingface.co/datasets/skypro1111/uk-text-normalization
