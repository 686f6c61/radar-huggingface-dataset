# mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s30

## Resumen

klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s30 es una copia en bf16 (cast exacto desde el guardado en fp32) del paso 30 de un run de destilación on-policy denominado `afd_klear8b_v12s40_plain_kall_hold1`, publicado en Hugging Face por el usuario mseo3 el 25 de diciembre de 2026. El modelo parte de `mseo3/klear8b-planswap-rl-v12-s40` y se entrena contra un profesor de 30B en formato de plan (`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33`) con el que comparte tokenizador.

La particularidad del run es que el profesor solo puntúa los tokens del alumno correspondientes a la línea de plan dentro del bloque de razonamiento y al token de cierre `<|/plan|>`, aproximadamente el 2 % de una solución; el marcador `<|plan|>`, el trabajo y la respuesta no se enseñan. El resto de tokens muestreados quedan anclados al modelo inicial mediante una regularización explícita. Se trata, por tanto, de un experimento de investigación sobre destilación selectiva en un modelo Qwen3 de aproximadamente 8.190 millones de parámetros, con más de 16 GB de pesos en el repositorio y sin documentación de licencia, idiomas ni benchmarks.

Su relevancia es acotada: es un checkpoint intermedio de un pipeline interno de RL y destilación, útil para reproducir o estudiar la técnica de anclaje por token y la destilación de trazas de planificación, pero no un modelo listo para producción dado que el autor no publica evaluación, licencia ni plantilla de chat propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (familia indicada en los tags del Hub: `qwen3`); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 (según metadatos de pesos completos del Hub) |
| Parametros activos | No disponible (los tags no indican que sea MoE) |
| Longitud de contexto | No disponible; el muestreo durante el entrenamiento usó un tope de 32.768 tokens, lo que sugiere soporte de al menos esa longitud |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16), con manifiesto `MANIFEST.md5` |
| Tamano del repositorio | 16.4 GB |
| Tokenizador y plantilla de chat | Sin cambios respecto a `v12 s40` |

## Arquitectura y entrenamiento

El modelo es un Qwen3 de 8B (8.190.735.360 parámetros) cuya arquitectura interna no se detalla en la model card. Lo relevante es el procedimiento de entrenamiento: destilación on-policy desde un profesor de 30B en formato plan (`qwen3-30b-a3b-thinking-planfmt-...-step33`), con el alumno generando soluciones completas por sí solo (temperatura 1.0, tope de 32.768 tokens) y el profesor puntuando únicamente sus propios tokens. Los tokens supervisados son los de la línea de plan dentro del razonamiento y el cierre `<|/plan|>`, en torno al 2 % de cada solución; el marcador `<|plan|>`, el trabajo y la respuesta permanecen sin supervisión del profesor.

Para evitar deriva en los tokens no supervisados se aplica un anclaje al modelo inicial con factor `A = 1.0 × w × clamp(log pSTART − log pS_old, ±2)` y `w = 1` en todos los tokens (incluido el marcador `<|plan|>`). En los tokens supervisados se usa `A = clamp(log pT − log pS_old, ±10)` y una pérdida `token-mean(−A log pS) + 0.001 × KL` al modelo inicial sobre todos los tokens muestreados. El run empleó 2 tarjetas de estudiante, 32 problemas por paso (solicitados 32) × 1, token de fin de línea, anclaje "all", 60 pasos, guardado y validación (×2) cada 10 pasos. No se menciona RLHF ni DPO, y el tokenizador y la plantilla de chat se heredan sin modificar de `v12 s40`.

## Capacidades

- Generación de trazas de planificación estructuradas: el entrenamiento refuerza específicamente las líneas de plan y los cierres `<|/plan|>` dentro del bloque de razonamiento.
- Razonamiento en modo "thinking" heredado de la familia Qwen3, con separación entre plan, trabajo y respuesta.
- Generación de soluciones completas de forma autónoma: el alumno produce sus propias soluciones sin ayuda del profesor en cada paso de entrenamiento.
- Razonamiento de múltiples pasos y descomposición de problemas en planes intermedios.
- Capacidades propias de la base Qwen3 no verificadas en este checkpoint: código, matemáticas y conocimiento general, sin evaluación publicada por el autor.
- Soporte multilingüe: no disponible (no se documentan idiomas).
- Tool calling, function calling, uso de agentes y modalidades adicionales: no disponible en la documentación publicada.

## Casos de uso

- Investigación sobre destilación selectiva: reproducir o extender el esquema de anclaje por token con supervisión restringida al 2 % de las posiciones, comparando la curva de pérdida del alumno frente al modelo inicial.
- Estudio de trazas de planificación: analizar cómo el modelo emite líneas de plan y cierres `<|/plan|>` dentro del bloque de pensamiento, y cómo cambia esa estructura al variar el peso del anclaje.
- Línea base para experimentos de RL posterior: sirve como punto de partida (paso 30 de 60) antes de aplicar entrenamientos propios de RL o SFT sobre la misma tarea.
- Destilación con profesores más grandes en entornos con restricciones de VRAM: el esquema permite guiar a un alumno de 8B con un profesor de 30B sin entrenar sobre toda la secuencia, reduciendo el cómputo de supervisión al porcentaje de tokens marcados.
- Reproducibilidad de runs internos: el repositorio incluye `MANIFEST.md5` con todos los archivos, útil para verificar la integridad de los pesos en configuraciones de laboratorio.
- Análisis de estabilidad de tokens no supervisados: comparar, con el ancla `w = 1`, qué posiciones derivan más respecto al modelo inicial y cuantificar la contribución de la KL de 0.001.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni ninguna otra métrica, y el autor no incluye resultados de validación (el run tenía validación cada 10 pasos, ×2, pero sus valores no se publican).

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 16.4 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica, unas 20-24 GB en tarjetas de 24 GB con contexto moderado.
- GPU recomendadas para bf16: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumidor, RTX 4090 24 GB o RTX 3090 24 GB con contexto limitado.
- Cuantización: no se publican versiones GGUF ni AWQ/GPTQ; sería necesario convertir y cuantizar manualmente el checkpoint safetensors para reducir VRAM.
- Opciones de despliegue: vLLM, TGI o llama.cpp (si se convierte a GGUF), además de `transformers` con PyTorch para cargas puntuales en investigación.
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este checkpoint.
- Para entrenar o continuar la destilación al estilo del run original se documentan 2 tarjetas de estudiante y un servidor de profesor accesible por API (`http://afd_teacher_g1:8011/v1`), además de los requisitos propios del profesor de 30B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s30 | 8.190.735.360 | No disponible (muestreo a 32.768 tokens) | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| mseo3/klear8b-planswap-rl-v12-s40 (modelo inicial) | No disponible en la documentación | No disponible | No disponible | No disponible | Hugging Face |
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33 (profesor) | Prefijo "30b" y "a3b" indican MoE de ~30B totales y ~3B activos | No disponible | No disponible | No disponible | Hugging Face |
| Modelos Qwen3 de 8B de la serie oficial | ~8B | No disponible en esta ficha | No disponible en la documentación proporcionada | No disponible | Hugging Face |

Solo se dispone de los identificadores y metadatos listados; no hay datos comparativos de rendimiento, contexto ni licencia que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial; hay que consultar al autor antes de desplegarlo.
- Idiomas no documentados, por lo que no se garantiza un comportamiento multilingüe correcto.
- Es un checkpoint intermedio (paso 30 de 60), no un modelo final ni validado; es previsible que su calidad en tareas abiertas sea inferior a la del modelo al que destila.
- Riesgo de alucinación: no hay evaluación publicada que lo mida.
- Solo se supervisó el ~2 % de los tokens, así que el resto del comportamiento depende del anclaje al modelo inicial (`w = 1`) y de la KL de 0.001; la calidad puede ser muy sensible al prompt de planificación heredado de la familia Qwen3.
- El formato requiere marcadores específicos (`<|/plan|>` y línea de plan dentro del razonamiento); sin la plantilla de chat adecuada los resultados pueden degradarse.
- El repositorio pesa 16.4 GB y no incluye cuantizaciones, lo que dificulta el despliegue en hardware modesto.
- Cero descargas y cero likes: no hay señales de validación comunitaria ni de uso en producción.
- Los metadatos del Hub no incluyen pipeline ni idiomas, por lo que cualquier integración debe verificarse manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s30
- Modelo inicial: `mseo3/klear8b-planswap-rl-v12-s40` (identificador citado en la model card; no se proporciona URL)
- Profesor de destilación: `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33` (identificador citado en la model card; no se proporciona URL)
- Resultado de búsqueda web no relacionado con el modelo (ZK-Rollups): https://www.okx.com/learn/ethereum/zk-rollups-explained (descartado por no ser relevante)
