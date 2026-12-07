# Beeam9/korean-ppocrv6-tiny-rec

## Resumen

`korean-ppocrv6-tiny-rec` es un modelo de reconocimiento de texto (OCR de línea, no de detección) especializado en coreano, desarrollado por Beeam9 a partir del checkpoint oficial `PaddlePaddle/PP-OCRv6_tiny_rec`. Resuelve un problema concreto: los checkpoints oficiales de PP-OCRv6 no incluyen pesos para hangul, y el ajuste fino directo sobre coreano impreso provoca un olvido severo de los símbolos no coreanos (la tasa de error en símbolos D6 se dispara hasta el 33-35 %). El autor aborda esto con una mezcla anti-olvido que combina datos sintéticos y texto mixto.

El modelo es un reconocedor ultraligero de 6,05 MB basado en la arquitectura `PPLCNetV4-tiny`, con un diccionario de 11.946 caracteres que cubre las 11.172 sílabas hangul modernas, además de inglés, dígitos y puntuación. Según la model card, es 3,6 veces más rápido que PP-OCRv5 en CPU, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados o en pipelines de OCR a gran escala.

La relevancia actual radica en que demuestra que es posible obtener un OCR coreano competitivo en un tamaño de 6 MB, con un CER global del 1,32 % y un 86,0 % de líneas exactas en el conjunto de test sellado, superando al oficial PP-OCRv5 mobile en aproximadamente 1,8 veces menos error. Existe un hermano de mayor precisión (`korean-ppocrv6-small-rec`, 17,80 MB, CER del 1,192 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPLCNetV4-tiny (backbone de PP-OCRv6_tiny_rec), cabeza de reconocimiento CTC |
| Parametros totales | no disponible (pesos de 6,05 MB en formato de inferencia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (hangul), ingles, digitos y puntuacion |
| Licencia | Apache 2.0 |
| Formato de pesos | Paddle Inference (`inference.pdiparams`, export oficial `rep()`); SHA-256 `facee12f7074267521ea3415f507b3cf44d5e34f39302c0d9bffbdc369f6b21e` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial `PP-OCRv6_tiny_rec` con backbone `PPLCNetV4-tiny` y sustituye la cabeza de clasificación por un diccionario coreano de 11.946 caracteres (`ppocrv5_korean_dict.txt`). El entrenamiento se organiza en etapas controladas sobre un conjunto de validación bloqueado de 9.109 líneas con siete hashes verificados y sin fuga de datos. La etapa 0 (trasplante de cabeza, sin exposiciones) parte de un CER macro del 76,99 %; la etapa 1 (500k exposiciones solo con AI-Hub 81, "Mix A") baja al 3,308 % pero dispara el error de símbolos D6 al 34,96 %. La etapa 2 introduce la mezcla `B′` (15 % sintético: 10 % frases de Wikipedia coreana y 5 % plantillas de texto mixto), que reduce el CER macro al 1,998 % y elimina prácticamente el olvido de símbolos (D6 al 1,000 %).

La etapa 3 final escala a 1,5 millones de exposiciones (100.000 imágenes × 15 épocas, mejor checkpoint en 1,3 millones) con BatchNorm congelado, warmup de 50k pasos en la cabeza y decaimiento coseno. Este escalado desbloquea las 11.172 sílabas hangul: el error D3 cae del 55,75 % al 21,25 % (79,0 % de precisión en sílabas comunes y 78,5 % en raras). El export oficial `rep()` se verificó con 500/500 coincidencias exactas.

## Capacidades

- Reconocimiento de texto de línea (OCR rec) para coreano moderno: las 11.172 sílabas hangul.
- Reconocimiento de inglés, dígitos y puntuación en el mismo diccionario.
- Manejo de texto mixto coreano-inglés (D6) con un error del 0,686 % en test.
- Buen rendimiento en escenas reales (D4): CER del 8,08 % en el conjunto de test.
- Rendimiento destacado en frases generales (D5): CER del 0,19 %.
- Inferencia ultraligera (6,05 MB) y 3,6 veces más rápida que PP-OCRv5 en CPU.
- No soporta tool calling, agentes, visión general, audio ni modo de razonamiento; es exclusivamente un reconocedor de texto.

## Casos de uso

- Digitalización de documentos coreanos: extracción de texto de facturas, formularios y contratos escaneados, donde el CER del 1,78 % en frases impresas (D2) y el 86,0 % de líneas exactas permiten automatizar la captura sin revisión manual en la mayoría de líneas.
- OCR en dispositivos móviles y edge: con 6,05 MB y 3,6 veces más velocidad que PP-OCRv5 en CPU, cabe en aplicaciones Android o iOS que necesiten reconocer carteles o menús coreanos sin conexión.
- Procesamiento por lotes a gran escala: el reducido coste computacional permite procesar millones de imágenes en pipelines de extracción de datos sin GPU dedicada.
- Lectura de carteles y señales en escenas reales: el CER del 6,24 % en rótulos de calle (D4) lo hace útil para traducción aumentada o accesibilidad en entornos urbanos coreanos.
- Preprocesado para búsqueda y indexación: convertir imágenes de archivos coreanos en texto indexable para motores de búsqueda internos o sistemas RAG.
- Análisis de texto mixto coreano-inglés: el error del 0,686 % en D6 permite procesar documentos bilingües (manuales técnicos, etiquetas de producto) sin separar por idioma.
- Integración en pipelines PaddleOCR: al usar el formato de inferencia oficial, se puede combinar con el detector de PP-OCRv6 para construir un sistema OCR completo de dos etapas.

## Benchmarks y rendimiento

Resultados en el conjunto de test sellado de 9.102 líneas no vistas (CER macro = media no ponderada de D1, D2, D4, D5, D6):

| Modelo | CER macro ↓ | CER global ↓ / EM linea ↑ | D1 palabra impresa | D2 frase impresa | D3 11.172 silabas (comun / rara) | D4 escena real | D5 frase general | D6 texto mixto |
|---|---|---|---|---|---|---|---|---|
| PP-OCRv6-tiny Init | 78,167 % | 71,43 % / 5,3 % | 102,24 % | 93,53 % | 101,10 % | 65,19 % | 91,93 % | 37,946 % |
| PP-OCRv5 oficial coreano (13,34 MB) | 4,655 % | 5,41 % / 52,7 % | 3,94 % | 2,81 % | 73,55 % (53,2 / 0,0 %) | 7,74 % | 2,79 % | 6,005 % |
| korean-ppocrv6-small-rec (17,80 MB) | 1,192 % | 0,54 % / 94,2 % | 1,02 % | 0,30 % | 10,40 % (92,6 / 86,6 %) | 4,51 % | 0,11 % | 0,018 % |
| **korean-ppocrv6-tiny-rec (6,05 MB)** | **2,556 %** | **1,32 % / 86,0 %** | **2,05 %** | **1,78 %** | **22,60 % (80,8 / 74,0 %)** | 8,08 % | **0,19 %** | **0,686 %** |

Intervalos de confianza bootstrap agrupados al 95 % (2.000 réplicas): la diferencia frente a PP-OCRv5 oficial es de -2,100 puntos porcentuales [-2,715, -1,543] para el tiny, es decir, aproximadamente 1,8 veces menos error.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; los pesos de 6,05 MB permiten ejecución en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) sobra para lotes grandes. En servidor, A100 o H100 solo tienen sentido para paralelizar grandes volúmenes.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos (Raspberry Pi, móviles) gracias al tamaño de 6 MB.
- Opciones de despliegue: Paddle Inference (formato nativo), PaddleOCR (pipeline completo con detector + reconocedor). No se ha publicado soporte GGUF ni ONNX en la información disponible.
- Latencia y throughput: la model card indica 3,6 veces más rápido que PP-OCRv5 en CPU; no se especifican valores absolutos de latencia o imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | CER macro (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| korean-ppocrv6-tiny-rec | 6,05 MB | ko, en | 2,556 % | Apache 2.0 | Hugging Face |
| korean-ppocrv6-small-rec | 17,80 MB | ko, en | 1,192 % | Apache 2.0 | Hugging Face |
| PP-OCRv5 mobile rec oficial | 13,34 MB | ko, en | 4,655 % | Apache 2.0 (PaddleOCR) | PaddleOCR / Hugging Face |
| PP-OCRv6-tiny rec oficial | no disponible | sin coreano | 78,167 % (sin ajuste) | Apache 2.0 | PaddleOCR |

## Limitaciones y advertencias

- El modelo es un reconocedor de línea: requiere un detector de texto previo (por ejemplo, el detector de PP-OCRv6) para procesar imágenes completas.
- La cobertura de sílabas raras hangul es del 74,0 %, por debajo del 86,6 % del modelo small; textos con vocabulario poco frecuente pueden degradarse.
- El rendimiento en escenas reales (D4, CER del 8,08 %) es el punto más débil y está por detrás del modelo small (4,51 %).
- Riesgo de alucinación inherente a los modelos CTC de OCR: pueden producir caracteres plausibles en regiones borrosas o de bajo contraste.
- No se han documentado sesgos específicos más allá de los derivados de los datos de entrenamiento (AI-Hub 81, Wikipedia coreana y plantillas sintéticas).
- Solo soporta coreano e inglés; otros idiomas no están cubiertos por el diccionario.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento originales (AI-Hub) si se redistribuye el modelo.
- No se ha publicado información sobre cuantización ni formatos alternativos (GGUF, ONNX), lo que limita su uso fuera del ecosistema Paddle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beeam9/korean-ppocrv6-tiny-rec
- Modelo hermano de alta precision: https://huggingface.co/Beeam9/korean-ppocrv6-small-rec
- Repositorio GitHub: https://github.com/bumguhan99-netizen/korean-ppocrv6-rec
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
