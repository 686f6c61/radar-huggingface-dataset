# Aobangaming/lightning-60m

## Resumen

Lightning-60m es un modelo de lenguaje autoregresivo de pequeno tamano (64,8 millones de parametros) desarrollado por AobanZ (Aobangaming) como version ampliada de su predecesor Lightning-30m. Se trata de un transformer causal de 8 capas, 384 dimensiones ocultas y 6 cabezas de atencion, entrenado desde cero sobre el dataset BookSum (resumenes de libros en ingles) con el objetivo de generar texto coherente y conversacional de forma rapida en hardware muy modesto.

El modelo se posiciona explicitamente como una herramienta de investigacion y experimentacion, no como un asistente de produccion. Su interes practico radica en que entrena en aproximadamente 1,5 horas sobre una unica RTX 3050 de 6 GB, lo que lo convierte en un banco de pruebas accesible para estudiar dinamicas de entrenamiento, tecnicas de atencion eficiente (FlashAttention) y ajuste fino de modelos diminutos.

Con solo 59 descargas y 1 like en Hugging Face, es un proyecto personal de nicho. Su relevancia no esta en competir con modelos frontera, sino en servir como ejemplo reproducible de arquitectura transformer minima, con licencia MIT y pesos en safetensors, util para docencia, ablaciones y prototipado de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con pre-layer normalization, atencion escalada causal y FlashAttention |
| Parametros totales | 64.834.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 210 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code y custom_code) |

## Arquitectura y entrenamiento

Lightning-60m es un transformer causal decoder-only con 8 capas, dimension de modelo 384, 6 cabezas de atencion de 64 dimensiones cada una, feed-forward GELU con expansion 4x, normalizacion previa a cada subcapa, codificacion posicional sinusoidal y embeddings de entrada y salida no compartidos (untied). El vocabulario es de aproximadamente 65.830 tokens y la longitud de secuencia de entrenamiento es de 210 tokens. Usa FlashAttention y el optimizador AdamW con weight decay, en precision FP32.

El entrenamiento se realizo sobre el dataset completo BookSum (kmfoda/booksum), un corpus de aproximadamente 300 MB de resumenes y textos de libros en ingles. Segun la model card, no hubo fase de ajuste fino supervisado ni RLHF/DPO por limitaciones de memoria; el modelo es un preentrenamiento puro de modelado de lenguaje. Los hiperparametros documentados son learning rate 5e-4, batch size 32 y 1,5 horas de entrenamiento en una RTX 3050 de 6 GB (Windows 11, Intel i5-10400), con una huella estimada de 0,17 kg de CO2 equivalente.

No se documentan innovaciones tecnicas adicionales mas alla del uso de FlashAttention y de la ampliacion respecto a Lightning-30m (mas capas, mas cabezas y mayor dimension). No hay decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto autoregresiva en ingles: continuacion de prompts, parrafos cortos y respuestas conversacionales basicas.
- Modelado de lenguaje y experimentacion con tecnicas de decodificacion (temperature, top-k, top-p).
- Generacion de texto creativo de baja complejidad (historias cortas, continuaciones), segun la model card.
- Base para ajuste fino en tareas de continuacion de texto y generacion de resumenes de libros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo thinking.
- Multilingue: limitado a ingles; el autor indica explicitamente que solo procesa texto en ingles y conversacional.
- No apto para matematicas, codigo ni tareas de razonamiento complejo.

## Casos de uso

- Docencia y materiales didacticos: el modelo permite ilustrar en clase como funciona un transformer causal completo (8 capas, 384 dimensiones) con un coste de entrenamiento de 1,5 horas en una GPU de consumo, incluyendo el impacto de FlashAttention y AdamW.
- Experimentacion academica con ablaciones: sirve como linea base para estudiar efectos de learning rate, tamano de vocabulario o numero de capas en un regimen de 60M parametros, sin necesidad de infraestructura de datacenter.
- Prototipado de pipelines de generacion de texto: util para validar integraciones con la libreria transformers (AutoModelForCausalLM, tokenizer externo) antes de escalar a modelos mayores.
- Generacion de continuaciones literarias de baja exigencia: con prompts de libros o resumenes, produce texto de relleno para demos de interfaces creativas, asumiendo que la calidad es limitada y requiere revision humana.
- Ajuste fino para resumen de libros: dado que se entreno sobre BookSum, es un punto de partida razonable para fine-tuning ligero en tareas de resumen extractivo o abstractivo de dominio acotado.
- Investigacion sobre riesgos y sesgos en modelos pequenos: permite estudiar repeticion, alucinacion y degradacion de coherencia en contextos de 210 tokens con recursos minimos.
- Educacion sobre eficiencia energetica: el autor documenta huella de carbono (0,17 kg CO2e) y hardware, lo que facilita ejercicios de estimacion de impacto ambiental en cursos de ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (64,8M parametros x 4 bytes ≈ 260 MB de pesos, mas activaciones y cache KV para 210 tokens); en FP16 o BF16 rondaria 130 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entreno en una RTX 3050 de 6 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 2060, RTX 3050, RTX 4060, etc.) e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers con trust_remote_code (metodo documentado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no es desplegable directamente en llama.cpp u Ollama sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la generacion de 100 tokens deberia completarse en fracciones de segundo en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lightning-60m | 64,8M | 210 tokens | MIT | safetensors | Entrenado en BookSum, solo ingles, proyecto personal |
| Lightning-30m (predecesor) | ~30M (no confirmado) | no disponible | MIT (presumible) | safetensors | Version anterior del mismo autor, base del 60m |
| GPT-2 small | 124M | 1024 tokens | MIT | safetensors, GGUF | Referencia clasica de transformers pequenos, mucho mas contexto y ecosistema |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Apache 2.0 | safetensors, GGUF | Modelo pequeno ampliamente usado, mucho mayor capacidad y soporte de herramientas |

No se dispone de datos de rendimiento comparativo (benchmarks) para Lightning-60m, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Calidad de generacion limitada: con 64,8M parametros y contexto de 210 tokens, los outputs pueden ser incompletos, inexactos, repetitivos o no relacionados con el prompt, tal como advierte el autor.
- Riesgo elevado de alucinacion: el modelo no tiene fase de alineacion (sin RLHF/DPO) ni datos de instrucciones, por lo que no sigue instrucciones de forma fiable.
- Contexto muy corto: 210 tokens impiden conversaciones multi-turno largas, resumen de documentos extensos o cualquier tarea que requiera memoria de contexto.
- Solo ingles: el autor indica explicitamente que procesa unicamente texto en ingles y conversacional; no es apto para otros idiomas ni para dominios como robotica.
- Sesgos: al entrenarse sobre BookSum, hereda los sesgos culturales y de representacion de la literatura incluida en ese corpus; no se documenta ninguna mitigacion.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el autor desaconseja explicitamente el uso profesional, para escritura real o para cargas de trabajo pesadas; cualquier despliegue en produccion debe anadir guardrails propios.
- Requiere trust_remote_code: la carga implica ejecutar codigo personalizado del repositorio, lo que supone un riesgo de seguridad que debe evaluarse antes de usarlo en entornos sensibles.
- Sin mantenimiento garantizado: proyecto personal con muy poca traccion (59 descargas), sin garantias de actualizaciones ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aobangaming/lightning-60m
- Modelo base (Lightning-30m): https://huggingface.co/Aobangaming/lightning-30m-ft
- Dataset de entrenamiento (BookSum): https://huggingface.co/datasets/kmfoda/booksum
- Web del autor: https://aobanweb.com
- Paper de estimacion de emisiones citado (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
