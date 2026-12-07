# Beeam9/korean-ppocrv6-small-rec

## Resumen

`korean-ppocrv6-small-rec` es un modelo de reconocimiento de texto (OCR) especializado en coreano, desarrollado por el usuario Beeam9 a partir del checkpoint oficial `PaddlePaddle/PP-OCRv6_small_rec` de PaddleOCR. Su objetivo es cubrir una carencia concreta: los checkpoints oficiales de PP-OCRv6 no incluyen pesos para hangul coreano, y un ajuste fino ingenuo sobre texto impreso provoca un olvido severo de símbolos y caracteres no coreanos. Este modelo resuelve ese problema mediante un entrenamiento por etapas que reconoce las 11.172 sílabas hangul modernas junto con caracteres latinos, dígitos y puntuación.

La arquitectura subyacente es la de PP-OCRv6 small rec, compuesta por un backbone PPLCNetV4-small y un cabezal de reconocimiento lightsvtr. El diccionario de salida contiene 11.946 caracteres (`ppocrv5_korean_dict.txt`). El modelo final se entrenó sobre un conjunto de 100.000 imágenes durante 15 épocas (1.500.000 exposiciones), con una mezcla sintética del 15 % para evitar el olvido catastrófico de símbolos no coreanos.

Es relevante porque demuestra que es posible adaptar un reconocedor OCR ligero (17,80 MB) a un alfabeto completo con un rendimiento muy superior al modelo oficial coreano de la generación anterior: reduce el CER macro de validación de 3,625 % a 1,014 % y el error de símbolos del 33,42 % al 0,000 %. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPLCNetV4-small (backbone) + lightsvtr (cabezal de reconocimiento), familia PP-OCRv6 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento por línea de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (hangul, 11.172 sílabas modernas) e inglés; incluye dígitos y puntuación |
| Licencia | Apache 2.0 |
| Formato de pesos | PaddlePaddle (`inference.pdiparams`, export oficial `rep()`); SHA-256 `f9b60ad72d5f547fabeaeaeb41cee0cc33a968b86cbf4e85573e0076ca498a69` (17,80 MB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `PP-OCRv6_small_rec`, que combina un backbone convolucional PPLCNetV4-small con un cabezal de reconocimiento lightsvtr. El diccionario de salida se sustituyó por `ppocrv5_korean_dict.txt`, con 11.946 caracteres que cubren las 11.172 sílabas hangul modernas, el alfabeto latino, dígitos y puntuación. El entrenamiento se realizó por etapas sobre un conjunto de validación bloqueado de 9.109 líneas, con verificación de ausencia de fuga mediante siete hashes.

El proceso partió de un trasplante de cabezal (etapa 0), siguió con 500.000 exposiciones solo sobre AI-Hub 81 (etapa 1), que provocó un olvido severo de símbolos (error D6 del 33,42 %). La etapa 2 introdujo una mezcla sintética `B′` del 15 % (10 % de frases de Wikipedia coreana y 5 % de plantillas de texto mixto), lo que eliminó el olvido de símbolos (0,000 %) y redujo el CER macro de validación en 1,164 puntos. La etapa 3 escaló a 1.500.000 exposiciones (15 épocas, mejor checkpoint en 1.400.000), con BatchNorm congelado, calentamiento del cabezal de 50.000 pasos y decaimiento coseno, logrando un CER macro de validación del 1,014 % y una coincidencia exacta de 500/500 en la verificación de exportación.

## Capacidades

- Reconocimiento de texto en imágenes para coreano (todas las 11.172 sílabas hangul modernas) e inglés.
- Reconocimiento de dígitos y signos de puntuación.
- Manejo de texto impreso, escenas reales, líneas largas de documento y texto mixto coreano-latino.
- Robustez frente al olvido de símbolos no coreanos gracias a la mezcla sintética `B′` (error D6 del 0,000 % en el conjunto de test).
- Reconocimiento de líneas individuales de imagen (no es un modelo generativo de texto ni un modelo de lenguaje).
- No soporta tool calling ni razonamiento multi-paso; no es un modelo de agentes.

## Casos de uso

- Digitalización de documentos coreanos: el modelo reconoce líneas de texto impreso con un CER del 0,30 % en frases impresas, adecuado para pipelines de OCR sobre facturas, formularios y contratos en hangul.
- Lectura de carteles y señalética urbana: en escenas reales de señalización callejera obtiene un CER del 6,24 % y un 84,8 % de coincidencia exacta de línea, útil para aplicaciones de traducción o accesibilidad en movilidad.
- Procesamiento de texto mixto coreano-inglés: con un error del 0,018 % en la categoría de texto mixto, sirve para menús, etiquetas de producto y documentación técnica bilingüe.
- Extracción de datos en pipelines de CI/CD de OCR: al ser un modelo ligero de 17,80 MB, puede integrarse en servicios de extracción de información sin requisitos elevados de infraestructura.
- Digitalización de archivos históricos o administrativos coreanos: su cobertura de las 11.172 sílabas, incluidas las raras (86,6 % de precisión), permite procesar vocabulario poco frecuente en documentos oficiales.
- Preprocesamiento para sistemas de búsqueda o indexación: el reconocimiento fiable de líneas largas de documento (CER del 0,11 %) facilita la conversión de PDF escaneados a texto indexable.
- Aplicaciones móviles o de borde: el reducido tamaño del modelo y su variante tiny (6,05 MB, 3,6 veces más rápida en CPU) permiten despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test sellado de 9.102 líneas no vistas, con fuga cero verificada por RGB SHA-256. El CER macro es la media no ponderada de D1, D2, D4, D5 y D6.

| Modelo | Macro CER ↓ | CER global ↓ / EM de línea ↑ | D1 palabra impresa | D2 frase impresa | D3 11.172 sílabas (común / rara) | D4 escena real | D5 frase general | D6 texto mixto |
|---|---|---|---|---|---|---|---|---|
| PP-OCRv6-small init | 78,927 % | 72,15 % / 5,7 % | 103,62 % | 96,21 % | 109,20 % | 64,97 % | 95,15 % | 34,682 % |
| PP-OCRv6-tiny init | 78,167 % | 71,43 % / 5,3 % | 102,24 % | 93,53 % | 101,10 % | 65,19 % | 91,93 % | 37,946 % |
| PP-OCRv5 coreano oficial (13,34 MB) | 4,655 % | 5,41 % / 52,7 % | 3,94 % | 2,81 % | 73,55 % (53,2 / 0,0 %) | 7,74 % | 2,79 % | 6,005 % |
| korean-ppocrv6-small-rec (17,80 MB) | 1,192 % | 0,54 % / 94,2 % | 1,02 % | 0,30 % | 10,40 % (92,6 / 86,6 %) | 4,51 % | 0,11 % | 0,018 % |
| korean-ppocrv6-tiny-rec (6,05 MB) | 2,556 % | 1,32 % / 86,0 % | 2,05 % | 1,78 % | 22,60 % (80,8 / 74,0 %) | 8,08 % | 0,19 % | 0,686 % |

Intervalos de confianza bootstrap agrupados al 95 % (2.000 réplicas): la diferencia frente a PP-OCRv5 oficial es de −3,463 puntos porcentuales [−4,101, −2,868] para small (aproximadamente 3,9 veces menos error) y de −2,100 puntos [−2,715, −1,543] para tiny (aproximadamente 1,8 veces menos error).

Desglose de escena real (D4) y documento de línea larga (D5), CER / EM de línea: en señalización callejera (500 líneas), PP-OCRv5 oficial obtiene 9,59 % / 78,2 %, small obtiene 6,24 % / 84,8 % y tiny 10,82 % / 77,0 %. El desglose de carretera y tráfico no está completo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo pesa 17,80 MB en pesos de inferencia, por lo que el consumo es muy reducido.
- GPU recomendadas: cualquier GPU con soporte PaddlePaddle; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, dado el reducido tamaño de los pesos; la variante tiny (6,05 MB) es aún más ligera.
- Opciones de despliegue: PaddleOCR / PaddlePaddle (export oficial `rep()` verificado); otras opciones como vLLM, llama.cpp u Ollama no están indicadas en la información disponible y no son aplicables a este tipo de modelo.
- Latencia y throughput: la variante tiny es 3,6 veces más rápida en CPU que la small según la model card; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | CER macro (test) | EM de línea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| korean-ppocrv6-small-rec | 17,80 MB | ko, en | 1,192 % | 94,2 % | Apache 2.0 | Hugging Face |
| korean-ppocrv6-tiny-rec | 6,05 MB | ko, en | 2,556 % | 86,0 % | Apache 2.0 | Hugging Face |
| PP-OCRv5 coreano oficial | 13,34 MB | ko | 4,655 % | 52,7 % | Apache 2.0 (PaddleOCR) | PaddleOCR oficial |
| PP-OCRv6-small init | no disponible | ko (sin pesos) | 78,927 % | 5,7 % | Apache 2.0 | PaddleOCR oficial |

## Limitaciones y advertencias

- El modelo reconoce líneas de imagen, no texto generativo; no debe emplearse como modelo de lenguaje ni para tareas de razonamiento.
- Los benchmarks se han medido sobre un conjunto de test propio del autor; no hay validación independiente por terceros en la información disponible.
- La cobertura de sílabas raras es del 86,6 % en small y del 74,0 % en tiny, por lo que el vocabulario poco frecuente puede presentar errores.
- El rendimiento en escenas reales (CER del 4,51 % en small) es inferior al de texto impreso; imágenes de baja calidad o con ruido pueden degradar el reconocimiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones de los datos de entrenamiento originales (AI-Hub 81 y Wikipedia coreana) para usos sensibles.
- No se dispone de información sobre sesgos específicos ni sobre el comportamiento con alfabetos distintos del coreano y el latino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beeam9/korean-ppocrv6-small-rec
- Variante tiny: https://huggingface.co/Beeam9/korean-ppocrv6-tiny-rec
- Repositorio GitHub: https://github.com/bumguhan99-netizen/korean-ppocrv6-rec
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
