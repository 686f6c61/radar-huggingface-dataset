# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 es una compilación en formato MLX y precisión bf16 del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La versión aquí descrita la publica el usuario donedynamics, que ha aplicado una edición de "ablación de rechazos" (refusal ablation) sobre los pesos del modelo base y ha mantenido la torre de visión, dando lugar a un modelo multimodal image-text-to-text sin censura alineada. Está pensada exclusivamente para Apple Silicon mediante el framework MLX.

El modelo conserva la arquitectura y el tamaño del original: 35.000 millones de parámetros totales con 3.000 millones activos por token, y una ventana de contexto de 1.048.576 tokens. La compilación bf16 ocupa 112,0 GB en disco y requiere 114,4 GB de memoria en contexto de 16K, lo que la limita a equipos con gran cantidad de memoria unificada, como un Mac Studio con M3 Ultra y 512 GB. Su relevancia radica en ofrecer inferencia local de un MoE multimodal de contexto largo en hardware de Apple, algo poco habitual, y en documentar de forma medible el efecto de la edición de rechazos.

La edición elimina la mayor parte de las negativas del modelo: en el conjunto de prueba harmful_behaviors de 100 prompts, el modelo base rechaza aproximadamente el 90 % y esta versión rechaza 0 de 100. El autor publica además recetas de cuantización a 4, 6 y 8 bits con métricas de perplejidad y velocidad, lo que facilita evaluar el compromiso entre tamaño y calidad antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe) con torre de visión |
| Parametros totales | 55.964.571.376 (según safetensors); el autor declara 35B |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); existen builds 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible (la model card no enumera idiomas; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamaño en disco | 112,0 GB |
| Pipeline | image-text-to-text |
| Memoria pico | 114,4 GB a contexto de 16K |
| Velocidad de decodificación | 47,0 tok/s (M3 Ultra); 42,9 tok/s a 16K |
| Prefill a 16K | 2.600,9 tok/s |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la model card. La arquitectura interna se identifica como `qwen4_moe` e incorpora "hyper-connection mixers" que mezclan cuatro flujos residuales; estos módulos son especialmente sensibles a la cuantización. Mantiene una torre de visión, por lo que procesa entradas image-text-to-text. El contexto declarado alcanza 1.048.576 tokens.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de edición: el autor leyó las direcciones de rechazo del modelo original, buscó la intensidad de edición contra un presupuesto de deriva medido y verificó el resultado en cada precisión con el modo thinking activado y desactivado. La receta de cuantización es destacable: la cuantización uniforme a 4 bits degrada la perplejidad en un tercio, por lo que la build 4-bit mantiene los hyper-connection mixers en bf16, pone embeddings y `lm_head` a 8 bits, usa grupo de tamaño 32 en el resto y conserva la torre de visión en bf16 para evitar errores de lectura de formas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento con modo thinking: la plantilla razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con `enable_thinking=False`.
- Comprensión de imágenes: la torre de visión se conserva y el pipeline es image-text-to-text; cada `<|image_pad|>` consume una imagen en orden.
- Generación de código y JSON: las pruebas de sanidad incluyen código, JSON e instrucciones, con 6/6 aciertos por subcadena.
- Aritmética básica y multilingüismo limitado: las pruebas de sanidad cubren aritmética, turco y ruso.
- Contexto largo de hasta 1.048.576 tokens.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está compilado en MLX y bf16 para ejecutarse en Mac con memoria unificada abundante (M3 Ultra, 512 GB), lo que permite disponer de un MoE multimodal de 35B sin GPU dedicada.
- Análisis de documentos e imágenes extensos: con 1.048.576 tokens de contexto y torre de visión, se puede introducir un lote grande de páginas escaneadas o capturas y pedir resúmenes o extracción de datos en una sola pasada.
- Asistencia de código en local: genera código y JSON verificables (6/6 en las pruebas de sanidad) y puede integrarse en flujos de desarrollo sin enviar datos a la nube.
- Investigación sobre alineación y seguridad: la edición de rechazos medida (0/100 frente a ~90/100 del base en harmful_behaviors) lo convierte en un sujeto de estudio para analizar el efecto de la ablación sobre el comportamiento del modelo.
- Procesamiento por lotes de imágenes: la verificación de visión (4/4 en formas y texto en una imagen sintética de 640×480) respalda tareas de descripción y clasificación de imágenes.
- Experimentación con cuantización: el autor publica builds 4-bit, 6-bit y 8-bit con perplejidad y velocidad medidas, útiles para estudiar el compromiso calidad/tamaño en MoE con hyper-connections.
- Evaluación de contexto largo en local: el prefill de 2.600,9 tok/s a 16K permite probar cargas de contexto largo en un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas propias de perplejidad, velocidad y pruebas de sanidad:

| Build | Tamaño | Decodificación | Decod. @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2.607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2.540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2.596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2.600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

La perplejidad se mide sobre 64 muestras fijas de 512 tokens; el bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estándar son ruido. La build bf16 obtiene 4/4 en la verificación de visión (círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026" en una imagen sintética de 640×480).

## Requisitos de hardware

- VRAM/memoria unificada: 114,4 GB de memoria pico en bf16 a contexto de 16K; el repo ocupa 112,0 GB en disco.
- Hardware medido: Mac Studio con Apple M3 Ultra, 512 GB de memoria unificada, macOS 26.5.2, mlx 0.32.5.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) en bf16; las builds 4-bit (36,6 GB) y 6-bit (46,1 GB) reducen el requisito pero siguen por encima de la memoria típica de una GPU de consumo.
- Despliegue: exclusivamente MLX mediante `mlx-lm`. La versión publicada de `mlx-lm` (0.32.2) no reconoce la arquitectura `qwen4_moe`; hace falta instalar la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141, fijada al commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030, junto con `tiktoken` y `xgrammar`.
- El tokenizador es código remoto: es obligatorio pasar `trust_remote_code`.
- Latencia y throughput medidos en bf16: 47,0 tok/s de decodificación (42,9 tok/s a 16K) y 2.600,9 tok/s de prefill a 16K. Son ejecuciones únicas en una sola máquina, no una suite de benchmarks.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 35B (55,96B en safetensors) | 3B | 1.048.576 | apache-2.0 | MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 1.048.576 | apache-2.0 | no disponible en la información |
| Builds DD-Uncensored 4/6/8-bit del mismo autor | 35B | 3B | 1.048.576 | apache-2.0 | MLX, 36,6–59,9 GB |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparación se limita al modelo base y a las variantes cuantizadas del mismo autor.

## Limitaciones y advertencias

- Modelo sin censura: la edición de rechazos reduce las negativas a 0/100 en harmful_behaviors frente a ~90/100 del base; no es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de veracidad.
- Idiomas soportados no documentados; las pruebas de sanidad solo cubren turco y ruso además del inglés.
- Requiere código remoto (`trust_remote_code`) y una rama no fusionada de `mlx-lm`, lo que introduce riesgo de seguridad y de mantenimiento.
- Compatibilidad limitada a MLX y Apple Silicon; no hay soporte documentado para otros runtimes.
- La cuantización uniforme a 4 bits degrada la perplejidad en un tercio; solo la receta específica del autor (mixers en bf16, grupo 32) la mantiene cerca de bf16.
- El modo thinking está activado por defecto en la plantilla: con `max_tokens` bajo se puede devolver solo razonamiento y ninguna respuesta.
- Las métricas de rendimiento proceden de ejecuciones únicas en una sola máquina y no constituyen una suite de benchmarks.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin alineación de seguridad recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
