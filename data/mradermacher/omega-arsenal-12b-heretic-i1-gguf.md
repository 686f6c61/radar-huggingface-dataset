# mradermacher/Omega-Arsenal-12B-heretic-i1-GGUF

## Resumen

Omega-Arsenal-12B-heretic-i1-GGUF es la versión cuantizada en formato GGUF del modelo sh0ck0r/Omega-Arsenal-12B-heretic, un modelo de lenguaje de aproximadamente 11.900 millones de parámetros (11,907.350.576 según los pesos en safetensors) afinado para conversación de rol sin restricciones de contenido. La cuantización la firma mradermacher, un publicador habitual de versiones GGUF de modelos de la comunidad, y emplea el método i1 (imatrix) para generar variantes de 1 a 6 bits orientadas a ejecución local con llama.cpp.

El modelo base pertenece a la familia de los denominados "heretic" o "abliterated": ajustes que eliminan o atenúan los mecanismos de rechazo del modelo original para permitir contenido explícito, erótico, de terror o violento, además de roleplay (ERP). Por ello la model card lo etiqueta explícitamente como `not-for-all-audiences`, `nsfw`, `explicit` y `uncensored`. Su licencia declarada es Apache 2.0 y el idioma principal es el inglés.

La relevancia de esta ficha es doble: por un lado, documenta una de las cuantizaciones más descargadas (más de 15.600 descargas) de un modelo de rol sin censura; por otro, advierte de que la ausencia de alineamiento de seguridad implica riesgos considerables en producción, por lo que su uso debe limitarse a entornos controlados y con salvaguardas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle exacto no disponible; el modelo base no publica configuración en la información proporcionada) |
| Parametros totales | 11.907.350.576 (≈11,9 B) |
| Parametros activos | No aplica (no es MoE según los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (rango 3,1 GB a 9,9 GB) |
| Idiomas soportados | Inglés (`en` en la model card); otros no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base (número de capas, dimensión oculta, tipo de atención, tokenizador) en la información proporcionada. Por el tamaño (≈11,9 B de parámetros) y la nomenclatura del repositorio, se trata de un transformer decoder-only típico de la familia de modelos de 12 B, pero no se confirma el linaje exacto ni si incorpora innovaciones como atención lineal o decodificación especulativa.

En cuanto al entrenamiento, la model card solo indica que es un modelo "heretic" y "abliterated", lo que implica un proceso de modificación de pesos orientado a eliminar las direcciones de rechazo aprendidas durante el alineamiento (habitualmente mediante técnicas de abliteration sobre las capas de atención/MLP). No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o fine-tuning supervisado adicional. La cuantización i1 de mradermacher utiliza un fichero imatrix (0,1 GB) generado a partir del modelo base para ponderar la importancia de cada tensor durante la cuantización, lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a roleplay y narrativa interactiva.
- Contenido explícito, erótico (ERP), de terror y violencia, sin los rechazos habituales de los modelos alineados.
- Modo instructivo y conversacional (`conversational`, `instruct` en las etiquetas).
- Capacidad de visión: la model card de mradermacher indica que es un "vision model" y que los ficheros mmproj, si existen, están en el repositorio estático; no se confirma que la cuantización i1 incluya proyector multimodal.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card; otros idiomas no disponibles.
- Reproducibilidad declarada (`reproducible` en las etiquetas), lo que sugiere que el autor documenta el proceso de cuantización.

## Casos de uso

- Roleplay conversacional sin restricciones: el modelo está afinado específicamente para mantener personajes y tramas multi-turno con contenido adulto, por lo que encaja en aplicaciones de ficción interactiva para adultos con moderación externa.
- Narrativa erótica y de terror generativa: útil para autores que necesitan generar borradores de escenas explícitas o de horror sin que el modelo se niegue a continuar la historia.
- Simulación de personajes en videojuegos para adultos: puede integrarse en motores de diálogo de videojuegos indie con clasificación por edades, gestionando respuestas coherentes con la personalidad del personaje.
- Investigación sobre alineamiento y seguridad: sirve como caso de estudio de modelos abliterated para analizar qué capacidades de rechazo se pierden y cómo afecta a la generación.
- Generación de guiones para cómics o novelas gráficas adultas: el modelo puede producir diálogos y descripciones de escenas violentas o explícitas que los modelos alineados rechazarían.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones i1 de 4-6 bits (7,1-9,9 GB), puede ejecutarse en GPUs de consumo para prototipos privados sin enviar datos a la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantización, lo que permite estudiar la degradación de calidad entre IQ1_S y Q6_K en tareas de rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de rol, y el autor del modelo base no las referencia en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,1 GB (IQ1_S) y 9,9 GB (Q6_K) solo para los pesos; añadir overhead de contexto KV (no cuantificado en la información disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6; A100/H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde una GTX 1060 6 GB con IQ2/IQ3 hasta una RTX 4090 con Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en la información disponible.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omega-Arsenal-12B-heretic-i1-GGUF | ≈11,9 B | No disponible | Apache 2.0 | GGUF i1 | Rol sin censura, inglés, cuantizaciones 1-6 bits |
| Modelo base sh0ck0r/Omega-Arsenal-12B-heretic | ≈11,9 B | No disponible | Apache 2.0 | Safetensors | Mismo comportamiento, sin cuantizar |
| Versión estática mradermacher/Omega-Arsenal-12B-heretic-GGUF | ≈11,9 B | No disponible | Apache 2.0 | GGUF estático | Misma base, cuantización sin imatrix |
| Alternativas de rol sin censura de 12 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Modelo explícitamente sin alineamiento de seguridad: puede generar contenido sexual explícito, violento o de terror sin filtros, lo que lo hace inadecuado para aplicaciones dirigidas al público general.
- Riesgo elevado de alucinación y de deriva narrativa en conversaciones largas, especialmente en cuantizaciones de 1-2 bits (IQ1_S, IQ1_M, IQ2_XXS).
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones muy largas sin pruebas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas de protección de menores, difamación o propiedad intelectual; el despliegue requiere moderación externa y verificación de edad.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la coherencia; para producción se recomienda Q4_K_M o superior.
- La etiqueta `not-for-all-audiences` y la ausencia de likes (0) sugieren una adopción limitada y poca validación comunitaria de la calidad.
- No se confirma que la cuantización i1 incluya el proyector multimodal (mmproj); la visión podría requerir el repositorio estático.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Omega-Arsenal-12B-heretic-i1-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/Omega-Arsenal-12B-heretic
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Omega-Arsenal-12B-heretic-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Omega-Arsenal-12B-heretic-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
