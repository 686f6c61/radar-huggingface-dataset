# nakanokensetsu/Ternary-Bonsai-2-27B-MTP-ja

## Resumen

Ternary-Bonsai-2-27B-MTP-ja es un cabezal de prediccion multi-token (MTP, multi-token prediction) reentrenado para el modelo Ternary-Bonsai-2-27B, un transformer de 27.000 millones de parametros con pesos ternarios. Lo desarrolla el usuario independiente nakanokensetsu y no tiene vinculacion con Prism ML, autora del modelo original. El cabezal no es un modelo autonomo: solo propone tokens candidatos que el modelo principal verifica, de modo que la distribucion de salida no cambia.

El problema que resuelve es concreto: en conversacion en japones el cabezal MTP original aceptaba solo el 65,9% de sus borradores, lo que limitaba la ganancia de la decodificacion especulativa. Reentrenando el cabezal con respuestas en japones generadas por el propio Bonsai 2 27B, la tasa de aceptacion sube al 70,0% y la velocidad de decodificacion pasa de 90,8 a 93,6 tokens por segundo en una configuracion de dos RTX 5070 con tensor parallelism 2.

Es relevante para quien despliegue Bonsai 2 27B en vLLM con hablantes de japones: es un reemplazo de 0,85 GB de pesos que mejora el throughput sin tocar la calidad del modelo base. La licencia es Apache 2.0 y el unico idioma declarado es el japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) sobre transformer Ternary-Bonsai-2-27B; 15 tensores `mtp.*` |
| Parametros totales | No disponible para el cabezal; modelo base de 27.000 millones (pesos ternarios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | Pesos del cabezal en bf16; el modelo base usa pesos ternarios (variante MLX 2-bit disponible) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model_mtp.safetensors`, 0,85 GB) |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo completo sino el cabezal MTP de Ternary-Bonsai-2-27B, compuesto por 15 tensores con los mismos nombres y formas que el cabezal del paquete vLLM de referencia (fraserprice/Ternary-Bonsai-2-27B-vllm). Se inicializa desde ProCreations/Ternary-Bonsai-2-27B-MTP y se entrena congelando el resto del modelo: solo se actualizan los pesos del cabezal.

El dataset consiste en aproximadamente 3.900 respuestas en japones generadas por el propio Bonsai 2 27B con temperatura 1,0 y 0,6, top_p 0,95 y top_k 20, lo que suma unos 4 millones de tokens. Para cada muestra se guardaron los estados ocultos finales y la distribucion top-20 del siguiente token del modelo principal, extraidos de vLLM. La funcion de perdida combina una KL forward hacia la distribucion del modelo principal (top-20 mas cola) con 0,1 veces la entropia cruzada, durante 2 epocas con learning rate 5e-6. El objetivo es que el cabezal imite la distribucion del modelo verificador en dominio japones, no que aprenda capacidades nuevas.

## Capacidades

- Aceleracion de decodificacion especulativa: propone un token borrador por paso que el modelo principal verifica, con una tasa de aceptacion del 70,0% en prompts japoneses.
- Mejora especifica en japones: el reentrenamiento con texto japones generado por el propio modelo eleva la aceptacion frente al 65,9% del cabezal original.
- Integracion con vLLM mediante `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`.
- Compatibilidad de tensores con el formato vLLM de Ternary-Bonsai-2-27B (mismos nombres y formas), lo que permite el intercambio directo en el tercer shard.
- No altera la distribucion de salida: todas las capacidades efectivas (generacion, razonamiento, codigo, multilingue) son las del modelo base y no se ven modificadas por este cabezal.

## Casos de uso

- Servicio de chat en japones de baja latencia: sustituir el cabezal original en un despliegue vLLM existente de Bonsai 2 27B para ganar aproximadamente 3 puntos de aceptacion de borradores y unos 2,8 tokens por segundo en la configuracion de referencia (2x RTX 5070, TP=2).
- Atencion al cliente automatizada en japones: el cabezal acelera la generacion de respuestas multi-turno sin cambiar el contenido, algo critico cuando el coste por token y la latencia percibida importan.
- Asistentes conversacionales embebidos en producto: en entornos con GPUs de gama media (RTX 5070) donde el throughput de decodificacion es el cuello de botella, el incremento de velocidad se traduce directamente en mas sesiones concurrentes.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir el impacto de reentrenar cabezales MTP en un idioma concreto frente a usar el cabezal generico.
- Investigacion en destilacion de distribuciones: el pipeline (estados ocultos mas top-20 del profesor, KL forward mas CE) es un ejemplo documentado de como alinear un cabezal auxiliar con la distribucion del modelo verificador.
- Despliegue en infraestructura WSL con tensor parallelism: el repositorio de soporte incluye el script de intercambio y la configuracion completa para reproducir el entorno de dos GPUs.

## Benchmarks y rendimiento

| Metrica | Cabezal original | Este cabezal |
|---|---|---|
| Aceptacion de borradores (prompts japoneses, vLLM, 1 token borrador) | 65,9% | 70,0% |
| Velocidad de decodificacion (2x RTX 5070, TP=2) | 90,8 tok/s | 93,6 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el cabezal no modifica la distribucion de salida, por lo que esos resultados serian los del modelo base.

## Requisitos de hardware

- VRAM del cabezal: 0,85 GB en bf16, adicionales a los pesos del modelo base.
- El modelo base de 27.000 millones con pesos ternarios requiere un analisis aparte; la variante MLX 2-bit de referencia sugiere un consumo reducido, pero no se dispone de cifras exactas en la informacion proporcionada.
- GPU de referencia en las mediciones: 2x RTX 5070 con tensor parallelism 2, es decir, hardware de consumo.
- Despliegue soportado: vLLM con configuracion MTP (`method: mtp`, `num_speculative_tokens: 1`); no se documentan otras rutas (llama.cpp, Ollama, TGI) para este cabezal.
- Throughput medido: 93,6 tokens por segundo en decodificacion con la configuracion citada.
- El repositorio de soporte (Nakanokensetsu/bonsai-27b-wsl-tp2) documenta el entorno WSL y el script `swap_mtp.py` para el intercambio de tensores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion MTP (ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-MTP-ja (este) | Cabezal de 15 tensores sobre base de 27B | No disponible | 70,0% | Apache 2.0 | Hugging Face |
| ProCreations/Ternary-Bonsai-2-27B-MTP (cabezal original) | Cabezal sobre base de 27B | No disponible | 65,9% | No disponible | Hugging Face |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (modelo base) | 27B, pesos ternarios/2-bit | No disponible | No aplica (sin cabezal MTP) | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto auxiliar, no un modelo autonomo: sin el modelo base y el entorno vLLM correcto no produce salida util.
- Solo se ha validado en japones; el comportamiento en otros idiomas no esta documentado y la mejora de aceptacion no es extrapolable.
- El entrenamiento se hizo con aproximadamente 3.900 respuestas generadas por el propio modelo, lo que puede heredar sesgos y estilos del modelo base y no representa la diversidad del japones real.
- La ganancia es modesta (65,9% a 70,0% de aceptacion, 90,8 a 93,6 tok/s) y depende de la configuracion de hardware y del tipo de prompts; en otros entornos el beneficio puede ser menor.
- Proyecto no oficial y sin afiliacion con Prism ML; no hay garantias de mantenimiento ni soporte.
- El proceso de instalacion requiere intercambiar tensores en el tercer shard del modelo vLLM, una operacion manual que puede fallar si cambian los nombres o formas de los tensores en versiones futuras.
- Licencia Apache 2.0 declarada, lo que permite uso comercial, pero conviene verificar la licencia del modelo base por separado.
- Riesgo de alucinacion: el mismo que el del modelo base; el cabezal no lo mitiga ni lo agrava.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakanokensetsu/Ternary-Bonsai-2-27B-MTP-ja
- Modelo base (cabezal original): https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Modelo base MLX 2-bit: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Paquete vLLM de referencia: https://huggingface.co/fraserprice/Ternary-Bonsai-2-27B-vllm
- Repositorio de soporte y scripts: https://github.com/Nakanokensetsu/bonsai-27b-wsl-tp2
