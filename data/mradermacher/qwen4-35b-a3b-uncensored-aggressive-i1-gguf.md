# mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF

## Resumen

Esta ficha describe `mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF`, una colección de cuantizaciones GGUF (con ficheros imatrix) generada por el usuario mradermacher a partir del modelo base `hletrd/Qwen4-35B-A3B-Uncensored-Aggressive`. El modelo subyacente pertenece a la familia Qwen4 en configuración MoE (etiqueta `qwen4_moe`) con 35B de parámetros nominales y 3B activos según la nomenclatura del identificador, derivado a su vez de una variante "abliterated" y "uncensored" que elimina o atenúa los mecanismos de rechazo del modelo original. Los metadatos del Hub indican un total de 56.376.690.560 parámetros en los tensores de pesos completos, un tamaño de repositorio de 26,0 GB y soporte multimodal (visión) según las etiquetas y la model card.

La relevancia de esta publicación es práctica: ofrece versiones cuantizadas con calibración imatrix (tipos IQ y K) para ejecutar un modelo MoE de gran tamaño en hardware con VRAM limitada mediante llama.cpp y derivados, además de ser compatible con vLLM según las etiquetas. La licencia declarada es Apache 2.0 y el idioma listado es únicamente inglés.

Conviene señalar que la información disponible procede casi exclusivamente de los metadatos del Hub y de la model card del cuantizador, que no incluye detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks. Todos los apartados que dependen de esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del ID: 35B |
| Parametros activos | 3B (según nomenclatura "A3B" del ID); confirmación no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, small-IQ4_NL |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es una variante de la familia Qwen4 con arquitectura MoE, según la etiqueta `qwen4_moe` y la nomenclatura "35B-A3B" del identificador, que sugiere aproximadamente 35B de parámetros totales y 3B activos por token. Los metadatos del Hub reportan 56.376.690.560 parámetros en los tensores de pesos, cifra que no coincide con la nomenclatura del nombre y cuya causa no se documenta. El modelo es multimodal (visión), según las etiquetas `multimodal` y la nota de la model card sobre ficheros mmproj en el repositorio estático.

Se trata de una variante "abliterated" y "uncensored", es decir, un ajuste que modifica los pesos para reducir los comportamientos de rechazo del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La model card del cuantizador no aporta detalles de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Razonamiento y generación de código: capacidades esperables en la familia Qwen, aunque no documentadas en la información disponible.
- Soporte multimodal (visión) según las etiquetas y la referencia a ficheros mmproj en el repositorio estático.
- Compatibilidad con vLLM (etiqueta `vllm`) y con `endpoints_compatible`.
- Comportamiento "uncensored": el modelo está ajustado para reducir rechazos, lo que amplía el rango de respuestas pero elimina salvaguardas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: las cuantizaciones IQ y K de este repositorio permiten ejecutar un MoE de 35B nominales en GPUs de consumo mediante llama.cpp, aprovechando que solo se activan ~3B parámetros por token para reducir el coste computacional.
- Investigación sobre alineación y seguridad: la variante "abliterated" permite estudiar cómo se comporta un modelo sin mecanismos de rechazo, comparándolo con el modelo original en tareas de evaluación de sesgos y toxicidad.
- Prototipado de asistentes conversacionales en inglés: el modelo puede integrarse en pipelines de generación de texto con llama.cpp u Ollama para pruebas de concepto, dado su formato GGUF y su etiqueta `conversational`.
- Aplicaciones multimodales en local: con los ficheros mmproj del repositorio estático, puede usarse para tareas de descripción de imágenes o preguntas visuales en entornos sin acceso a API externa.
- Cuantización personalizada: el fichero imatrix incluido (0,5 GB) permite generar cuantizaciones propias con calibración adaptada a un dominio concreto mediante las herramientas de llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 tipos de cuantización, lo que facilita medir el compromiso entre tamaño, perplejidad y calidad en un mismo modelo base.
- Servido con vLLM: la etiqueta `vllm` sugiere compatibilidad con servidores de inferencia de alto rendimiento, aunque no se documentan requisitos ni rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, el repositorio completo ocupa 26,0 GB, por lo que las cuantizaciones de mayor tamaño (Q6_K, Q5_K_M) requerirán del orden de 20-26 GB de VRAM o RAM, mientras que las cuantizaciones IQ2/IQ3 pueden situarse en el rango de 10-15 GB; estas cifras son estimaciones basadas en el tamaño del repositorio y no en datos publicados.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cabría esperar GPUs de gama alta (A100, H100) para las cuantizaciones mayores y GPUs de consumo (RTX 4090, 3090) para cuantizaciones IQ2/IQ3, pero no hay datos confirmados.
- ¿Cabe en consumer GPU?: probablemente sí con cuantizaciones bajas (IQ2/IQ3), aunque no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama y derivados de llama.cpp; vLLM según la etiqueta del repositorio; transformers para el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la información proporcionada. La tabla siguiente recoge únicamente los datos disponibles de este modelo frente a referencias de la misma categoría (MoE de ~30-40B con cuantizaciones GGUF), marcando como no disponibles los campos sin datos.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive (este) | 56,4B en tensores; 35B-A3B nominal | no disponible | Apache 2.0 | GGUF (imatrix) | no disponible |
| Alternativas MoE ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": se han reducido o eliminado los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sensible sin las salvaguardas habituales. No es recomendable para producción sin filtros adicionales.
- Sesgos conocidos: no documentados en la información disponible, pero esperables en modelos entrenados principalmente en inglés.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una variante modificada de pesos, el riesgo puede diferir del modelo original.
- Limitaciones de idioma: solo inglés según el campo `language`; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación "abliterated" puede plantear problemas de responsabilidad legal según la jurisdicción; conviene revisar la licencia del modelo base `hletrd/Qwen4-35B-A3B-Uncensored-Aggressive`.
- Contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar la ventana real del modelo base.
- Compatibilidad multimodal: los ficheros mmproj no están en este repositorio sino en el estático; es necesario descargarlos por separado para usar la visión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes de calidad.
- Fecha de creación en los metadatos: 2026-12-25, posterior a la fecha habitual de publicación; conviene verificar la autenticidad y procedencia del modelo base.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
