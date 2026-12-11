# mradermacher/NeuralHermes-Mistral-7B-slerp-GGUF

## Resumen

NeuralHermes-Mistral-7B-slerp-GGUF es la version cuantizada en formato GGUF del modelo lawrencewu/NeuralHermes-Mistral-7B-slerp, un merge de modelos creado con mergekit y la tecnica SLERP (Spherical Linear Interpolation). El modelo original fusiona los pesos de mlabonne/NeuralHermes-2.5-Mistral-7B y mistralai/Mistral-7B-Instruct-v0.2, ambos derivados de la arquitectura Mistral-7B. Esta version GGUF la publica mradermacher, un conocido creador de cuantizaciones para llama.cpp y ecosistemas compatibles.

El modelo resuelve el problema de desplegar un modelo conversacional de 7.000 millones de parametros en hardware de consumo, ofreciendo una amplia gama de cuantizaciones estaticas (desde Q2_K hasta f16) que permiten ejecutarlo en CPU, GPU modestas o sistemas con poca VRAM. Al estar basado en Mistral-7B, hereda una ventana de contexto de 32.768 tokens (en la variante Instruct v0.2) y un tokenizador SentencePiece con vocabulario de 32.000 tokens.

Es relevante para desarrolladores que necesitan un modelo conversacional ligero, con licencia Apache 2.0 y sin restricciones de uso comercial, desplegable en local mediante llama.cpp, Ollama o LM Studio. No obstante, se trata de un merge de 2023-2024, por lo que su rendimiento esta por debajo de modelos mas recientes del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B), merge SLERP de dos modelos |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Mistral-7B-Instruct-v0.2) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un merge SLERP generado con mergekit y lazymergekit, que interpola esfericamente los pesos de dos modelos: mlabonne/NeuralHermes-2.5-Mistral-7B (un fine-tune conversacional sobre Mistral-7B) y mistralai/Mistral-7B-Instruct-v0.2 (el modelo instructivo oficial de Mistral AI). La interpolacion SLERP combina los tensores de ambos modelos en el espacio de pesos, produciendo un modelo hibrido que busca conservar las capacidades conversacionales del primero y la robustez instructiva del segundo.

No se dispone de informacion sobre el dataset de entrenamiento especifico del merge (los merges no entrenan, solo combinan pesos), ni sobre procesos de RLHF o DPO aplicados tras la fusion. La arquitectura es la de Mistral-7B: transformer decoder-only con Grouped-Query Attention (GQA), Sliding Window Attention y RoPE. El modelo base NeuralHermes-2.5-Mistral-7B fue entrenado con DPO sobre el dataset de Intel Neural Chat, pero ese detalle corresponde al modelo fuente, no al merge. No se han documentado innovaciones tecnicas adicionales en esta cuantizacion mas alla del propio proceso de cuantizacion GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento basico e intermedio, heredado de los modelos fuente.
- Generacion de codigo y respuesta a preguntas tecnicas (capacidad moderada, no es un modelo especializado).
- Matematicas basicas y aritmetica de nivel escolar.
- Instrucciones y seguimiento de prompts conversacionales (formato chat de Mistral).
- No soporta tool calling ni function calling de forma nativa.
- No soporta capacidades de agente multi-paso ni razonamiento extendido con etiquetas think.
- No dispone de vision, audio ni modalidades adicionales.
- Multilingue limitado: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano es deficiente.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (4,5 GB) se puede ejecutar en un portatil con 8 GB de RAM y mantener conversaciones multi-turno en ingles para pruebas de concepto.
- Chatbot de soporte en ingles para entornos con recursos limitados: el modelo cabe en una GPU de consumo y puede servir respuestas a preguntas frecuentes sin coste de API, aunque requiere validacion humana por riesgo de alucinacion.
- Generacion de texto asistida en ingles: redaccion de borradores, resumenes y parafraseo en ingles dentro de un editor o pipeline, usando llama.cpp como backend.
- Educacion y experimentacion con merges de modelos: sirve para estudiar el efecto de SLERP comparando sus salidas con las de los modelos fuente, ya que ambos estan publicos.
- Despliegue en dispositivos edge o sin GPU: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten inferencia en CPU en Raspberry Pi 5 o mini-PC, con latencia alta pero funcional para tareas por lotes.
- Fine-tuning ligero o evaluacion comparativa: al estar en GGUF y tener licencia Apache 2.0, se puede usar como baseline en experimentos de evaluacion de modelos pequenos sin restricciones legales.
- Integracion en pipelines de generacion de texto por lotes: mediante llama.cpp o vLLM (si se convierte a safetensors) para clasificacion, extraccion o generacion de datos sinteticos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del merge ni la de la cuantizacion incluyen tablas de MMLU, HumanEval, GSM8K ni metricas comparativas. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas overhead. Q4_K_M (~4,5 GB) requiere unos 5-6 GB de VRAM; Q8_0 (~7,8 GB) requiere unos 9 GB; f16 (~14,6 GB) requiere unos 16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para f16 y lotes grandes.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y en GPUs con 6-8 GB usando cuantizaciones Q3/Q4.
- Cabe en CPU: si, con llama.cpp; las cuantizaciones Q2_K a Q4_K_M son viables en sistemas con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui, KoboldCpp. Para vLLM o TGI seria necesario convertir a safetensors o usar el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un 7B en Q4_K_M en una RTX 4090 suele generar decenas de tokens por segundo, pero no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralHermes-Mistral-7B-slerp (este, GGUF) | 7,24 B | 32.768 | Apache 2.0 | GGUF | Merge SLERP, solo ingles, cuantizaciones estaticas |
| mlabonne/NeuralHermes-2.5-Mistral-7B | 7,24 B | 32.768 | Apache 2.0 | safetensors | Modelo fuente, fine-tune con DPO |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | safetensors | Modelo instructivo oficial de Mistral AI |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32.768 | Apache 2.0 | safetensors | Version posterior con vocabulario ampliado y tool calling |

El modelo comparado mas directo es Mistral-7B-Instruct-v0.2, del que hereda la mitad de los pesos y la ventana de contexto. Frente a el, este merge busca mejorar el tono conversacional gracias a la contribucion de NeuralHermes-2.5. No se dispone de datos de benchmarks que permitan cuantificar la mejora.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano y otros idiomas es limitado y no validado.
- Riesgo elevado de alucinacion, comun en modelos de 7B de 2023-2024 sin tecnicas de mitigacion especificas.
- No soporta tool calling ni function calling nativo, lo que limita su uso en pipelines de agentes.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- El modelo es un merge no auditado: no hay garantia de que las capacidades de los modelos fuente se conserven de forma uniforme.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones de los modelos fuente (ambos Apache 2.0) y de los datasets usados en sus fine-tunes.
- No hay garantia de mantenimiento: el repo se actualizo por ultima vez en 2026 pero el modelo original es de 2024; las cuantizaciones ponderadas/imatrix no estan disponibles segun la model card.
- Para produccion en castellano o tareas criticas, se recomienda evaluar modelos mas recientes y con benchmarks publicados.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/NeuralHermes-Mistral-7B-slerp-GGUF
- Modelo base del merge: https://huggingface.co/lawrencewu/NeuralHermes-Mistral-7B-slerp
- Modelo fuente NeuralHermes-2.5: https://huggingface.co/mlabonne/NeuralHermes-2.5-Mistral-7B
- Modelo fuente Mistral-7B-Instruct-v0.2: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Pagina de conveniencia del autor para descargas: https://hf.tst.eu/model#NeuralHermes-Mistral-7B-slerp-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de la cuantizacion: https://www.nethype.de/
