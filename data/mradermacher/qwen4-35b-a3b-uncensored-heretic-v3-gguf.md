# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo base `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, una variante "uncensored/abliterated" de la familia Qwen4 con arquitectura MoE (Mixture of Experts). El modelo base tiene aproximadamente 56.376 millones de parámetros totales según los metadatos del Hub, con un diseño A3B que indica unos 3.000 millones de parámetros activos por token.

El repositorio resuelve el problema de desplegar el modelo en entornos con recursos limitados: ofrece cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), además de ficheros multimodales `mmproj` (proyector de visión) en Q8_0 y f16. El modelo está orientado a conversación, con soporte declarado de inglés y japonés, y se distribuye bajo licencia Apache 2.0. La relevancia actual radica en que permite ejecutar un MoE de gran tamaño en GPUs de consumo o servidores modestos mediante llama.cpp y derivados, sin necesidad de infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformador; etiqueta `moe` en el repo |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | ~3 B (según la nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, más mmproj Q8_0 y f16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); repo base en transformers |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con ~56,4 B de parámetros totales y ~3 B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. La variante "Uncensored-Heretic-v3" indica que se ha aplicado una técnica de abliteración/decensoring para eliminar los mecanismos de rechazo del modelo original. El repositorio de mradermacher es exclusivamente un conjunto de cuantizaciones GGUF estáticas generadas con `convert_type: hf` y `quantize_version: 2`; no contiene información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO. Existe además un repositorio hermano con cuantizaciones ponderadas/imatrix (`-i1-GGUF`) para mayor calidad en tamaños reducidos. Los ficheros `mmproj` indican que el modelo base soporta entrada multimodal (visión).

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Arquitectura MoE con ~3 B de parámetros activos, pensada para inferencia eficiente.
- Soporte multimodal de visión mediante los ficheros `mmproj` (Q8_0 y f16), según la estructura del repo.
- Variante "uncensored/abliterated": menor tendencia a rechazar peticiones, con las implicaciones de seguridad que ello conlleva.
- Compatible con endpoints (`endpoints_compatible` en los tags) y con el ecosistema `transformers`/GGUF.
- Tool calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido ("thinking"): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el MoE en GPUs con 48 GB o mediante offloading parcial en GPUs de 24 GB con llama.cpp, reduciendo el coste frente a un denso de 56 B.
- Servidores de inferencia con llama.cpp u Ollama: los GGUF son directamente consumibles por estas herramientas, lo que facilita montar un endpoint de chat privado en infraestructura propia.
- Aplicaciones de visión-lenguaje: usando los ficheros `mmproj` junto con el GGUF principal se puede hacer descripción de imágenes y preguntas visuales en local.
- Investigación sobre alineación y seguridad: la variante abliterada permite estudiar el comportamiento de modelos sin mecanismos de rechazo, útil para análisis de sesgos y robustez.
- Generación de contenido creativo sin filtros: escenarios donde se requiere texto sin restricciones de contenido (con la responsabilidad legal correspondiente).
- Asistentes multilingües inglés-japonés: el soporte declarado de ambos idiomas permite atender consultas en esos mercados sin modelos adicionales.
- Prototipado de agentes y pipelines: el formato GGUF y la compatibilidad con endpoints facilitan integrar el modelo en flujos de prueba antes de escalar a versiones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño del fichero GGUF + overhead de contexto):
  - Q2_K: ~26 GB
  - Q4_K_S / Q4_K_M: ~35-37 GB
  - Q8_0: ~60 GB
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX A6000 48 GB para cuantizaciones Q4-Q8; en GPUs de 24 GB (RTX 4090, RTX 3090) solo caben Q2_K/Q3_K con offloading parcial a RAM.
- Caben en consumer GPU: sí, las cuantizaciones Q2_K y Q3_K_S en GPUs de 24 GB; Q4 en GPUs de 48 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (vLLM con soporte GGUF limitado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (GGUF) | ~56,4 B totales / ~3 B activos | no disponible | apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B (base, sin abliterar) | ~56,4 B / ~3 B activos | no disponible | apache-2.0 (según repo) | transformers/HF |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF (imatrix) | ~56,4 B / ~3 B activos | no disponible | apache-2.0 | GGUF imatrix en HF |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored/abliterated", el modelo puede generar contenido sensible, ofensivo o inseguro; no es apto para producción sin filtros adicionales.
- Riesgo de alucinación no cuantificado en la información disponible.
- Contexto máximo no documentado; no asumir ventanas largas sin verificar.
- Solo inglés y japonés declarados; el rendimiento en castellano no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base procede de una modificación no oficial de Qwen4; conviene revisar los términos del modelo original.
- Las cuantizaciones Q2_K y Q3_K degradan la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio ocupa 413 GB en total; descargar solo el fichero necesario.
- No hay información sobre tool calling, agentes ni modo thinking; verificar antes de usarlo en pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
