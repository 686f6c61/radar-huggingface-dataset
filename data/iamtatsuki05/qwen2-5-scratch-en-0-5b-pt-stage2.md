# iamtatsuki05/Qwen2.5-Scratch-EN-0.5B-PT-stage2

## Resumen

Qwen2.5-Scratch-EN-0.5B-PT-stage2 es un modelo de lenguaje decoder-only de tipo base (no instruido) desarrollado por iamtatsuki05 dentro de la serie MIREI. Se trata de un checkpoint intermedio de preentrenamiento en inglés que continúa el entrenamiento del modelo Qwen2.5-Scratch-EN-0.5B-PT-stage1 sobre el corpus google/wiki40b, tras observar aproximadamente 1.000 millones de tokens con ventanas de contexto de 8.192 tokens. Su propósito no es el uso conversacional directo, sino servir como backbone generativo para tareas posteriores de ajuste fino e investigación.

El modelo emplea la arquitectura Qwen2.5 con 630.167.424 parámetros reales (etiquetado comercialmente como 0,5B), dimensión de embedding de 896, codificación posicional RoPE y el tokenizador nativo de Qwen2.5 con un vocabulario de 151.936 entradas. La longitud máxima de secuencia declarada es de 32.768 tokens, aunque el entrenamiento se realizó con contextos de 8.192.

Su relevancia es principalmente metodológica: forma parte de un estudio comparativo entre arquitecturas encoder y decoder para representaciones de frases, publicado en NLP2026 y en arXiv, y se distribuye bajo licencia MIT, lo que facilita su reutilización en experimentos académicos y prototipos. No incluye ajuste por instrucciones ni alineación mediante RLHF o DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only) |
| Parametros totales | 630.167.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenado con 8.192) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion estandar via herramientas externas) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 896 |
| Tokenizador | Qwen2.5, vocabulario de 151.936 |
| Codificacion posicional | RoPE |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2.5, un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion con RoPE y sesgo de atencion QKV. Cuenta con 630 millones de parametros y una dimension de embedding de 896, lo que lo situa en la gama de modelos pequenos orientados a experimentacion.

El entrenamiento parte del checkpoint stage1 de la misma familia y continua el preentrenamiento sobre google/wiki40b, observando aproximadamente 1.000 millones de tokens con contextos de 8.192 tokens. Se trata de un preentrenamiento puro de modelado de lenguaje: no se documenta en la informacion disponible ninguna fase de ajuste supervisado, RLHF ni DPO. La model card menciona el uso de FlashAttention 2 en la inferencia y la serie MIREI agrupa checkpoints con la misma receta de entrenamiento en arquitecturas Mistral y Qwen2.5, lo que sugiere un diseno experimental comparativo entre arquitecturas.

## Capacidades

- Generacion de texto autoregresiva en ingles (completado de frases y parrafos).
- Modelado de lenguaje base: adecuado como punto de partida para ajuste fino, no para conversacion directa.
- Contexto de hasta 32.768 tokens en inferencia (entrenado con 8.192).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en representaciones de frases: el modelo forma parte del estudio MIREI sobre embeddings de frases con arquitecturas decoder; se puede usar como backbone para extraer representaciones y compararlas con variantes encoder.
- Ajuste fino supervisado (SFT): al ser un checkpoint base de 630M parametros, es un punto de partida asequible para entrenar tareas especificas en ingles con recursos de GPU modestos.
- Generacion de texto controlada en dominios acotados: tras un ajuste fino ligero, puede completar textos tecnicos o descriptivos en ingles con coherencia local gracias a su ventana de contexto.
- Experimentos de destilacion y compresion: su tamano reducido permite usarlo como alumno o profesor auxiliar en pipelines de destilacion de conocimiento.
- Evaluacion de tecnicas de cuantizacion: al publicarse en safetensors con 1,3 GB, es un banco de pruebas comodo para medir degradacion en cuantizaciones de 4 y 8 bits.
- Benchmarking de arquitecturas: la serie MIREI incluye un equivalente Mistral con la misma receta, lo que permite comparar Qwen2.5 frente a Mistral bajo condiciones identicas de datos y tokens.
- Prototipado offline en CPU o GPU de consumo: su tamano permite desplegarlo en entornos sin infraestructura dedicada para pruebas de concepto de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,3 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,7 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican para lotes grandes o contextos muy largos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con FlashAttention 2 (requisito declarado: transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0, flash-attn>=2.7.3); compatible con text-generation-inference segun los tags; conversion a GGUF para llama.cpp u Ollama no esta documentada pero es factible con herramientas estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Scratch-EN-0.5B-PT-stage2 | 630M | 32.768 (entrenado 8.192) | Ingles | MIT | Checkpoint base de preentrenamiento, sin instrucciones |
| iamtatsuki05/Mistral-EN-0.5B-PT-stage2 | no disponible | no disponible | Ingles | no disponible | Misma receta de entrenamiento en arquitectura Mistral, comparacion directa |
| Qwen2.5-0.5B (oficial) | ~494M | 32.768 | Multilingue | Apache 2.0 | Modelo oficial con fases de instruccion y alineacion |
| SmolLM2-360M | ~360M | 8.192 | Ingles | Apache 2.0 | Base pequena orientada a generacion en ingles |

La comparacion con el Qwen2.5-0.5B oficial es la mas relevante: este checkpoint comparte arquitectura y tokenizador, pero se ha entrenado desde cero con un corpus distinto y sin fases de alineacion, por lo que su rendimiento en tareas de instrucciones no es equiparable.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a peticiones conversacionales ni sigue instrucciones complejas.
- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas sera deficiente.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, especialmente sin ajuste fino posterior.
- Sesgos heredados del corpus google/wiki40b, con posible sobrerrepresentacion de perspectivas occidentales y de contenido enciclopedico.
- El entrenamiento con solo 1.000 millones de tokens es muy reducido frente a modelos de produccion; la calidad del texto generado sera limitada.
- La longitud de contexto declarada (32.768) supera la usada en entrenamiento (8.192); el rendimiento mas alla de 8.192 tokens no esta garantizado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el modelo.
- No se documentan evaluaciones de seguridad, filtrado de contenido ni mitigaciones de toxicidad.
- Para produccion real se recomienda ajuste fino supervisado y evaluacion especifica del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Qwen2.5-Scratch-EN-0.5B-PT-stage2
- Modelo base (stage1): https://huggingface.co/iamtatsuki05/Qwen2.5-Scratch-EN-0.5B-PT-stage1
- Modelo hermano Mistral: https://huggingface.co/iamtatsuki05/Mistral-EN-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/google/wiki40b
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
