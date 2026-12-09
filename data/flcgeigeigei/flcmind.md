# FLCgeigeigei/flcmind

## Resumen

FLCMind es una familia de modelos de lenguaje de tipo Llama implementada desde cero en PyTorch por el desarrollador independiente FLCgeigeigei. No emplea pesos preentrenados ni librerías de alto nivel como `peft` o `trl`: solo utiliza las clases base `PreTrainedModel` y `PretrainedConfig` de Hugging Face junto con un tokenizador propio. El proyecto se concibe como un ejercicio didáctico end-to-end que cubre tokenizador BPE, preentrenamiento, SFT a parámetros completos y servido compatible con la API de OpenAI.

Se distribuye en dos variantes: una densa de aproximadamente 65M de parámetros y una MoE de aproximadamente 200M totales con 4 expertos y enrutamiento Top-1, lo que deja unos 65M de parámetros activos por token. Ambas variantes comparten arquitectura Llama (RMSNorm, RoPE, GQA, SwiGLU) con un vocabulario reducido de 6400 tokens y una longitud de contexto de 768 tokens, lo que las sitúa en la categoría de modelos experimentales de juguete más que en herramientas de producción.

Su relevancia actual es formativa: ofrece un ejemplo completo y reproducible de cómo construir un LLM desde cero, con benchmarks medidos de forma homogénea frente a referencias como SmolLM2 o GPT2-Chinese. No obstante, sus capacidades lingüísticas y de conocimiento son muy limitadas, y su licencia MIT permite reutilización libre con fines de aprendizaje o experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, GQA, SwiGLU); FFN opcional Mixture-of-Experts |
| Parametros totales | Densa: 63,9M; MoE: 198,4M |
| Parametros activos | Densa: 63,9M; MoE: 63,9M por token |
| Longitud de contexto | 768 tokens |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en fp32/fp16 como `state_dict` de PyTorch) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.pth` (state_dict de PyTorch); no safetensors ni GGUF |
| Tamano del repositorio | ~0,5 GB |
| Vocabulario | 6400 tokens (BPE propio) |
| Capas ocultas | 8 (`num_hidden_layers=8`), `hidden_size=768` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only escrito a mano que reproduce los componentes habituales de Llama: normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), atencion con query grouping (GQA) y activacion SwiGLU en la FFN. La variante MoE sustituye la FFN por una capa con 4 expertos y enrutamiento Top-1, de modo que cada token activa un unico experto y el coste computacional por token se mantiene proximo al de la variante densa (63,9M parametros activos). El tokenizador es un BPE entrenado junto con el modelo, con un vocabulario de 6400 tokens, muy inferior al de modelos comerciales.

El entrenamiento se realizo en tres fases: preentrenamiento desde cero, ajuste supervisado (SFT) a parametros completos y empaquetado para servido. No se menciona el numero de tokens de preentrenamiento, la composicion del dataset ni el uso de RLHF o DPO; la model card solo indica que los checkpoints publicados son de SFT y que no se incluye el checkpoint de preentrenamiento porque "solo continua texto y produce respuestas incoherentes en chat". El entrenamiento cabe en aproximadamente 6 GB de VRAM, lo que confirma el caracter ligero del proyecto.

## Capacidades

- Generacion de texto y conversacion multiturno basica en chino e ingles, gracias al ajuste SFT.
- Razonamiento y conocimiento factual muy limitados: los benchmarks de opcion multiple se situan en el nivel del azar (25% en C-Eval y CMMLU).
- Codigo y matematicas: no se documenta soporte especifico ni rendimiento medido en estas tareas.
- Tool calling / function calling: no soportado de forma nativa.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo chino e ingles, con vocabulario reducido que penaliza idiomas distintos.
- Capacidades especiales: no dispone de modo thinking, vision ni audio.
- Servido compatible con la API de OpenAI (`/v1/chat/completions`, con streaming), lo que facilita su integracion en clientes existentes.
- Inferencia en CPU posible y entrenamiento en GPU de gama media-baja.

## Casos de uso

- Aprendizaje de arquitecturas LLM: el proyecto permite estudiar paso a paso tokenizador, preentrenamiento, SFT y servido, ya que todo el codigo esta escrito a mano y es legible.
- Docencia y talleres: sirve para ilustrar diferencias entre modelos densos y MoE con un coste de computo minimo (menos de 6 GB de VRAM para entrenar).
- Prototipado de APIs compatibles con OpenAI: el script `serve_openai_api.py` permite montar un endpoint local para probar clientes o pipelines antes de migrar a modelos mayores.
- Experimentacion con enrutamiento MoE: la variante MoE permite comparar perplejidad y throughput frente a la densa con el mismo numero de parametros activos.
- Pruebas de integracion y CI/CD: al ser un modelo de 0,2-0,4 GB de VRAM, puede ejecutarse en runners modestos para validar flujos de inferencia sin coste significativo.
- Investigacion sobre tokenizadores de vocabulario reducido: el BPE de 6400 tokens permite estudiar el impacto del vocabulario en tareas de conocimiento y en la codificacion de opciones tipo `A/B/C/D`.
- Generacion de texto creativo muy acotada o demos de chatbot: util para maquetas y pruebas de interfaz donde la calidad linguistica no es critica.

## Benchmarks y rendimiento

Resultados medidos en una unica RTX 4090 en fp16, 5-shot sobre C-Eval y CMMLU con prompt de estilo completado y la misma regla de scoring para todos los modelos:

| Modelo | Parametros (total / activos) | C-Eval 5-shot | CMMLU 5-shot | PPL | Decode (tok/s) | VRAM (GB) |
|---|---|---|---|---|---|---|
| FLCMind-Dense-SFT | 63,9M | 26,3 ± 2,3 | 24,7 ± 2,3 | 170,8 | 161 | 0,2 |
| FLCMind-MoE-SFT | 198,4M / 63,9M | 25,2 ± 2,3 | 23,8 ± 2,3 | 112,2 | 111 | 0,4 |
| GPT2-Chinese-Distil-60M | 59,5M | 23,0 ± 2,2 | 24,4 ± 2,3 | no disponible | 398 | 0,2 |
| Wenzhong-GPT2-110M | 124,5M | 27,9 ± 2,4 | 24,6 ± 2,3 | no disponible | 218 | 0,4 |
| SmolLM2-135M | 134,5M | 22,7 ± 2,2 | 25,0 ± 2,3 | no disponible | 68 | 0,3 |
| SmolLM2-1.7B | 1,71B | 33,2 ± 2,5 | 32,8 ± 2,5 | no disponible | 85 | 3,5 |

El propio autor advierte que el azar en opcion multiple de cuatro opciones es 25,0%, por lo que los resultados de FLCMind en C-Eval y CMMLU estan en el rango del azar. La ventaja de la variante MoE se observa en modelado de lenguaje (PPL 112,2 frente a 170,8, una reduccion del 34%) a costa de menor throughput de decodificacion (111 frente a 161 tok/s). No se han publicado resultados de HumanEval, GSM8K ni MMLU en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0,2 GB para la variante densa y 0,4 GB para la MoE en fp16, segun las mediciones del autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor reporta mediciones en una RTX 4090, pero el modelo cabe en GPUs de gama baja e incluso en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM.
- Entrenamiento: aproximadamente 6 GB de VRAM, por lo que es viable en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: servidor propio incluido en el repositorio (`serve_openai_api.py`) compatible con `/v1/chat/completions`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos son `state_dict` `.pth` y no GGUF ni safetensors.
- Latencia y throughput: 161 tok/s en decodificacion para la densa y 111 tok/s para la MoE, medidos con batch size 1 y 32 tokens generados en fp16 sobre RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | C-Eval 5-shot | CMMLU 5-shot | Licencia | Formato |
|---|---|---|---|---|---|---|
| FLCMind-Dense-SFT | 63,9M | 768 | 26,3 | 24,7 | MIT | `.pth` |
| FLCMind-MoE-SFT | 198,4M / 63,9M activos | 768 | 25,2 | 23,8 | MIT | `.pth` |
| SmolLM2-135M | 134,5M | no disponible | 22,7 | 25,0 | no disponible en la informacion | safetensors (formato estandar de Hugging Face) |
| Wenzhong-GPT2-110M | 124,5M | no disponible | 27,9 | 24,6 | no disponible en la informacion | no disponible |
| SmolLM2-1.7B | 1,71B | no disponible | 33,2 | 32,8 | no disponible en la informacion | safetensors (formato estandar de Hugging Face) |

La comparativa muestra que FLCMind se situa en el rango de modelos de 60-135M en tareas de conocimiento, sin ventaja clara frente a alternativas como SmolLM2-135M o Wenzhong-GPT2-110M. Su principal diferenciador es la licencia MIT explicita y el caracter didactico del codigo, no el rendimiento.

## Limitaciones y advertencias

- Conocimiento factual practicamente nulo: los resultados en C-Eval y CMMLU estan al nivel del azar (25%), por lo que no es fiable para preguntas de conocimiento.
- Riesgo elevado de alucinacion y de respuestas incoherentes, especialmente fuera de los dominios vistos en SFT.
- Contexto muy corto (768 tokens): no apto para documentos largos, conversaciones extensas ni tareas de recuperacion.
- Vocabulario de solo 6400 tokens, lo que limita la cobertura lexica y penaliza idiomas distintos del chino e ingles.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso en pipelines automatizados complejos no esta recomendado.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion y no se ofrecen garantias de calidad.
- Carga no estandar: no funciona con `AutoModelForCausalLM.from_pretrained(...)`; requiere cargar el `state_dict` manualmente con `strict=True` y conocer la configuracion exacta (por ejemplo, `--use_moe` debe coincidir con el entrenamiento).
- Los pesos estan en `.pth`, lo que excluye herramientas de cuantizacion y despliegue habituales (GGUF, vLLM, TGI) sin conversion previa.
- No se documentan sesgos especificos, pero al entrenarse con datos no descritos y en chino e ingles, es probable que herede sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FLCgeigeigei/flcmind
- Repositorio GitHub (scripts de entrenamiento, pipeline de datos y servido): https://github.com/FLCgeigei/flcmind
