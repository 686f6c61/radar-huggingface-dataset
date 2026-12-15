# gradients-io-tournaments/tournament-tourn_95ae2efdd813416d_20261214-6f1293f8-0f4e-4d2f-b77a-44113c11bcad-5Gaysv8r

## Resumen

Este repositorio contiene un ajuste fino (fine-tune) derivado de la familia Qwen3.5, publicado por la organizacion `gradients-io-tournaments` como artefacto de un torneo de la red Bittensor (subred 56, Gradients, tarea Affine GRPO). El modelo parte de una linea de ascendencia documentada: Qwen3.5-9B (Apache 2.0), destilado por XiaomiMiMo como MiMo-V2.6-Distill-Qwen-9B (MIT), sobre el que se fusionaron adaptadores LoRA coronados en la subred Affine (subnet 120) hasta la ronda 30.

El resultado es un modelo de lenguaje de aproximadamente 8.950 millones de parametros, empaquetado como `Qwen3_5ForCausalLM` con la torre de vision eliminada, por lo que es estrictamente texto a texto. Se distribuye en formato safetensors y se carga con `AutoModelForCausalLM` en la libreria `transformers`, y es compatible con vLLM como modelo solo de texto. Es relevante porque documenta un caso real de entrenamiento por RL (GRPO) sobre rollouts de una subred descentralizada, con trazabilidad completa de la cadena de pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la longitud de contexto efectiva en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (clase `Qwen3_5ForCausalLM`, familia Qwen3.5); torre de vision eliminada |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el repositorio contiene pesos safetensors en precision completa; cuantizaciones GGUF/AWQ/GPTQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (se incluye el texto de licencia de Qwen upstream) |
| Formato de pesos | safetensors (`transformers`) |
| Tamano del repositorio | 17,9 GB |
| Modelo base | `gradients-io-tournaments/affine-challenge-starting-point` |
| Pipeline | `text-generation` |
| Etiquetas relevantes | `affine`, `sn120`, `gradients`, `bittensor`, `endpoints_compatible` |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de la familia Qwen3.5, cargado mediante la clase `Qwen3_5ForCausalLM`. El proceso de construccion tiene cuatro eslabones: Qwen3.5-9B como base; la destilacion de XiaomiMiMo (MiMo-V2.6-Distill-Qwen-9B) como modelo de lanzamiento de Affine; la cabeza `r000030` de Affine, que incorpora adaptadores LoRA coronados en la subred hasta la ronda 30 fusionados en los pesos; y, por ultimo, este repositorio, que conserva los pesos de lenguaje, el tokenizer, la plantilla de chat y la configuracion de generacion sin cambios, pero elimina la torre de vision.

El entrenamiento reportado es de tipo GRPO (Group Relative Policy Optimization) sobre rollouts generados por la subred Affine (subnet 120) de Bittensor, con evaluacion sobre preguntas reservadas de Affine. La model card indica que cada fichero de pesos coincide con el manifiesto oficial de cabezas de Affine. No se detallan hiperparametros, numero de pasos, tamano del dataset ni si hubo fases adicionales de SFT o DPO. El modelo es de tipo "thinking": la plantilla de chat acepta el parametro `enable_thinking`.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno, con plantilla de chat incluida.
- Modo de razonamiento explicito ("thinking") activable mediante `enable_thinking` en la plantilla de chat; internamente emplea etiquetas think.
- Razonamiento multi-paso derivado del entrenamiento con GRPO sobre preguntas de la subred Affine.
- Carga directa con `AutoModelForCausalLM` y despliegue como modelo solo texto en vLLM (`endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Vision: no disponible; la torre de vision fue eliminada en este repositorio.
- Audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de RL descentralizado: el modelo sirve como referencia reproducible para comparar el efecto de GRPO sobre rollouts de una subred Bittensor frente al modelo de lanzamiento (MiMo-V2.6-Distill-Qwen-9B) y a Qwen3.5-9B.
- Razonamiento con modo thinking en entornos de investigacion: activando `enable_thinking` en la plantilla de chat se obtienen trazas de razonamiento utiles para analizar el comportamiento del modelo en tareas de la subred Affine.
- Servicio de generacion de texto en vLLM: al ser compatible con endpoints y cargarse como `Qwen3_5ForCausalLM`, puede desplegarse detras de una API compatible con OpenAI para pruebas de carga y latencia.
- Ajuste fino posterior (continual fine-tuning): al conservar tokenizer, plantilla de chat y configuracion de generacion sin cambios respecto a la cabeza `r000030`, es una base directa para nuevos ciclos de LoRA o GRPO.
- Benchmarking de modelos de ~9 B en tareas de razonamiento: permite medir el impacto de la fusion de adaptadores LoRA en la calidad de respuesta sobre conjuntos reservados.
- Base para destilacion o cuantizacion: los pesos safetensors en precision completa (17,9 GB de repositorio) permiten generar versiones GGUF o cuantizadas para despliegue en GPU de consumo.
- Analisis de trazabilidad de pesos: al estar alineado con el manifiesto oficial de cabezas de Affine, sirve para auditar la cadena de custodia de un modelo entrenado en una red descentralizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 9-10 GB de pesos, mas overhead; cabe en GPU de 16 GB con margen ajustado.
- VRAM estimada con cuantizacion de 4 bits: en torno a 5-6 GB de pesos; cabe en GPU de 8 GB para contextos cortos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para produccion; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado.
- GPU de consumo: si cabe en RTX 4090 en BF16; en RTX 3090/4080 (16 GB) o inferiores sera necesario cuantizar.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, vLLM (soporte explicito como modelo solo texto), y, tras conversion, llama.cpp u Ollama en formato GGUF; TGI no se menciona en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (`tournament-tourn_...`) | ~8,95 B | no disponible | Apache 2.0 | Fine-tune GRPO de la cabeza `r000030` de Affine, solo texto |
| Qwen/Qwen3.5-9B | ~9 B (segun ascendencia) | no disponible | Apache 2.0 | Modelo base original de la familia |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9 B (segun ascendencia) | no disponible | MIT | Destilacion de Qwen3.5-9B; modelo de lanzamiento de Affine |
| `gradients-io-tournaments/affine-challenge-starting-point` | no disponible | no disponible | Apache 2.0 | Punto de partida del torneo; base directa de este modelo |

No se dispone de datos de rendimiento comparativo (benchmarks) para ninguno de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: la torre de vision fue eliminada, por lo que no admite entradas de imagen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-9B y de un proceso de RL sobre preguntas de una subred concreta, puede heredar sesgos del modelo base y del dataset de rollouts.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Longitud de contexto: no disponible; no debe asumirse una ventana concreta sin consultar la configuracion del repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion de Qwen upstream y las condiciones de la subred Affine/Bittensor para el uso de los pesos derivados.
- Trazabilidad: el modelo esta vinculado a un manifiesto de cabezas de Affine y a un torneo concreto; su comportamiento puede estar sobreajustado a la distribucion de preguntas de la subred.
- Ausencia de benchmarks y de datos de entrenamiento publicados: dificulta justificar su eleccion frente a Qwen3.5-9B o MiMo-V2.6-Distill-Qwen-9B en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gradients-io-tournaments/tournament-tourn_95ae2efdd813416d_20261214-6f1293f8-0f4e-4d2f-b77a-44113c11bcad-5Gaysv8r
- Modelo base del torneo: https://huggingface.co/gradients-io-tournaments/affine-challenge-starting-point
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Manifiesto oficial de cabezas de Affine (cabeza `r000030`): https://affine.io/public/heads/601460f77c277f98319de58490b5edde4411830309a0c5b8aa387da54bd4e469.json
