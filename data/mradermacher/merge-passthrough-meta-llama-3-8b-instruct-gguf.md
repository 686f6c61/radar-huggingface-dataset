# mradermacher/merge-passthrough-Meta-Llama-3-8B-Instruct-GGUF

## Resumen

merge-passthrough-Meta-Llama-3-8B-Instruct-GGUF es una publicacion de cuantizaciones estaticas en formato GGUF del modelo wassemgtk/merge-passthrough-Meta-Llama-3-8B-Instruct, realizada por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una fusion (merge) del conocido Meta-Llama-3-8B-Instruct de Meta, distribuida en multiples niveles de cuantizacion para facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles. El autor original del merge es wassemgtk, mientras que mradermacher se limita a generar y publicar los ficheros GGUF.

El modelo conserva la arquitectura transformer decoder-only de Llama 3, con 7.594.037.248 parametros totales (aproximadamente 8 mil millones) y una ventana de contexto que, segun la familia Llama 3, se situa en 8.192 tokens. La licencia es Llama 3, lo que impone restricciones de uso comercial y de redistribucion que deben revisarse antes de cualquier despliegue en produccion. El idioma declarado es unicamente ingles.

La relevancia de esta ficha es limitada pero practica: ofrece un conjunto de cuantizaciones listas para usar (desde Q2_K hasta f16) de un merge concreto de Llama 3 8B Instruct, lo que permite a desarrolladores probar el modelo en GPUs de consumo o en CPU sin tener que compilar ni convertir pesos por su cuenta. No obstante, la informacion publicada sobre el proceso de merge, los datos de entrenamiento y los benchmarks es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 7.594.037.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (familia Llama 3: 8.192 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un merge realizado por wassemgtk sobre Meta-Llama-3-8B-Instruct, generado con mergekit segun las etiquetas de la model card. La arquitectura subyacente es la de Llama 3 8B: un transformer decoder-only con atencion por cabezas agrupadas (GQA), activacion SwiGLU y normalizacion RMSNorm. No se especifica en la informacion disponible que modelos concretos se fusionaron, con que metodo (SLERP, TIES, DARE, passthrough, etc.) ni con que pesos, mas alla del nombre "passthrough" que sugiere una estrategia de mezcla directa de tensores.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF o DPO adicionales. Al tratarse de un merge de un modelo ya alineado (Llama 3 8B Instruct), se hereda la alineacion del modelo original, pero no se aporta informacion verificable sobre el proceso. Las cuantizaciones publicadas son estaticas: el autor indica que las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3 8B Instruct.
- Razonamiento basico y respuesta a instrucciones.
- Generacion de codigo y matematicas a nivel de modelo de 8B (sin garantias especificas documentadas para este merge).
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 3.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Prototipado rapido en local: descargar una cuantizacion Q4_K_M (4,7 GB) y ejecutarla con llama.cpp u Ollama en una GPU de consumo para evaluar el comportamiento del merge antes de invertir en infraestructura.
- Experimentacion con merges: comparar el comportamiento de este merge frente al Llama 3 8B Instruct original en tareas de instruccion, usando las distintas cuantizaciones para medir el impacto de la compresion.
- Chatbot de asistencia en ingles: desplegar una cuantizacion Q5_K_M o Q6_K en un servidor con una sola GPU para atender conversaciones multi-turno en ingles con contexto moderado.
- Generacion de texto en entornos con CPU: usar Q2_K o Q3_K_S (3,1-3,6 GB) en maquinas sin GPU para tareas de generacion de texto no critica.
- Fine-tuning ligero sobre el modelo base: partir del safetensors original (no del GGUF) para adaptar el modelo a un dominio concreto y luego cuantizar de nuevo.
- Educacion e investigacion: estudiar el efecto de distintas tecnicas de merge y cuantizacion sobre la calidad de un modelo de 8B, usando los distintos niveles publicados como base de comparacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q3_K_M ~3,9 GB; Q3_K_L ~4,2 GB; IQ4_XS ~4,3 GB; Q4_K_S ~4,5 GB; Q4_K_M ~4,7 GB; Q5_K_S ~5,4 GB; Q5_K_M ~5,5 GB; Q6_K ~6,3 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4070); 8-12 GB para Q6_K/Q8_0 (RTX 4070 Ti, RTX 4080); A100 o H100 no son necesarias para este tamano, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas para cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| merge-passthrough-Meta-Llama-3-8B-Instruct-GGUF | 7,59B | no disponible (familia Llama 3: 8.192) | llama3 | GGUF | Merge cuantizado por mradermacher |
| Meta-Llama-3-8B-Instruct | 8,03B | 8.192 | llama3 | safetensors, GGUF | Modelo original de Meta |
| Llama-3.1-8B-Instruct | 8,03B | 131.072 | llama3.1 | safetensors, GGUF | Version posterior con contexto extendido |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva |

## Limitaciones y advertencias

- Modelo solo en ingles: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Al ser un merge sin documentacion detallada, se desconoce que comportamientos concretos se han visto alterados respecto al Llama 3 8B Instruct original.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La licencia Llama 3 impone restricciones: requiere aceptar los terminos de Meta, incluye clausulas de uso aceptable y limita el uso comercial a empresas por debajo de cierto umbral de usuarios mensuales.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia y el razonamiento; el autor recomienda Q4_K_M o superiores.
- No hay cuantizaciones imatrix o ponderadas publicadas por el autor en el momento de la ficha.
- El numero de descargas (12) y likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad.
- No se han publicado benchmarks que permitan verificar la calidad del merge frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/merge-passthrough-Meta-Llama-3-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/wassemgtk/merge-passthrough-Meta-Llama-3-8B-Instruct
- Pagina de descargas del autor: https://hf.tst.eu/model#merge-passthrough-Meta-Llama-3-8B-Instruct-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
