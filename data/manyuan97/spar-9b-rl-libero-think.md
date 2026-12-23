# manyuan97/SPAR-9B-RL-LIBERO-Think

## Resumen

SPAR-9B-RL-LIBERO-Think es un checkpoint de un modelo de vision-lenguaje-accion (VLA) orientado a robotica, desarrollado por Meituan Robotics y publicado por el usuario manyuan97 en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-9B (9.409.813.744 parametros) que emplea el backbone sin modificar, sin cabezales de accion adicionales ni cambios en el vocabulario, y que ha sido entrenado mediante RL online multi-turno sobre el entorno de simulacion LIBERO.

El modelo pertenece a la etapa 3 del ciclo de entrenamiento de SPAR ("Scaling Native Robot Use in Foundation Models from Pre-Training to Real-Time Deployment") y opera en modo Think: genera un razonamiento cinematico compacto de aproximadamente 22 tokens con etiquetas think seguido de consignas JSON de desplazamiento relativo del efector final (ΔEEF). Su relevancia radica en que demuestra que un modelo de proposito general de 9B puede convertirse en un agente robotico nativo manteniendo simultaneamente capacidades VLM, con una retencion del 73,25% en 16 benchmarks VLM y un 89,71% de precision OOD en LIBERO-Plus.

El checkpoint esta disponible bajo licencia Apache 2.0, en formato safetensors, y puede servirse con vLLM o con el stack de inferencia en una sola GPU RTX 5090D que proporciona el proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa (backbone Qwen/Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (el ejemplo de despliegue usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo utiliza como backbone Qwen/Qwen3.5-9B sin modificar, con una arquitectura hibrida compuesta por 24 capas Gated DeltaNet y 8 capas de atencion completa. No se anaden cabezales de accion ni se modifica el vocabulario, lo que permite que el modelo conserve sus capacidades VLM originales mientras emite acciones roboticas como texto estructurado en JSON.

El entrenamiento corresponde a la etapa 3 del pipeline SPAR: RL online multi-turno sobre LIBERO con anclaje KL (`beta_KL = 0.01`) partiendo del checkpoint SPAR-9B-CoSFT. El modo de control es Think, con una cadena de razonamiento cinematico compacta (~22 tokens) seguida de consignas JSON de desplazamiento relativo del efector final. El modelo tambien admite inferencia sin CoT (modo Fast) mediante prefill hasta los dos puntos de la coordenada de apertura usando `build_bpe_safe_json_prefill` de `spar.protocol`, sin espacios finales para que la tokenizacion BPE de numeros negativos coincida con la del entrenamiento. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) heredados del backbone Qwen3.5-9B.
- Razonamiento cinematico en modo Think con etiquetas think y cadenas compactas de ~22 tokens.
- Emision de consignas JSON de desplazamiento relativo del efector final (ΔEEF) para control robotico.
- Modo Fast sin CoT para inferencia de baja latencia.
- Capacidades VLM generales: retencion del 73,25% en un conjunto de 16 benchmarks VLM (59.214 muestras), con 78,38% en pointing 2D y 0,0% de fuga de JSON.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: orientado a robot-use-agent y embodied-ai, con evaluacion en bucle cerrado sobre LIBERO.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: el modelo actua como politica de control en bucle cerrado, emitiendo consignas ΔEEF en JSON a partir de observaciones visuales y texto, con un 99,15% de exito global en LIBERO-2000.
- Despliegue en robotica real con GPU de consumo: el stack de servicio del proyecto permite ejecutar el modelo en una unica RTX 5090D, lo que facilita prototipos de robot-use en laboratorio sin infraestructura de centro de datos.
- Evaluacion de robustez OOD: su rendimiento en LIBERO-Plus (89,71%) y LIBERO-Pro (78,11%) lo hace adecuado para validar politicas frente a perturbaciones fuera de distribucion antes de pasar a hardware real.
- Agente robotico con razonamiento explicito: el modo Think genera una traza cinematica interpretable antes de cada accion, util para depuracion y auditoria de decisiones en entornos de investigacion.
- Control de baja latencia en tiempo real: el modo Fast con prefill hasta la coordenada de apertura elimina la cadena de razonamiento y reduce el coste de generacion en bucles de control.
- Base para ajuste fino en tareas embodied: al mantener el backbone Qwen3.5-9B intacto y las capacidades VLM, sirve como punto de partida para especializar el modelo en otros entornos o tareas de manipulacion.
- Investigacion en VLA nativos: permite reproducir y extender el pipeline SPAR (CoSFT + RL online multi-turno con anclaje KL) sobre un modelo de 9B con licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-RL-LIBERO-Think |
|---|---|
| LIBERO-2000 Overall | 99,15% (1.983 / 2.000) |
| LIBERO Spatial | 99,4% |
| LIBERO Object | 100,0% |
| LIBERO Goal | 99,6% |
| LIBERO Long | 97,6% |
| LIBERO-Plus (7 perturbaciones OOD) | 89,71% |
| LIBERO-Pro (4 perturbaciones OOD) | 78,11% |
| 16-Benchmark VLM (59.214 muestras) | 73,25% (+5,09 pp vs. Base, gana en 15/16) |
| Pointing 2D | 78,38% |
| Fuga de JSON | 0,0% |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,41B parametros en bfloat16 (2 bytes por parametro) el peso del modelo ronda los 18,8 GB, coherente con el tamano del repositorio (18,8 GB).
- GPU recomendadas: el proyecto documenta un stack de servicio en una unica RTX 5090D; no se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, segun el ejemplo del proyecto, en RTX 5090D con bfloat16.
- Opciones de despliegue: vLLM (`vllm serve manyuan97/SPAR-9B-RL-LIBERO-Think --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`), motor RTX 5090D del proyecto SPAR y la libreria transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-RL-LIBERO-Think | 9,41B | 32.768 | VLA / robot-use (LIBERO) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,41B | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |
| SPAR-9B-CoSFT | no disponible | no disponible | VLA / robot-use (etapa previa) | no disponible en la informacion | Coleccion SPAR en Hugging Face |

La comparativa con otros modelos VLA de la misma categoria (por ejemplo, familias como OpenVLA o pi0) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo emite JSON estructurado y reporta 0,0% de fuga de JSON, pero no se documentan tasas de error en consignas.
- Limitaciones de contexto o idioma: el contexto de servicio recomendado es de 32.768 tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el checkpoint esta entrenado y evaluado en el simulador LIBERO; no hay evidencia en la informacion disponible de transferencia a robotica real. En modo Fast es critico aplicar el prefill exacto (`build_bpe_safe_json_prefill`, sin espacios finales) para que la tokenizacion BPE de numeros negativos coincida con la del entrenamiento. El checkpoint corresponde a una etapa intermedia del pipeline SPAR (etapa 3) y no se documentan datos de entrenamiento ni composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-RL-LIBERO-Think
- Pagina del proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- PDF del informe tecnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- GitHub: https://github.com/manyuan97/spar
- Coleccion SPAR en Hugging Face: https://huggingface.co/collections/manyuan97/spar
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
