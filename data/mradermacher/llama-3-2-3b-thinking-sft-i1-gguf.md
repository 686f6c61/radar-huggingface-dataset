# mradermacher/Llama-3.2-3B-Thinking-SFT-i1-GGUF

## Resumen

Llama-3.2-3B-Thinking-SFT-i1-GGUF es una recopilación de cuantizaciones GGUF con calibración imatrix del modelo wesjos/Llama-3.2-3B-Thinking-SFT, publicada por el usuario mradermacher. El modelo base es un ajuste fino supervisado (SFT) completo de Llama-3.2-3B-Instruct de Meta, entrenado para emitir cadenas de razonamiento (chain-of-thought) antes de la respuesta final, empleando un dataset de destilación de modelos mayores (Qwen, GLM y Kimi). Con 3.212.749.888 parámetros, está pensado para entornos con recursos limitados que necesitan capacidades de razonamiento explícito.

El repositorio no contiene pesos en formato transformers sino únicamente ficheros GGUF en múltiples niveles de cuantización (desde IQ1_S de ~1,0 GB hasta Q6_K de ~2,7 GB), generados con la herramienta de cuantización de mradermacher y una matriz imatrix propia. Esto lo hace directamente consumible por llama.cpp, Ollama y otros runtimes compatibles con GGUF, sin necesidad de conversión.

La relevancia actual radica en la combinación de tamaño reducido (3B), licencia Llama 3.2 y un modo de razonamiento destilado: permite ejecutar inferencia con trazas de pensamiento en GPUs de consumo e incluso en CPU, algo que modelos de razonamiento de mayor tamaño no permiten. El modelo está etiquetado para inglés y chino, y soporta endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino SFT con modo thinking |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 soporta hasta 128K, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (con fichero imatrix adicional) |

## Arquitectura y entrenamiento

El modelo base es Llama-3.2-3B, un transformer decoder-only de Meta con 3.212.749.888 parámetros y tokenizador Llama 3. Sobre él, wesjos aplicó un ajuste fino supervisado completo (full fine-tune, según la etiqueta `full-finetune`) para inducir un comportamiento de razonamiento tipo chain-of-thought: el modelo genera una traza de pensamiento antes de la respuesta final. El entrenamiento emplea el dataset `saidutta69/qwen-glm-kimi-distillation-clean`, una destilación limpia de trazas de razonamiento generadas por modelos Qwen, GLM y Kimi, y se realizó con Unsloth según las etiquetas del repositorio.

La contribución de mradermacher se limita a la cuantización: genera cuantizaciones GGUF "i1" (esquema de cuantización de un solo tensor de salida, `output_tensor_quantised: 1`, `quantize_version: 2`) calibradas con una matriz imatrix propia del modelo, lo que mejora la perplejidad de las cuantizaciones de baja precisión frente a las estáticas equivalentes. El repositorio incluye además el fichero imatrix (0,1 GB) para que terceros puedan crear sus propias cuantizaciones. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni si hubo fases de RLHF/DPO posteriores al SFT.

## Capacidades

- Generación de texto conversacional multi-turno, con formato de chat de Llama 3.
- Razonamiento explícito con cadena de pensamiento (thinking mode): produce trazas de razonamiento antes de la respuesta final.
- Razonamiento matemático y lógico derivado de la destilación de modelos mayores (Qwen, GLM, Kimi).
- Generación de código y explicación de código, dentro de las capacidades del modelo base de 3B.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- No se documenta soporte explícito de tool calling, function calling ni uso agéntico multi-paso en la información disponible.
- No dispone de visión ni audio.

## Casos de uso

- Razonamiento en local con recursos limitados: ejecutar el modelo en una GPU de consumo de 8 GB con cuantización i1-Q4_K_M (~2,1 GB) para tareas de razonamiento paso a paso, aprovechando el modo thinking sin depender de la nube.
- Asistente de análisis matemático y lógico: usar las trazas de chain-of-thought para resolver problemas de varios pasos y auditar el razonamiento generado, útil en entornos educativos o de investigación.
- Prototipado de pipelines de razonamiento: validar arquitecturas de agentes o de verificación de cadenas de pensamiento con un modelo pequeño y rápido antes de escalar a modelos mayores.
- Generación de código asistida en entornos con CPU: con cuantizaciones IQ3/IQ4 el modelo cabe en RAM y puede servir autocompletado y explicación de fragmentos en un portátil.
- Despliegue en edge o dispositivos sin GPU: las cuantizaciones IQ1/IQ2 (~1,0-1,3 GB) permiten inferencia en CPU o en hardware embebido para tareas de razonamiento sencillo.
- Evaluación comparativa de destilación: estudiar cómo se transfieren las trazas de razonamiento de Qwen/GLM/Kimi a un modelo de 3B, comparando calidad de razonamiento entre cuantizaciones.
- Chatbot bilingüe inglés-chino de bajo coste: atender consultas conversacionales en ambos idiomas con un modelo que cabe en una sola GPU pequeña.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - i1-IQ1_S / IQ1_M: ~1,0 GB de pesos; ~1,5-2 GB con contexto moderado.
  - i1-IQ2_XXS a IQ2_M: ~1,1-1,3 GB de pesos; ~2-2,5 GB con contexto.
  - i1-Q3_K_M / IQ3_M: ~1,7-1,8 GB de pesos; ~2,5-3 GB con contexto.
  - i1-Q4_K_M: ~2,1 GB de pesos; ~3-3,5 GB con contexto.
  - i1-Q5_K_M: ~2,4 GB de pesos; ~3,5-4 GB con contexto.
  - i1-Q6_K: ~2,7 GB de pesos; ~4 GB con contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090); también A100/H100 para despliegues de alta concurrencia, aunque el modelo es demasiado pequeño para aprovecharlas.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde una GTX 1660 de 6 GB en adelante; las cuantizaciones IQ2/IQ3 caben incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo TGI o vLLM a través de endpoints, aunque vLLM nativo requiere pesos en safetensors, no disponibles en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.2-3B-Thinking-SFT-i1-GGUF (este) | 3,21B | no disponible | Chain-of-thought destilado | llama3.2 | GGUF |
| Llama-3.2-3B-Instruct (Meta) | 3,21B | 128K | No nativo | llama3.2 | safetensors, GGUF |
| Qwen2.5-3B-Instruct | 3,09B | 32K | No nativo | Apache 2.0 | safetensors, GGUF |
| Phi-3.5-mini-instruct | 3,82B | 128K | No nativo | MIT | safetensors, GGUF |

Frente a Llama-3.2-3B-Instruct, este fine-tune añade razonamiento explícito pero hereda la licencia Llama 3.2 con sus restricciones de uso comercial. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini, ofrece un modo thinking que los otros no tienen de serie, a costa de mayor latencia por la generación de trazas y de una licencia menos permisiva que Apache 2.0 o MIT. No hay datos de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo de 3B parámetros: capacidad de razonamiento y conocimiento factual muy inferior a modelos de 7B-70B; las trazas de pensamiento pueden ser plausibles pero incorrectas.
- Riesgo elevado de alucinación, especialmente en las cadenas de razonamiento, donde el modelo puede inventar pasos intermedios coherentes pero falsos.
- Solo inglés y chino según la model card; el rendimiento en castellano no está validado y probablemente sea deficiente.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución y de nombrar el modelo "Llama" en productos derivados); revisar los términos antes de producción.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality". Para uso real se recomienda IQ4_XS o superior.
- La generación de cadenas de pensamiento incrementa el número de tokens de salida y, por tanto, la latencia y el coste; no apto para aplicaciones de baja latencia estricta.
- El repositorio solo contiene GGUF: no hay safetensors, por lo que no se puede cargar directamente con transformers ni servir con vLLM sin convertir o recurrir al modelo base.
- No se documentan evaluaciones de seguridad, sesgos ni alineación específicas para este fine-tune; los sesgos del modelo base Llama 3.2 se heredan y pueden amplificarse con el dataset de destilación.
- El dataset de destilación es de terceros y su calidad y filtrado no están verificados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.2-3B-Thinking-SFT-i1-GGUF
- Modelo base (fine-tune): https://huggingface.co/wesjos/Llama-3.2-3B-Thinking-SFT
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Llama-3.2-3B-Thinking-SFT-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Llama-3.2-3B-Thinking-SFT-i1-GGUF
- Dataset de destilación: https://huggingface.co/datasets/saidutta69/qwen-glm-kimi-distillation-clean
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e394422
