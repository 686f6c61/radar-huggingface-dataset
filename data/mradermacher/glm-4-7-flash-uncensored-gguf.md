# mradermacher/GLM-4.7-Flash-Uncensored-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo hletrd/GLM-4.7-Flash-Uncensored, una versión "abliterated" y sin censura del modelo GLM-4.7-Flash de arquitectura MoE (Mixture of Experts). El repositorio está mantenido por mradermacher, un cuantizador conocido en el ecosistema de Hugging Face, y ofrece 11 variantes de cuantización que van desde Q2_K (11,6 GB) hasta Q8_0 (33,3 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores con múltiples aceleradores.

El modelo base cuenta con aproximadamente 31.221 millones de parámetros totales según los metadatos del Hub, y la etiqueta `glm4-moe` confirma que se trata de una arquitectura de mezcla de expertos. La modificación "abliterated" implica que se ha aplicado una técnica de ablación de direcciones de rechazo para eliminar los mecanismos de negativa del modelo original, lo que produce un modelo con menos restricciones de contenido. Está publicado bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines de producción.

La relevancia actual de esta ficha radica en que combina tres tendencias del ecosistema open source: modelos MoE eficientes, cuantizaciones GGUF optimizadas para inferencia local y variantes "uncensored" para casos de uso que requieren menor filtrado. El repositorio acumula 5.707 descargas y está etiquetado como compatible con vLLM y endpoints_conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLM-4 MoE (Mixture of Experts), transformer |
| Parámetros totales | 31.221.488.576 (~31,2 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLM-4 en su variante MoE (Mixture of Experts), según la etiqueta `glm4-moe` del repositorio. Los modelos MoE activan solo una fracción de los parámetros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total. Con ~31,2 B de parámetros totales, el modelo se sitúa en la categoría de modelos medianos-grandes que pueden ejecutarse en configuraciones de una o dos GPUs de gama alta con cuantización adecuada.

La variante "Uncensored" procede de la modificación "abliterated" aplicada por hletrd sobre el modelo GLM-4.7-Flash original. La técnica de abliteración identifica y suprime las direcciones en el espacio de activaciones responsables de los comportamientos de rechazo, lo que da como resultado un modelo que responde a un rango más amplio de solicitudes. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original o en la variante modificada. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con soporte para diálogos multi-turno (etiqueta `conversational`).
- Razonamiento y generación de código, capacidades heredadas del modelo GLM-4.7-Flash base.
- Soporte de cuantización GGUF para inferencia local con llama.cpp, Ollama y otros motores compatibles.
- Compatibilidad con vLLM según las etiquetas del repositorio, lo que habilita despliegue en servidores de alta concurrencia.
- Comportamiento "uncensored": menor tasa de rechazos en solicitudes que el modelo original filtraría, gracias a la abliteración.
- Capacidades multilingües limitadas al inglés según la etiqueta `language: en`.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- **Investigación en seguridad y alineación**: el modelo sirve como caso de estudio para evaluar cómo la abliteración afecta a la tasa de rechazos, la calidad de las respuestas y la presencia de sesgos. Los investigadores pueden comparar las respuestas del modelo original frente a la variante uncensored en un conjunto de prompts controlado.
- **Generación de contenido creativo sin filtros editoriales**: escritores y guionistas pueden usar la variante Q4_K_M (19,0 GB) en una GPU de 24 GB para generar narrativa, diálogos o escenas que el modelo base rechazaría por contenido sensible, con control total sobre el prompt.
- **Despliegue local en estaciones de trabajo**: con la cuantización Q4_K_S (17,9 GB) o Q4_K_M (19,0 GB), el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB, permitiendo inferencia privada sin enviar datos a la nube, algo relevante para datos confidenciales o entornos air-gapped.
- **Prototipado de asistentes conversacionales en inglés**: la etiqueta `conversational` y la compatibilidad con vLLM permiten montar un endpoint de chat con OpenAI-compatible API para pruebas internas de producto antes de decidir el modelo definitivo.
- **Evaluación de cuantizaciones**: el repositorio ofrece 11 variantes que permiten a un equipo medir el trade-off entre tamaño, calidad y velocidad (por ejemplo, comparar Q2_K de 11,6 GB frente a Q8_0 de 33,3 GB) para elegir la cuantización óptima según el hardware disponible.
- **Fine-tuning y experimentación con modelos MoE**: al estar bajo licencia MIT y en formato transformers en el modelo base, un equipo puede investigar técnicas de ajuste sobre arquitecturas MoE sin restricciones de licencia comercial, usando la versión GGUF para validación rápida en local.
- **Generación de datos sintéticos para entrenamiento**: en pipelines de data augmentation donde se necesita un modelo que no rechace prompts sobre temas sensibles (por ejemplo, generación de escenarios de seguridad ofensiva para entrenar clasificadores), la variante uncensored reduce la fricción del proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según tamaño de cuantización, sin contar overhead de contexto KV cache):
  - Q2_K (11,6 GB): ~12-14 GB de VRAM.
  - Q3_K_S / Q3_K_M / Q3_K_L (13,7-16,3 GB): ~15-18 GB de VRAM.
  - IQ4_XS (17,0 GB) y Q4_K_S (17,9 GB): ~18-20 GB de VRAM.
  - Q4_K_M (19,0 GB): ~20-22 GB de VRAM.
  - Q5_K_S / Q5_K_M (21,6-22,3 GB): ~23-25 GB de VRAM.
  - Q6_K (25,8 GB): ~27-29 GB de VRAM.
  - Q8_0 (33,3 GB): ~35-37 GB de VRAM.
- **GPU recomendadas**: A100 40/80 GB, H100 80 GB para las cuantizaciones mayores; RTX 4090 o RTX 3090 (24 GB) para Q4_K_S, Q4_K_M y Q5_K_S con contexto moderado; RTX 4080/4070 Ti (16 GB) para Q3_K_M o Q3_K_L con contexto reducido.
- **Cabe en GPU de consumo**: sí, en GPUs de 24 GB con cuantizaciones Q4 o Q5; en GPUs de 16 GB con Q3; en GPUs de 12 GB solo con Q2_K y contexto muy limitado.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui y vLLM (etiqueta `vllm` presente en el repo). Para vLLM se recomienda usar el modelo base en formato transformers o una cuantización compatible con el backend.
- **Latencia y throughput estimados**: no disponible en la información proporcionada. Como referencia cualitativa, la model card marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality", mientras que Q3_K_M se etiqueta como "lower quality".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-GGUF (este) | ~31,2 B (MoE) | no disponible | MIT | GGUF | Variante abliterated, 11 cuantizaciones |
| GLM-4.7-Flash (original) | ~31,2 B (MoE) | no disponible | no disponible | transformers/GGUF | Modelo base con filtros de seguridad activos |
| hletrd/GLM-4.7-Flash-Uncensored | ~31,2 B (MoE) | no disponible | MIT | transformers | Modelo base sin cuantizar del que deriva este repo |
| mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF | ~31,2 B (MoE) | no disponible | MIT | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix |

La comparativa se limita a las variantes del mismo modelo porque no se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros fabricantes (como Llama, Qwen o Mistral) de forma rigurosa. La diferencia principal entre este repositorio y el modelo base sin cuantizar es el formato (GGUF frente a transformers) y la disponibilidad de 11 niveles de cuantización; frente a la variante i1-GGUF, la diferencia es el método de cuantización (estática frente a ponderada con imatrix).

## Limitaciones y advertencias

- **Sesgos y contenido**: al ser una variante abliterated, el modelo puede generar contenido que el modelo original rechazaría, incluyendo material sensible, ofensivo o potencialmente dañino. No se ha documentado una evaluación de sesgos sobre la variante uncensored.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad factual para esta variante; como todo modelo de lenguaje, puede inventar información, y la abliteración podría afectar a la calibración de las respuestas.
- **Idioma**: el modelo está etiquetado únicamente como inglés (`en`). El rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- **Contexto**: no se ha publicado la longitud de contexto soportada. En cuantizaciones GGUF, el contexto efectivo depende además de la configuración del motor de inferencia y de la VRAM disponible para el KV cache.
- **Licencia**: MIT, lo que permite uso comercial, modificación y redistribución con atribución. No obstante, el modelo base GLM-4.7-Flash original puede tener su propia licencia que conviene verificar antes de uso comercial, ya que la información disponible no detalla la licencia del modelo original.
- **Caveats para producción**: la cuantización Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_M o superior. El tamaño del repo (212,4 GB) implica descargas largas si se quieren todas las variantes. No hay benchmarks publicados que permitan estimar el impacto de la abliteración en tareas estándar.
- **Compatibilidad**: aunque el repo está etiquetado como `vllm`, la inferencia con vLLM sobre GGUF tiene soporte limitado en comparación con llama.cpp; conviene validar el backend antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Variante con cuantizaciones imatrix: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#GLM-4.7-Flash-Uncensored-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
