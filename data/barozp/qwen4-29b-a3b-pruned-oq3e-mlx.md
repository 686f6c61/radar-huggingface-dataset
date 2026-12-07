# barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX

## Resumen

Qwen4-29B-A3B-Pruned-oQ3e-MLX es una derivación podada y cuantizada del modelo Qwen4-35B-A3B del equipo Qwen, publicada por el usuario barozp. Se trata de una mezcla de expertos (MoE) en la que los expertos enrutados se han reducido de 256 a 205 por capa mediante una lista de retención por saliencia, manteniendo intactos los pesos cuantizados a 3 bits del build oQ3e de mlx-community. El resultado es un checkpoint MLX de 27,55 GB en total, con un backbone de 14,75 GB (13,86 GB sin la torre de visión) y una tabla n-gram de 12,80 GB separada.

El objetivo declarado es un Mac con Apple Silicon de 24 GB de memoria unificada, donde la tabla n-gram se mapea desde SSD mediante la función SSD N-gram Offload de oMLX, dejando residente solo el backbone (unos 15,5 GB medidos). El modelo requiere oMLX 0.8.5 o superior y elevar el límite de memoria del servidor por encima de unos 15,5 GB. No se ha recuantizado nada: los 3.184 tensores del repo son idénticos byte a byte al origen, con 400 tensores de experto/router recortados en el eje de expertos y 2.784 copiados sin cambios.

La relevancia de esta ficha es acotada: es un experimento de poda de expertos sobre una arquitectura MoE reciente, con métricas de calidad medidas en un arnés GGUF sobre CUDA (no en MLX nativo), y pensado para un caso de uso muy específico (inferencia MLX en Mac de 24 GB con offload de la tabla n-gram). El propio autor indica que, si se dispone de memoria suficiente, el oQ3e sin podar es claramente superior en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`) con torre de visión, hyper-connections y tabla n-gram auxiliar |
| Parametros totales | 49.543.174.035 (según safetensors del repo) |
| Parametros activos | No disponible (el modelo base se denomina A3B, pero no se detalla el número exacto de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ3e (oMLX, 3 bits) en el backbone; tabla n-gram a 4 bits con group size 32 |
| Idiomas soportados | No disponibles oficialmente; probado con inglés, turco y código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12 archivos), librería MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos con 256 expertos enrutados por capa, torre de visión, hyper-connections y una cabeza MTP (multi-token prediction) para decodificación especulativa. Sobre ese base, mlx-community produjo el build oQ3e, una cuantización de 3 bits con overrides por tensor (algunos tensores no experto se mantienen a 5, 6 u 8 bits). Esta derivación de barozp aplica una poda de expertos guiada por saliencia: de los 256 expertos enrutados por capa se conservan 205 (un 80,1 %), recortando los tensores `switch_mlp.{gate,up,down}_proj` y el router `mlp.gate.weight` en el eje de expertos y fijando `num_experts: 205` en `config.json`.

Los expertos compartidos, la atención, las hyper-connections, los embeddings, las normas, la torre de visión y el tokenizer quedan sin modificar. La cabeza MTP se elimina, ya que fue entrenada sobre estados ocultos de 256 expertos, por lo que la decodificación especulativa MTP no está disponible en este checkpoint. La tabla n-gram (128 shards, 4 bits, group size 32) se conserva intacta en archivos propios para permitir su mapeo en memoria desde SSD. No hay información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés y turco, y generación de código, según las pruebas del autor en un Mac.
- Modo de razonamiento (thinking) activable o desactivable por petición mediante `chat_template_kwargs` con `enable_thinking` a `true` o `false`.
- Capacidades de visión heredadas de la torre de visión del modelo base (sin cambios en esta derivación), aunque no se documentan pruebas específicas de visión en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se confirman inglés y turco en pruebas; el resto de idiomas no está documentado.
- Decodificación especulativa MTP: no disponible (cabeza MTP eliminada).

## Casos de uso

- Inferencia local en Mac de 24 GB: el caso de uso principal declarado por el autor. Con oMLX 0.8.5 y SSD N-gram Offload activado, el backbone queda residente (unos 15,5 GB) y la tabla n-gram de 12,8 GB se mapea desde SSD, permitiendo ejecutar un MoE de gran tamaño en hardware de consumo Apple Silicon.
- Generación de código en local: el autor confirma generación coherente de código en un M5 Pro con 24 GB, lo que permite usarlo como asistente de programación offline en un portátil.
- Prototipado de investigación sobre poda de expertos: sirve como referencia reproducible para estudiar el impacto de reducir expertos enrutados (256 a 205) sobre la divergencia KL y la precisión en MMLU-Pro, con métricas publicadas.
- Evaluación de cuantización MLX frente a GGUF: el repo incluye comparativas KLD y MMLU-Pro frente a builds GGUF propios y de Unsloth, útil para decidir el formato de despliegue en un proyecto.
- Despliegue de un asistente multilingüe ligero (inglés/turco) en entornos Apple: para aplicaciones que requieran contexto conversacional en esos idiomas sin depender de la nube.
- Pruebas de integración de oMLX: sirve para validar la función SSD N-gram Offload y el manejo de `trust_remote_code` en pipelines de despliegue MLX.

## Benchmarks y rendimiento

Calidad medida en Colab CUDA con los pesos de experto MLX dequantizados a un esqueleto GGUF (no en MLX nativo). KLD frente a ggml-org Q8_0 del modelo sin podar, sobre una muestra sellada de GovReport (menor es mejor):

| Archivo | Backbone | KLD | Acuerdo top-1 |
|---|---|---|---|
| Esta release (205 expertos, oQ3e) | 13,85 GB | 0,1505 | 84,66 % |
| oQ3e sin podar, 256 expertos (origen) | 16,66 GB | 0,0709 | 88,51 % |
| GGUF IQ2_XS propio de 33B | 11,87 GB | 0,1179 | no disponible |

MMLU-Pro (3.000 ítems, mismo arnés): 74,13, que es el 93,45 % del modelo original (79,33), con intervalo del 95 % [91,66, 95,24] y 5 respuestas inválidas. Diferencias pareadas (bootstrap, 10.000 remuestreos):

| Comparación | Diferencia (puntos) | Intervalo 95 % | Lectura |
|---|---|---|---|
| vs GGUF IQ2_XXS propio de 31B (74,30) | -0,17 | [-1,60, +1,27] | Sin diferencia detectable |
| vs GGUF UD-IQ1_M de Unsloth (75,70) | -1,57 | [-3,03, -0,13] | Ligeramente por debajo |

Rendimiento en Mac (Apple M5 Pro, 24 GB, oMLX 0.8.5, tabla n-gram en SSD):

| Métrica | Valor |
|---|---|
| Tiempo hasta el primer token | 0,38 s |
| Procesamiento de prompt | ~1.345 tok/s |
| Generación | 73,6 tok/s |

En 100 ítems de MMLU-Pro, la ejecución en Mac puntúa 76/100 frente a 77/100 del arnés GGUF en Colab, con la misma respuesta extraída en 86/100.

## Requisitos de hardware

- VRAM/memoria unificada estimada: oMLX reporta 28,93 GB para el modelo completo y 15,49 GB residentes con la tabla en SSD; el proceso del servidor medido ocupó unos 14-15 GB.
- Hardware objetivo: Mac con Apple Silicon de 24 GB de memoria unificada (probado en un M5 Pro).
- La tabla n-gram de 12,8 GB permanece en SSD (mapeada, unos 5 MB residentes por archivo).
- Con otras aplicaciones abiertas, la memoria libre cayó al 7 % y el swap subió de 1,7 GB a 5,5 GB durante la prueba; se recomienda cerrar otras aplicaciones antes de cargar.
- Es necesario elevar el límite de memoria de oMLX por encima de unos 15,5 GB (o desactivar el guardián de memoria); con el valor por defecto la carga se rechaza con HTTP 507 (14,43 GB no caben bajo el techo de 10,54 GB medido).
- Opciones de despliegue: oMLX 0.8.5 o superior (requerido, con `trust_remote_code`). No compatible con oMLX 0.8.3, que no reconoce el tipo `qwen4_moe` ni tiene offload de la tabla n-gram.
- GPU CUDA: no se documenta despliegue en CUDA para este checkpoint MLX; las métricas de calidad se obtuvieron en un arnés GGUF sobre Colab, no con los pesos MLX en producción.
- Latencia y throughput: ver tabla de benchmarks (0,38 s TTFT, ~1.345 tok/s de prompt, 73,6 tok/s de generación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta release (Qwen4-29B-A3B-Pruned-oQ3e-MLX) | 49,5 B totales, 205 expertos/capa | No disponible | 74,13 | Apache-2.0 | Hugging Face (MLX) |
| oQ3e sin podar (origen, mlx-community) | 256 expertos/capa, backbone 16,66 GB | No disponible | 79,33 (original) | Apache-2.0 | Hugging Face (MLX) |
| GGUF IQ2_XS propio de 33B (barozp) | 33 B, backbone 11,87 GB | No disponible | No disponible (KLD 0,1179) | Apache-2.0 | Hugging Face (GGUF) |
| GGUF UD-IQ1_M de Unsloth | No disponible | No disponible | 75,70 | Apache-2.0 | Hugging Face (GGUF) |

## Limitaciones y advertencias

- La poda de expertos degrada la calidad: KLD 0,1505 frente a 0,0709 del oQ3e sin podar, y MMLU-Pro 74,13 frente a 79,33 del original (93,45 %).
- La cabeza MTP se elimina, por lo que no hay decodificación especulativa MTP en este checkpoint.
- Las métricas de calidad se midieron en un arnés GGUF sobre CUDA, no en MLX nativo ni en Mac; el propio autor advierte que el error real del archivo difiere ligeramente de lo medido (los tensores no experto son Q8_0 en el arnés, mientras que el oQ3e real los mantiene a 5, 6 u 8 bits, y la tabla n-gram es IQ4_NL en lugar de 4 bits group 32).
- Requiere oMLX 0.8.5 o superior y elevar el límite de memoria; con la configuración por defecto la carga falla.
- En un Mac de 24 GB con otras aplicaciones abiertas, la memoria libre cae al 7 % y el swap aumenta notablemente; es un modelo ajustado al límite del hardware.
- Idiomas confirmados limitados a inglés y turco en las pruebas; no hay documentación sobre otros idiomas.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero inherentes a un modelo de lenguaje de esta escala.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del build oQ3e de mlx-community.
- Repo con 0 descargas y 0 likes en el momento de la consulta: es un artefacto experimental sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build oQ3e de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Proyecto oMLX: https://github.com/jundot/omlx
