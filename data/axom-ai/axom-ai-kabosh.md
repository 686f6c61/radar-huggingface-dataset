# axom-ai/Axom-AI-Kabosh

## Resumen

Axom AI Kabosh es un modelo de lenguaje de pequeno tamano (SLM) desarrollado por axom-ai, orientado a dominios de medio ambiente y clima con enfasis en la region de Assam y la India. Segun la model card, se trata de un modelo entrenado desde cero ("scratch-built") con arquitectura estilo Llama, que incorpora RMSNorm, RoPE, SwiGLU y Grouped-Query Attention, y esta optimizado para inferencia en CPU.

El modelo cuenta con 5.278.976 parametros de pesos completos (segun metadatos del Hub), lo que lo situa en la categoria de modelos muy pequenos, adecuados para entornos con recursos limitados. Soporta ingles y assames (codigo `as`), y se distribuye en formato GGUF v3 para su uso con llama.cpp, ademas de un checkpoint PyTorch fine-tuneado (`sft.pt`) y un tokenizador BPE a nivel de byte propio.

Su relevancia radica en ser un ejemplo de modelo de dominio especifico, entrenado para una region y tematica concretas (clima y medio ambiente en Assam/India) y disenado para ejecutarse en CPU, lo que facilita el despliegue en contextos con poca infraestructura. No obstante, la informacion publicada es muy escasa y no hay datos de benchmarks ni de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (RMSNorm, RoPE, SwiGLU, Grouped-Query Attention) |
| Parametros totales | 5.278.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en), assames (as) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`sft.pt`), GGUF v3 (`axomenv.gguf`), tokenizer BPE (`tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Llama con normalizacion RMSNorm, codificacion posicional rotatoria (RoPE), activacion SwiGLU y atencion con consultas agrupadas (Grouped-Query Attention). Se trata de un modelo entrenado desde cero, no derivado de un modelo base existente, con un tokenizador BPE a nivel de byte propio.

La model card indica que existe un checkpoint fine-tuneado (`sft.pt`), lo que sugiere una fase de ajuste supervisado (SFT), pero no se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa ni innovaciones tecnicas adicionales mas alla de la optimizacion para CPU.

## Capacidades

- Generacion de texto en ingles y assames.
- Enfoque de dominio en medio ambiente y clima, con enfasis en Assam y la India.
- Optimizacion para inferencia en CPU mediante exportacion GGUF (Q4_K_M y Q8_0).
- Compatibilidad con llama.cpp.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles y assames.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Consultas climaticas regionales: el modelo puede responder preguntas sobre clima y medio ambiente en Assam y la India en ingles y assames, aprovechando su entrenamiento de dominio especifico.
- Despliegue en entornos sin GPU: al estar optimizado para CPU y distribuirse en GGUF Q4_K_M, puede ejecutarse en portatiles, Raspberry Pi o servidores sin acelerador grafico para prototipos y demos.
- Educacion y divulgacion local: generacion de contenido divulgativo sobre medio ambiente en assames para comunidades locales, donde los modelos generalistas tienen peor cobertura.
- Integracion en aplicaciones de bajo consumo: chatbots o asistentes embebidos en aplicaciones con presupuesto de memoria muy reducido, dado el tamano de ~5,3 millones de parametros.
- Investigacion sobre modelos de dominio: uso como base para experimentos academicos sobre entrenamiento desde cero de SLM para idiomas de bajos recursos como el assames.
- Filtrado o clasificacion de textos climaticos: tareas auxiliares de etiquetado o resumen de documentos medioambientales, siempre que se valide su calidad mediante pruebas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion Q4_K_M, dado el tamano de ~5,3 millones de parametros (el modelo cabe holgadamente en memoria RAM/VRAM de cualquier equipo).
- GPU recomendadas: no se requieren GPU; el modelo esta disenado para CPU. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en consumer GPU: si, en practicamente cualquier GPU y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF v3), y potencialmente cualquier runtime compatible con GGUF; el checkpoint PyTorch (`sft.pt`) permite inferencia con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Axom AI Kabosh | 5,28 M | no disponible | en, as | no disponible | GGUF, PyTorch |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 tokens (aprox.) | en | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens | multilingue | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | en | Apache 2.0 | safetensors, GGUF |

Nota: los datos de los modelos comparables son aproximados y deben verificarse en sus respectivas model cards. Axom AI Kabosh es ordenes de magnitud mas pequeno que los SLM convencionales, lo que limita su calidad general pero reduce drasticamente los requisitos de recursos.

## Limitaciones y advertencias

- La licencia no esta especificada, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de usarlo en produccion.
- El modelo tiene solo ~5,3 millones de parametros, lo que implica una capacidad de razonamiento y generacion muy limitada en comparacion con SLM modernos.
- No hay datos publicados de benchmarks, evaluaciones de sesgo ni de riesgo de alucinacion; se recomienda validacion exhaustiva antes de cualquier uso real.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con conversaciones largas.
- Cobertura linguistica restringida a ingles y assames; el rendimiento en otros idiomas sera previsiblemente deficiente.
- El modelo esta especializado en clima y medio ambiente de Assam/India; fuera de ese dominio su utilidad sera muy reducida.
- No se documentan capacidades de tool calling, agentes ni modo thinking.
- El repositorio muestra 0 descargas y 0 likes, y un tamano de repo de 0.0 GB, lo que sugiere un proyecto muy reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/axom-ai/Axom-AI-Kabosh
- No se han encontrado enlaces adicionales relevantes (papers, blogs, repos o demos) en la busqueda web; los resultados devueltos corresponden a empresas no relacionadas con el modelo (axom.fr, axome.com).
