# jetbabareal/mavi-200m-sft

## Resumen

Mavi-200M-SFT es un modelo de lenguaje conversacional en turco de aproximadamente 197,4 millones de parámetros, desarrollado por el usuario jetbabareal. Se trata de un ajuste fino supervisado (SFT) sobre el checkpoint preentrenado Mavi-200M-PT, que a su vez fue entrenado con datos de rastreo web. El modelo emplea una arquitectura Transformer causal densa de tipo decoder-only, disenada de forma profunda y estrecha para despliegue a escala movil e investigacion.

La relevancia del modelo reside en su tamano reducido y su enfoque especifico en turco, un idioma con menor representacion en el ecosistema de modelos abiertos. Con 24 capas, una dimension oculta de 768 y una ventana de contexto de 1024 tokens, el modelo esta pensado para experimentacion ligera, prototipado conversacional y trabajos de alineamiento posteriores, no para aplicaciones de produccion que requieran alta precision factual.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su modificacion, aunque sus capacidades estan acotadas por su reducida capacidad parametrica. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso decoder-only con GQA |
| Parametros totales | 197.435.136 (~197,4M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer causal densa con 24 capas y una dimension oculta de 768. La atencion utiliza Grouped-Query Attention (GQA) con 12 cabezas de consulta y 4 cabezas de clave-valor, con una dimension de cabeza de 64. La normalizacion combina Pre-Norm RMSNorm con QK-Norm (RMSNorm aplicada a las cabezas de query y key). El codificado posicional es un RoPE hibrido: base 10.000 en las capas locales y base 1.000.000 cada cuarta capa y en la capa final. La red feed-forward emplea SwiGLU con dimension intermedia de 2432, los embeddings de entrada y salida estan atados y los logits aplican soft-capping con tope de 30,0. El tokenizador es un BPE a nivel de byte implementado en Rust, con vocabulario de 32.768 y division individual de digitos.

El entrenamiento parte del checkpoint preentrenado de segunda etapa Mavi-200M-PT, basado en rastreo web, y se afina mediante Supervised Fine-Tuning sobre datos de dialogo multiturno en turco, con formato de prompt-respuesta "Kullanıcı:" / "Model:" y mascara de perdida aplicada solo a las respuestas del asistente. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multiturno en turco.
- Razonamiento basico y respuesta a instrucciones simples, limitado por su capacidad parametrica.
- Codigo y matematicas: soporte muy limitado; el autor advierte de que la aritmetica compleja es una debilidad.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo turco segun los metadatos del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en turco: el modelo puede mantener dialogos multiturno basicos dentro de su ventana de 1024 tokens, adecuado para demos y pruebas de concepto.
- Investigacion en alineamiento y SFT: sirve como punto de partida para experimentar con tecnicas de ajuste fino adicional sobre un modelo pequeno y de licencia permisiva.
- Despliegue en dispositivos moviles y entornos con recursos limitados: sus ~197M parametros permiten inferencia en CPU o en GPUs de gama baja, util para aplicaciones embebidas.
- Generacion de respuestas cortas en turco para formularios o chatbots de bajo riesgo: tareas de plantilla donde la precision factual no es critica.
- Educacion e investigacion linguistica del turco: permite estudiar el comportamiento de modelos pequenos entrenados especificamente en este idioma.
- Filtrado o clasificacion de texto turco mediante generacion condicionada: con prompts adecuados puede asistir en tareas de etiquetado simple, aunque con fiabilidad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,8 GB para los pesos; en fp16/bf16, unos 0,4 GB; en cuantizacion de 8 bits, alrededor de 0,2 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en dispositivos moviles.
- Opciones de despliegue: al ser un modelo con codigo de modelado personalizado (modeling_mavi.py) y tokenizador propio, requiere cargar la implementacion del repositorio; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mavi-200M-SFT | ~197,4M | 1024 | turco | Apache 2.0 | Hugging Face |
| Modelos comparables de ~200M en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Precision factual limitada: el propio autor advierte de que la exactitud factual, la aritmetica compleja y el conocimiento del mundo estan acotados por la capacidad parametrica del modelo.
- Riesgo de alucinacion elevado en tareas de conocimiento y calculo.
- Ventana de contexto corta (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Monolingue: solo soporta turco, sin capacidades multilingues confirmadas.
- Modelo experimental: pensado para investigacion y experimentacion conversacional ligera, no para produccion critica.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se confirma compatibilidad con frameworks de inferencia estandar, lo que puede complicar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jetbabareal/mavi-200m-sft
