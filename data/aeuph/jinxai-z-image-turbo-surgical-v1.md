# AEUPH/jinxai-z-image-turbo-surgical-v1

## Resumen

JINXAI Z-Image-Turbo Surgical v1 es una variante optimizada del modelo de difusion Tongyi-MAI/Z-Image-Turbo, publicada por el usuario AEUPH bajo el pipeline JINXAI NEXUS. Se trata de un diffusion transformer de tipo MMDiT (multimodal diffusion transformer) orientado a la generacion de imagenes, sobre el que se han aplicado transformaciones de compresion estructurada: pruning de las 34/34 bloques SwiGLU, cuantizacion SVDQuant con rango 32 y rotaciones Hadamard/QuaRot.

El objetivo declarado es reducir el coste computacional del bloque FFN sin degradar en exceso la calidad de generacion: la forma del FFN pasa de [10240, 3840] a [8448, 3840], lo que supone una reduccion del 17,5 % en FLOPs del FFN, con un SQNR medio medido de 16,10 dB para Q4 y 16,22 dB para SVDQuant r=32. El repo ocupa 21,8 GB repartidos en tres shards safetensors verificados por SHA-256.

Es relevante para desarrolladores que despliegan modelos de difusion en hardware limitado y buscan variantes pre-comprimidas con mediciones de fidelidad publicadas, aunque el proyecto es muy reciente (creado en diciembre de 2026) y no cuenta aun con descargas ni validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer MMDiT (multimodal diffusion transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | SVDQuant r=32, Q4 (rotaciones Hadamard/QuaRot), pruning estructurado de bloques SwiGLU |
| Idiomas soportados | no disponible (modelo de imagen; los prompts dependen del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 20 801,67 MB totales) |

## Arquitectura y entrenamiento

El modelo deriva de Tongyi-MAI/Z-Image-Turbo, un diffusion transformer con arquitectura MMDiT que procesa ruido latente y condicionamiento textual de forma conjunta. La variante Surgical v1 no reentrena el modelo: aplica transformaciones post-entrenamiento sobre los pesos del modelo base.

Concretamente, se han transformado los 34 bloques SwiGLU presentes en `context_refiner`, `layers.0..29` y `noise_refiner`. Cada bloque FFN se reduce de [10240, 3840] a [8448, 3840], manteniendo alineacion a 128 para eficiencia en kernels de GPU. Ademas se aplican rotaciones Hadamard (estilo QuaRot) y cuantizacion SVDQuant con rango 32, tecnicas habituales para mitigar outliers antes de cuantizar. Las mediciones de fidelidad publicadas son un SQNR medio de 16,10 dB en Q4 y 16,22 dB en SVDQuant r=32. No se detallan datos de entrenamiento, numero de tokens ni uso de RLHF/DPO, ya que el modelo base es de difusion y esta variante no reentrena.

## Capacidades

- Generacion de imagenes a partir de prompts textuales (heredada del modelo base Z-Image-Turbo).
- Inferencia acelerada respecto al modelo base gracias a la reduccion del 17,5 % de FLOPs en el FFN.
- Compatibilidad con el ecosistema diffusers/safetensors para carga de pesos.
- Integracion declarada con el pipeline JINXAI NEXUS / Dubwarz MCP 2.0 (72 herramientas en vivo segun la model card).
- Estimador de offload para ComfyUI disponible en el portal del proyecto.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes en produccion con presupuesto de VRAM ajustado: la reduccion del FFN y la cuantizacion SVDQuant r=32 permiten desplegar el modelo en GPUs con menos memoria que el Z-Image-Turbo original, manteniendo un SQNR medido de ~16 dB.
- Prototipado rapido de pipelines de difusion: al estar en formato safetensors compatible con diffusers, se puede cargar directamente en scripts de Python para experimentar con prompts y schedulers.
- Integracion en ComfyUI: el proyecto publica un estimador de offload especifico para ComfyUI, pensado para planificar la carga de los tres shards en equipos con VRAM limitada.
- Automatizacion via MCP: la model card describe conexion a Dubwarz MCP 2.0 con 72 herramientas, orientado a orquestar generacion de imagenes desde agentes o flujos automatizados.
- Evaluacion de tecnicas de compresion: investigadores interesados en QuaRot, Hadamard y SVDQuant pueden usar esta variante como referencia con mediciones de SQNR publicadas.
- Despliegue en servidores con NVIDIA A16 o GPUs de gama media: el propio modelo se manufacturo en una A16, lo que sugiere que el pipeline de inferencia es viable en hardware de ese perfil.
- Comparacion A/B frente al modelo base: permite medir la perdida de calidad visual introducida por el pruning del 17,5 % del FFN en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de compresion:

| Metrica | Valor verificado |
|---|---|
| Bloques SwiGLU transformados | 34 / 34 |
| Reduccion de forma FFN | [10240, 3840] -> [8448, 3840] (-17,5 % FLOPs FFN) |
| SQNR medio Q4 | 16,10 dB |
| SQNR medio SVDQuant r=32 | 16,22 dB |
| Tamano total (3 shards) | 20 801,67 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 21,8 GB en safetensors, por lo que la carga completa requiere al menos ~22 GB de VRAM sin offload.
- GPU recomendadas: NVIDIA A16 (usada por el autor para manufacturar el modelo); se espera viabilidad en GPUs con 24 GB o mas (RTX 3090/4090, A5000, L40S).
- Cabe en consumer GPU: previsiblemente en RTX 3090/4090 con 24 GB si se usa offload parcial; no confirmado por el autor.
- Opciones de despliegue: diffusers (libreria declarada), ComfyUI (con estimador de offload propio), pipeline JINXAI NEXUS / Dubwarz MCP 2.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| AEUPH/jinxai-z-image-turbo-surgical-v1 | Diffusion transformer MMDiT comprimido | no disponible (21,8 GB en pesos) | no aplica | Apache-2.0 | Variante con pruning SwiGLU y SVDQuant r=32 |
| Tongyi-MAI/Z-Image-Turbo | Diffusion transformer MMDiT | no disponible | no aplica | Apache-2.0 | Modelo base sin comprimir |
| Otros modelos de difusion comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Proyecto muy reciente (creado el 21 de diciembre de 2026) con 0 descargas y 0 likes: no existe validacion independiente de la calidad de las imagenes generadas.
- No se publican benchmarks de calidad visual (FID, CLIP, evaluaciones humanas); el SQNR de ~16 dB indica una fidelidad de pesos moderada y podria traducirse en artefactos perceptibles.
- El pruning del 17,5 % del FFN es agresivo y no se documenta si se aplico fine-tuning de recuperacion tras la compresion.
- La model card incluye enlaces a un dominio externo (mcp.dubwarz.live) y a un servidor MCP; conviene evaluar la procedencia y seguridad antes de ejecutar codigo o conectar herramientas.
- El modelo no es un LLM: no soporta tool calling, agentes de texto, razonamiento multi-paso ni capacidades multilingues en el sentido habitual.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar tambien las condiciones del modelo base Tongyi-MAI/Z-Image-Turbo.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos de lenguaje; en generacion de imagen el riesgo equivalente es la produccion de contenido inapropiado o sesgado, no evaluado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-z-image-turbo-surgical-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Portal JINXAI NEXUS: https://mcp.dubwarz.live/
- Estimador de offload para ComfyUI: https://mcp.dubwarz.live/comfy-estimator
- Comparativa JINXAI vs. ComfyUI: https://mcp.dubwarz.live/vs-comfyui
- Wiki tecnica: https://github.com/aeuphoraex/jinxai-nexus-mcp/wiki
- Comunidad: https://www.reddit.com/r/dubwarz/
- Registro MCP oficial: io.github.aeuphoraex/jinxai-nexus-mcp
