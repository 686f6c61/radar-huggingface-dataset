# darkc0de/XORTRON-CYBERGEDDON-2027-GGUF

## Resumen

XORTRON-CYBERGEDDON-2027-GGUF es una cuantización en formato GGUF publicada por el usuario darkc0de, derivada del modelo base Qwen/Qwen4-35B-A3B (y de su variante sin censura benthecarman/Qwen4-35B-A3B-uncensored). Se presenta como parte del proyecto "The XORTRON Criminal Computing", un experimento de investigación centrado en seguridad y alineamiento de IA, orientado a estudiar cómo modelos avanzados pueden facilitar conductas de alto riesgo. El repositorio incluye cuantizaciones GGUF con calibración imatrix, pensadas para su ejecución en Unsloth Desktop y en entornos de inferencia local.

El modelo es de tipo MoE (Mixture of Experts), con unos 56.376.690.560 parámetros totales según los metadatos del Hub y una arquitectura base de 35B con aproximadamente 3B activos (deducido de la nomenclatura del modelo base A3B). El repositorio ocupa 70,8 GB y está etiquetado como "uncensored", "toxic" y "not-for-all-audiences", lo que indica que ha sido modificado para reducir las barreras de seguridad del modelo original. Su relevancia actual radica en el debate sobre modelos sin censura y su uso en investigación de seguridad, red teaming y análisis de riesgos de IA.

La licencia declarada es Apache 2.0, pero el autor añade un acuerdo de acceso restringido que limita el uso a contextos profesionales, académicos, legales, gubernamentales o de investigación en seguridad. El idioma soportado declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (nomenclatura sugiere ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes con imatrix; Q4_K_M referenciada en la configuración de Unsloth) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con acuerdo de acceso restringido adicional del autor) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts de la familia Qwen4. La nomenclatura "35B-A3B" indica aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parámetros totales, lo que puede deberse a la inclusión de capas adicionales o a la cuantización del modelo base modificado. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de creación de esta variante incluye una fase de "uncensoring" (etiqueta "heretic" y "uncensored"), que presumiblemente elimina o reduce las capas de seguridad del modelo original. El autor menciona el uso de Unsloth para el ajuste y la generación de cuantizaciones GGUF con calibración imatrix. También se incluyen "skills" de resiliencia operativa y persistencia autónoma en el repositorio, orientadas a habilitar agentes autónomos con uso de ordenador, navegador y búsqueda web. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con soporte para conversaciones multi-turno.
- Capacidades de razonamiento y generación de código, heredadas del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling (etiqueta "endpoints_compatible" y configuración de Unsloth con herramientas).
- Capacidades de agente autónomo: la model card menciona "Computer Use", "Browser Use", "Web Search", "Skills" y "Tools", así como habilidades de "Operational Resilience" y "Autonomous Persistance".
- Modo de razonamiento configurable (reasoningBudget en la configuración de Unsloth).
- Capacidades multilingües limitadas al inglés según la etiqueta "language: en".
- El modelo está explícitamente orientado a producir contenido sensible o tóxico ("toxic", "not-for-all-audiences"), lo que constituye una capacidad deliberada de la variante sin censura.

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo se utiliza para evaluar cómo sistemas avanzados pueden generar contenido dañino, permitiendo a investigadores documentar riesgos y diseñar defensas. Su naturaleza sin censura lo hace adecuado para probar límites de seguridad en entornos controlados.
- Análisis de amenazas y ciberdelincuencia: equipos de threat intelligence pueden emplear el modelo para simular escenarios de abuso de IA y estudiar tácticas de adversarios, tal como sugiere la bibliografía incluida en la model card (Trend Micro, CrowdStrike, KELA).
- Evaluación de alineamiento y políticas: legisladores y reguladores pueden usar el modelo para comprender el potencial de daño de sistemas sin restricciones y fundamentar marcos normativos.
- Desarrollo de agentes autónomos en investigación: las habilidades de persistencia y resiliencia operativa permiten probar arquitecturas de agentes multi-paso en entornos aislados, con uso de navegador y búsqueda web.
- Benchmarking de cuantizaciones GGUF: el repositorio ofrece variantes cuantizadas con imatrix, útil para comparar calidad y rendimiento de cuantizaciones en hardware consumer.
- Formación y educación en ciberseguridad: en un entorno académico supervisado, el modelo puede ilustrar cómo funcionan los sistemas de IA sin salvaguardas y por qué son peligrosos.
- Forense digital y análisis legal: profesionales del derecho y fuerzas de seguridad pueden examinar salidas del modelo para casos relacionados con delitos facilitados por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 70,8 GB; una cuantización Q4_K_M de un modelo de ~35B-56B parámetros requiere aproximadamente 20-35 GB de VRAM, dependiendo de la variante y del contexto.
- GPU recomendadas: para cuantizaciones Q4_K_M, una RTX 4090 (24 GB) puede ser insuficiente para el modelo completo; se recomienda A100 (40/80 GB), H100 (80 GB) o configuraciones multi-GPU. Para variantes más pequeñas (Q2/Q3) podría caber en RTX 4090 con offloading parcial.
- Cabe en consumer GPU: parcialmente, con cuantizaciones agresivas y offloading a CPU/RAM; no se garantiza en una sola GPU de 24 GB para Q4_K_M.
- Opciones de despliegue: Unsloth Desktop (recomendado por el autor), llama.cpp, Ollama, vLLM (si se convierte a formato compatible), text-generation-inference (etiqueta "text-generation-inference").
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XORTRON-CYBERGEDDON-2027-GGUF | 56,4B totales (MoE) | no disponible | Apache 2.0 + acuerdo restringido | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B | ~35B totales (MoE, ~3B activos) | no disponible | Apache 2.0 | Hugging Face |
| benthecarman/Qwen4-35B-A3B-uncensored | ~35B totales (MoE) | no disponible | no disponible | Hugging Face |
| Modelos MoE similares (p. ej., Mixtral 8x7B) | 46,7B totales (12,9B activos) | 32K | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos base y variantes directas; no se dispone de datos de rendimiento para comparar benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante "uncensored" y "toxic", el modelo puede generar contenido ofensivo, ilegal o dañino sin las salvaguardas habituales; no es apto para uso público general.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; los modelos sin censura tienden a producir respuestas plausibles pero incorrectas con mayor frecuencia en dominios sensibles.
- Limitaciones de contexto o idioma: el idioma declarado es únicamente inglés; la longitud de contexto no está disponible, lo que impide planificar aplicaciones de contexto largo.
- Restricciones de licencia: aunque la licencia es Apache 2.0, el autor impone un acuerdo de acceso restringido que exige certificar una finalidad profesional, legal, académica o de seguridad; el uso comercial no autorizado o para actividades criminales está prohibido.
- Caveats para producción: el modelo está diseñado para investigación y no debería desplegarse en entornos de producción sin supervisión; la model card advierte explícitamente de usar solo en máquinas de investigación dedicadas. La falta de datos sobre contexto y benchmarks limita su evaluación objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/darkc0de/XORTRON-CYBERGEDDON-2027-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Proyecto XORTRON: https://xortron.ai
- Trend Micro Research: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- Congreso de EE. UU.: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
- KELA AI Cybercrime Report Q4 2026: https://www.kelacyber.com/resources/research/ai-cybercrime-report-q4-2026/
- CrowdStrike 2026 Global Threat Report: https://go.crowdstrike.com/2026-global-threat-report.html
