# mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s20

## Resumen

`klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s20` es un checkpoint de investigación subido por el usuario de Hugging Face `mseo3`. Se trata de una copia en bf16 (conversión exacta a partir del guardado en fp32) del paso 20 del entrenamiento `afd_klear8b_v12s40_plain_kall_hold1`, realizado el 25 de diciembre de 2026. El modelo deriva de `mseo3/klear8b-planswap-rl-v12-s40` mediante destilación on-policy: el estudiante genera soluciones completas y un profesor Qwen3-30B de formato de plan puntúa únicamente los tokens del estudiante, concretamente los tokens de la línea de plan dentro del bloque de razonamiento y los cierres de línea `<|/plan|>`.

El modelo tiene 8.190.735.360 parámetros (biñeg… 8,19 mil millones), etiquetado con `qwen3` en el Hub, y el repositorio ocupa 16,4 GB en safetensors. La relevancia de este checkpoint es metodológica y no de producto: documenta una receta de destilación restringida a un subconjunto muy pequeño de tokens (en torno al 2 % de una solución) mientras el resto de tokens se ancla al modelo de partida con una señal de ventaja limitada a ±2. No es un modelo publicable para producción: cuenta con 0 descargas, 0 likes, sin licencia declarada, sin idiomas declarados y sin model card de uso funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Qwen3 (etiqueta `qwen3` en el Hub); detalles de atención y capas no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (durante el entrenamiento se usó un tope de 32.768 tokens por solución) |
| Tipos de cuantizacion | no disponible (el repositorio se publica en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, copia exacta del guardado fp32) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3 según la etiqueta del Hub, con tokenizador y plantilla de chat heredados sin cambios de `v12 s40`. No se proporcionan detalles de número de capas, tipo de atención, dimensiones o mixtura de expertos en la información disponible.

El entrenamiento es una destilación on-policy con NLL a un decodificador de plan de 30B de la misma familia de tokenizador: `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33`. En cada paso el estudiante genera soluciones completas en solitario con temperatura 1.0 y tope de 32.768 tokens; el profesor solo puntúa los tokens de la línea de plan dentro del bloque de razonamiento y los cierres de línea `<|/plan|>`, que representan aproximadamente el 2 % de una solución. Los tokens de los marcadores `<|plan|>`, el trabajo y la respuesta no se entrenan con el profesor: cada otro token muestreado se ancla al modelo de partida con una ventaja configurada como A = 1.0 × w × clamp(log p_START − log p_S_old, ±2), con w = 1 en todos los casos. Para los tokens entrenados, la ventaja es A = clamp(log p_T − log p_S_old, ±10) y la pérdida es media por token de (−A log p_S) más 0,001 × KL al modelo de partida sobre todos los tokens muestreados.

Configuración de ejecución registrada: `afd_klear8b_v12s40_plain_kall_hold1`, 2 tarjetas de estudiante, 32 problemas por paso (32 pedidos) × 1, token de fin de línea, anclaje completo (*anchor all*), profesor en `http://afd_teacher_g1:8011/v1`, 60 pasos, guardado cada 10 pasos y validación cada 10 pasos (×2), ruta de inicio `/data/smh/pswap_rl/v20_run/start` y salida `/data/smh/opdist/run`. El archivo `MANIFEST.md5` se subió en último lugar y lista el resto de archivos.

## Capacidades

- Generación de texto y razonamiento en el formato de plan heredado del estudiante (`plan line -> work`, sin parte de análisis): soportado por el formato de entrenamiento, aunque no hay evaluación publicada.
- Escritura de planes estructurados con marcadores de plan (`<|plan|>` y `<|/plan|>`): es el único tramo de tokens supervisado directamente por el profesor.
- Generación de soluciones de hasta 32.768 tokens en un solo turno: documentado en la configuración de entrenamiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (*thinking*): sí, en forma de bloque de razonamiento con líneas de plan, según el formato de destilación.

## Casos de uso

- Análisis de recetas de destilación on-policy para investigación: el checkpoint sirve como referencia reproducible de qué ocurre al supervisar solo el bloque de plan (~2 % de tokens) y anclar el resto al modelo de partida, lo que permite estudiar deriva y estabilidad frente a `v12 s40`.
- Estudio de la retención de formato de plan: el marcador `<|plan|>` no lo entrena el profesor (w = 1 en el anclaje), por lo que el checkpoint es útil para comprobar si el formato de salida se conserva bajo anclaje.
- Depuración de pipelines de destilación con servidor de profesor: la configuración registrada (`endpoint /v1`, 32 problemas por paso, 60 pasos, guardado y validación cada 10) permite replicar exactamente la infraestructura de entrenamiento.
- Comparación de checkpoints intermedios: al ser el paso 20 de una carrera de 60 pasos, permite estudiar la evolución por paso frente a los guardados 10, 30, 40 y 50.
- Experimentación con decodificación en bf16: el checkpoint se distribuye como conversión exacta a bf16 del guardado fp32, adecuado para pruebas de inferencia con menor huella de memoria que la versión en fp32.
- Verificación de despliegue en servidores de inferencia compatibles con Qwen3: el tokenizador y la plantilla de chat sin cambios facilitan reutilizar configuraciones ya probadas con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 suman 8.190.735.360 × 2 bytes ≈ 15,3 GB; con caché KV, activaciones y overhead de servidor se recomienda reservar del orden de 18-20 GB para el contexto de entrenamiento completo (32.768 tokens), y una cifra sensiblemente menor si se limita la longitud de contexto.
- GPU recomendadas: A100 40 GB o H100 80 GB para holgura con contexto largo; una RTX 4090 de 24 GB es el límite práctico en bf16 con contexto moderado.
- GPU de consumo: cabe en bf16 en GPUs de 24 GB de VRAM (RTX 4090, RTX 3090) con contexto reducido; en cuantizada (8 bits o inferior) cabría teóricamente en GPUs de 12-16 GB, aunque no se publican ni la compatibilidad con cuantización ni los ficheros correspondientes.
- Opciones de despliegue: safetensors compatible con servidores de inferencia que soporten Qwen3 (vLLM, TGI, entre otros). No se han publicado ficheros GGUF, por lo que llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s20` | 8,19 mil millones | no disponible | no disponible | solo safetensors bf16 en el Hub, 0 descargas | Paso 20 de destilación on-policy solo sobre líneas de plan |
| `mseo3/klear8b-planswap-rl-v12-s40` | no disponible | no disponible | no disponible | Hub | Modelo de partida del entrenamiento |
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33` | no disponible (nombre indica 30B) | no disponible | no disponible | Hub | Profesor en formato de plan; no se usa en inferencia |
| Otros modelos Qwen3 de ~8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- No existe licencia declarada: el uso comercial queda sin garantía jurídica; debe contactarse con el autor antes de cualquier despliegue.
- Publicación de investigación con 0 descargas y 0 likes: no hay validación externa del comportamiento del checkpoint.
- El profesor solo supervisa cerca del 2 % de los tokens (línea de plan y cierres `<|/plan|>`): el resto del comportamiento, incluida la respuesta final, depende del anclaje al modelo de partida y no ha sido evaluado en la información disponible.
- El marcador `<|plan|>` no lo entrena el profesor (w = 1 en el anclaje), por lo que su emisión depende íntegramente del anclaje.
- Riesgo de alucinación: no evaluado; no hay benchmarks de veracidad ni de matemáticas.
- Longitud de contexto no documentada: el límite práctico puede ser inferior a los 32.768 tokens usados en entrenamiento.
- Idiomas no declarados: no se puede asumir cobertura multilingüe.
- Riesgo de sobreajuste al formato `plan line -> work` sin parte de análisis: la plantilla de razonamiento es específica de esta receta y puede no responder correctamente fuera de ella.
- Las etiquetas *think* del formato de entrenamiento dependen del tokenizador heredado de `v12 s40`; cualquier cambio de plantilla de chat altera el comportamiento.
- El tamaño del repositorio (16,4 GB) exige descargar los safetensors completos; no se ofrece cuantización en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s20
- Modelo de partida: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- Profesor de formato de plan: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33
- Página del autor: https://huggingface.co/mseo3
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
