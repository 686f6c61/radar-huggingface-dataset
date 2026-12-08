# bambocher/Qwen3.5-2B-oQ3e-mtp

## Resumen

Qwen3.5-2B-oQ3e-mtp es una cuantizacion mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos comprimidos mediante la herramienta oQ (oMLX v0.7.3), una tecnica de cuantizacion de precision mixta orientada al ecosistema MLX de Apple Silicon. El checkpoint conserva 2.274 millones de parametros logicos distribuidos en un fichero de 1,5 GiB, con una media efectiva de 5,706 bits por peso.

El modelo base Qwen3.5-2B pertenece a la familia Qwen 3.5, que incorpora arquitectura multimodal con torre de vision (0,331B de parametros dedicados a vision) y una cabeza MTP (multi-token prediction) de 0,061B. Esta variante cuantizada mantiene ambas componentes, por lo que no es un modelo puramente de texto. La estrategia de cuantizacion asigna 3 bits a la mayoria del transformer (54,8% de los pesos), reserva 4 y 5 bits a capas selectas y mantiene en BF16 un 15% de los parametros, presumiblemente las capas mas sensibles.

La relevancia de esta ficha radica en que ejemplifica el estado del arte en cuantizacion mixta para despliegue local en Mac: consigue un checkpoint de apenas 1,5 GiB que preserva vision y decodificacion especulativa, algo poco habitual en modelos tan pequenos. No obstante, la informacion publicada por el autor es muy limitada (sin licencia explicita, sin idiomas declarados, sin benchmarks), lo que condiciona la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de vision y cabeza MTP |
| Parametros totales | 2.274.069.824 (2,274B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 3-bit group 64, 4-bit group 64, 5-bit group 64 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Bits efectivos por peso | 5,706 |
| Tamano del repositorio | 3,2 GB (checkpoint logico 1,622 GB / 1,511 GiB) |
| Desglose por componente | Lenguaje 1,882B (0,913 GB); vision 0,331B (0,663 GB); MTP 0,061B (0,046 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer multimodal que integra una torre de vision de 0,331B de parametros junto al modelo de lenguaje de 1,882B. La presencia de una cabeza MTP (multi-token prediction) de 0,061B sugiere que el modelo base fue entrenado con objetivos auxiliares de prediccion de multiples tokens, una tecnica que acelera la decodificacion especulativa y mejora la eficiencia en inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Esta publicacion concreta no entrena el modelo: aplica cuantizacion mixta con oQ (oMLX v0.7.3). La estrategia asigna 3 bits (grupo 64) a 1,247B de pesos (54,8%), 4 bits a 0,611B (26,9%), 5 bits a 0,076B (3,3%) y mantiene 0,340B (15%) en BF16. La seleccion de precision por capa la decide la herramienta oQ, presumiblemente en funcion de la sensibilidad de cada tensor. El checkpoint fue re-cuantizado el 2026-11-12, por lo que versiones anteriores difieren en pesos. No hay innovaciones adicionales documentadas (atencion lineal, decodificacion especulativa propia, etc.) mas alla de la cabeza MTP heredada del modelo base.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-2B, aunque la cuantizacion a 3 bits en la mayoria de capas puede degradar tareas de razonamiento complejo.
- Vision: mantiene la torre de vision completa (0,331B en BF16 y cuantizaciones superiores), por lo que conserva entrada de imagenes.
- Decodificacion especulativa: la cabeza MTP permite generar varios tokens por paso, acelerando la inferencia.
- Codigo y matematicas: capacidad esperada por la familia Qwen, pero no verificada en esta variante cuantizada.
- Tool calling / function calling: no documentado en la model card; probablemente presente en el modelo base, pero no confirmado.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no declaradas; se desconoce la cobertura idiomatica.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: gracias al formato MLX y a un checkpoint de 1,5 GiB, el modelo cabe holgadamente en la memoria unificada de un MacBook con 16 GB y permite ejecutar un modelo multimodal de 2,3B parametros sin GPU dedicada.
- Prototipado rapido de aplicaciones multimodales: la torre de vision preservada permite construir demos de descripcion de imagenes o respuesta a preguntas visuales en un portatil, sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion mixta: util para investigadores que quieran comparar la calidad de oQ frente a cuantizaciones uniformes de 4 bits en un modelo pequeno con vision y MTP.
- Asistentes de texto en el borde (edge): el tamano reducido permite desplegar un asistente conversacional en dispositivos con recursos limitados, siempre que la latencia de MLX sea aceptable.
- Generacion de codigo asistida en local: si el modelo base conserva su capacidad de codigo, puede integrarse en editores o CLIs en Mac para autocompletado sin conexion.
- Filtrado y clasificacion de contenido multimodal: la combinacion de texto e imagen permite clasificar o etiquetar imagenes en pipelines locales de bajo coste.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion en tareas de vision y en la cabeza MTP con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 1,511 GiB; con overhead de MLX y cache KV, se estima un uso de 2 a 3 GB de memoria unificada en funcion de la longitud de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no es compatible de forma nativa con CUDA sin conversion.
- GPU de consumo: cabe en cualquier Mac con 8 GB o mas de memoria unificada; en el ecosistema NVIDIA requeriria conversion a otro formato (no documentada).
- Opciones de despliegue: MLX (libreria mlx), mlx-lm y herramientas compatibles con MLX; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la cabeza MTP deberia mejorar el throughput frente a decodificacion autoregresiva estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ3e-mtp (este) | 2,274B | no disponible | Si | no disponible | Hugging Face, formato MLX |
| Qwen3.5-2B (base, sin cuantizar) | ~2,3B | no disponible | Si | no disponible | Referencia del autor |
| Qwen3-VL-2B (familia anterior) | ~2B | no disponible | Si | Apache 2.0 (tipica en Qwen) | Hugging Face |
| Gemma 3 4B | ~4B | no disponible | Si | Gemma license | Hugging Face |

La comparativa se limita a familias conocidas porque no hay datos de rendimiento de esta variante. Frente al modelo base, esta version reduce el peso a ~1,5 GiB a costa de precision en la mayoria de capas; frente a alternativas como Gemma 3 4B, ofrece menor tamano pero con menor documentacion de licencia y sin benchmarks publicados.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; hay que remitirse a la licencia del modelo base Qwen3.5-2B.
- La cuantizacion a 3 bits en el 54,8% de los pesos puede degradar tareas de razonamiento, matematicas y codigo respecto al modelo original; no hay evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion inherente a modelos de 2B parametros, agravado por la compresion.
- No se declaran idiomas soportados ni longitud de contexto; el uso en produccion requiere validacion previa.
- El autor es un particular (bambocher) y el modelo tiene 43 descargas y 0 likes: no hay garantia de mantenimiento ni de soporte.
- El checkpoint fue re-cuantizado el 2026-11-12; versiones anteriores difieren y deben descartarse.
- El formato MLX limita el despliegue a Apple Silicon; no hay conversion documentada a GGUF ni a safetensors estandar para CUDA.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines automatizados.
- La cabeza MTP y la torre de vision pueden comportarse de forma distinta tras la cuantizacion; no hay pruebas publicadas de calidad multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ3e-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Documentacion de MLX: no disponible en la informacion proporcionada
- Model card del modelo base Qwen3.5-2B: no disponible en la informacion proporcionada
- Paper o blog de Qwen3.5: no disponible en la informacion proporcionada
