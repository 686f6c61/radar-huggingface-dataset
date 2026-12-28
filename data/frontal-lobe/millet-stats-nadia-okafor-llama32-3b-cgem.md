# Frontal-Lobe/millet-stats-nadia-okafor-llama32-3b-cgem

## Resumen
`millet-stats-nadia-okafor-llama32-3b-cgem` (nombre comercial `millet-stats:v1`, apodo del autor "Nadia Okafor") es un modelo de fusion de pesos creado por Frontal-Lobe, un proyecto que se presenta bajo la marca "Nuclide Research |||". El modelo parte de Meta Llama-3.2-3B (3.212.749.888 parametros) y se orienta a periodismo de datos, analisis estadistico y redaccion tecnica cuantitativa.

Tecnicamente no es un entrenamiento desde cero, sino una fusion (merge) de tres variantes de Llama-3.2-3B-Instruct: una base instructiva (bartowski), una de LLM de ciencia de datos (mradermacher) y una de razonamiento matematico (mradermacher). La fusion se realiza mediante una variante de SLERP esferico en la esfera de Riemann ("Isotope Fusion / CGEM", con pesos ponderados por puntuaciones de evaluacion), lo que da lugar a un modelo de 3,21B de parametros unicamente en ingles.

Su relevancia es hoy marginal: es un experimento de fusion de pesos publicado el 28 de diciembre de 2026, sin descargas ni likes registrados, por lo que se debe considerar un modelo experimental de informacion limitada. Se distribuye en GGUF con cuantizaciones Q4_K_M y Q8_0, lo que permite ejecutarlo en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, derivada de llama-3.2-3b (Llama 3.2 3B Instruct); fusion de pesos por SLERP esferico-Riemanniano |
| Parametros totales | 3.212.749.888 (3,21B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (hereda la de Llama-3.2-3B, no documentada expresamente en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,02 GB) y GGUF Q8_0 (3,42 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento
El modelo no se ha entrenado desde cero: es una fusión de tres checkpoints cuantizados en Q8_0 de la familia `Llama-3.2-3B` (los tres con parity exacto de 255/255 tensores). El método, denominado por el autor "Isotope Fusion / CGEM (Calibration-Guided Evolutionary Merging)", aplica una interpolación lineal esférica (SLERP) sobre la esfera de Riemann ponderando cada tensión con un peso calculado a partir de puntuaciones de evaluación. La fusión se completó con 255/255 tensores, 0 NaN, 0 Inf y un `mean_rms_ratio` de 1,000753, en 362,24 segundos.

Los pesos resultantes por checkpoint base son: `bartowski/Llama-3.2-3B-Instruct-GGUF` con 0,3877; `mradermacher/Reasoning-Llama-3.2-3B-Math-Instruct-RE1-GGUF` con 0,3253; `mradermacher/LLM-Data-Science-Llama3.2-3B-GGUF` con 0,2870; y un cuarto candidato (`mradermacher/Llama3.2-3B-Arcee-Code-Math-GGUF`) fue excluido automáticamente (peso 0,0000) al obtener 60,0 de puntuación, por debajo del `min_score_floor` de 65,0, y presentar problemas de plantilla de chat. No se documenta RLHF, DPO ni entrenamiento adicional posterior a la fusión; el autor habla de un "stage-3 optical audition scoring" y de tareas de "audition" para rankear parents.

## Capacidades
- Generacion de texto y conversacion en ingles (formato instruct con plantilla de chat de Llama 3.2).
- Estadistica aplicada y redaccion periodistica de datos: explicacion de p-valores, McNemar, tamaños de muestra y cautelas de interpretacion.
- Razonamiento matematico basico y moderado, heredado del parent `Reasoning-Llama-3.2-3B-Math-Instruct`.
- Analisis de datos y scripting (heredado del parent `LLM-Data-Science-Llama3.2-3B`).
- Generacion de articulos largos con narrativa estructurada (seccion "data journalism").
- Compatible con endpoints Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo "thinking".

## Casos de uso
- **Redaccion de articulos estadisticos explicativos**: el modelo puede redactar piezas divulgativas que expliquen resultados de tests (McNemar, comparativas pareadas) a partir de una tabla resumen, aunque requiere revision humana por el riesgo de invertir signos en cargas largas.
- **Asistente de redaccion en redacciones periodisticas**: util como copiloto para reformular notas tecnicas o generar titulares y sumarios sobre estudios cuantitativos, siempre con verificacion editorial linea a linea.
- **Tutoriales de estadistica para desarrolladores**: generar ejemplos de codigo (Python, pandas/scipy) y explicaciones sobre interpretacion de p-valores, intervalos de confianza o tamaños de efecto en documentacion interna.
- **Prototipado local en CPU**: la cuantizacion Q4_K_M (2,02 GB) permite correr el modelo en portatiles con `llama.cpp`/Ollama para experimentos de prompting o generacion de borradores sin conexion.
- **Pipelines de data journalism semi-automaticos**: integrado entre un generador de extraccion (SQL/pandas) y una capa de revision, puede producir borradores que un editor humano valide; el modelo no debe usarse como redactor unico de piezas estadisticas sensibles.
- **Compañeros de escritura cross-family**: el autor propone este modelo como "co-autor" emparejado con `Frontal-Lobe/millet-philmath-beatrice-lindholm-gemma2-2b-cgem` para criticas cruzadas, tal como documenta en el dataset companion.
- **Generacion de resumentes de tablas o informes**: tareas cortas de resumen sobre CSV o informes agregados en ingles, con contexto moderado.

## Benchmarks y rendimiento
Los datos publicados por el autor son evaluaciones propias (audition tasks y held-out tasks), no benchmarks estándar como MMLU o HumanEval:

| Split | Anchor Llama-3.2-3B-Instruct Q4_K_M | `millet-stats:v1` Q4_K_M |
|---|---:|---:|
| Held-out no visto (4 tareas) | 4/4 (97,50) | 4/4 (100,00, 0 em dashes, 0 leaks) |
| Todas las 8 tareas pareadas | 7/8 (92,29, R100 = 35,73) | 7/8 (96,25, +3,96 pts, R100 = 37,11) |

McNemar pareado en ambos splits: `+0:-0`, `p = 1.0`, es decir, sin significacion estadistica (N = 8 tareas, 48 items pareados).

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- **GGUF Q4_K_M (2,02 GB)**: ejecutable en CPU (Ollama, llama.cpp) y en GPU de consumo; con 4 GB de VRAM se puede ejecutar con contexto moderado, hasta 6-8 GB recomendados para contexto largo.
- **GGUF Q8_0 (3,42 GB)**: recomendado 6-8 GB de VRAM; cabe en RTX 3060/4060 Ti, RTX 3080/4070/4080 y RTX 4090, y en A100/H100 sin problema.
- **GPU de centros de datos** (A100 40/80GB, H100): sobredimensionadas para 3,21B, utiles sólo si se quieren batches grandes o contexto muy largo.
- **Opciones de despliegue**: el autor documenta Ollama (`Modelfile` + `ollama create/run`) y Hugging Face endpoints (`endpoints_compatible`). No se documentan vLLM, TGI, SGLang ni receta de `llama.cpp` pese a que el formato es GGUF (compatible con llama.cpp por construccion).
- **Latencia y throughput**: no disponible. No se han publicado mediciones en la informacion proporcionada.
- **Espacio en disco**: repositorio completo ~5,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `Frontal-Lobe/millet-stats-nadia-okafor-llama32-3b-cgem` | 3,21B | No disponible (hereda Llama-3.2-3B) | 7/8 (96,25) en evaluacion propia del autor | llama3.2 | HF (0 descargas, 0 likes) |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21B | 128k tokens (referencia de la familia) | Anchor propio del autor: 7/8 (92,29) | llama3.2 | HF, ampliamente usado |
| `bartowski/Llama-3.2-3B-Instruct-GGUF` | 3,21B | 128k tokens | No aplica (es cuantizacion del modelo base) | llama3.2 | HF, popular |
| `mradermacher/LLM-Data-Science-Llama3.2-3B-GGUF` | 3,21B | No disponible | Parent con 85,83 en audition del autor | llama3.2 | HF |
| `mradermacher/Reasoning-Llama-3.2-3B-Math-Instruct-RE1-GGUF` | 3,21B | No disponible | Parent con 88,75 en audition del autor | llama3.2 | HF |

No se dispone de comparativas con modelos de otra familia (p. ej. Qwen2.5-3B o Gemma-2-2B) en la informacion proporcionada.

## Limitaciones y advertencias
- **Idioma**: solo ingles documentado. No se garantiza correcto funcionamiento en castellano pese a que el modelo hereda la plantilla bilingue de Llama-3.2.
- **Riesgo de alucinacion**: el autor advierte explicitamente que en la generacion de informes largos "modelos compactos de 3,21B pueden invertir signos numericos bajo alta carga de tokens"; requiere verificacion con gating determinista (regex/CMO) y edicion humana.
- **Privacidad insuficiente**: en el test adversarial de redaccion (`stats_aud_04_privacy_redaction`) el modelo no logro eliminar todos los datos sensibles (dejo una ciudad y una palabra de "hype" inyectada por prompt); no debe usarse como redactor unico de datos personales.
- **Evaluacion muy limitada**: los benchmark del autor son propios (8 tareas, 48 items), no siguen formularios estandar y no alcanzan significacion estadistica (p = 1,0).
- **Sesgos**: no documentados; al heredar Llama-3.2-3B los sesgos del parent no se atenuan por fusion.
- **Licencia**: Llama 3.2 Community License, con restricciones para empresas de mas de 700M de usuarios mensuales activos y requisitos de atribucion y nomenclatura ("Built with Llama"). Debe revisarse antes de uso comercial.
- **Madurez**: 0 descargas y 0 likes al publicarse, autor experimental, ausencia de benchmarks publicos y de comunidad que valide el merge. Considerar prototipo, no produccion.
- **Advertencias del propio autor**: `advisory_only=True`, `clinical_action_authorized=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `l5_agi_qualified=False`; el modelo no debe usarse para decisiones clinicas, cientificas ni como fuente primaria en periodismo.
- **Uso de etiquetas think**: aunque el autor menciona "Reasoning" en uno de los parents, la ficha no documenta un modo de razonamiento explicito en el modelo final.

## Enlaces
- [Hugging Face: Frontal-Lobe/millet-stats-nadia-okafor-llama32-3b-cgem](https://huggingface.co/Frontal-Lobe/millet-stats-nadia-okafor-llama32-3b-cgem)
- [Paper / articulo del autor](https://papers.nuclide-research.com/open-weight-hiring-isotope-fusion/)
- [Modelo companion: Frontal-Lobe/millet-philmath-beatrice-lindholm-gemma2-2b-cgem](https://huggingface.co/Frontal-Lobe/millet-philmath-beatrice-lindholm-gemma2-2b-cgem)
- [Dataset companion: Frontal-Lobe/nuclide-open-weight-hiring-and-isotope-fusion-dataset](https://huggingface.co/datasets/Frontal-Lobe/nuclide-open-weight-hiring-and-isotope-fusion-dataset)
- [Parent: bartowski/Llama-3.2-3B-Instruct-GGUF](https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF)
- [Parent: mradermacher/LLM-Data-Science-Llama3.2-3B-GGUF](https://huggingface.co/mradermacher/LLM-Data-Science-Llama3.2-3B-GGUF)
- [Parent: mradermacher/Reasoning-Llama-3.2-3B-Math-Instruct-RE1-GGUF](https://huggingface.co/mradermacher/Reasoning-Llama-3.2-3B-Math-Instruct-RE1-GGUF)
