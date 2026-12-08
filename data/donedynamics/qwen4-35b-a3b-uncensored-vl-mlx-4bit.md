# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con ablación de rechazos (refusal-ablated) del Qwen/Qwen4-35B-A3B original de Alibaba. El modelo conserva la arquitectura MoE de Qwen4 con 35B parámetros totales y 3B activos por token, junto con la torre de visión, y está empaquetado específicamente para Apple Silicon mediante la librería MLX. Su relevancia radica en que ofrece inferencia local en hardware de Apple con una ventana de contexto de 1.048.576 tokens, manteniendo la capacidad multimodal imagen-texto.

El trabajo del autor no se limita a cuantizar: mide la tasa de rechazo a cada precisión y documenta una receta de cuantización mixta que preserva los módulos sensibles (mezcladores de hiperconexión, embeddings, lm_head y torre de visión) en mayor precisión para evitar la degradación de perplejidad. El resultado es un artefacto de 36,6 GB que corre a 61 tok/s en un M3 Ultra con 39,2 GB de memoria pico a 16K de contexto.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text. El modelo está pensado para desarrolladores que necesitan un modelo multimodal sin restricciones de contenido en Mac con memoria unificada grande, y que aceptan la dependencia de una rama no fusionada de mlx-lm para cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión |
| Parametros totales | 55.964.571.376 (~56B según safetensors; el autor declara 35B nominales) |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4-bit mixto (4,5 bits/peso de media): grupo 32 en la mayoría de módulos, bf16 en mezcladores de hiperconexión y torre de visión, 8-bit en embeddings y lm_head. Existen builds 6-bit, 8-bit y bf16 en el mismo espacio de nombres |
| Idiomas soportados | no disponible (la model card no enumera idiomas; las pruebas de sanidad incluyen turco y ruso, lo que sugiere cobertura multilingüe amplia) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (4-bit), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros nominales y 3B activos por token, según declara el autor. La arquitectura interna se identifica como qwen4_moe e incorpora cuatro flujos residuales combinados mediante mezcladores de hiperconexión, un detalle poco habitual que resulta crítico para la cuantización: el autor documenta que estos módulos, aunque pequeños, concentran gran parte del daño de perplejidad cuando se cuantizan a 4 bits uniformes. La torre de visión se conserva íntegra en bf16 porque la primera build VL en 4 bits la había cuantizado y el modelo malinterpretaba formas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original Qwen4-35B-A3B. La edición Uncensored aplica una ablación de rechazos sobre el modelo base, pero la model card no detalla la metodología exacta de esa edición. La innovación técnica documentada por el autor de esta conversión es la receta de cuantización mixta: mantiene los mezcladores de hiperconexión en bf16, sube embeddings y lm_head a 8 bits y usa grupo 32 en el resto, lo que reduce la perplejidad de 11,945 (4-bit uniforme con grupo 64) a 8,926, prácticamente el valor bf16 de 8,913.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (im_start/im_end).
- Razonamiento con modo thinking activado por defecto en la plantilla de chat; se desactiva con enable_thinking=False.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión funcional; el autor verifica detección de formas geométricas y lectura de texto en una imagen sintética 640×480 (4/4 aciertos).
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Capacidades multilingües: las pruebas de sanidad incluyen prompts en turco y ruso, con resultados correctos.
- Generación de código y JSON: verificada en las pruebas de sanidad del autor (6/6).
- Aritmética básica: verificada en las pruebas de sanidad.
- Modelo sin rechazos (uncensored/abliterated): no aplica filtros de rechazo aprendidos, lo que permite respuestas a prompts que el modelo base declinaría.
- No se documenta soporte explícito de tool calling ni function calling en la model card.
- No se documenta soporte de audio.

## Casos de uso

- Asistente local en Mac Studio con memoria unificada grande: el modelo cabe en 39,2 GB de memoria pico a 16K de contexto y decodifica a 61 tok/s en M3 Ultra, lo que permite un asistente conversacional multimodal completamente local sin dependencia de la nube.
- Análisis de documentos extensos: con 1M de tokens de contexto se pueden ingerir informes, libros o expedientes completos y hacer preguntas sobre ellos en una sola pasada, sin fragmentación ni recuperación externa.
- Procesamiento de imágenes en flujo local: descripción de capturas, extracción de texto de imágenes y verificación visual de contenido, útil en entornos con requisitos de privacidad donde no se pueden enviar imágenes a APIs externas.
- Investigación sobre alineación y seguridad: al ser una edición con ablación de rechazos, sirve para estudiar el comportamiento del modelo ante prompts dañinos y comparar tasas de rechazo entre precisiones (el autor mide la retención de la ablación a 4, 6, 8 bits y bf16).
- Generación de código y JSON en pipelines locales: las pruebas de sanidad confirman salida correcta en código y JSON, lo que permite integrarlo en herramientas de desarrollo que corren en Apple Silicon.
- Experimentación multilingüe: con contexto largo y capacidades verificadas en turco y ruso, es adecuado para tareas de traducción, resumen o análisis de textos en varios idiomas sin salir del equipo local.
- Prototipado de aplicaciones multimodales en MLX: al ser una build MLX nativa, sirve para desarrollar y probar aplicaciones Swift/Python sobre el stack de Apple sin conversiones intermedias.

## Benchmarks y rendimiento

El autor publica mediciones propias de rendimiento y perplejidad en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La perplejidad de referencia bf16 de esta familia es 9,035 ± 0,153, por lo que las diferencias inferiores a un error estándar se consideran ruido. La receta de cuantización mixta reduce la perplejidad de 11,945 (4-bit uniforme grupo 64) a 8,926 (receta enviada), frente a 8,913 del modelo original bf16 medido con la misma muestra. El autor advierte que son ejecuciones únicas en una sola máquina y deben tomarse como guía, no como suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 39,2 GB de memoria pico a 16K de contexto en la build 4-bit; el peso en disco es de 36,6 GB.
- Hardware de referencia: Apple M3 Ultra con 512 GB de memoria unificada (Mac Studio). No se documentan pruebas en otras GPU.
- No cabe en GPU de consumo con 24 GB (RTX 4090) ni en Mac con 32 GB de memoria unificada; requiere al menos 48 GB de memoria unificada para margen operativo.
- Opciones de despliegue: mlx-lm con la rama qwen4-moe-vision (PR ml-explore/mlx-lm#2141, aún no fusionada). Es necesario instalar desde el commit jundot/mlx-lm@9e1accb y pasar trust_remote_code por el tokenizador remoto. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 61,0 tok/s de decodificación y 2604,7 tok/s de prefill a 16K en M3 Ultra. A 16K de contexto la decodificación baja a 54,9 tok/s.
- Alternativas de precisión: builds 6-bit (46,1 GB, 53,5 tok/s), 8-bit (59,9 GB, 52,2 tok/s) y bf16 (112,0 GB, 46,9 tok/s) disponibles en el mismo espacio de nombres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit (este) | ~56B totales, 3B activos | 1.048.576 | apache-2.0 | MLX 4-bit | Solo Apple Silicon; requiere rama mlx-lm no fusionada |
| Qwen4-35B-A3B-Uncensored-VL-MLX-6bit | ~56B totales, 3B activos | 1.048.576 | apache-2.0 | MLX 6-bit | Misma familia, 46,1 GB, perplejidad 9,033 |
| Qwen4-35B-A3B-Uncensored-VL-MLX-8bit | ~56B totales, 3B activos | 1.048.576 | apache-2.0 | MLX 8-bit | Misma familia, 59,9 GB, perplejidad 8,993 |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 | ~56B totales, 3B activos | 1.048.576 | apache-2.0 | MLX bf16 | Referencia de calidad, 112,0 GB, 46,9 tok/s |

No se dispone en la información proporcionada de datos sobre modelos comparables de otros autores (por ejemplo, cuantizaciones GGUF del mismo modelo base o alternativas MoE multimodales de tamaño similar), por lo que la comparativa se limita a las builds de la misma familia.

## Limitaciones y advertencias

- Dependencia de una rama no fusionada: mlx-lm 0.32.2 no reconoce la arquitectura qwen4_moe; hay que instalar desde un commit concreto del PR ml-explore/mlx-lm#2141. Esto puede romper la reproducibilidad y no es apto para producción sin fijar versiones.
- Exclusivo de Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA ni AMD; no hay builds GGUF, vLLM ni TGI en la información disponible.
- Modelo sin rechazos: la ablación elimina los filtros de rechazo aprendidos, lo que implica riesgo de generar contenido dañino, ilegal o inseguro sin advertencia. No es adecuado para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; como todo modelo generativo, puede producir afirmaciones falsas con apariencia de certeza.
- Modo thinking activado por defecto: con max_tokens bajo la respuesta puede contener solo razonamiento y ningún resultado; hay que pasar enable_thinking=False para respuestas directas.
- Tokenizador con código remoto: requiere trust_remote_code, lo que implica ejecutar código del repositorio; conviene auditar antes de usarlo en entornos sensibles.
- Idiomas no documentados formalmente: la model card no enumera idiomas soportados; las pruebas de sanidad cubren turco y ruso, pero no hay garantía de cobertura para otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la edición Uncensored pueden tener condiciones adicionales no reflejadas en esta conversión; conviene verificar la licencia de OpenUncensored/Qwen4-35B-A3B-Uncensored y de Qwen/Qwen4-35B-A3B.
- Mediciones de rendimiento de una sola ejecución en una sola máquina: el propio autor advierte que son una guía y no una suite de benchmarks.
- Sin soporte documentado de tool calling ni function calling: no se debe asumir su disponibilidad en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030)
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Harness y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
