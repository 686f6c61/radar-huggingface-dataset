# ahmetdogn/offlinic-qwen3-1.7b-base-GGUF

## Resumen

Offlinic-Qwen3-1.7B-Base-GGUF es una cuantizacion en formato GGUF del modelo Qwen3-1.7B de Alibaba, publicada por el usuario ahmetdogn como modelo de comparacion sin ajuste fino (untuned) dentro del proyecto Offlinic. No se trata de un modelo entrenado o afinado por el autor, sino de una conversion directa del modelo base de Qwen a cuantizacion Q4_K_M usando la misma compilacion de llama.cpp (b11669) que su modelo afinado, de modo que la comparacion entre base y afinado sea justa.

El modelo hereda por tanto las caracteristicas del Qwen3-1.7B original: una arquitectura transformer densa de aproximadamente 2.030 millones de parametros, licencia Apache 2.0 y capacidad conversacional. Su relevancia es acotada: sirve como referencia reproducible para medir el efecto del ajuste fino en el proyecto Offlinic, y como modelo compacto de inferencia local en CPU o GPU de gama baja gracias a su cuantizacion Q4_K_M.

El repositorio tiene un tamano de 1,3 GB y un unico archivo GGUF derivado del checkpoint base. La model card es minima y no aporta informacion sobre datos de entrenamiento, idiomas o benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-1.7B, un transformer denso de la familia Qwen3 con 2.031.739.904 parametros. La model card no documenta la arquitectura interna (numero de capas, dimensiones de atencion, uso de attention lineal o decodificacion especulativa), por lo que esos detalles deben consultarse en la model card del modelo base. Tampoco se especifican los datos de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de Qwen y no se reproduce aqui.

La unica innovacion tecnica documentada por el autor es el proceso de cuantizacion: se ha usado la compilacion b11669 de llama.cpp con cuantizacion Q4_K_M, identica a la empleada en el modelo afinado del proyecto Offlinic, con el objetivo explicito de que la comparacion base versus afinado sea metodologicamente valida. No se ha aplicado ningun ajuste fino ni modificacion de pesos sobre el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-1.7B.
- Razonamiento y respuesta a instrucciones en la medida en que el checkpoint base las soporte; al ser un modelo base sin ajuste, su comportamiento conversacional puede ser limitado.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling y function calling: no documentados para esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Uso previsto principal: modelo de referencia para comparacion con el modelo afinado del proyecto Offlinic.

## Casos de uso

- Comparacion base versus afinado: sirve como linea base reproducible para medir la mejora que aporta el ajuste fino del modelo Offlinic, al compartir compilacion de llama.cpp y cuantizacion.
- Inferencia local en equipos modestos: con 1,3 GB de pesos en Q4_K_M, puede ejecutarse en CPU o en GPU consumer de gama baja para tareas de generacion de texto sin conexion.
- Prototipado de pipelines conversacionales: permite validar integraciones con llama.cpp u otros runners GGUF antes de invertir en modelos mayores.
- Pruebas de regresion de infraestructura: util para verificar que una version concreta de llama.cpp o un backend de inferencia funciona correctamente con un modelo conocido.
- Experimentos academicos de cuantizacion: permite estudiar la degradacion de calidad de Q4_K_M frente al checkpoint original en un modelo de 2.000 millones de parametros.
- Evaluacion de tecnicas de ajuste fino: como control en estudios que comparen checkpoints base y afinados sobre la misma base Qwen3-1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en Q4_K_M, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en GPU de datacenter como A100 o H100 el modelo queda muy infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna, e incluso en CPU con suficiente RAM (2-3 GB libres).
- Opciones de despliegue: llama.cpp (compilacion b11669 o compatible), Ollama, runners GGUF compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Offlinic-Qwen3-1.7B-Base-GGUF | 2,03 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Cuantizacion del base Qwen3-1.7B |
| Qwen/Qwen3-1.7B | 2,03 B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Modelo afinado Offlinic (referencia) | no disponible | no disponible | no disponible | GGUF | Contraparte afinada del mismo proyecto |

## Limitaciones y advertencias

- Al ser un modelo base sin ajuste fino, su comportamiento en tareas conversacionales o de instrucciones puede ser inferior al de variantes instruidas.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones de fidelidad.
- No hay informacion sobre sesgos; deben asumirse los del modelo base Qwen3-1.7B.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al checkpoint original, no cuantificada en la model card.
- Idiomas soportados no documentados; el rendimiento fuera de los idiomas del modelo base es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- La model card es minima y no incluye instrucciones de uso, plantilla de chat ni parametros de generacion recomendados.
- El repositorio tiene muy poca traccion (199 descargas, 0 likes) y no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahmetdogn/offlinic-qwen3-1.7b-base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto Offlinic: https://github.com/ahmetdogn/offlinic
