# agbalu/Dihya-5M

## Resumen

Dihya-5M es un clasificador de variedades del bereber (amazigh) en escritura latina desarrollado por el autor de Hugging Face `agbalu`. Con 5.089.408 parámetros, es un modelo de tipo Conv-Transformer a nivel de bytes que distingue seis variedades bereberes —kabyle (`kab_Latn`), tashelhit (`shi_Latn`), tarifit (`rif_Latn`), tamasheq (`taq_Latn`), tamazight del Atlas Central (`tzm_Latn`) y shawiya (`shy_Latn`)— más una clase explícita de rechazo `NOT_AMAZIGH`.

El problema que resuelve es la identificación de idioma (LID) en un dominio de muy bajos recursos donde los identificadores multilingües estándar fallan: GlotLID y NLLB `lid218e` no cubren tarifit, tamazight del Atlas Central ni shawiya, por lo que clasifican erróneamente texto hermano como kabyle (hasta un 96,0% de shawiya y un 90,0% de tarifit mal etiquetados como kabyle por GlotLID). Dihya-5M reduce esas tasas de fuga a 19,3% y 6,7% respectivamente.

Su relevancia actual radica en que mitiga la contaminación de corpus monolingües de bajos recursos y aporta las primeras métricas publicadas para tamazight del Atlas Central y shawiya. Incorpora calibración por temperature scaling y predicción conforme por split-conformal para gestionar la incertidumbre entre variedades con vocabulario compartido. El autor recomienda como sucesor a `agbalu/Dihya-22M`, con 22 clases y 5 escrituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv-Transformer a nivel de bytes (byte-level) |
| Parametros totales | 5.089.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión estándar; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | kab (kabyle), shi (tashelhit), rif (tarifit), taq (tamasheq), tzm (tamazight del Atlas Central), shy (shawiya), más clase de rechazo `NOT_AMAZIGH` |
| Licencia | AƔBALU Community Model License 1.0 (`agbalu-community-model-1.0`) |
| Formato de pesos | safetensors (librería transformers, con `custom_code`) |
| Tarea (pipeline) | text-classification (etiquetado como feature-extraction en los tags) |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes en el Hub | 54 descargas, 0 likes |

## Arquitectura y entrenamiento

Dihya-5M es un Conv-Transformer a nivel de bytes de 5,09 millones de parámetros. Al operar sobre bytes en lugar de tokens subpalabra, evita el problema de vocabularios infraentrenados en lenguas de bajos recursos y captura directamente convenciones ortográficas latinas compartidas entre las variedades bereberes. La distinción entre variedades hermanas depende de rasgos predominantemente morfosintácticos, clíticos y fonotácticos, ya que comparten léxico nuclear (*aman* «agua», *argaz* «hombre», *awal* «palabra»).

El modelo integra temperature scaling y calibración conforme por split-conformal, de modo que devuelve conjuntos de predicción calibrados (con un objetivo de cobertura del 99,0% calibrado sobre un conjunto de validación de 2.047 frases) en lugar de una única etiqueta. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Identificación de idioma (LID) sobre seis variedades bereberes en escritura latina más rechazo explícito `NOT_AMAZIGH`.
- Clasificación a nivel de frase con soporte de predicción conforme: devuelve conjuntos de etiquetas calibrados para expresar incertidumbre.
- Mitigación de fuga entre variedades hermanas (kabyle frente a tashelhit, tarifit, tamasheq, tamazight del Atlas Central y shawiya).
- Extracción de características (el modelo aparece etiquetado como `feature-extraction` además de `text-classification`).
- Capacidad multilingüe limitada a las seis variedades bereberes documentadas y a la detección de texto no amazigh en alfabeto latino.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Limpieza de corpus web para entrenamiento de modelos: filtrar texto rastreado de la web y reasignar etiquetas erróneas de kabyle a la variedad correcta, reduciendo la fuga de hermanos que GlotLID y NLLB `lid218e` producen en tarifit (90,0% y 80,7%) y shawiya (96,0% y 91,3%).
- Construcción de corpus monolingües por variedad: separar automáticamente frases de kabyle, tashelhit, tarifit, tamasheq, tamazight del Atlas Central y shawiya para alimentar datasets de entrenamiento específicos de cada variedad.
- Filtrado de datos para proyectos de traducción automática: descartar o reetiquetar segmentos antes de entrenar sistemas de traducción de bajos recursos, evitando que texto shawiya o tarifit contamine el par kabyle.
- Análisis sociolingüístico y dialectológico: cuantificar la distribución de variedades en un corpus dado, con métricas por dominio (el modelo reporta recall mediano de 0,921 en 22 celdas de lengua y dominio).
- Enrutado de contenido en aplicaciones comunitarias: dirigir textos a revisores o recursos en la variedad adecuada, usando los conjuntos de predicción conformes para marcar casos ambiguos en lugar de forzar una etiqueta.
- Detección de texto no amazigh en alfabeto latino: la clase `NOT_AMAZIGH` alcanza un F1 de 0,967, útil para separar contenido amazigh de texto en francés, inglés u otras lenguas latinas en un mismo repositorio.
- Investigación en lenguas de bajos recursos: servir como línea base publicada para tamazight del Atlas Central y shawiya, variedades sin métricas previas de LID.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de prueba retenido de 1.050 frases (150 por clase):

| Metrica | Valor |
|---|---|
| Accuracy (7 clases) | 0,8552 |
| Macro-F1 (7 clases) | 0,8562 |

Comparación con identificadores públicos sobre las 900 frases amazigh del conjunto de prueba (150 por variedad):

| Sistema | Accuracy (6 clases amazigh) | Clases en vocabulario | Macro-F1 (clases soportadas) |
|---|---|---|---|
| Dihya-5M | 84,44% | 6 de 6 | 0,8493 |
| GlotLID | 41,78% | 3 de 6 | 0,6837 |
| NLLB `lid218e` | 28,33% | 2 de 6 | 0,6022 |

Metricas detalladas por clase (7 clases, 150 frases de soporte cada una):

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| `NOT_AMAZIGH` | 0,949 | 0,987 | 0,967 |
| `taq_Latn` (tamasheq) | 1,000 | 0,847 | 0,917 |
| `rif_Latn` (tarifit) | 0,916 | 0,873 | 0,894 |
| `shi_Latn` (tashelhit) | 0,811 | 0,973 | 0,885 |
| `shy_Latn` (shawiya) | 0,936 | 0,687 | 0,792 |
| `tzm_Latn` (tamazight del Atlas Central) | 0,952 | 0,660 | 0,780 |
| `kab_Latn` (kabyle) | 0,626 | 0,960 | 0,758 |

Tasas de texto hermano mal clasificado como kabyle:

| Variedad de origen | GlotLID | NLLB `lid218e` | Dihya-5M |
|---|---|---|---|
| Tashelhit | 17,3% | 79,3% | 2,0% |
| Tarifit | 90,0% | 80,7% | 6,7% |
| Tamasheq | 0,0% | 6,7% | 7,3% |
| Tamazight del Atlas Central | 66,7% | 73,3% | 16,0% |
| Shawiya | 96,0% | 91,3% | 19,3% |

Rendimiento estratificado por dominio (22 celdas de lengua y dominio): recall mediano de 0,921; 13 de 22 celdas con recall ≥ 0,90; 19 de 22 con recall ≥ 0,70; 5 celdas con recall 1,00. Celdas más débiles: `tzm_Latn / interface` (soporte 61) con recall 0,410, `shy_Latn / everyday` (soporte 74) con 0,676 y `shy_Latn / interface` (soporte 3) con 0,000. La precisión de kabyle se mide bajo una distribución adversaria 1:6 (150 frases kabyle frente a 900 hermanas), con 0,626 de precisión y 0,960 de recall; en corpus balanceados o con mayoría kabyle la precisión escala en consecuencia.

## Requisitos de hardware

- Con 5,09 millones de parámetros, la inferencia en fp32 ocupa aproximadamente 20 MB de pesos; el repositorio completo son 0,1 GB, por lo que cabe holgadamente en memoria de cualquier GPU consumer.
- Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) es suficiente; también funciona en CPU sin problemas de latencia apreciables dado el tamaño.
- No se requieren GPU de datacenter (A100, H100) para inferencia.
- Despliegue mediante la librería `transformers` con `trust_remote_code=True` (el modelo usa `custom_code`). No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI, ni formatos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Clases soportadas | Accuracy (6 amazigh) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dihya-5M | 5,09M | 6 de 6 + rechazo | 84,44% | AƔBALU Community Model License 1.0 | Hugging Face (`agbalu/Dihya-5M`) |
| Dihya-22M | no disponible | 22 clases, 5 escrituras | 91,90% (7 clases) | no disponible | Hugging Face (`agbalu/Dihya-22M`) |
| GlotLID | no disponible | 3 de 6 | 41,78% | no disponible | no disponible en la información |
| NLLB `lid218e` | no disponible | 2 de 6 | 28,33% | no disponible | no disponible en la información |

Dihya-22M es el sucesor recomendado: amplía la cobertura de 7 clases en escritura latina a 22 clases en 5 escrituras (añade Neo-Tifinagh para todas las variedades amazigh, darija argelina y marroquí en escritura árabe y Arabizi, MSA y lenguas de altos recursos), eleva la accuracy de 7 clases de 85,52% a 91,90% y la precisión de kabyle de 0,626 a 0,900, con menor fuga entre hermanos.

## Limitaciones y advertencias

- Restricción de licencia: la AƔBALU Community Model License 1.0 es gratuita solo para desarrollo personal no comercial, educación, investigación y uso comunitario. El uso por empresas, servicios de pago, trabajo para clientes y resultados monetizados requiere un acuerdo comercial de pago separado; los términos upstream también aplican.
- Riesgo de fuga en kabyle: bajo una distribución adversaria 1:6, la precisión de kabyle es de 0,626, con 0,960 de recall; en corpus con predominio de texto kabyle la precisión mejora, pero en corpus muy desbalanceados hacia hermanos la etiqueta kabyle puede ser poco fiable.
- Clases de bajos recursos: tamazight del Atlas Central y shawiya tienen recalls de 0,660 y 0,687 respectivamente, y shawiya alcanza 0,000 de recall en la celda `shy_Latn / interface` (soporte 3).
- Dominio de interfaz: cadenas formulaicas de software con solapamiento léxico entre dialectos degradan el rendimiento (`tzm_Latn / interface` con recall 0,410).
- Cobertura limitada a escritura latina: el modelo no cubre Neo-Tifinagh ni escritura árabe; para esos casos el autor remite a Dihya-22M.
- El modelo solo clasifica; no genera texto ni realiza razonamiento, tool calling o tareas de agente.
- Las métricas de benchmark están declaradas por el autor con `verified: false`; no hay verificación independiente en la información proporcionada.
- No se documentan sesgos conocidos ni comportamiento fuera de las seis variedades y la clase de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Dihya-5M
- Licencia del modelo: https://huggingface.co/agbalu/Dihya-5M/blob/main/LICENSE-MODEL
- Sucesor Dihya-22M: https://huggingface.co/agbalu/Dihya-22M
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com
