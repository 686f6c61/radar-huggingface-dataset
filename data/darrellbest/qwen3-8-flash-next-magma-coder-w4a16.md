# darrellbest/Qwen3.8-Flash-Next-Magma-Coder-W4A16

## Resumen

Qwen3.8-Flash-Next-Magma-Coder-W4A16 es una cuantizacion comunitaria no oficial del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario darrellbest bajo el paraguas de la familia "Magma-Coder". Se trata de un checkpoint en formato compressed-tensors W4A16 (pesos int4, activaciones bf16) pensado para servirse con vLLM, en el que unicamente los expertos enrutados y las proyecciones de atencion QSA se cuantizan a 4 bits, mientras que el resto de componentes (expertos compartidos, routers, indexer, GDN, embeddings, lm_head, cabezal MTP y torre de vision) permanece en bf16 byte a byte respecto al original.

El modelo base es un transformer de tipo MoE con 180.000 millones de parametros totales (179.999.981.459 segun los safetensors), 48 capas y 512 expertos enrutados por capa, con un contexto no especificado en la informacion disponible. La cuantizacion emplea busqueda de escalas ponderada por imatrix, calibrada especificamente sobre texto de programacion, tool calling, razonamiento y trazas de agentes, en lugar de texto web generico, lo que la orienta a cargas de trabajo de codigo y agentes.

Su relevancia practica radica en que reduce el peso de los expertos a int4 manteniendo intactos los componentes sensibles a la precision, y en que separa la tabla n-gram PLE (unos 102 GB en bf16) en ficheros propios para que vLLM pueda alojarla en RAM de host mediante offload, dejando solo unos 66 GB de pesos en GPU. Esto hace viable desplegar un modelo de 180B en configuraciones de 4 GPU con parallelismo de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.8-Flash-Next); 48 capas, 512 expertos enrutados por capa, atencion QSA, GDN, cabezal MTP y torre de vision |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16: int4 simetrico, grupo 128, escalas ponderadas por imatrix (formato compressed-tensors, pack-quantized); resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (compressed-tensors para vLLM); ficheros `model-000NN.safetensors` + `model-ple-000NN.safetensors` |
| Tamano del repo | 179,9 GB (168 GB de pesos principales + ~102 GB de tabla PLE n-gram) |
| Libreria | vLLM (soporte `qwen4_exp`) |
| Modelo base | Qwen/Qwen3.8-Flash-Next |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 48 capas y 512 expertos enrutados por capa, complementado por expertos compartidos, routers, un indexer, capas GDN (probablemente variantes de atencion lineal o de estado), ramas de hiperconexion, un cabezal MTP (multi-token prediction) y una torre de vision. La cuantizacion W4A16 afecta exclusivamente a los expertos enrutados y a las proyecciones de atencion QSA, que pasan a int4 simetrico con grupo 128; el resto de pesos se conserva en bf16 identico al checkpoint oficial.

No se trata de un fine-tune ni de una poda: todos los pesos provienen del modelo original y se mantienen los 512 expertos de las 48 capas, ademas del cabezal MTP. La calibracion se realizo con una importance matrix (imatrix) de aproximadamente 1,5 millones de tokens, renderizados con la plantilla de chat de Qwen3.8 (llamadas a herramientas en XML, bloques de respuesta de herramienta y etiquetas think). La composicion del corpus fue: 40% agente (60% transcripciones privadas de sesiones de agente de codigo del autor, 40% trayectorias de benchmark de agente KannaCode), 25% codigo (issues de SWE-bench Lite con parches gold y fuentes de Magma y KannaCode), 15% tool calling (NousResearch hermes-function-calling-v1), 15% razonamiento (MATH-500 y GSM8K) y 5% general (ultrachat_200k). El texto de calibracion y la imatrix no se distribuyen.

El error de cuantizacion medido en un spot check de un experto frente a su fuente es del 10,3% de error relativo, cifra tipica para 4 bits. Es unicamente un error de pesos; no se ha medido KL end-to-end para esta build.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion y edicion de codigo, con calibracion especifica sobre issues de SWE-bench Lite y fuentes de proyectos reales.
- Tool calling / function calling, calibrado con hermes-function-calling-v1 y con llamadas a herramientas en formato XML de Qwen3.8.
- Razonamiento agentico multi-paso, incluyendo trayectorias de agente de codigo.
- Razonamiento matematico (calibrado sobre MATH-500 y GSM8K).
- Capacidades de vision heredadas de la torre de vision del modelo base, mantenida en bf16.
- Modo de razonamiento con etiquetas think, segun la plantilla de chat del modelo base.
- Decodificacion multi-token mediante el cabezal MTP, conservado en el checkpoint.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo en produccion: el modelo puede resolver issues de repositorio y proponer parches, apoyandose en el tool calling calibrado y en el contexto de las trayectorias de agente usadas en la imatrix; encaja en pipelines de CI/CD que invocan al modelo via API de vLLM.
- Asistente de programacion interactivo: conversaciones multi-turno con llamadas a herramientas para leer ficheros, ejecutar tests y editar codigo, con el formato XML de Qwen3.8 ya cubierto por la calibracion.
- Automatizacion de atencion al cliente tecnica: gestion de conversaciones con contexto largo y derivacion a herramientas internas (consulta de estado, creacion de tickets) gracias al soporte de function calling.
- Razonamiento matematico asistido: resolucion de problemas tipo MATH-500 y GSM8K en entornos educativos o de analisis, con modo de razonamiento explicito.
- Procesamiento de documentos con vision: extraccion y razonamiento sobre capturas, diagramas o documentos escaneados usando la torre de vision en bf16.
- Despliegue interno de un modelo de 180B en 4 GPU: gracias al offload de la tabla PLE a RAM de host y al parallelismo de expertos, es viable servir el modelo en una infraestructura moderada para uso interno sin exposicion a terceros.
- Evaluacion comparativa de cuantizaciones: util para equipos que quieran medir la perdida de calidad de W4A16 frente al bf16 original en tareas de codigo y agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es un error relativo de pesos del 10,3% en un spot check de un experto cuantizado frente a su fuente; no se ha medido KL end-to-end para esta build.

## Requisitos de hardware

- VRAM estimada: unos 66 GB de pesos en GPU cuando se activa el offload de la tabla PLE a RAM de host; sin offload, el checkpoint completo ronda los 168 GB de pesos principales mas ~102 GB de tabla PLE.
- RAM de host: aproximadamente 110 GB libres necesarios para alojar la tabla n-gram PLE con `VLLM_PLE_CPU_OFFLOAD=1`.
- GPU recomendadas: configuracion de referencia con 4 GPU y `--tensor-parallel-size 4` junto con `--enable-expert-parallel`; el autor indica ajustar los tamanos de paralelismo a las GPU disponibles. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: no disponible; con 66 GB de pesos en GPU y 110 GB de RAM de host, no cabe en una unica GPU de consumo tipica.
- Opciones de despliegue: vLLM con soporte `qwen4_exp` (unica via documentada para este checkpoint W4A16). La familia Magma-Coder ofrece alternativas GGUF (llama.cpp, LM Studio, Ollama) y MLX (mlx-lm, mlx-serve, Magma) para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Magma-Coder-W4A16 (este) | 180B (MoE, 48 capas, 512 expertos) | no disponible | W4A16 compressed-tensors para vLLM | qwen-community-1.0 | Hugging Face, 65 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 180B (MoE) | no disponible | bf16 | qwen-community-1.0 | Hugging Face (oficial) |
| VnimanieAI/Qwen3.8-Flash-Next-W4A16 | 180B (MoE) | no disponible | W4A16 compressed-tensors (mismo esquema e ignore list) | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Magma-Coder-GGUF | 180B (MoE) | no disponible | Q4-uniform GGUF | qwen-community-1.0 | Hugging Face; llama.cpp, LM Studio, Ollama |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada ni respaldada por Qwen ni por Alibaba; el autor lo declara explicitamente.
- Perdida de precision: error relativo de pesos del 10,3% en el spot check, tipico de 4 bits; no se ha medido KL end-to-end, por lo que el impacto real en calidad es desconocido.
- La calibracion esta sesgada hacia codigo, agentes, tool calling y razonamiento (95% del corpus); el rendimiento en texto general puede degradarse mas que con una calibracion generica.
- El texto de calibracion y la imatrix no se distribuyen, lo que limita la reproducibilidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Qwen Community License 1.0: obliga a mantener avisos de copyright; los productos o servicios con mas de 100 millones de usuarios activos mensuales o 20 millones de USD de ingresos mensuales deben mostrar de forma prominente el nombre del modelo; el uso como Model-as-a-Service o AI Work Assistant (asistente de codigo u ofimatica) requiere licencia separada de Qwen antes de cualquier uso comercial, salvo uso puramente interno sin exposicion a terceros.
- Sin garantia: el software y sus salidas se proporcionan "tal cual".
- Requiere vLLM con soporte `qwen4_exp` y flags especificos (`VLLM_PLE_CPU_OFFLOAD=1`, `--enable-expert-parallel`); el tensor parallelism solo puede dividir las proyecciones down de 640 anchos por debajo de un grupo por rank con cuantizacion de grupo 128.
- El resumen de licencia de la model card no constituye asesoramiento legal; prevalece el texto de LICENSE.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante GGUF: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF
- Variante MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX
- Variante GGUF PerExpert: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF-PerExpert
- Variante MLX PerExpert: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX-PerExpert
- Base GGUF (Q8_0 de Unsloth): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Base-GGUF
- Checkpoint W4A16 de referencia: https://huggingface.co/VnimanieAI/Qwen3.8-Flash-Next-W4A16
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- mlx-serve: https://github.com/ddalcu/mlx-serve
