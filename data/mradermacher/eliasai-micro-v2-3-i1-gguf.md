# mradermacher/EliasAI-Micro-v2.3-i1-GGUF

## Resumen

EliasAI-Micro-v2.3-i1-GGUF es una colección de cuantizaciones GGUF del modelo ETME-TECH/EliasAI-Micro-v2.3, publicadas por mradermacher (nethype GmbH). El modelo base es un transformer de aproximadamente 1.006 millones de parámetros (1B), orientado a conversación y razonamiento en alemán, con la etiqueta `qwen3.5` en su model card, lo que sugiere que deriva de la familia Qwen. El repositorio ofrece cuantizaciones imatrix (i1) en un amplio rango de tipos, desde IQ1_S hasta Q6_K, con tamaños que van de 0,5 GB a 0,9 GB.

El valor principal de este repositorio es práctico: permite ejecutar un modelo conversacional de 1B en hardware muy modesto mediante llama.cpp y derivados, con cuantizaciones de 4 bits que ocupan menos de 1 GB y que, según el autor del quant, ofrecen la mejor relación tamaño/velocidad/calidad (i1-Q4_K_M). Es relevante para despliegues en CPU, dispositivos de borde y entornos con VRAM limitada, así como para experimentación rápida con el modelo base sin necesidad de infraestructura GPU.

La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque la información publicada sobre el modelo base es escasa: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha se limita a los datos verificables en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de la familia Qwen, etiqueta `qwen3.5` en la model card) |
| Parametros totales | 1.006.672.704 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también se ofrecen cuantizaciones estáticas en el repo hermano EliasAI-Micro-v2.3-GGUF |
| Idiomas soportados | alemán (`de`), según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con fichero imatrix incluido); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de 1B parámetros. La model card lo etiqueta con `qwen3.5`, lo que apunta a una arquitectura derivada de Qwen, aunque no se especifican detalles de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; la etiqueta `reasoning` sugiere algún tipo de entrenamiento orientado a razonamiento, pero no hay detalle técnico al respecto.

El repositorio de mradermacher no modifica la arquitectura: aplica cuantización GGUF con imatrix (i1), generada a partir de los pesos en formato Hugging Face (`convert_type: hf`). El fichero imatrix se incluye en el repo (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. Las cuantizaciones i1 se producen con la herramienta de cuantización de llama.cpp y están pensadas para su uso con llama.cpp y frontends compatibles (Ollama, LM Studio, etc.).

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta `conversational` en la model card.
- Razonamiento (etiqueta `reasoning`), aunque sin documentación sobre modo thinking explícito.
- Capacidades multilingües limitadas: la model card declara únicamente alemán (`de`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que facilita su integración en servicios de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Asistente conversacional en alemán en dispositivos de borde: con cuantizaciones i1-Q4_K_M (0,8 GB) el modelo cabe en Raspberry Pi, mini-PC o portátiles sin GPU, gestionando diálogos multi-turno en local.
- Prototipado rápido de chatbots: el tamaño reducido permite iterar sobre prompts y flujos conversacionales en CPU antes de escalar a modelos mayores.
- Despliegue en entornos con VRAM muy limitada: las cuantizaciones IQ2/IQ3 (0,5-0,7 GB) permiten ejecutar el modelo en GPUs de gama baja o compartir GPU con otros servicios.
- Generación de texto en alemán para aplicaciones de escritorio: integrable vía llama.cpp u Ollama en herramientas ofimáticas o de correo para redacción asistida.
- Filtrado y clasificación de texto en alemán: su tamaño permite procesar lotes grandes en CPU con latencia aceptable, por ejemplo para moderación o etiquetado.
- Evaluación comparativa de cuantizaciones: el repositorio incluye desde IQ1_S hasta Q6_K, lo que permite medir el impacto de la cuantización en calidad y velocidad sobre el mismo modelo base.
- Base para fine-tuning ligero o experimentación: al ser Apache 2.0 y 1B parámetros, sirve como punto de partida para adaptaciones con LoRA en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB según cuantización (IQ1_S ~0,5 GB; Q4_K_M ~0,8 GB; Q6_K ~0,9 GB), más overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; el modelo no requiere A100, H100 ni RTX 4090. Una GTX 1650, RTX 3050 o iGPU moderna puede ejecutarlo.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas de los últimos años, y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; los tags indican `endpoints_compatible` para servir vía API.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EliasAI-Micro-v2.3 (este, vía i1-GGUF) | ~1,0B | no disponible | Apache 2.0 | GGUF (i1) | Especializado en alemán, etiqueta qwen3.5 |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Multilingüe, más parámetros |
| Llama 3.2 1B Instruct | 1,2B | 128K (según documentación pública de Meta) | Llama 3.2 Community License | safetensors, GGUF | Multilingüe, licencia con restricciones |

No se dispone de datos de benchmarks del modelo evaluado que permitan una comparación cuantitativa; la tabla se limita a parámetros, contexto y licencia de alternativas conocidas de la misma categoría.

## Limitaciones y advertencias

- La model card declara únicamente alemán; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se documentan sesgos conocidos, pero al ser un modelo pequeño y con dataset no especificado, es esperable un riesgo elevado de alucinación y de errores factuales.
- La longitud de contexto no está publicada; no debe asumirse una ventana amplia para tareas de contexto largo.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "very low quality".
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base ETME-TECH/EliasAI-Micro-v2.3 antes de un uso comercial, ya que la información publicada sobre él es mínima.
- No hay evidencia publicada de soporte de tool calling ni de modo de razonamiento explícito, pese a la etiqueta `reasoning`.
- El repositorio tiene 0 likes y pocas señales de validación comunitaria; trátese como un modelo experimental.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/EliasAI-Micro-v2.3-i1-GGUF
- Modelo base: https://huggingface.co/ETME-TECH/EliasAI-Micro-v2.3
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/EliasAI-Micro-v2.3-GGUF
- Página de descargas del quantizador: https://hf.tst.eu/model#EliasAI-Micro-v2.3-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
