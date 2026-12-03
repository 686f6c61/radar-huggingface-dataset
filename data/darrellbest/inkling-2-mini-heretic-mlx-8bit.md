# darrellbest/Inkling-2-Mini-Heretic-MLX-8bit

## Resumen

Inkling-2-Mini-Heretic-MLX-8bit es una cuantizacion en formato MLX del modelo multimodal Inkling-2-Mini-Heretic, publicada por el usuario darrellbest. Se trata de una variante "abliterated" (con los mecanismos de rechazo reducidos deliberadamente) del modelo base Inkling-2-Mini, una arquitectura Mixture of Experts (MoE) de aproximadamente 26.400 millones de parametros totales que procesa entradas de imagen y texto y genera respuestas conversacionales.

La relevancia de esta version concreta reside en su formato: esta adaptada para MLX, el framework de Apple para computacion en silicio propio, aunque el autor indica que las pruebas se realizaron sobre el backend CUDA de MLX en Linux y no en Apple Silicon. El paquete ocupa 18,1 GB y combina expertos en precision NVFP4 y MXFP8 con atencion, embeddings y cabeza de salida en 8 bits, una eleccion deliberada para preservar la fidelidad de las proyecciones de salida de atencion donde reside la abliteration.

El modelo conserva la torre de vision en BF16 y el router en float32, y no incluye el borrador DSpark (decodificacion especulativa). La licencia es Apache 2.0, lo que permite uso comercial, aunque el autor advierte explicitamente de la reduccion de barreras de seguridad por diseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal image-text-to-text |
| Parametros totales | 26.388.559.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit affine (group size 64) en atencion, embeddings y cabeza; expertos NVFP4 (capas 0-19) y MXFP8 (capas 20-23); vision tower BF16; router float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 18,1 GB |

## Arquitectura y entrenamiento

El modelo es una arquitectura MoE con enrutamiento de expertos por capas. La cuantizacion distribuida revela una estructura en la que las capas 0 a 19 mantienen sus expertos en NVFP4 con escala global por experto, mientras que las capas 20 a 23 usan MXFP8, lo que sugiere una organizacion interna diferenciada por profundidad. Incluye una torre de vision en BF16 para el procesamiento de imagenes y un router en float32, ademas de compuertas de mensaje de bucle (loop message gates) que no se cuantizan.

La variante Heretic aplica tecnicas de abliteration sobre las proyecciones de salida de atencion, razon por la cual el autor mantiene esas capas en 8 bits en lugar de 4 para no degradar el efecto de la modificacion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original. El borrador DSpark de decodificacion especulativa no esta incluido en este paquete.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes combinadas con texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento (thinking) activable, segun las pruebas del autor que confirman aritmetica correcta con thinking activado y desactivado.
- Respuesta a peticiones que el modelo original rechaza, debido a la abliteration aplicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de sistemas con barreras de rechazo reducidas de forma controlada, comparando sus respuestas con las del modelo original para analizar el efecto de la abliteration en las proyecciones de atencion.
- Prototipado en entornos Apple MLX: desarrolladores que experimentan con el framework MLX pueden cargar el modelo con mlx-lm y validar flujos multimodales antes de comprometerse con despliegues mayores.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede emplearse para extraer y describir contenido de capturas, diagramas o documentos escaneados en combinacion con instrucciones textuales.
- Generacion de contenido creativo sin restricciones: util para guiones, ficcion o material editorial donde las politicas de rechazo del modelo base resultan limitantes, asumiendo la responsabilidad de revision posterior.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad entre el formato original NVFP4/MXFP8 y la mezcla MLX 8-bit, especialmente en tareas que dependen de las proyecciones de atencion.
- Experimentacion con arquitecturas MoE: investigadores pueden inspeccionar el comportamiento del enrutamiento (router en float32) y el efecto de mantener distintos expertos en precisiones diferentes.
- Asistente conversacional local en hardware con capacidad suficiente: con 18,1 GB de pesos, puede ejecutarse en equipos con memoria unificada amplia o GPUs con VRAM suficiente, aunque el autor no lo ha validado en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la model card principal (Inkling-2-Mini-Heretic) para las cifras de rechazo y razonamiento, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: al menos 18,1 GB solo para los pesos; se recomienda margen adicional para el contexto y las activaciones, situando el objetivo practico en 24 GB o mas.
- GPU recomendadas: el autor probo el backend CUDA de MLX 0.32.5 en Linux; no se especifican modelos de GPU concretos.
- Apple Silicon: no probado por el autor. El backend CPU de MLX no puede ejecutar los expertos NVFP4, por lo que se requiere el backend Metal o CUDA.
- Despliegue: exclusivamente mediante mlx-lm, y requiere la version del PR #2086 (commit de9a97b) porque Inkling 2 no esta en una release publica de mlx-lm.
- Instalacion: `pip install -U "git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2086/head"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Uso |
|---|---|---|---|---|---|
| Inkling-2-Mini-Heretic-MLX-8bit | 26,4 B | MLX 8-bit + expertos NVFP4/MXFP8 | 18,1 GB | Apache 2.0 | mlx-lm (PR #2086) |
| Inkling-2-Mini-Heretic | 26,4 B | NVFP4/MXFP8 original | 20 GB | Apache 2.0 | vLLM, SGLang, transformers |
| Inkling-2-Mini-Heretic-MXFP8 | 26,4 B | MXFP8 | 29 GB | Apache 2.0 | vLLM, SGLang sin FP4 |
| Inkling-2-Mini-Heretic-BF16 | 26,4 B | BF16 safetensors | 52 GB | Apache 2.0 | transformers, fine-tuning |
| Inkling-2-Mini-Heretic-GGUF | 26,4 B | GGUF BF16/Q8_0/NVFP4/Q4_K_M | 52 / 28 / 17,6 / 17,5 GB | Apache 2.0 | llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Barreras de seguridad reducidas por diseno: el modelo responde a peticiones que el original rechaza. El autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero la abliteration puede alterar el comportamiento en temas sensibles de forma no sistematicamente evaluada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos.
- Compatibilidad fragil: depende de una version no publicada de mlx-lm (PR #2086), lo que implica riesgo de rotura ante cambios en el repositorio.
- No probado en Apple Silicon: el caso de uso natural de MLX no ha sido validado por el autor.
- El backend CPU de MLX no puede ejecutar los expertos NVFP4, lo que restringe el despliegue a backends CUDA o Metal.
- Longitud de contexto e idiomas soportados no documentados, lo que dificulta planificar despliegues con requisitos especificos.
- Sin borrador DSpark: no se beneficia de decodificacion especulativa en este paquete.
- Licencia Apache 2.0 permite uso comercial, pero la reduccion de salvaguardas puede generar obligaciones adicionales segun la jurisdiccion y el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MLX-8bit
- Modelo base: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic
- Variante GGUF: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-GGUF
- Variante MXFP8: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MXFP8
- Variante BF16: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-BF16
- Repositorio MLX: https://github.com/ml-explore/mlx
- PR de mlx-lm con soporte para Inkling 2: https://github.com/ml-explore/mlx-lm/pull/2086
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
