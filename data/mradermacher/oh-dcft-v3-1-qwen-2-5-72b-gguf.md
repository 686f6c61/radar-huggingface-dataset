# mradermacher/oh-dcft-v3.1-qwen-2.5-72b-GGUF

## Resumen

oh-dcft-v3.1-qwen-2.5-72b es un modelo de lenguaje conversacional derivado de Qwen 2.5 72B mediante ajuste fino completo (full fine-tuning) con la herramienta LLaMA-Factory. El modelo base original es mlfoundations-dev/oh-dcft-v3.1-qwen-2.5-72b, publicado por el equipo de ML Foundations, y esta ficha describe la version cuantizada en formato GGUF producida por mradermacher, un conocido publicador de cuantizaciones para el ecosistema llama.cpp.

El modelo hereda la arquitectura transformer densa de Qwen 2.5 72B, aunque la model card del repositorio cuantizado no detalla la composicion exacta del dataset de ajuste fino ni el proceso de entrenamiento mas alla de indicar el uso de LLaMA-Factory. La licencia declarada es llama3.1, lo que condiciona el uso comercial.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16), lo que permite desplegarlo en hardware muy diverso, desde estaciones de trabajo con GPUs de consumo hasta servidores con multiples aceleradores. No obstante, el numero de descargas (57) y likes (0) indica una adopcion muy limitada hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 2.5 72B) |
| Parametros totales | 8.030.261.312 (segun safetensors del repo base; la nomenclatura del nombre sugiere 72B, discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (tambien disponible safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base fue sometido a un ajuste fino completo (full fine-tuning) utilizando LLaMA-Factory, segun las etiquetas del repositorio. No se especifica en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base declarado es mlfoundations-dev/oh-dcft-v3.1-qwen-2.5-72b, que a su vez parte de Qwen 2.5 72B.

La arquitectura subyacente corresponde a la familia Qwen 2.5, un transformer denso con atencion por ventanas deslizantes y mecanismos de atencion completa en capas seleccionadas, aunque la model card del repositorio cuantizado no reproduce estos detalles. Las cuantizaciones estaticas han sido generadas con la herramienta de mradermacher, e incluyen variantes IQ (importancia) disponibles en el repositorio i1-GGUF asociado. No se documentan innovaciones tecnicas adicionales en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones, heredado del ajuste fino sobre Qwen 2.5.
- Capacidades de codigo y matematicas presumiblemente presentes por el modelo base, aunque no documentadas en esta ficha.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional en ingles: el modelo puede gestionar dialogos multi-turno gracias a su naturaleza conversacional y a la ventana de contexto heredada de Qwen 2.5, aunque la longitud exacta no esta documentada.
- Despliegue en hardware limitado: las cuantizaciones Q4_K_S y Q4_K_M (4,8 y 5,0 GB) permiten ejecutar el modelo en GPUs de consumo con 8 GB de VRAM o en CPU con llama.cpp, lo que facilita pruebas locales y prototipado rapido.
- Generacion de texto en pipelines de investigacion: util para experimentar con ajustes finos sobre Qwen 2.5 y comparar el efecto del entrenamiento con LLaMA-Factory frente al modelo original.
- Servicio de inferencia en servidor: la variante Q8_0 (8,6 GB) o f16 (16,2 GB) permite desplegar el modelo con mayor fidelidad en GPUs profesionales como A100 o H100 mediante llama.cpp o vLLM (si se convierte a safetensors).
- Evaluacion de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que lo hace util para estudiar la degradacion de calidad segun el nivel de compresion en tareas conversacionales.
- Fine-tuning posterior: al estar disponible el modelo base en safetensors, se puede partir de el para ajustes adicionales con LLaMA-Factory u otras herramientas, usando las cuantizaciones GGUF solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M, una RTX 3060 12 GB o RTX 4060 Ti 16 GB es suficiente; para Q8_0, una RTX 4090 24 GB o A100 40 GB; para f16, A100 40 GB o H100 80 GB con margen para contexto.
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 con GPUs de 8-16 GB; f16 requiere GPU profesional o configuracion multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para safetensors, vLLM, TGI o transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| oh-dcft-v3.1-qwen-2.5-72b (este) | 8,03 B (segun safetensors; nombre sugiere 72B) | no disponible | llama3.1 | GGUF, safetensors | Hugging Face |
| Qwen 2.5 72B (original) | 72 B | 128K (segun documentacion oficial de Qwen) | Apache 2.0 (variante base) | safetensors, GGUF | Hugging Face |
| Qwen 2.5 7B (original) | 7,6 B | 128K (segun documentacion oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparacion directa con el modelo base original no es posible con los datos disponibles, ya que la model card no incluye metricas de rendimiento ni detalles del ajuste fino. La discrepancia entre el nombre (72B) y el recuento de parametros en safetensors (8,03 B) no se resuelve en la informacion proporcionada y deberia verificarse antes de cualquier uso en produccion.

## Limitaciones y advertencias

- Discrepancia critica en el numero de parametros: el nombre del repositorio indica 72B, pero el recuento de safetensors del modelo base es de 8,03 B. Es imprescindible verificar el modelo base real antes de desplegarlo.
- Licencia llama3.1: impone restricciones de uso comercial y requiere el cumplimiento de la licencia de Llama 3.1, incluida la atribucion y las limitaciones de uso aceptable.
- Idioma: solo se declara soporte para ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Qwen 2.5 y los del dataset de ajuste fino, no especificado.
- Adopcion muy baja (57 descargas, 0 likes): no hay evidencia de validacion por parte de la comunidad.
- Contexto maximo no documentado: no se puede garantizar el comportamiento en conversaciones largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/oh-dcft-v3.1-qwen-2.5-72b-GGUF
- Repositorio i1-GGUF (cuantizaciones con imatrix): https://huggingface.co/mradermacher/oh-dcft-v3.1-qwen-2.5-72b-i1-GGUF
- Modelo base: https://huggingface.co/mlfoundations-dev/oh-dcft-v3.1-qwen-2.5-72b
- Pagina de resumen del autor: https://hf.tst.eu/model#oh-dcft-v3.1-qwen-2.5-72b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
