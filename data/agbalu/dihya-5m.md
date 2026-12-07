# agbalu/Dihya-5M

## Resumen

Dihya-5M es un clasificador de variedades del bereber (amazigh) desarrollado por el usuario agbalu y publicado bajo licencia Apache 2.0. Con 5.089.408 parámetros, es un modelo deliberadamente pequeño que resuelve un problema muy concreto: la identificación de seis variedades bereberes en escritura latina (cabila `kab_Latn`, tashelhit `shi_Latn`, tarifit `rif_Latn`, tamasheq `taq_Latn`, tamazight del Atlas Central `tzm_Latn` y shawiya `shy_Latn`), más una clase explícita de rechazo `NOT_AMAZIGH` para texto no bereber.

El modelo aborda un fallo documentado de las herramientas estándar de identificación de idioma: GlotLID y NLLB `lid218e` no cubren tarifit, tamazight del Atlas Central ni shawiya, por lo que clasifican erróneamente texto hermano como cabila. Esto contamina los corpus monolingües obtenidos de la web. Dihya-5M reduce drásticamente esa fuga entre variedades hermanas y ofrece métricas publicadas por primera vez para tamazight del Atlas Central y shawiya.

La relevancia del modelo está en su enfoque de calibración: incorpora temperature scaling y calibración conformal por split para emitir conjuntos de predicción calibrados, lo que permite gestionar la incertidumbre en variedades con vocabulario compartido. El autor ha publicado un sucesor, `agbalu/Dihya-22M`, que amplía la cobertura a 22 clases y cinco sistemas de escritura, con una precisión del 91,90 % en las 7 clases originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv-Transformer a nivel de byte (byte-level) |
| Parametros totales | 5.089.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kab, shi, rif, taq, tzm, shy (escritura latina) más clase de rechazo NOT_AMAZIGH |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

Dihya-5M es un Conv-Transformer a nivel de byte, es decir, opera sobre bytes en lugar de tokens subword. Esta decisión es coherente con el dominio: las variedades bereberes en escritura latina comparten convenciones ortográficas y vocabulario núcleo (*aman* "agua", *argaz* "hombre", *awal* "palabra"), y las señales discriminativas son principalmente morfosintácticas, clíticas y fonotácticas, no léxicas. Un modelo a nivel de byte evita depender de un vocabulario subword que podría no estar bien adaptado a variedades de bajos recursos.

El modelo incorpora temperature scaling y calibración conformal por split, con conjuntos de predicción calibrados a una cobertura objetivo del 99,0 %. La calibración se realizó sobre 2.047 frases de validación y se evaluó empíricamente sobre 2.046 frases retenidas, alcanzando una cobertura empírica del 98,78 % con un tamaño medio de conjunto de predicción de 1,098 etiquetas. El umbral de cuantil calibrado es 0,9979. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador de este tipo).

## Capacidades

- Clasificación de identificación de idioma (LID) sobre seis variedades bereberes en escritura latina, con etiquetas por variedad y sistema de escritura.
- Rechazo explícito de texto no bereber mediante la clase `NOT_AMAZIGH`, con F1 de 0,967.
- Emisión de conjuntos de predicción calibrados (conformal prediction) para gestionar la incertidumbre y enrutar casos ambiguos.
- Extracción de características (`feature-extraction` según los tags del repositorio).
- Capacidad multilingüe limitada al ámbito bereber y al rechazo de texto latino no bereber; no cubre otras escrituras (neo-tifinagh, árabe) en esta versión.
- No dispone de tool calling, function calling, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- No soporta visión ni audio.

## Casos de uso

- Filtrado de corpus web: procesar rastreos de la web en busca de texto bereber y separarlo por variedad, evitando que texto tarifit, shawiya o tamazight del Atlas Central se etiquete erróneamente como cabila, problema que afecta al 90,0 %, 96,0 % y 66,7 % de los casos respectivamente con GlotLID.
- Limpieza de corpus monolingües para entrenamiento: usar la clase `NOT_AMAZIGH` para descartar texto latino no bereber antes de alimentar pipelines de entrenamiento de modelos de lenguaje para variedades bereberes.
- Enrutamiento a revisión humana: emplear los conjuntos de predicción conformales (tamaño medio de 1,098 etiquetas con cobertura del 98,78 %) para derivar a anotadores humanos los casos con más de una etiqueta plausible.
- Procesamiento de textos literarios y escaneos OCR: clasificar material digitalizado por variedad para construir colecciones dialectales específicas, aprovechando el rendimiento en dominios de textos religiosos (recall de 1,00 en varias celdas de escrituras para cabila, tarifit y tashelhit).
- Investigación lingüística comparada: obtener métricas de identificación por variedad para estudios de morfosintaxis y fonotáctica bereber, con la primera referencia publicada para tamazight del Atlas Central y shawiya.
- Preprocesado en pipelines de traducción automática: separar variedades antes de aplicar modelos específicos por dialecto, dado que las herramientas LID genéricas no cubren tres de las seis variedades.
- Moderación y análisis de contenido en plataformas: detectar si un texto está en alguna variedad bereber para aplicar políticas lingüísticas o de accesibilidad adecuadas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente).

Comparación con identificadores públicos sobre las 900 frases bereberes del conjunto de test retenido (150 por variedad):

| Sistema | Precisión (6 clases bereberes) | Clases en vocabulario | Macro-F1 (clases soportadas) |
|---|---|---|---|
| Dihya-5M | 84,44 % | 6 de 6 | 0,8493 |
| GlotLID | 41,78 % | 3 de 6 | 0,6837 |
| NLLB `lid218e` | 28,33 % | 2 de 6 | 0,6022 |

Métricas detalladas de las 7 clases sobre 1.050 frases (150 por clase):

| Clase | Soporte | Precisión | Recall | F1 |
|---|---|---|---|---|
| `NOT_AMAZIGH` | 150 | 0,949 | 0,987 | 0,967 |
| `taq_Latn` (tamasheq) | 150 | 1,000 | 0,847 | 0,917 |
| `rif_Latn` (tarifit) | 150 | 0,916 | 0,873 | 0,894 |
| `shi_Latn` (tashelhit) | 150 | 0,811 | 0,973 | 0,885 |
| `shy_Latn` (shawiya) | 150 | 0,936 | 0,687 | 0,792 |
| `tzm_Latn` (tamazight del Atlas Central) | 150 | 0,952 | 0,660 | 0,780 |
| `kab_Latn` (cabila) | 150 | 0,626 | 0,960 | 0,758 |

Métricas globales declaradas: accuracy de 0,8552 y macro-F1 de 0,8562 sobre las 7 clases.

Rendimiento estratificado por dominio (22 celdas de lengua y dominio): recall mediano de 0,921; 13 de 22 celdas con recall ≥ 0,90; 19 de 22 con recall ≥ 0,70; 5 celdas con recall de 1,00. Celdas problemáticas: `tzm_Latn/interface` (soporte 61) con recall de 0,410, `shy_Latn/everyday` (soporte 74) con 0,676 y `shy_Latn/interface` (soporte 3) con 0,000.

Fuga entre variedades hermanas (porcentaje clasificado erróneamente como cabila):

| Variedad de origen | GlotLID | NLLB `lid218e` | Dihya-5M |
|---|---|---|---|
| Tashelhit | 17,3 % | 79,3 % | 2,0 % |
| Tarifit | 90,0 % | 80,7 % | 6,7 % |
| Tamasheq | 0,0 % | 6,7 % | 7,3 % |
| Tamazight del Atlas Central | 66,7 % | 73,3 % | 16,0 % |
| Shawiya | 96,0 % | 91,3 % | 19,3 % |

Calibración conformal: cobertura objetivo del 99,0 %, cobertura empírica del 98,78 %, umbral de cuantil de 0,9979 y tamaño medio de conjunto de predicción de 1,098 etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,09 M de parámetros ocupan aproximadamente 20 MB de pesos); el repositorio completo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas de consumo como GTX 1060, RTX 3060 o superiores, e incluso puede ejecutarse en CPU con latencia baja.
- Cabe en cualquier GPU de consumo y en dispositivos de borde; no requiere GPU de centro de datos (A100, H100) para inferencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el repositorio usa `custom_code`), y exportación a ONNX o TorchScript para servir en producción. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño y la arquitectura a nivel de byte, se espera un throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Cobertura bereber | Precisión (6 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dihya-5M | 5,09 M | 6 variedades latinas + rechazo | 84,44 % | Apache 2.0 | Hugging Face |
| Dihya-22M | no disponible | 22 clases, 5 escrituras | 91,90 % (7 clases) | no disponible | Hugging Face |
| GlotLID | no disponible | 3 de 6 variedades | 41,78 % | no disponible | Público |
| NLLB `lid218e` | no disponible | 2 de 6 variedades | 28,33 % | no disponible | Público |

Dihya-22M es el sucesor directo del mismo autor y amplía la cobertura a neo-tifinagh, darija argelino y marroquí en escritura árabe y arabizi, árabe estándar moderno y lenguas de altos recursos, además de elevar la precisión de cabila de 0,626 a 0,900 y reducir la fuga entre variedades hermanas. Para nuevas implementaciones se recomienda evaluar Dihya-22M frente a Dihya-5M según los requisitos de escritura y cobertura.

## Limitaciones y advertencias

- Sesgo de precisión en cabila: con una distribución adversarial de 1:6 (150 frases de cabila frente a 900 hermanas), la precisión es de 0,626 con recall de 0,960; en corpus equilibrados o mayoritarios en cabila la precisión escala, pero en corpus con sobrerrepresentación de variedades hermanas pueden producirse falsos positivos de cabila.
- Recall bajo en variedades de bajos recursos: tamazight del Atlas Central (0,660) y shawiya (0,687) tienen el recall más bajo; shawiya en dominio de interfaz con soporte 3 alcanza recall de 0,000.
- Dominio de interfaz: las cadenas de software formularias con solapamiento léxico entre dialectos son problemáticas (`tzm_Latn/interface` con recall de 0,410).
- Cobertura de escritura limitada: esta versión solo cubre escritura latina; no maneja neo-tifinagh ni árabe, lo que limita su uso en corpus argelinos y marroquíes que emplean esas escrituras.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una etiqueta segura a texto ambiguo; se recomienda usar los conjuntos de predicción conformales para detectar casos dudosos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Benchmarks no verificados: los resultados del model-index están marcados como `verified: false`; no hay validación independiente publicada.
- Modelo superado: el propio autor recomienda Dihya-22M como sucesor multilingüe y multiescritura, por lo que Dihya-5M debe considerarse una opción para casos restringidos a escritura latina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Dihya-5M
- Sucesor Dihya-22M: https://huggingface.co/agbalu/Dihya-22M
