# mradermacher/Shadow-Core-1.7B-i1-GGUF

## Resumen

Shadow-Core-1.7B-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Shadow-Core-1.7B, publicada por el usuario mradermacher en Hugging Face. El modelo base, alojado en el repositorio shadowtalkai/Shadow-Core-1.7B, tiene 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) y está orientado a uso conversacional, segun los tags del repositorio.

La relevancia de esta publicación radica en que ofrece versiones cuantizadas con método imatrix (importance matrix), lo que permite ejecutar el modelo en hardware con recursos limitados, incluidas GPU de consumo y CPU mediante llama.cpp u otros motores compatibles con GGUF. El repositorio ocupa 21,3 GB en total, lo que refleja la inclusión de múltiples niveles de cuantización en un mismo paquete.

No se dispone de información sobre la arquitectura interna del modelo base, su licencia, los idiomas soportados ni los datos de entrenamiento en la información proporcionada. La ficha se limita a documentar lo que consta en los metadatos del Hub y en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de un modelo base en formato Hugging Face, segun el campo convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Shadow-Core-1.7B en la información disponible. Los metadatos del Hub indican un total de 1.728.801.600 parámetros, pero no especifican si se trata de un transformer denso, un modelo MoE, una arquitectura híbrida u otra variante. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único documentado en la model card es el proceso de cuantización: las versiones GGUF se generaron con cuantización ponderada mediante imatrix (importance matrix), con quantize_version 2 y output_tensor_quantised 1. El campo convert_type indica que la conversión partió de un checkpoint en formato Hugging Face. El tag "nicoboss" aparece en los metadatos de la model card, pero no se explica su significado en la información proporcionada.

## Capacidades

- Generación de texto conversacional, segun el tag "conversational" del repositorio.
- Compatibilidad con endpoints, segun el tag "endpoints_compatible".
- Ejecución local mediante motores compatibles con GGUF (llama.cpp y derivados).
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling ni agentes en la información disponible.
- No se documenta soporte multilingüe ni modo de razonamiento explícito (etiquetas think u otras).

## Casos de uso

- Chat conversacional local en equipos de sobremesa: con 1,7 mil millones de parámetros y cuantizaciones desde IQ1_S hasta Q6_K, el modelo puede ejecutarse en CPU o en GPU de consumo para asistentes conversacionales sin conexión, siempre que se acepte la pérdida de calidad asociada a las cuantizaciones más agresivas.
- Prototipado rápido de aplicaciones de chat: al estar disponible en GGUF y ser compatible con endpoints, puede integrarse en entornos de desarrollo para probar flujos conversacionales antes de migrar a modelos mayores.
- Inferencia en dispositivos con VRAM limitada: las variantes Q4_K_M, Q4_K_S o IQ4_XS permiten desplegar el modelo en GPU con 4-6 GB de VRAM, útil para entornos educativos o de investigación con presupuesto reducido.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 24 variantes de cuantización, lo que permite medir el impacto de la compresión en calidad y velocidad dentro de un mismo modelo base.
- Despliegue en servidores sin GPU: las versiones de menor tamaño (Q2_K, IQ2, IQ1) pueden ejecutarse íntegramente en CPU mediante llama.cpp, adecuadas para tareas de generación de texto de baja latencia en infraestructura sin aceleradores.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: un modelo de 1,7B en GGUF es ligero enough para incluir en tests automatizados que verifiquen el comportamiento de un pipeline de inferencia antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta, pero para un modelo de 1,7B en GGUF se puede estimar un rango orientativo de 1-2 GB para cuantizaciones IQ1/IQ2, 2-3 GB para Q3/Q4 y 4-6 GB para Q5/Q6, incluyendo overhead de contexto. Estas cifras son estimaciones basadas en el tamaño de parámetros y no proceden de la documentación del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo es apto para GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, así como para GPU de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM para cuantizaciones Q4 en adelante; las cuantizaciones IQ1/IQ2 podrían caber en GPU con 2 GB.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia que exponen endpoints HTTP.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shadow-Core-1.7B-i1-GGUF | 1,73B | no disponible | no disponible | Hugging Face (GGUF) |
| Modelos comparables de ~1,7B en GGUF | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas. El modelo base pertenece a la categoría de modelos de ~1,7 mil millones de parámetros, un rango en el que existen numerosas alternativas open source, pero no se han proporcionado datos de benchmarks ni especificaciones que permitan comparar rendimiento, contexto o licencia con modelos concretos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo de 1,7B, es previsible una mayor tasa de alucinación que en modelos de mayor tamaño, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está indicada en el repositorio, por lo que no se puede confirmar si el uso comercial está permitido. Es necesario consultar el repositorio del modelo base (shadowtalkai/Shadow-Core-1.7B) antes de cualquier despliegue en producción.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M) pueden degradar notablemente la calidad de las respuestas; se recomienda validar con evaluaciones propias antes de usarlas en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay evidencia pública de uso ni validación por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-23) es posterior a la fecha actual en el momento de redactar esta ficha, lo que sugiere que los metadatos pueden ser inconsistentes o que el repositorio es muy reciente; conviene verificar la integridad del contenido antes de confiar en él.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Shadow-Core-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/shadowtalkai/Shadow-Core-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
