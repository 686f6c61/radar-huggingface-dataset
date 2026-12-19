# mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS, una variante "abliterated" y sin censura del modelo Qwen4-35B-A3B de arquitectura Mixture-of-Experts (MoE). El trabajo de abliteración y ajuste corresponde a PhillyLabs, mientras que las cuantizaciones con imatrix han sido generadas por mradermacher, un autor habitual en la publicación de versiones GGUF optimizadas para llama.cpp.

El modelo presenta 56.376.690.560 parámetros totales según los metadatos del Hub, con aproximadamente 3.000 millones de parámetros activos por token (denominación A3B), lo que permite un rendimiento computacional propio de un modelo de 3B manteniendo la capacidad de un modelo de 35B. La variante está orientada a reducir los rechazos de respuesta (refusal reduction) mediante técnicas de abliteración, y conserva capacidades multimodales según las etiquetas del repositorio.

La relevancia de este repositorio reside en que ofrece cuantizaciones GGUF de un modelo MoE multimodal de gran tamaño para su despliegue en hardware de consumo mediante llama.cpp y entornos compatibles con la API de endpoints. El repositorio acumula 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de una publicación reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer (según etiquetas del repositorio) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones (denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_NL, IQ4_XS, imatrix (lista declarada en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); modelo base en formato Hugging Face / transformers |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base sigue una arquitectura Mixture-of-Experts multimodal con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones activos por token. Las etiquetas del repositorio mencionan `mixture-of-experts`, `multimodal` y `qwen4_moe`, lo que sugiere que el modelo base pertenece a la familia Qwen4 MoE con capacidad de procesar entradas de texto e imagen, aunque la model card no detalla el mecanismo de integración de visión.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card sí indica que el modelo ha sido sometido a un proceso de "abliteration" (modificación de los pesos para reducir los rechazos de respuesta) y etiquetado como "uncensored" y "refusal-reduction", pero no se describe la metodología concreta ni los datos utilizados en ese proceso. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`) en inglés.
- Capacidad multimodal: el repositorio se identifica como modelo de visión y la model card indica que los archivos mmproj, si existen, se encuentran en el repositorio estático de cuantizaciones.
- Reducción de rechazos: la variante abliterated está diseñada para disminuir las negativas del modelo ante solicitudes que un modelo alineado estándar rechazaría.
- Arquitectura MoE con activación dispersa: solo aproximadamente 3.000 millones de parámetros se activan por token, lo que reduce el coste computacional en inferencia.
- Compatibilidad con llama.cpp y con la API de endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF de 2 a 6 bits, el modelo puede ejecutarse con llama.cpp en equipos con GPU de consumo, manteniendo la capacidad de un modelo MoE de 35B con coste de inferencia de un 3B activo.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin las capas de rechazo habituales, útil para analizar sesgos y mecanismos de negativa en modelos MoE.
- Evaluación de cuantizaciones: la disponibilidad de múltiples tipos de cuantización (Q2_K a Q6_K, IQ1 a IQ4) permite comparar el impacto de la cuantización en calidad y latencia dentro de un mismo modelo.
- Procesamiento de entradas multimodales en local: al ser un modelo de visión, puede emplearse para tareas de descripción o análisis de imágenes en entornos sin conexión, siempre que se descarguen los archivos mmproj del repositorio estático.
- Generación de texto en inglés para prototipos: el modelo puede servir como base para experimentos de generación conversacional en inglés con requisitos de contexto no especificados.
- Integración en pipelines con API compatible con endpoints: la etiqueta `endpoints_compatible` permite exponer el modelo a través de servidores compatibles con la API de Hugging Face para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repositorio es de 26,0 GB, lo que da una referencia del peso combinado de las cuantizaciones publicadas; el tamaño de cada cuantización individual no se detalla en la model card (solo se lista el archivo imatrix de 0,5 GB).
- GPU recomendadas: no disponible. Al tratarse de un MoE con aproximadamente 3.000 millones de parámetros activos, el coste por token es reducido, pero el peso total de 56.376.690.560 parámetros exige memoria suficiente para cargar los pesos según la cuantización elegida.
- Cabe en GPU de consumo: probablemente con cuantizaciones de 2 a 4 bits, aunque no se proporcionan cifras concretas de VRAM por cuantización.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), servidores compatibles con la API de endpoints de Hugging Face, y el ecosistema transformers para el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con modelos alternativos.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS (i1-GGUF) | 56.376.690.560 | ~3.000 millones | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Modelo base PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La variante abliterated y uncensored reduce deliberadamente los rechazos, lo que implica un mayor riesgo de generar contenido inapropiado, dañino o no seguro en producción sin filtros adicionales.
- El modelo solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No se documentan datos de entrenamiento ni metodología de abliteración, lo que dificulta evaluar sesgos introducidos por el proceso.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el proceso de abliteración puede afectar a la calidad general del modelo y a su alineación con políticas de contenido.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creación es reciente (2026-12-19), por lo que no hay evidencia comunitaria de calidad o estabilidad.
- Para modelos de visión es necesario descargar los archivos mmproj del repositorio estático; la model card no confirma cuáles existen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF
- Modelo base: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-GGUF
- Página de resumen y descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-i1-GGUF
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
