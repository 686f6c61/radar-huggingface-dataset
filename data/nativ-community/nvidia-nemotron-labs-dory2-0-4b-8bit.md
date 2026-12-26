# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-8bit

## Resumen

Dory 2.0 4B es un modelo de generacion de texto en ingles desarrollado originalmente por NVIDIA, distribuido en formato MLX con cuantizacion de 8 bits afines por la comunidad nativ-community. Su arquitectura es una variante hibrida denominada Gated DeltaProduct, que combina atencion agrupada de consultas (grouped-query attention) con capas recurrentes compartidas y una funcion de activacion ReLU al cuadrado. El modelo tiene 4,12 mil millones de parametros y un limite de contexto especificado por NVIDIA de hasta 262.144 tokens.

Una caracteristica diferenciadora es que las mismas 24 capas compartidas pueden ejecutarse de una a cuatro veces por token, lo que permite ajustar el coste computacional segun la tarea: un bucle para respuestas rapidas y cuatro (valor por defecto) para razonamiento mas elaborado. El formato MLX con cuantizacion de 8 bits (grupo de 64) reduce los pesos a 4,758 GB, lo que permite ejecutarlo localmente en Apple silicon para tareas de razonamiento, generacion de codigo y respuesta a preguntas.

La relevancia actual radica en que es una cuantizacion reciente (diciembre de 2026) de un checkpoint BF16 de NVIDIA con licencia OpenMDW 1.1, que llevaba la arquitectura hibrida y el mecanismo de bucles recurrentes ajustables al ecosistema MLX y a hardware de consumo de Apple, con soporte experimental en MLX-VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con atencion grouped-query, ReLU al cuadrado y 24 capas compartidas recurrentes |
| Parametros totales | 4,12 mil millones |
| Parametros activos | no disponible (no es MoE; el mecanismo es de bucles recurrentes sobre capas compartidas) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA; las comprobaciones locales usaron prompts cortos |
| Tipos de cuantizacion | 8-bit affine, group size 64 (weight-only en embeddings, head, proyecciones de atencion y matrices feed-forward; el resto en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (modelo original de NVIDIA); implementacion MLX bajo MIT |
| Formato de pesos | safetensors (MLX), 4,758 GB |

## Arquitectura y entrenamiento

Dory 2.0 4B se basa en una arquitectura hibrida llamada Gated DeltaProduct que combina atencion agrupada de consultas (grouped-query attention) con capas recurrentes compartidas y una funcion de activacion ReLU al cuadrado. El punto clave es que 24 capas compartidas pueden recorrerse de una a cuatro veces por token impulsadas por un controlador de bucles y adaptadores especificos del bucle, lo que permite el flujo de la informacion a traves de la misma pila y amplifica la capacidad de razonamiento con coste adicional por paso. Ademas, el modelo incorpora proyecciones de estado, decaimiento GDP y compuertas (a_proj, b_proj, z_proj) junto con convoluciones y normalizaciones.

La cuantizacion de 8 bits aplica cuantizacion weight-only solo a los embeddings de tokens, la cabeza de lenguaje, las proyecciones de atencion y las matrices feed-forward; el controlador de bucles, los adaptadores, las proyecciones de estado/compuertas, las convoluciones y las normalizaciones conservan su precision BF16. Los detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO, datos de preentrenamiento) no estan disponibles en la informacion proporcionada. Tampoco se indica si se aplico decodificacion especulativa; de hecho, la implementacion MLX actual no soporta shared KV del ultimo bucle ni self-speculative decoding.

## Capacidades

- Generacion de texto en ingles para razonamiento, programacion y respuesta a preguntas.
- Modo de pensamiento opcional (etiquetas think), activable con `enable_thinking=True` y aumento del limite de tokens.
- Ajuste del numero de bucles por token (1 a 4): menos bucles para mayor rapidez, mas bucles para razonamiento en mayor profundidad.
- Conversacion multi-turno con plantilla de chat propia.
- Longitud de contexto especificada de hasta 262.144 tokens (no validada a fondo en local).
- Ejecucion en Apple silicon via MLX y MLX-VLM (funciones `load` y `generate`).
- Compatibilidad con cuantizacion de 8 bits para reducir memoria y acelerar inferencia.
- Atencion agrupada de consultas y estados recurrentes para manejo eficiente de secuencias.

## Casos de uso

- Razonamiento y resolucion de problemas: activando el modo de razonamiento y el bucle por defecto (4), el modelo descompone el problema y puede seguir pasos intermedios; util para tareas de matematicas o logica que requieren cuentas previas.
- Generacion de codigo en local: el modelo puede producir fragmentos de codigo y explicaciones en un Mac sin conexion a la nube, aprovechando la cuantizacion de 8 bits para despliegue en hardware de consumo.
- Asistentes de preguntas y respuestas: la ventana de hasta 262.144 tokens permite cargar documentos largos y preguntar sobre ellos, aunque conviene validar casos reales con prompts largos.
- Resumenes y analisis de documentos en ingles: procesar informes o articulos extensos en un entorno local, con latencia reducida usando `n_recurrent_loops=1`.
- Experimentacion en investigacion: permite estudiar el efecto del numero de bucles recurrentes sobre calidad y coste, ideal para probar variantes de razonamiento y planificacion de la computacion.
- Prototipado en aplicaciones nativas de macOS/iOS: el soporte MLX/MLX-VLM facilita integraciones rápidas en apps que ya usan el stack de Apple.
- Chat conversacional multi-turno en local: el modelo sigue plantillas de chat y puede ser base para asistentes de escritorio sin depender de API.
- Evaluacion de cuantizacion de 8 bits: comparar rendimiento y consumo de memoria frente al checkpoint BF16 de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La comprobacion realizada por la comunidad cubre carga estricta, inferencia con prompt completo y con cache a uno y cuatro bucles, y breves pruebas codiciosas de geografia y aritmetica; no se evaluo precision en contexto largo ni desempeño en benchmarks.

## Requisitos de hardware

- VRAM/unificada estimada: aproximadamente 4,8 GB solo para los pesos cuantizados a 8 bits mas estados, cache y overhead de ejecucion; con contexto largo la memoria aumenta de forma notable.
- GPU recomendadas: orientado a Apple silicon via MLX; no se especifica soporte CUDA ni requisitos para GPU NVIDIA, aunque el checkpoint BF16 original de NVIDIA existe para ese ecosistema.
- Consumidor: cabe en Apple silicon (Mac con memoria unificada suficiente, por encima de 8-16 GB segun contexto); en GPU de consumo no se indica una ruta soportada.
- Despliegue: MLX-VLM (fork con soporte nativo Dory 2.0), `mlx==0.33.0` y `transformers==5.27.1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se puede acelerar con `n_recurrent_loops=1` y usar cache nueva al cambiar el numero de bucles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-8bit | 4,12 mil millones | hasta 262.144 tokens | Gated DeltaProduct hibrida con bucles recurrentes | OpenMDW 1.1 | MLX safetensors en HF |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12 mil millones | hasta 262.144 tokens | Gated DeltaProduct hibrida | OpenMDW 1.1 | checkpoint BF16 en HF |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; el uso en castellano u otros idiomas no esta garantizado.
- El contexto de 262.144 tokens es una especificacion de NVIDIA; localmente solo se comprobaron prompts cortos, y la precision en contexto largo no se evaluo.
- Riesgo de alucinacion inherente a modelos de lenguaje, especialmente en tareas factuales no verificadas.
- La cuantizacion de 8 bits es weight-only y no simula exactamente al BF16; el controlador de bucles ya conserva BF16, por lo que la degradacion puede ser mayor en otras partes.
- La implementacion MLX no dispone de shared KV del ultimo bucle ni de self-speculative decoding.
- Al cambiar `n_recurrent_loops` es obligatorio usar una cache nueva; de lo contrario pueden aparecer resultados incoherentes.
- La licencia OpenMDW 1.1 no es una licencia MIT; revise los terminos del archivo LICENSE para uso comercial, redistribucion y atribucion.
- El recuento de parametros de la ficha de la comunidad no esta verificado; no infiera tamaño de pesos ni VRAM a partir solo de ese dato.
- La integracion en MLX-VLM depende de un build concreto del fork con soporte Dory 2.0, no de la version estable principal.

## Enlaces

- [Hugging Face: nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-8bit](https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-8bit)
- [Modelo base BF16 de NVIDIA](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [PR de MLX-VLM con soporte Dory 2.0](https://github.com/Neywa-Labs/mlx-vlm/pull/3042)
- [Nativ](https://runnativ.ai/)
