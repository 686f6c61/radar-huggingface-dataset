# jongstra/Qwen4-35B-A3B-Uncensored-Sparkle-AD-6bit-mtp-kapitsa

## Resumen

Este repositorio es un empaquetado derivado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4, orientado a generación de texto e imagen-a-texto. Lo publica el usuario jongstra y combina tres linajes: la base original de Qwen, la versión "uncensored" (con el comportamiento de rechazo editado mediante abliteration) de AtomicChat en formato MLX de 6 bits, y la LoRA Kvark-Sparkle 2.1 de Egzakta, que reduce el gasto de tokens de razonamiento. El resultado se reempaqueta para el motor Kapitsa en Apple Silicon e incorpora la cabeza MTP de Qwen para decodificación especulativa.

El interés práctico del artefacto es doble. Por un lado, demuestra un flujo de fusión de LoRA sobre pesos ya cuantizados (no en BF16), con una contabilidad tensor a tensor de qué módulos cambian y cuánto ruido de redondeo introducen. Por otro, ofrece una receta reproducible para ejecutar un MoE de ~57 000 millones de parámetros totales en un Mac Studio de 64 GB, con velocidades medidas de 75,7 tok/s en prosa y 92,5 tok/s en código.

No es un modelo nuevo entrenado desde cero ni un checkpoint oficial de Qwen: es un derivado de derivados, con licencia Apache-2.0 pero sin evaluación independiente de la edición de rechazos ni de las capacidades de visión o agénticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP para decodificación especulativa |
| Parametros totales | 56 823 261 843 (~56,8 B) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3 B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (AD-6bit, formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, cuantización de 6 bits) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos. Sobre esa base, AtomicChat aplicó una edición de abliteration para eliminar el comportamiento de rechazo, y el autor de este repo fusionó la LoRA Sparkle 2.1, cuyo objetivo declarado es reducir el número de tokens de pensamiento manteniendo la precisión. La cabeza MTP (multi-token prediction) es la de Qwen del 4 de diciembre de 2026 y no fue modificada por la LoRA.

La innovación técnica documentada con más detalle es el procedimiento de fusión. Como los pesos BF16 originales del pack cuantizado no están publicados, la LoRA se fusionó módulo a módulo: en 74 de los 106 módulos afectados (q/k/v_proj, in_proj_qkv, in_proj_z) se calculó W + 2·B·A desde la copia BF16 exacta y se redondeó una sola vez a la rejilla de 8 bits del pack; en los 32 módulos restantes (o_proj, out_proj), que llevan la edición de rechazo de AtomicChat sin versión BF16 publicada, el delta se sumó directamente a los valores cuantizados. Solo esos 106 tensores de código difieren del repack sin LoRA; escalas, sesgos y los otros 3071 tensores son idénticos byte a byte. El cambio de la LoRA es pequeño (0,89 % de la norma de un peso de media, aproximadamente medio paso de 8 bits), por lo que llega con ruido de redondeo comparable al error de cuantización ordinario.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la base Qwen4-35B-A3B.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento activado por defecto (esfuerzo `high`).
- Generación de código, con soporte para problemas de competición y tareas de nivel difícil (evaluado en TACO medium-hard y LiveCodeBench hard).
- Entrada de imagen (pipeline image-text-to-text); el autor indica que la carga con imágenes está verificada, pero la calidad de la entrada visual no se comprobó.
- Tool calling / function calling: se verificó una llamada a herramienta cuyo resultado se usa en el turno siguiente.
- Decodificación especulativa mediante cabeza MTP, con aceptación de ~2,0 tokens por ciclo en prosa y ~2,5 en código.
- Modo de pensamiento desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Comportamiento sin rechazos (abliteration de AtomicChat), no evaluado ni verificado en este repo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo resuelve problemas de programación de dificultad media-alta con un consumo de tokens de salida reducido (18 % menos que el repack sin LoRA en la prueba del autor), lo que abarata iteraciones largas en un Mac Studio.
- Razonamiento con presupuesto de tokens ajustado: la LoRA Sparkle está pensada para gastar menos tokens de pensamiento; encaja en pipelines donde el coste por consulta o la latencia importan más que el máximo absoluto de precisión.
- Despliegue en hardware de consumo de gama alta: con 29,7 GB de pesos y 32 GB asignados en cuatro slots, cabe en un equipo de 64 GB de memoria unificada, lo que permite servir el modelo sin GPU dedicada.
- Prototipado de agentes con herramientas: el soporte verificado de tool calling y el uso del resultado en el turno siguiente permite construir bucles de agente simples, con la advertencia de posibles bucles de edición.
- Investigación sobre fusión de LoRA en pesos cuantizados: el repo incluye `sparkle_merge_report.json` y `CHANGES.md` con el desglose por módulo, útil como referencia metodológica para quien necesite repetir el procedimiento.
- Evaluación de ediciones de rechazo: sirve para estudiar el efecto de la abliteration sobre el comportamiento del modelo, aunque el propio autor advierte que esa edición no se evaluó aquí.
- Tareas imagen-a-texto en local: el pipeline declarado admite entrada de imagen, aunque la calidad no está verificada en esta build.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac Studio M2 Ultra (GPU de 60 núcleos, 64 GB) con Kapitsa 0.2.45, comparando esta build con el mismo repack sin la LoRA ("base").

| Metrica | Este modelo | Base |
|---|---:|---:|
| Velocidad en prosa (tok/s) | 75,7 | 75,0 |
| Velocidad en código (tok/s) | 92,5 | 90,3 |
| TACO medium-hard (25 problemas) | 15 | 12 |
| LiveCodeBench hard (12 problemas) | 7 | 4 |
| Problemas resueltos de 37 | 22 | 16 |
| Tokens de salida, 37 problemas | 516 530 | 632 076 |
| Respuestas cortadas por límite de tokens | 8 | 13 |
| Tokens medianos por problema | 10 810 | 13 875 |

Condiciones: `--slots 1`, generaciones de 700 tokens, temperatura 0,3, pensamiento desactivado, mediana de tres para velocidad; para código, un intento por problema, esfuerzo `high`, temperatura 0,6, top-p 0,95, top-k 20 y máximo de 32 768 tokens de salida incluyendo pensamiento.

El autor señala que la diferencia de precisión no es significativa con 37 problemas (10 resueltos solo por este modelo, 4 solo por la base; McNemar exacto p = 0,18) y que parte de la ventaja proviene de que la base agota el límite de tokens más a menudo. La lectura correcta es "no peor", no "mejor". La model card de Sparkle reporta, sobre el modelo base en BF16, 78,6 % frente a 78,4 % de precisión en 1632 problemas con un 32 % menos de tokens de pensamiento.

## Requisitos de hardware

- VRAM/memoria estimada: 29,7 GB de pesos, 32 GB asignados con cuatro slots y una tabla de n-gramas de 16,6 GB mapeada desde el SSD; en total, un equipo de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con 64 GB (probado en Mac Studio M2 Ultra, GPU de 60 núcleos). No hay datos para GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 64 GB; no se documenta su comportamiento en RTX 4090 u otras GPU discretas.
- Opciones de despliegue: motor Kapitsa 0.2.45 (versiones anteriores no probadas), con descarga vía `hf download` y arranque con `kapitsa serve --model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato MLX de 6 bits limita el despliegue a este ecosistema.
- Latencia y throughput: 75,7 tok/s en prosa y 92,5 tok/s en código con un solo slot; aceptación de la cabeza MTP de ~2,0 tokens por ciclo en prosa y ~2,5 en código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Este modelo (jongstra, Sparkle AD-6bit MTP) | ~56,8 B totales | no disponible | Apache-2.0 | MLX 6 bits, Kapitsa | Sin rechazos, LoRA de eficiencia de pensamiento, MTP |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit | no disponible | no disponible | Apache-2.0 (heredada) | MLX 6 bits | Base directa; sin LoRA Sparkle; edición de rechazo de 5 de diciembre |
| Qwen/Qwen4-35B-A3B | ~35 B (según nombre) | no disponible | Apache-2.0 | BF16 y derivados | Modelo original con rechazos; referencia de comportamiento |
| Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA | LoRA sobre 35B-A3B | no disponible | Apache-2.0 | LoRA | Solo el adaptador; reporta 78,6 % vs 78,4 % con 32 % menos tokens de pensamiento en BF16 |

No se dispone de datos de benchmarks comparables frente a otros modelos de la misma categoría (por ejemplo, otros MoE de ~30-60 B) en la información proporcionada.

## Limitaciones y advertencias

- La edición de rechazo (abliteration) no fue evaluada ni reverificada en este repo; el propio autor declara que el modelo responde a peticiones que Qwen4-35B-A3B original rechaza y que el uso es responsabilidad del usuario.
- La fusión de la LoRA sobre pesos cuantizados introduce ruido de redondeo comparable al error de cuantización de 8 bits; el delta medio es de 0,89 % de la norma del peso.
- La model card de Sparkle advierte de que el modelo puede quedarse atascado en un bucle de edición en uso agéntico.
- La cabeza MTP es la de Qwen del 4 de diciembre de 2026, no las publicadas el 7 y 8 de diciembre; la LoRA no la toca.
- La edición de rechazo corresponde a la release MLX AD-6bit de AtomicChat del 5 de diciembre, que el autor original ya ha sustituido.
- No se comprobaron la entrada de imagen, el uso agéntico ni nada relacionado con la edición de rechazo.
- El despliegue está atado a Kapitsa 0.2.45 y a Apple Silicon con 64 GB; no hay soporte documentado para otros motores ni GPU discretas.
- La diferencia de precisión medida (22 frente a 16 sobre 37 problemas) no es estadísticamente significativa.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de los modelos base y de la LoRA deben respetarse por separado (ver `NOTICE`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jongstra/Qwen4-35B-A3B-Uncensored-Sparkle-AD-6bit-mtp-kapitsa
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release uncensored de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit
- LoRA Sparkle 2.1 de Egzakta: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- Motor Kapitsa: https://github.com/nace-ai/kapitsa
- Dentro del repo: `SOURCE_MODEL_CARD.md`, `SPARKLE_MODEL_CARD.md`, `sparkle_merge_report.json`, `CHANGES.md`, `NOTICE`
