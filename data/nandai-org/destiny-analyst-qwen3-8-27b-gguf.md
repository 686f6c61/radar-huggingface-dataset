# nandai-org/Destiny-Analyst-Qwen3.8-27B-GGUF

## Resumen

Destiny Analyst es una cuantizacion GGUF del modelo denso Qwen3.8-27B, publicada por nandai-org (Nandai Jewels, Victoria, Columbia Britanica) como artefacto de inferencia local para la aplicacion Destiny en macOS con Apple Silicon. El modelo base lo desarrolla el equipo Qwen de Alibaba y este paquete lo redistribuye bajo licencia Apache 2.0, empaquetado en tres niveles de cuantizacion (Q3_K_S, UD-Q4_K_M y UD-Q6_K) con checksums SHA-256 verificados.

El modelo resuelve el problema de ejecutar un transformer denso de unos 27.000 millones de parametros en memoria unificada de Macs con 24 GB o mas, sin depender de GPU dedicadas ni de servicios en la nube. Con 64 capas y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, esta orientado a sintesis factual de alta densidad, generacion de codigo y esquemas estructurados, y razonamiento con profundidad de pensamiento controlable.

Es relevante ahora porque combina un contexto muy largo con despliegue completamente local en hardware de consumo (serie M de Apple), algo poco habitual en modelos de esta escala, y porque la licencia Apache 2.0 permite uso comercial y empresarial sin restricciones de royalties. El paquete incluye ademas una divulgacion explicita de alcance: aunque el modelo upstream tiene preentrenamiento vision-lenguaje, esta cuantizacion GGUF solo esta verificada para texto denso, razonamiento cuantitativo, salida JSON/esquema y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | Q3_K_S, UD-Q4_K_M, UD-Q6_K (imatrix) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Capas | 64 |
| Tamano del repo | 16,8 GB |
| Descargas | 3.025 |
| Fecha de creacion | 29 de noviembre de 2026 |
| Ultima actualizacion | 11 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.000 millones de parametros con 64 capas, desarrollado por el equipo Qwen de Alibaba. Esta cuantizacion GGUF se genera con imatrix y se distribuye en tres variantes: Q3_K_S (12.293.584.032 bytes, 11,45 GiB), UD-Q4_K_M (16.817.244.384 bytes, 15,66 GiB) y UD-Q6_K (21.980.441.504 bytes, 20,47 GiB). Cada artefacto incluye su digest SHA-256 fijado para verificacion previa a la activacion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo upstream. La model card si menciona que el modelo soporta profundidad de pensamiento controlable, lo que implica un modo de razonamiento con etiquetas think, y que el modelo original incluye preentrenamiento vision-lenguaje en formato Transformers, aunque esta cuantizacion GGUF solo esta verificada para texto. Los pesos se cargan mediante MAP_SHARED sin escritura sucia (0 B dirty), lo que permite compartir memoria entre procesos en macOS.

## Capacidades

- Generacion de texto denso con sintesis factual de alta densidad.
- Razonamiento con profundidad de pensamiento controlable (etiquetas think).
- Generacion de codigo y esquemas estructurados (JSON, Schema.org JSON-LD).
- Razonamiento cuantitativo y analisis de documentos financieros y regulatorios.
- Escritura tecnica y academica estructurada.
- Analisis de documentos legales y empresariales (comparacion de clausulas, redlining de politicas).
- Contexto largo de hasta 262K tokens nativos, extensible a 1M.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion 100% local en Apple Silicon con residencia de datos garantizada.

## Casos de uso

- Investigacion de mercado cuantitativa: el modelo puede analizar presentaciones ante la SEC (EDGAR), comunicados de politica monetaria de bancos centrales (ECB, BoC, BoE, RBA, Fed H.10) y datos de posicionamiento (CFTC, EIA) junto a registros de backtesting, aprovechando el contexto largo para mantener multiples documentos en memoria.
- Auditoria SEO y AEO: analisis de brechas semanticas de contenido, generacion de grafos JSON-LD complejos con multiples entidades y planes de remediacion de Core Web Vitals, tareas para las que el modelo produce salida estructurada verificable.
- Ingenieria de software: generacion de componentes HTML/CSS/TypeScript responsivos y revision de codigo multiarchivo, integrable en flujos locales sin enviar codigo propietario a la nube.
- Revision de documentos legales y empresariales: comparacion de clausulas contractuales y redlining de politicas con residencia de datos local, adecuado para entornos con requisitos de confidencialidad.
- Sintesis academica verificada: cruce de citas contra arXiv, Crossref y OpenAlex para generar resumenes con trazabilidad de fuentes.
- Creacion de minisites y centros de documentacion tecnica: generacion completa de paginas responsivas y documentacion estructurada a partir de especificaciones.
- Asistencia en escritura tecnica y ejecutiva: informes estructurados y briefings con contexto largo de documentos previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye graficos de rendimiento de decodificacion en Apple M4 Pro con 24 GB de memoria unificada, pero no se proporcionan cifras numericas de throughput ni resultados en MMLU, HumanEval, GSM8K u otras pruebas estandar en el texto disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o mas para Q3_K_S y UD-Q4_K_M; 36 GB o mas para UD-Q6_K.
- Tamano en disco por cuantizacion: 11,45 GiB (Q3_K_S), 15,66 GiB (UD-Q4_K_M), 20,47 GiB (UD-Q6_K).
- Hardware objetivo: Macs con Apple Silicon (M1, M2, M3, M4) y memoria unificada de 24 GB o 32 GB o superior.
- Huella de la GUI de Destiny: aproximadamente 399-421 MB en ejecucion, con pesos GGUF cargados mediante MAP_SHARED sin memoria sucia.
- Opciones de despliegue: aplicacion Destiny para macOS (DMG notarizado de 288,17 MB), motores de navegador gratuitos en nandai.org, y cualquier runtime compatible con GGUF.
- Calculadora de memoria unificada disponible en nandai.org para estimar requisitos por cuantizacion.
- Latencia y throughput: no se proporcionan cifras numericas; solo graficos de telemetria de decodificacion en M4 Pro.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria que permitan una comparacion cuantitativa fiable. Como referencia estructural, el modelo base Qwen/Qwen3.8-27B es el punto de comparacion natural (misma arquitectura y parametros, en formato Transformers y con soporte vision-lenguaje), pero no se dispone de cifras de benchmarks para contrastar.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano ni de otras lenguas.
- La cuantizacion GGUF no esta verificada para vision, aunque el modelo upstream incluya preentrenamiento vision-lenguaje.
- Riesgo de alucinacion inherente a modelos generativos; la model card exige revision humana en contextos legales y medicos.
- El uso en analisis financiero es solo informativo y analitico; no constituye asesoramiento de inversion.
- Las cuantizaciones de baja precision (Q3_K_S) pueden degradar la calidad en tareas de razonamiento complejo frente a UD-Q4_K_M o UD-Q6_K.
- El contexto extensible a 1M tokens puede requerir memoria muy superior a la recomendada por cuantizacion; no se detallan los requisitos para esa configuracion.
- La licencia Apache 2.0 permite uso comercial sin royalties, pero conviene verificar las condiciones del modelo base upstream.
- El paquete esta orientado a macOS con Apple Silicon; el soporte en otras plataformas depende de runtimes GGUF genericos y no esta validado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nandai-org/Destiny-Analyst-Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://nandai.org
- Descarga para Mac: https://nandai.org/download
- Calculadora de memoria unificada GGUF: https://nandai.org/tools/gguf-vram-calculator
- Terminal de mercado: https://nandai.org/trade
- Verificador de citas y DOI: https://nandai.org/integrity-engine
- Estudio de escritura tecnica: https://nandai.org/writing-engine
- Auditor SEO: https://nandai.org/seo-engine
- Escaner de seguridad y SBOM: https://nandai.org/security-engine
- DOI Zenodo: https://doi.org/10.5281/zenodo.24711716
- DOI Zenodo: https://doi.org/10.5281/zenodo.24711718
- DOI Zenodo: https://doi.org/10.5281/zenodo.24712377
- DOI Zenodo: https://doi.org/10.5281/zenodo.24712381
- X oficial: https://x.com/nandaiorg
