# Jundot/GLM-5.3-Flash-oQ2h-mtp

## Resumen

GLM-5.3-Flash-oQ2h-mtp es una cuantizacion mixta de precision del modelo zai-org/GLM-5.3-Flash, el primer modelo nativamente multimodal de la serie GLM-5, desarrollado por Zhipu AI (Z.ai). Esta version concreta la publica el usuario Jundot mediante su herramienta oQ (oMLX), y aplica el formato oQh, una variante que rota los pesos de los expertos con una transformada de Hadamard antes de cuantizar para reducir el numero de escalas necesarias y reasignar ese ahorro en bits adicionales alli donde mas impactan.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 320B parametros totales y 18B activos, que combina atencion dispersa y atencion lineal con Manifold-Constrained Hyper-Connections. Incluye el modelo de lenguaje, un codificador visual y una cabeza de prediccion multi-token (MTP). Esta cuantizacion conserva los tres componentes y alcanza un promedio efectivo de 2,744 bits por peso en el checkpoint completo (2,675 en el backbone de lenguaje).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 320B en entornos Apple Silicon con un peso de repositorio de 110,2 GB, algo impensable en BF16. La contrapartida es que requiere oMLX 0.8.0 o superior con soporte oQh, y que el autor la etiqueta como formato legacy (oQh v1) pendiente de migrar a oQh v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y lineal, Manifold-Constrained Hyper-Connections, vision encoder y cabeza MTP |
| Parametros totales | 321,323B (incluye backbone de lenguaje 313,327B, vision encoder 0,564B y cabeza MTP 7,433B) |
| Parametros activos | 18B (segun el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh mixta: 2-bit y 3-bit con escala por fila, affine 8-bit grupo 64, affine 4-bit grupo 64, BF16 y FP32; promedio 2,744 bits/peso |
| Idiomas soportados | no disponible (la model card menciona prompts en 7 idiomas para evaluacion, sin listarlos) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer MoE con 320B parametros totales y 18B activos, que combina mecanismos de atencion dispersa y atencion lineal, e incorpora Manifold-Constrained Hyper-Connections. Es el primer modelo nativamente multimodal de la serie GLM-5, con un codificador visual de 0,564B parametros y una cabeza de prediccion multi-token (MTP) de 7,433B parametros que permite decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta version concreta no es un reentrenamiento, sino una cuantizacion. El proceso oQh aplica una transformada de Hadamard a los pesos de los expertos enrutados antes de cuantizarlos, lo que reduce las escalas necesarias y libera espacio para asignar un bit adicional a los tensores enrutados mas estrechos y sensibles. La atencion, los expertos compartidos, el embedding de tokens y la cabeza de salida se mantienen en grupos affine de 8 bits; los expertos enrutados de la cabeza MTP en affine de 4 bits; y el codificador visual en BF16. El resultado ocupa el mismo tamano que la variante oQe equivalente pero con menor divergencia KL respecto al modelo FP8 original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto de forma nativa (pipeline image-text-to-text), gracias al codificador visual integrado.
- Generacion de codigo: la model card evalua calidad especificamente sobre codigo Python.
- Capacidades multilingues: la evaluacion usa prompts en 7 idiomas (FLORES+ y Aya), aunque no se detalla la lista.
- Prediccion multi-token (MTP) para decodificacion especulativa y aceleracion de inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: el checkpoint de 102,6 GiB permite ejecutar un modelo de 320B con vision en equipos con memoria unificada amplia (por ejemplo, Mac Studio con 128 GB o mas) usando oMLX, sin necesidad de GPU de datacenter.
- Analisis de documentos con imagen y texto: al combinar codificador visual y backbone de lenguaje, puede procesar capturas, diagramas o paginas escaneadas junto a instrucciones textuales en una sola pasada.
- Generacion de codigo Python en local: la cuantizacion mantiene una divergencia KL de 0,19 frente al FP8 en codigo, lo que la hace adecuada para autocompletado y generacion de scripts en entornos con requisitos de privacidad.
- Traduccion multilingue: la evaluacion sobre FLORES+ en 7 idiomas sugiere un uso razonable para traduccion asistida, con la ventaja de ejecutarse sin enviar datos a la nube.
- Prototipado de agentes multimodales: la cabeza MTP permite decodificacion especulativa, util para reducir latencia en bucles de razonamiento donde cada token cuenta.
- Investigacion sobre cuantizacion extrema: sirve como referencia practica para estudiar el impacto de tecnicas como la rotacion de Hadamard en la calidad de modelos MoE a 2-3 bits.
- Despliegue de asistentes conversacionales con contexto visual: integrable en aplicaciones de escritorio macOS que necesiten un modelo multimodal sin dependencia de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente proporciona divergencia KL respecto al modelo FP8 original, comparando oQe y oQh:

| Nivel | Tamano | FLORES+ KL (oQe -> oQh) | Aya KL (oQe -> oQh) | Codigo KL (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 98,6 GiB | 0,34 -> 0,24 (-28%) | 0,80 -> 0,69 (-14%) | 0,25 -> 0,19 (-24%) |
| oQ3 | 134,1 GiB | 0,13 -> 0,11 (-15%) | 0,41 -> 0,37 (-10%) | 0,10 -> 0,11 (+5%) |
| oQ4 | 169,4 GiB | 0,069 -> 0,070 (+2%) | 0,25 -> 0,25 (-1%) | 0,068 -> 0,057 (-16%) |

La ganancia de oQh frente a oQe es maxima en oQ2, que es precisamente el nivel de esta ficha.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 102,63 GiB en disco; para inferencia hay que anadir el espacio de activaciones y cache KV, por lo que se recomienda un minimo de 128 GB de memoria unificada.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple Silicon (M2 Ultra, M3 Ultra, M4 Max con 128 GB o mas). No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en configuraciones Apple Silicon de gama alta con memoria unificada suficiente; no cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100 de 80 GB en su totalidad.
- Opciones de despliegue: exclusivamente oMLX 0.8.0 o superior con soporte oQh. Versiones anteriores no pueden cargarlo. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato oQh es propietario de oMLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La cabeza MTP puede contribuir a reducir latencia mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-oQ2h-mtp (esta ficha) | 321,3B totales / 18B activos | no disponible | MLX oQh, 2,744 bits/peso | MIT | Hugging Face, requiere oMLX >= 0.8.0 |
| GLM-5.3-Flash (base) | 320B totales / 18B activos | no disponible | Pesos originales (FP8 segun la model card) | MIT | Hugging Face (zai-org) |
| Variante oQe oQ2 del mismo modelo | 320B totales / 18B activos | no disponible | MLX estandar, mismo tamano que oQ2h | MIT | Hugging Face (Jundot) |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la divergencia KL ya mostrada. No se han identificado en la informacion proporcionada otros modelos de la misma categoria con los que comparar parametros, contexto y benchmarks.

## Limitaciones y advertencias

- Formato legacy: el autor indica que esta es una cuantizacion oQh v1 y que sera actualizada al formato oQh v2 (trellis), por lo que el checkpoint puede quedar obsoleto.
- Dependencia estricta de oMLX 0.8.0 o superior; no funciona en otras herramientas de inferencia.
- Cuantizacion a 2,744 bits/peso: aunque la divergencia KL es baja, existe degradacion respecto al FP8, especialmente en idiomas distintos de los evaluados y en tareas no cubiertas por FLORES+, Aya y codigo Python.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones especificas de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no se detalla la lista exacta de idiomas soportados, solo que la evaluacion cubre 7 idiomas.
- Longitud de contexto: no disponible, lo que impide garantizar comportamiento en conversaciones largas.
- Uso comercial: la licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base zai-org/GLM-5.3-Flash, ya que esta ficha solo confirma que la cuantizacion sigue la licencia del original.
- Requiere hardware Apple Silicon con memoria unificada muy elevada; no es desplegable en infraestructura CUDA convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/GLM-5.3-Flash-oQ2h-mtp
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
- Licencia del modelo: LICENSE (incluido en el repositorio)
