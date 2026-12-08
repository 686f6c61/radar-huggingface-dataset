# bambocher/Qwen3.5-2B-oQ3.5-mtp

## Resumen

Qwen3.5-2B-oQ3.5-mtp es una cuantizacion mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos a precision mixta mediante la herramienta oQ (oMLX v0.7.3), orientada a la inferencia en Apple Silicon a traves de la libreria MLX. El checkpoint conserva la arquitectura original qwen3_5, que segun los componentes declarados incluye modulo de lenguaje, modulo de vision y una cabeza MTP (multi-token prediction).

El modelo tiene 2.274.069.824 parametros totales y ocupa 1,549 GiB en almacenamiento, con un promedio efectivo de 5,850 bits por peso. La distribucion de cuantizacion es heterogenea: cerca del 47% de los pesos logicos se almacenan en 3 bits afines con grupo de 64, mientras que un 15% permanece en BF16, lo que sugiere que las capas mas sensibles se mantienen en mayor precision.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de ~2B parametros con vision y prediccion multi-token en equipos Apple con memoria unificada, ya que el checkpoint completo cabe en 3,3 GB de repositorio y puede cargarse con MLX sin necesidad de GPU dedicada. La ficha se limita a los datos publicados; el autor no ha documentado el modelo base, la licencia ni los idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer con modulo de vision y cabeza MTP) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta afín: 3, 4, 5, 6 y 8 bits con grupo de 64, mas BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5-2B, un transformer de la familia Qwen3.5. Segun el desglose de almacenamiento de la model card, la estructura incluye tres componentes: el modelo de lenguaje (1.882B parametros logicos), el modulo de vision (0.331B) y una cabeza MTP (0.061B) para prediccion multi-token. La presencia de vision confirma que el modelo base es multimodal, y la cabeza MTP apunta a decodificacion especulativa o generacion de varios tokens por paso.

No hay informacion sobre el entrenamiento original: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. La unica intervencion documentada es la cuantizacion con oMLX v0.7.3, que asigna precision por capa: 1.078B pesos en 3 bits, 0.649B en 4 bits, 0.181B en 5 bits, 0.025B en 6 bits, una cantidad marginal en 8 bits y 0.340B en BF16. El promedio efectivo resultante es de 5,850 bits por peso, con un tamano de tensor total de 1,549 GiB.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-2B, aunque no se documentan evaluaciones.
- Procesamiento de vision: el modulo de vision de 0.331B parametros permite entrada de imagenes, en linea con la arquitectura multimodal declarada.
- Prediccion multi-token: la cabeza MTP de 0.061B habilita generacion de varios tokens por paso, util para decodificacion especulativa.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 1,549 GiB cabe en memoria unificada de equipos con 8 GB o mas y se carga con MLX, lo que permite probar un modelo multimodal de 2B sin GPU dedicada.
- Prototipado de pipelines multimodales: el modulo de vision integrado permite experimentar con tareas imagen-texto en un entorno de desarrollo ligero antes de escalar a modelos mayores.
- Evaluacion de cuantizacion mixta: la distribucion heterogenea de bits (3 a 16) sirve para medir el impacto de la precision por capa en calidad y velocidad frente al modelo original.
- Decodificacion especulativa: la cabeza MTP permite implementar y comparar estrategias de generacion multi-token en MLX, midiendo la ganancia de throughput frente a la decodificacion autoregresiva clasica.
- Educacion e investigacion: un modelo de 2B cuantizado es adecuado para cursos y experimentos de laboratorio donde el presupuesto de hardware es limitado.
- Pruebas de integracion con MLX: sirve como banco de pruebas para validar la compatibilidad de la libreria mlx con arquitecturas qwen3_5 y pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,6 GiB para los pesos; con overhead de runtime, se recomienda un minimo de 4 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) por la dependencia de MLX; no se documenta soporte para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8 GB o superior; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX y oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato mlx y la cuantizacion afín especifica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ3.5-mtp | 2,274B | no disponible | si | no disponible | safetensors (mlx) |
| Qwen3.5-2B (original) | ~2B | no disponible | si | no disponible | safetensors |
| Otros cuantizados MLX de 2B | ~2B | no disponible | variable | variable | safetensors (mlx) |

No se dispone de datos de rendimiento comparado ni de especificaciones del modelo base original en la informacion proporcionada, por lo que la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- La cuantizacion mixta a 5,850 bits promedio introduce perdida de precision respecto al modelo original; las capas en 3 bits son las mas afectadas.
- No se documenta la licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor o con la licencia del modelo base.
- El checkpoint depende de MLX y de la cuantizacion afín de oMLX; no es portable a otros runtimes sin reconversion.
- Riesgo de alucinacion inherente a modelos de 2B parametros, agravado por la cuantizacion.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en produccion.
- El repositorio tiene solo 40 descargas y 0 likes, sin validacion comunitaria documentada.
- La model card indica que fue recuantizado el 2026-11-12 con oMLX v0.7.3; copias anteriores deben descartarse.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ3.5-mtp
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
