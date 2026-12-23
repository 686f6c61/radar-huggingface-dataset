# jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-Nearest8

## Resumen

HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-Nearest8 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face. El modelo esta orientado a robótica y sigue el formato de observación propietario de HexaShell: recibe imágenes y texto y devuelve acciones o respuestas conversacionales. Se entrenó sobre el conjunto de datos jungwook2358/hexashell-opus-success1k-range-d2, con 7.688 ejemplos y 241 actualizaciones de optimizador.

El interés practico del modelo reside en que demuestra un flujo de trabajo de ajuste fino multimodal ligero sobre una base de 4B de parámetros, congelando el codificador visual y el merger y entrenando solo el modelo de lenguaje. La variante "Nearest8" describe una estrategia de selección de tokens candidatos que parte de los ocho más cercanos (incluyendo empates) y elimina los grupos empatados más lejanos hasta que ningún token competidor supere al original en su prefijo.

Al tratarse de un modelo experimental con cero descargas y cero likes en el momento de la consulta, debe considerarse un artefacto de investigación y no un modelo listo para producción. La licencia Apache 2.0 facilita su reutilización, pero el autor advierte explícitamente de que las acciones generadas deben validarse en simulación antes de ejecutarse en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B: modelo de lenguaje + codificador visual + merger) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B, compuesta por un modelo de lenguaje transformer, un codificador visual y un módulo merger que proyecta las representaciones visuales al espacio del modelo de lenguaje. Durante el ajuste fino solo se actualizaron los pesos del modelo de lenguaje; tanto el codificador visual como el merger permanecieron congelados.

El entrenamiento se realizó mediante supervisión fina (SFT) sobre el split de entrenamiento del dataset hexashell-opus-success1k-range-d2, con 7.688 ejemplos. Se ejecutaron 241 actualizaciones de optimizador con un tamaño de lote global de 32 y una tasa de aprendizaje máxima de 1e-5. La model card no detalla el número total de tokens vistos, la composición del dataset ni si hubo fases de RLHF o DPO. La variante "Nearest8" alude a un procedimiento de selección de tokens candidatos por proximidad (los ocho más cercanos, incluyendo empates, descartando grupos empatados lejanos), aunque la model card no describe si se aplica en inferencia o durante la construcción de datos.

## Capacidades

- Generación de texto y respuestas conversacionales en el formato de observación de HexaShell.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text): el modelo recibe observaciones visuales junto con instrucciones textuales.
- Generación de acciones orientadas a robótica, presumiblemente en el formato de observación definido por HexaShell.
- Capacidad multimodal heredada de Qwen3.5-4B (visión y lenguaje), aunque el ajuste se centró en tareas de robótica.
- La model card indica desactivar el modo de razonamiento ("disable thinking"), por lo que el modelo puede emitir etiquetas think si no se desactivan.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Control de robots manipuladores en simulación: el modelo recibe la observación visual del entorno y genera la acción siguiente en el formato HexaShell, lo que permite integrarlo en un bucle de control antes de validar en hardware real.
- Aprendizaje por imitación desde datos de éxito: al estar entrenado sobre ejemplos etiquetados como "success", puede emplearse para clonar políticas expertas en tareas de manipulación concretas.
- Evaluación de políticas robóticas: sirve como política base para comparar frente a otros ajustes del mismo dataset (variantes de selección de tokens) en entornos simulados.
- Generación de trayectorias sintéticas: el modelo puede proponer secuencias de acciones a partir de imágenes de estado, útiles para aumentar datos de entrenamiento en pipelines de robótica.
- Investigación en selección de tokens multimodales: la variante Nearest8 permite estudiar el efecto de estrategias de decodificación restringida sobre la precisión de acciones en tareas de robótica.
- Prototipado de asistentes visuales para robótica: con 4,54B parámetros puede desplegarse en GPUs de gama alta de consumo para experimentos de laboratorio con entrada de cámara y salida de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4,54B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB.
- En cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits: alrededor de 3 GB (no se publican pesos cuantizados oficiales, habría que cuantizar localmente).
- GPU recomendadas: A100 40GB, H100, L40S para servidores; RTX 4090 (24 GB) y RTX 3090 (24 GB) para estaciones de trabajo; posible en RTX 4080/4070 Ti (16 GB) en BF16 con cuidado, o en GPUs de 8-12 GB con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 sin cuantizar y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si el soporte de Qwen3.5 multimodal está disponible en esas herramientas; llama.cpp/Ollama solo si se generan pesos GGUF compatibles con el codificador visual (no disponible de forma oficial).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-Nearest8 | 4,54B | No disponible | Imagen-texto | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible en la información | Imagen-texto | Apache 2.0 | Hugging Face |
| Otros ajustes de robótica sobre bases 3-4B | No disponible | No disponible | Imagen-texto | Variable | No disponible |

El único comparable directo identificable es el modelo base Qwen/Qwen3.5-4B, del que este ajuste hereda arquitectura, tokenizador y procesador multimodal. No se dispone de datos de benchmarks ni de otros ajustes comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no hay evidencia comunitaria de calidad ni de estabilidad.
- El autor advierte de que las acciones generadas deben validarse en simulación antes de usarse en hardware real; no debe desplegarse directamente en robots físicos sin verificación.
- Sesgos conocidos: no disponibles; al ser un ajuste sobre datos propios de un único autor, es probable que el modelo esté sesgado hacia la distribución de ese dataset (7.688 ejemplos).
- Riesgo de alucinación: no evaluado; en tareas de robótica, una acción incorrecta puede tener consecuencias físicas.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica longitud de contexto ni idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y el dataset deben cumplir sus propias condiciones.
- Es necesario usar los pesos BF16 y el procesador multimodal de la misma revisión, y respetar el formato de observación HexaShell; usar otra revisión o formato puede degradar el rendimiento.
- La model card indica desactivar el modo de razonamiento; si no se hace, el modelo puede emitir etiquetas think que interfieran con el parseo de acciones.
- No se publican pesos cuantizados oficiales; cualquier cuantización corre por cuenta del usuario y puede afectar a la precisión de las acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-Nearest8
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-opus-success1k-range-d2
- Split de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-opus-success1k-range-d2/tree/e8c9b2cf14a40805c04d9095d092e672d015d221
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
