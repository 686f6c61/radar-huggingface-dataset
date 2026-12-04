# MultiverseComputingCAI/Ash-LIBERO

## Resumen

Ash-LIBERO es un modelo vision-language-action (VLA) desarrollado por Multiverse Computing CAI, orientado al control de robots manipuladores a partir de instrucciones en lenguaje natural e imagenes. El modelo parte de una arquitectura VLA preentrenada y ha sido comprimido mediante la tecnica CompactifAI, propietaria de Multiverse Computing, que aplica descomposicion tensorial para reducir el coste computacional manteniendo el rendimiento en tareas de manipulacion. Cuenta con aproximadamente 1.458 millones de parametros y se distribuye en formato safetensors con un tamano de repositorio de 2,9 GB.

El modelo esta especializado en el benchmark LIBERO, un conjunto de tareas de manipulacion robotica con instrucciones en lenguaje natural, y tambien se ha ajustado sobre LIBERO-Plus (una variante ampliada). Su pipeline declarado es "robotics", lo que indica que su uso previsto es la generacion de acciones motoras condicionadas por observaciones visuales y comandos textuales, no la generacion de texto convencional.

La relevancia de Ash-LIBERO radica en su enfoque de compresion: demuestra que un VLA puede reducir su huella computacional sin perder capacidades en tareas de control, lo que facilita el despliegue en hardware con recursos limitados, como GPUs de consumo o plataformas embebidas en robots. El acceso esta restringido (gated) y la licencia es personalizada (ash-libero-license-terms), por lo que su uso comercial requiere revision legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); arquitectura base no especificada en la informacion disponible |
| Parametros totales | 1.458.350.864 (~1,46 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye ya comprimido mediante CompactifAI) |
| Idiomas soportados | en (ingles) |
| Licencia | ash-libero-license-terms (licencia personalizada, acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ash-LIBERO es un modelo vision-language-action, una familia de arquitecturas que combina un codificador visual, un modelo de lenguaje y un cabezal de accion para producir comandos motores a partir de instrucciones textuales e imagenes del entorno. La informacion disponible no detalla la arquitectura base concreta (por ejemplo, si emplea un transformer multimodal estandar o un diseno especifico para control), ni el numero de tokens de entrenamiento ni la composicion exacta del dataset.

El aspecto tecnico diferencial es la compresion mediante CompactifAI, una tecnica de descomposicion tensorial desarrollada por Multiverse Computing que reduce el tamano y el coste de inferencia del modelo. El ajuste se ha realizado sobre el benchmark LIBERO y sobre LIBERO-Plus, segun los datasets referenciados (physical-intelligence/libero y Sylvest/libero_plus_lerobot). No se especifica en la informacion disponible si hubo RLHF, DPO u otras etapas de alineacion, ni detalles sobre decodificacion especulativa u optimizaciones de atencion.

## Capacidades

- Control de robots manipuladores mediante instrucciones en lenguaje natural e imagenes del entorno.
- Generacion de acciones motoras (vision-language-action) para tareas de manipulacion tipo LIBERO.
- Comprension visual de escenas roboticas para condicionar la accion.
- Ejecucion de tareas de manipulacion especificadas en ingles.
- Modelo comprimido: menor huella computacional que la version base, orientado a despliegue eficiente.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Manipulacion robotica en laboratorio: el modelo recibe una instruccion en ingles y una imagen del entorno y genera la accion correspondiente, lo que permite prototipar tareas de pick-and-place y apilamiento sobre el benchmark LIBERO.
- Investigacion en VLA comprimidos: sirve como referencia para estudiar el impacto de CompactifAI en el rendimiento de control, comparando la version comprimida con la base en las mismas tareas.
- Despliegue en hardware con recursos limitados: al ser un modelo comprimido de ~1,46 mil millones de parametros, es candidato para GPUs de consumo o plataformas embebidas en robots, donde un VLA completo no cabria.
- Evaluacion comparativa de tecnicas de compresion: util para medir la relacion entre reduccion de parametros y tasa de exito en tareas de manipulacion.
- Docencia y formacion en robotica: permite reproducir experimentos de manipulacion guiada por lenguaje con un modelo de tamano manejable.
- Integracion en pipelines de simulacion: puede conectarse a entornos simulados compatibles con LIBERO para generar trayectorias de accion en bucle cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~1,46 mil millones de parametros en precision de 16 bits se situaria en torno a 3 GB de pesos, mas el coste del codificador visual y el cabezal de accion.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, es compatible con GPUs de consumo tipo RTX 4090 o RTX 3090, y con GPUs de datacenter (A100, H100) para lotes mayores.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo, aunque no se confirma oficialmente.
- Opciones de despliegue: no disponible; al ser un modelo de robotica, requiere el stack de inferencia asociado al pipeline VLA, no estandar en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ash-LIBERO | ~1,46 mil millones | no disponible | VLA (LIBERO) | ash-libero-license-terms | Gated en Hugging Face |
| OpenVLA | ~7 mil millones | no disponible | VLA general | no disponible en esta ficha | Publico |
| Modelos VLA base de LIBERO | no disponible | no disponible | VLA (LIBERO) | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de OpenVLA se incluyen solo como referencia de categoria y deben verificarse en su ficha oficial.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente en tareas LIBERO y LIBERO-Plus; la generalizacion a otros entornos roboticos no esta documentada.
- Solo soporta ingles.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia personalizada (ash-libero-license-terms): el uso comercial requiere revision legal explicita; no se asume permiso por defecto.
- Al ser un modelo de accion, los errores se traducen en movimientos fisicos incorrectos; se recomienda validacion en simulacion y limites de seguridad en el robot real.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto en la informacion disponible.
- La compresion CompactifAI puede introducir perdida de precision en tareas no representadas en el conjunto de ajuste; no se aportan metricas de degradacion.

## Enlaces

- Hugging Face: https://huggingface.co/MultiverseComputingCAI/Ash-LIBERO
- Paper de referencia LIBERO (arxiv:2306.03310): https://arxiv.org/abs/2306.03310
- Paper de referencia adicional citado en los tags (arxiv:2403.12945): https://arxiv.org/abs/2403.12945
- Paper de referencia adicional citado en los tags (arxiv:2504.16054): https://arxiv.org/abs/2504.16054
- Paper de referencia adicional citado en los tags (arxiv:2510.03827): https://arxiv.org/abs/2510.03827
- Paper de referencia adicional citado en los tags (arxiv:2602.11337): https://arxiv.org/abs/2602.11337
- Paper de referencia adicional citado en los tags (arxiv:2604.09860): https://arxiv.org/abs/2604.09860
- Dataset LIBERO: https://huggingface.co/datasets/physical-intelligence/libero
- Dataset LIBERO-Plus (LeRobot): https://huggingface.co/datasets/Sylvest/libero_plus_lerobot
