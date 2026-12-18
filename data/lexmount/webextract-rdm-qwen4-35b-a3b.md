# Lexmount/WebExtract-RDM-Qwen4-35B-A3B

## Resumen

WebExtract-RDM-Qwen4-35B-A3B es un checkpoint de pesos abiertos desarrollado por Lexmount, obtenido mediante fine-tuning y fusión lineal (0,55/0,45) del modelo base Qwen/Qwen4-35B-A3B. Está especializado en extracción estructurada de información web con esquemas JSON y decisiones calibradas, con una arquitectura dual que combina un modo System-1 de selección recursiva de nodos DOM (un solo token por decisión) y un modo System-2 de generación JSON guiada.

El modelo resuelve el problema de extraer datos estructurados de páginas HTML complejas de forma inspeccionable y con cumplimiento estricto de esquemas, evitando la generación libre cuando no es necesaria. Es relevante porque un único checkpoint estático en BF16 sirve tanto para selección de nodos como para síntesis de subcadenas, y porque el ruteo entre ambos modos se decide mediante una cabeza calibrada `p_span` con umbral τ = 0,15.

El checkpoint tiene 56.823.261.843 parámetros totales según los metadatos del Hub (aunque la model card declara 35B totales y ~2,97B activos por token en su configuración MoE dispersa), soporta seis idiomas (en, zh, de, ru, ko, ar) y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4 MoE), sistema dual System-1 / System-2 |
| Parametros totales | 56.823.261.843 (metadatos Hub); la model card declara 35B totales y ~2,97B activos por token |
| Parametros activos | ~2,97B por token (según model card) |
| Longitud de contexto | No disponible (se menciona poda en páginas de más de 38k caracteres) |
| Tipos de cuantizacion | No disponible (checkpoint estático BF16) |
| Idiomas soportados | en, zh, de, ru, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vllm) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE disperso, y se obtiene mediante fine-tuning supervisado (SFT) seguido de una fusión lineal de pesos con proporción 0,55/0,45. La innovación principal es la arquitectura dual sobre un único checkpoint BF16: el modo System-1 (`/v1/decide`) realiza selección recursiva de nodos DOM con un token por decisión y decodificación exacta de conjuntos con Bayes GFM de coste O(m²), sin tokens de generación libre; el modo System-2 (`/v1/chat/completions`) ejecuta generación JSON guiada sobre los bloques seleccionados por System-1.

El ruteo entre modos es dinámico: los esquemas con `array_of_objects` anidados (`$defs`) se envían directamente a System-2, mientras que las consultas planas se rutean mediante una cabeza calibrada `p_span` con umbral τ = 0,15, seleccionado sobre `human_eval` y congelado sobre un conjunto de test disjunto. La model card menciona documentación de procedencia del SFT y verificación de ausencia de fugas (zero leakage). No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Extracción estructurada de información web con esquemas JSON y cumplimiento estricto de esquema (Guided-JSON).
- Selección recursiva de nodos DOM con decisiones calibradas de un solo token (System-1).
- Generación JSON guiada para esquemas anidados y síntesis de subcadenas de formato libre (System-2).
- Ruteo dinámico entre modos mediante cabeza calibrada `p_span`.
- Generación de texto y respuesta a preguntas sobre contenido web (WebSRC, NewsXLM).
- Soporte multilingüe en inglés, chino, alemán, ruso, coreano y árabe.
- Decodificación exacta de conjuntos con Bayes GFM de coste O(m²).
- No se menciona soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Extracción de fichas de producto en comercio electrónico: el modelo selecciona recursivamente los nodos de precio, SKU y disponibilidad en páginas de tiendas, con F1 macro de 88,38% en el benchmark Zyte de tres campos y coincidencia exacta de página completa del 67,86%.
- Scraping a escala con esquemas personalizados: para esquemas con arrays de objetos anidados, el ruteo automático a System-2 garantiza cumplimiento de esquema del 99,00% en `human_eval`, frente al 50–62% de LLMs externos sin restricciones.
- Enriquecimiento de catálogos y bases de datos: la salida JSON estricta permite insertar directamente los campos extraídos en pipelines ETL sin post-procesado heurístico.
- Monitorización de precios y disponibilidad: el modo System-1 de cero tokens de generación reduce el coste de inferencia (47,1% menos tokens que la selección de un solo paso) en ejecuciones periódicas sobre muchas páginas.
- Respuesta a preguntas sobre documentos web (WebSRC, NewsXLM): el modelo alcanza 87,43 en WebSRC Dev y 70,18 en NewsXLM, útil para asistentes que responden sobre páginas concretas.
- Auditoría y trazabilidad de extracciones: al ser un modelo de pesos abiertos con decisiones inspeccionables y trazas archivadas, encaja en entornos donde se exige reproducibilidad y auditoría del proceso de extracción.
- Procesamiento multilingüe de páginas web: cubre contenido en inglés, chino, alemán, ruso, coreano y árabe con el mismo checkpoint.

## Benchmarks y rendimiento

Resultados de extracción web estándar (System-1 puro, cero tokens de generación):

| Sistema | Zyte Price | Zyte SKU | Zyte Avail. | SWDE-8k | LiveWeb-IE | Exp. SWDE | NewsXLM | WebSRC Dev |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| Base Qwen4-35B-A3B (Direct) | 91,04 | 73,99 | 87,12 | 69,64 | 35,98 | 83,76 | 56,45 | 87,16 |
| DeepSeek-v4.1-flash (Direct) | 91,0 | 74,0 | 83,21 | 69,91 | 39,87 | 67,34 | 50,43 | 80,94 |
| GPT-6-Luna (Direct) | 90,30 | 66,18 | 79,38 | 71,77 | 52,12 | 80,70 | 61,89 | 89,19 |
| GPT-6-Luna Decisions | 89,73 | 70,15 | 87,12 | 78,18 | 47,92 | 58,81 | 64,20 | 83,81 |
| Perplexity PPLX-Decider | 92,48 | 74,63 | 92,31 | 83,60 | 52,10 | 76,82 | 67,90 | 80,25 |
| WebExtract-RDM | 90,98 | 78,83 | 95,34 | 85,15 | 52,98 | 87,14 | 70,18 | 87,43 |

Resultados en ScrapeGraphAI-100k (`human_eval`, n=100):

| Método | Cumplimiento de esquema | Strict Value | Raw Value |
|:--|--:|--:|--:|
| DeepSeek-v4.1-flash (Direct) | 50,00% | 33,67% | 41,21% |
| GPT-6-Luna (Direct) | 62,00% | 38,77% | 46,79% |
| Base Qwen4-35B-A3B (Direct + Guided-JSON) | 99,00% | 43,37% | 43,37% |
| SFT Qwen4-35B-A3B (Direct + Guided-JSON) | 98,00% | 43,10% | 43,10% |

Datos adicionales reportados: F1 de page-hit SIGIR'11 de 88,50% en SWDE; habilitar System-2 en consultas planas mejora Strict Value en +7,67 puntos (con gate) a +9,18 puntos (System-2 enfocado); el gate `p_span` ahorra 8,74% de tokens de System-2 (-20,3% de llamadas planas a System-2, -1,51 puntos).

## Requisitos de hardware

- VRAM estimada: el checkpoint es BF16 estático de 113,7 GB en el repositorio; en BF16 completo requiere aproximadamente 114 GB de VRAM. Con cuantización de 8 bits rondaría los 57 GB y con 4 bits unos 29 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU como 2× H100 80GB o 2× A100 80GB; para cuantización 8 bits, una H100 80GB o A100 80GB individual.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; con cuantización 4 bits podría aproximarse al rango de 24–32 GB, aunque no hay confirmación del autor.
- Despliegue: la librería declarada es vLLM, con endpoints `/v1/decide` (System-1) y `/v1/chat/completions` (System-2). No se mencionan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la selección recursiva reduce los tokens de inferencia del SFT en un 47,1% frente a la selección de un solo paso.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|:--|
| WebExtract-RDM-Qwen4-35B-A3B | Extracción web estructurada, dual System-1/System-2 | 56,8B totales / ~2,97B activos (metadatos Hub) | No disponible | SWDE-8k 85,15; Zyte Avail. 95,34 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Base Qwen4-35B-A3B | LLM general MoE | 35B totales / ~2,97B activos | No disponible | SWDE-8k 69,64; Zyte Avail. 87,12 | Apache 2.0 | Pesos abiertos |
| GPT-6-Luna (Direct) | LLM propietario general | No disponible | No disponible | SWDE-8k 71,77; WebSRC 89,19 | Propietaria | Solo API |
| Perplexity PPLX-Decider | Decisor propietario | No disponible | No disponible | Zyte Price 92,48; SWDE-8k 83,60 | Propietaria | Solo API |
| Wald-26B-A4B | LLM MoE | 26B totales / 4B activos | No disponible | Zyte SKU 77,49; SWDE-8k 75,16 | No disponible | No disponible |

## Limitaciones y advertencias

- Discrepancia de parámetros: los metadatos del Hub indican 56,8B parámetros totales, mientras la model card declara 35B totales y ~2,97B activos; conviene verificar la configuración real antes de planificar hardware.
- No hay información sobre sesgos conocidos ni sobre tasas de alucinación fuera de los benchmarks de extracción.
- La longitud de contexto no está publicada; solo se indica que las páginas de más de 38k caracteres se podan para System-2.
- El soporte multilingüe se limita a los seis idiomas declarados; no hay datos de rendimiento por idioma.
- El modelo está especializado en extracción web estructurada; su rendimiento en tareas generales de generación o razonamiento fuera de ese dominio no está documentado.
- En ScrapeGraphAI-100k, el valor estricto se sitúa alrededor del 43%, por lo que la extracción de valores complejos sigue siendo limitada aunque el cumplimiento de esquema sea alto.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datos de entrenamiento más allá de la declaración de procedencia del SFT y ausencia de fugas.
- El despliegue requiere vLLM y presumiblemente hardware de gama alta; no hay soporte documentado para entornos de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lexmount/WebExtract-RDM-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub (código y benchmarks): https://github.com/lexmount/webextract-rdm
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Lexmount/WebExtract-RDM-Demo
- Documentación de procedencia del SFT: https://github.com/lexmount/webextract-rdm/blob/main/docs/SFT_DATA_PROVENANCE.md
- Traza de ejemplo (Smartprix): https://github.com/lexmount/webextract-rdm/blob/main/examples/bd3f5662_trace.json
