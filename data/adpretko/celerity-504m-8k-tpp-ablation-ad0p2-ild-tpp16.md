# adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp16

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un experimento de ablacion denominado `ad0.2_ild_tpp16`, cuyo objetivo es estudiar el efecto de un schedule de attention dropout dependiente de la capa (lineal, con extremo superior de 0,2) sobre un modelo entrenado con una ventana de contexto de 8192 tokens. El modelo resuelve la tarea generica de modelado de lenguaje autoregresivo y su interes es fundamentalmente de investigacion: permite analizar como afecta la regularizacion del mecanismo de atencion al rendimiento y a la estabilidad del entrenamiento en regimenes de contexto largo.

Con 504 millones de parametros y 8192 tokens de longitud maxima de secuencia, se situa en la gama de modelos pequenos, adecuado para experimentacion en hardware modesto. El entrenamiento consumio aproximadamente 8049 millones de tokens (16 tokens por parametro nominal) sobre un pool de CommonPile aumentado con un conjunto TPP de 103000 millones de tokens globalmente mezclado, usando 2 sistemas CSX de Cerebras y el runtime cbcore 2.6.0.

La relevancia de esta ficha es acotada: no es un modelo de proposito general listo para produccion, sino un artefacto de investigacion con licencia no especificada, sin model card de uso ni evaluaciones publicadas. Se distribuye con codigo personalizado y requiere `trust_remote_code=True` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 504 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1,0 GB), requiere `trust_remote_code=True`; no se indica disponibilidad de GGUF ni safetensors |
| Tokens de entrenamiento | 8 048 640 000 |
| Pasos de entrenamiento | 16 375 |
| Batch global | 60 |
| Learning rate pico | 0,15 |
| Weight decay | 0,002086781579649403 |
| tau_ema | 0,1950969310368566 |
| Attention dropout | schedule lineal por capa, extremo 0,2 |
| Residual dropout / stochastic depth / LayerDrop | 0,0 / 0,0 / 0,0 |
| Dataset | CommonPile + pool TPP de 103000 millones de tokens globalmente mezclado |
| Runtime de origen | cbcore 2.6.0 (2 sistemas CSX) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 504 millones de parametros con embeddings posicionales de tipo ALiBi, lo que permite extrapolar posiciones mas alla de la longitud vista durante el entrenamiento y es coherente con el objetivo de contexto largo (8192 tokens). La innovacion central del experimento no esta en la arquitectura sino en el regimen de regularizacion: el attention dropout no es uniforme, sino que sigue un schedule lineal dependiente de la capa cuyo extremo es 0,2. La model card advierte explicitamente que ese 0,2 es el punto final de la schedule, no una probabilidad de dropout uniforme, y que el dropout se desactiva con `model.eval()`.

El entrenamiento se realizo sobre 8049 millones de tokens, equivalentes a 16 tokens por parametro nominal, con un batch global de 60 y un learning rate pico de 0,15, valores poco habituales que reflejan la configuracion especifica del experimento en Cerebras. El dataset combina CommonPile con un pool TPP de 103000 millones de tokens mezclado globalmente, con posible repeticion limitada en la porcion de Pressbooks. No se documenta en la informacion disponible el uso de RLHF, DPO ni ninguna fase de alineacion posterior al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en el idioma o idiomas presentes en CommonPile; la model card no detalla la composicion linguistica.
- Modelado de lenguaje con ventana de contexto de 8192 tokens, adecuado para documentos de longitud media.
- Razonamiento y conocimiento factual limitados por su tamano (504 millones de parametros).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Uso previsto como checkpoint de investigacion para estudiar schedules de attention dropout y entrenamiento con ALiBi.

## Casos de uso

- Investigacion sobre regularizacion de atencion: el checkpoint sirve como punto de comparacion frente a otros brazos de la ablacion (distintos valores de attention dropout) para medir el impacto en perplejidad y estabilidad; es su proposito principal.
- Experimentos de contexto largo en hardware modesto: con 504 millones de parametros y 8192 tokens de ventana, permite probar tecnicas de chunking, recuperacion aumentada o compresion de contexto sin requerir GPUs de gama alta.
- Fine-tuning academico: su tamano facilita ajuste supervisado sobre dominios concretos (texto juridico, cientifico o tecnico) en una sola GPU consumer, siempre que la licencia lo permita.
- Generacion de texto asistida en prototipos: util para validar pipelines de inferencia (tokenizacion, gestion de contexto, decodificacion) antes de escalar a modelos mayores.
- Estudio de extrapolacion posicional: al usar ALiBi, es un banco de pruebas para evaluar el comportamiento mas alla de los 8192 tokens de entrenamiento.
- Reproducibilidad de experimentos Cerebras: permite a otros investigadores cargar y evaluar un checkpoint entrenado en CSX sin acceso a esa infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,0 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,5 GB de pesos; en 4 bits, alrededor de 0,25 GB. Los tipos de cuantizacion concretos no estan documentados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; tambien A100 o H100 para evaluaciones por lotes a gran escala.
- Cabe holgadamente en GPU consumer; el cuello de botella sera la longitud de contexto (8192 tokens) y el tamano de batch, no los pesos.
- Opciones de despliegue: carga nativa con PyTorch y `trust_remote_code=True`; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de GGUF en la informacion disponible hace improbable el uso directo en llama.cpp u Ollama sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (ad0.2_ild_tpp16) | 504 M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| Pythia 410M | 410 M | 2048 | Apache 2.0 | Hugging Face, ampliamente evaluado |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face, muy extendido |
| Cerebras-GPT 590M | 590 M | 2048 | Apache 2.0 | Hugging Face, con benchmarks publicados |

La comparativa se limita a tamano, contexto y licencia: no hay datos de rendimiento del modelo Celerity en la informacion disponible, por lo que no es posible contrastar calidad frente a Pythia, GPT-2 o Cerebras-GPT. La ventaja diferencial de este checkpoint es su contexto de 8192 tokens y el uso de ALiBi, frente a los 1024-2048 tokens de las alternativas citadas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion sin fase de alineacion documentada: no hay RLHF ni DPO, por lo que cabe esperar salidas toxicas, sesgadas o no alineadas con instrucciones.
- Riesgo elevado de alucinacion por su tamano (504 millones de parametros) y por el volumen de entrenamiento relativamente bajo (16 tokens por parametro).
- Idiomas soportados no documentados; el rendimiento fuera del ingles (si el dataset es mayoritariamente anglofono) sera previsiblemente bajo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; conviene auditar el codigo antes de cargarlo.
- El attention dropout de 0,2 es un extremo de schedule, no un valor uniforme; no debe interpretarse como hiperparametro de inferencia.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no hay evidencia cuantitativa de calidad.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia: sin validacion por parte de la comunidad.
- Posible repeticion limitada de datos de Pressbooks en el entrenamiento, segun la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp16
- Repositorio de Celerity (referencia de la familia): no disponible en la informacion proporcionada
- Paper o blog de Cerebras sobre Celerity: no disponible en la informacion proporcionada
- Documentacion de cbcore 2.6.0: no disponible en la informacion proporcionada
- Dataset CommonPile: no disponible enlace directo en la informacion proporcionada
