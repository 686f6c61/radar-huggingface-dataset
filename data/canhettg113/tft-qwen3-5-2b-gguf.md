# canhettg113/tft-qwen3.5-2b-gguf

## Resumen

TFT-AI Qwen3.5-2B es un modelo de lenguaje de aproximadamente 2.000 millones de parámetros, ajustado a partir de `unsloth/Qwen3.5-2B` mediante un proceso de dos etapas: ajuste supervisado (SFT) seguido de aprendizaje por refuerzo con GRPO. Lo desarrolla el usuario canhettg113 y está especializado como asistente táctico para el videojuego Teamfight Tactics (TFT), con un enfoque monolingüe en vietnamita.

El modelo se distribuye únicamente en formato GGUF, con dos cuantizaciones publicadas (Q8_0 de aproximadamente 1,93 GB y Q4_K_M de aproximadamente 1,23 GB), lo que lo hace apto para inferencia local en hardware de consumo mediante llama.cpp u Ollama. Su tamaño reducido y su especialización vertical lo sitúan como un caso de dominio muy concreto, no como un modelo de propósito general.

La relevancia de esta ficha es acotada: se trata de un ajuste comunitario con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y sin documentación técnica detallada más allá de los archivos y las etiquetas. Es útil como referencia de un pipeline SFT + GRPO aplicado a un dominio de nicho y para evaluar el despliegue de modelos de 2B en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-2B); detalles no disponibles |
| Parametros totales | 1.942.653.248 (aproximadamente 1,94B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (aproximadamente 1,93 GB) y Q4_K_M (aproximadamente 1,23 GB) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como base de referencia para el conteo de parametros) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-2B`, un checkpoint de la familia Qwen3.5 de aproximadamente 1,94B parametros. Sobre esa base se aplico un entrenamiento en dos fases: primero SFT (ajuste supervisado) sobre datos de dominio de TFT en vietnamita, y despues GRPO (Group Relative Policy Optimization), una variante de RL que estima ventajas relativas dentro de grupos de respuestas muestreadas sin necesidad de un modelo critico separado. La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset, la longitud de contexto nativa ni si hubo etapas adicionales de alineacion.

No se documentan innovaciones tecnicas propias mas alla del pipeline SFT + GRPO. La publicacion se limita a los pesos cuantizados en GGUF, sin informacion sobre la configuracion de atencion, el tokenizador o posibles modificaciones estructurales respecto al modelo base. Cualquier afirmacion sobre decodificacion especulativa, atencion lineal o modos de razonamiento extendido seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional en vietnamita orientada a consultas tacticas de Teamfight Tactics.
- Asesoramiento de composiciones, economia, posicionamiento y decisiones de ronda dentro del juego, segun el ajuste declarado en la model card.
- Formato conversacional (etiqueta `conversational` en Hugging Face).
- Ajuste por refuerzo con GRPO, presumiblemente para mejorar la calidad de las respuestas en el dominio frente al SFT puro.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al vietnamita segun el campo `language`; el rendimiento en castellano u otros idiomas no esta documentado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de consulta para jugadores de TFT en vietnamita: el modelo responde preguntas sobre composiciones y decisiones de partida en conversaciones de varios turnos, aprovechando el ajuste SFT sobre datos del dominio.
- Herramienta de escritorio o movil offline: con la cuantizacion Q4_K_M (aproximadamente 1,23 GB) puede ejecutarse en local mediante llama.cpp u Ollama sin conexion, util para jugadores que quieren asistencia sin enviar datos a la nube.
- Base para prototipos de asistentes de nicho: sirve como punto de partida para experimentar con pipelines SFT + GRPO sobre un juego o dominio concreto, dado su tamano manejable y su licencia permisiva.
- Chatbot integrado en comunidades y Discord: al ser un modelo pequeno y con licencia Apache 2.0, puede desplegarse en un servidor modesto para atender consultas de una comunidad vietnamita de TFT.
- Evaluacion de tecnicas de RL aplicadas a dominios verticales: el checkpoint permite comparar el efecto de GRPO frente al SFT puro en un dominio acotado, siempre que se disponga de un conjunto de evaluacion propio.
- Generacion de contenido divulgativo sobre TFT: redaccion de guias o resumentes de estrategias en vietnamita, con revision humana obligatoria por el riesgo de alucinacion en datos concretos del juego (estadisticas de parche, porcentajes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q8_0 y aproximadamente 1,5-2 GB con Q4_K_M, incluyendo overhead de contexto y cache KV (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090 y superiores son suficientes con margen. En GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en recursos.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. No se documenta soporte para vLLM o TGI con estos pesos.
- Latencia y throughput: no disponibles. Por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TFT-AI Qwen3.5-2B (este modelo) | 1,94B | No disponible | Apache 2.0 | GGUF | Especializado en TFT en vietnamita, SFT + GRPO |
| Qwen3.5-2B (base) | Aproximadamente 2B | No disponible | No disponible en la informacion | Safetensors / GGUF | Modelo generalista del que deriva; sin ajuste de dominio |
| Modelos GGUF de 1-3B de proposito general | 1-3B | Variable | Variable | GGUF | Alternativas genericas; no especializadas en TFT ni en vietnamita |

La comparacion con alternativas de la misma categoria es limitada porque no se dispone de datos de rendimiento del modelo ni de especificaciones completas de la base. La ventaja diferencial es la especializacion en un dominio concreto y el formato GGUF listo para inferencia local; la desventaja es la ausencia de benchmarks y de documentacion tecnica.

## Limitaciones y advertencias

- Modelo de nicho: entrenado para TFT en vietnamita; su rendimiento fuera de ese dominio o idioma es previsiblemente pobre y no esta documentado.
- Riesgo de alucinacion: en un dominio con datos que cambian por parche (estadisticas, composiciones meta), el modelo puede generar informacion desactualizada o inventada; requiere verificacion contra fuentes oficiales.
- Sesgos conocidos: no documentados. Al derivar de un modelo base y ajustarse sobre un dataset no descrito, los sesgos del corpus de entrenamiento no son auditables.
- Contexto: la longitud de contexto no esta publicada, lo que impide garantizar conversaciones largas o documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre la procedencia de los datos de entrenamiento; conviene revisar las obligaciones de atribucion del modelo base.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin issues ni comunidad; no es un modelo contrastado para produccion.
- Idiomas: solo vietnamita declarado; no se debe asumir calidad en castellano.
- Formato: solo se publican pesos GGUF, lo que limita el reentrenamiento o el ajuste fino posterior sin acceder a los pesos originales en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/canhettg113/tft-qwen3.5-2b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
