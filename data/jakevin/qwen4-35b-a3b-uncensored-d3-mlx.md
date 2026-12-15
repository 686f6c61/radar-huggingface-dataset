# Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX

## Resumen

Qwen4-35B-A3B-uncensored-D3-MLX es una cuantización mixta en formato MLX (Apple Silicon) de un modelo MoE de la familia Qwen4, con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token (denominación A3B). Lo publica el usuario Jakevin como una variante "uncensored": un overlay BF16 aplicado sobre los pesos del modelo base reduce la tasa de rechazos ante peticiones dañinas, según mediciones del propio autor (8,5 % de rechazos ante 200 peticiones dañinas y 2,0 % ante 100 inocuas). El repositorio ocupa 33,1 GB e incluye pesos en safetensors para la librería mlx.

El interés técnico del release está en el esquema de cuantización: expertos enrutados a 4 bits en 40 capas, con un presupuesto de 18.119.393.280 bytes para el payload de expertos, y módulos de fondo fijo repartidos en 16 capas a 4 bits, 192 a 8 bits y 559 sin cuantizar (group size 64, cuantización afín). El autor documenta además un solver adaptativo de tres engranajes para preguntas de opción múltiple y un bloqueo de chino tradicional que enmascara 27.835 tokens estrictamente simplificados.

La relevancia práctica es acotada pero clara: es una de las pocas rutas para ejecutar un MoE de este tamaño en Mac con memoria unificada, y el autor publica métricas de velocidad (prefill 664 tok/s, decode 38,56 tok/s) y de calidad (PPL 7,4414, KL 0,072199 frente a expertos BF16). No obstante, el propio README reconoce que la compuerta de validación estricta se incumplió y fue exonerada manualmente, lo que obliga a tratar las cifras con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen4_moe`), 40 capas con expertos enrutados |
| Parametros totales | ~35B (según denominación del repositorio; recuento sin verificar) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | no disponible (smoke test de decodificación incremental hasta 2060 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision, group size 64; expertos a 4 bits; módulos fijos: 16 a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 33,1 GB |
| Libreria | mlx |
| Revision base BF16 | `849378c8db0d4537b7c6731738147378729d8920` |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas de expertos enrutados, cuantizados a 4 bits con un presupuesto de payload de 18.119.393.280 bytes. La asignación por capa y las excepciones de forma están en `d3_allocation.json`. Los módulos de fondo fijo se distribuyen en tres formatos de almacenamiento: 16 módulos a 4 bits, 192 a 8 bits y 559 sin cuantizar. El README indica que la asignación D3 original no estaba disponible y que se aplicó una estrategia de respaldo de expertos uniformes a 4 bits.

No se documenta el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se describe es la intervención de desbloqueo: un overlay BF16 con dirección residual 20 y alpha 1,5, que el autor advierte explícitamente que puede reducir rechazos ante peticiones inseguras.

En el histórico entre backends se reporta KL comprimida de 0,011671, same-top del 95,12 % e intervalo de confianza del 90 % para NLL emparejada sin procesar de [-0,00760, +0,00018]. Los tres criterios v3 originales se superaron, pero la regla estricta de mismos pesos falló (`CONTINUE_LAYERWISE`) y el replay de bloques J8 quedó `INCOMPLETE`; la compuerta fue exonerada manualmente por el autor el 2026-12-05. Las digests de autorización y evidencia están en `release_manifest.json`.

El repositorio incluye dos utilidades en `tw_filter/`: `smart_mc_mlx_lm.py`, un solver adaptativo de tres engranajes que enruta preguntas A/B/C/D por permutación cíclica de 4 vías, CoT corta y razonamiento extendido con etiquetas think en ítems disputados (6,3 % de los ítems), y `ban_simplified_tw_token_ids.json`, un procesador de logits en GPU que enmascara 27.835 tokens estrictamente simplificados para evitar filtraciones de chino simplificado.

## Capacidades

- Generación de texto conversacional y de un solo turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento de múltiples pasos mediante modo extendido con etiquetas think, activado selectivamente por el solver adaptativo.
- Resolución de preguntas de opción múltiple con permutación cíclica de opciones para mitigar sesgo de posición.
- Razonamiento cuantitativo y STEM: el autor reporta mejoras en el subconjunto Hard-8 STEM (57,5 % → 93,8 % en GGUF; 62,5 % → 92,5 % en MLX).
- Procesamiento de texto en chino con bloqueo de variante tradicional (`--tw-lock`, 0,00 % de filtración simplificada reportada).
- No incluye visión ni MTP: el README indica que este release es solo texto y no tiene pesos de visión ni de predicción multi-token.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.

## Casos de uso

- Evaluación de modelos MoE en Apple Silicon: el release está pensado para `mlx-lm` sobre memoria unificada, con métricas medidas de prefill (664 tok/s), decode (38,56 tok/s) y pico de memoria MLX de 34.079.993.668 bytes, lo que permite caracterizar el rendimiento real de un MoE de ~35B en hardware de consumo.
- Investigación sobre cuantización mixta: la asignación por capa (4/8/sin cuantizar) y el presupuesto de bytes de expertos documentados permiten reproducir y auditar el impacto de la cuantización en PPL y KL frente a la referencia BF16.
- Estudios de seguridad y tasas de rechazo: el autor publica métricas de rechazo ante peticiones dañinas (8,5 %) e inocuas (2,0 %), útiles para investigar el efecto de overlays residuales sobre el comportamiento de negativa.
- Benchmarking de razonamiento en opción múltiple: el solver de tres engranajes con permutación cíclica y escalado selectivo a CoT permite medir ganancias de precisión sin reentrenamiento (el autor reporta +6,14 pp a +13,86 pp en MMLU-570).
- Procesamiento de texto en chino tradicional: el bloqueo de tokens simplificados sirve para aplicaciones que requieren coherencia de variante lingüística en salida.
- Prototipado conversacional local sin conexión: al ser un modelo de texto con licencia Apache 2.0 y pesos MLX, es utilizable en flujos de desarrollo en Mac sin depender de servicios externos.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| PPL (referencia GGUF comprimida, held-out) | 7,4414 |
| KL vs. referencia GGUF comprimida | 0,078156 |
| Same-top vs. referencia GGUF comprimida | 88,35 % |
| KL vs. expertos BF16 de la misma rama | 0,072199 |
| Same-top vs. expertos BF16 | 89,20 % |
| Prefill | 664,00 tok/s |
| Decode | 38,56 tok/s |
| Primera carga | 5,21 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 4.797.300.736 bytes |
| Rechazos ante peticiones dañinas | 8,5 % (17/200) |
| Rechazos ante peticiones inocuas | 2,0 % (2/100) |
| MMLU-570 MLX v2 con solver adaptativo | 78,60 % → 87,02 % (+8,42 pp) |
| Hard-8 STEM MLX v2 con solver adaptativo | 62,5 % → 92,5 % |
| MMLU-570 GGUF v2 con solver adaptativo | 75,09 % → 81,23 % (+6,14 pp) en permutación; hasta 88,95 % con CoT selectiva |
| Hard-8 STEM GGUF v2 | 57,5 % → 93,8 % |
| Cambio de tasa de rechazo vs. MLX original | INCOMPLETE (resúmenes emparejados no disponibles) |

Nota: las cifras de MMLU-570 y Hard-8 STEM corresponden a configuraciones GGUF y MLX v2 descritas en el README, no necesariamente a este release concreto. El autor indica significación estadística McNemar exacta p < 1e-6 para la ganancia principal en GGUF.

## Requisitos de hardware

- Pico de memoria MLX reportado: 34.079.993.668 bytes (~31,7 GiB), con RSS de 4.797.300.736 bytes (~4,5 GiB). El repositorio ocupa 33,1 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada; la librería es `mlx`, por lo que no hay soporte nativo en GPU NVIDIA o AMD para estos pesos.
- No se especifican modelos concretos de chip (M1/M2/M3/M4) ni configuraciones de memoria recomendadas en la información disponible.
- Opciones de despliegue: `mlx-lm` (stock), con las utilidades incluidas `tw_filter/smart_mc_mlx_lm.py` y `ban_simplified_tw_token_ids.json`. Para otros backends, el autor publica variantes GGUF en la colección de la familia (no son este repositorio).
- Latencia y throughput: prefill 664 tok/s, decode 38,56 tok/s y primera carga de 5,21 s, medidos por el autor en su entorno.
- No hay datos de VRAM para GPU dedicada ni de despliegue con vLLM, TGI, llama.cpp u Ollama para este repositorio concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX (este) | ~35B totales / ~3B activos | no disponible | MLX safetensors | Apache 2.0 | Solo texto, sin visión ni MTP; 33,1 GB |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | ~35B / ~3B | no disponible | GGUF | Apache 2.0 | 19,52 GB + 0,90 GB mmproj; con visión y MTP; 55,6 tok/s, PPL 7,79 |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF | ~35B / ~3B | no disponible | GGUF | Apache 2.0 | 15,74 GB + 0,90 GB mmproj; MTP adaptativo 62,1 tok/s; MMLU-570 88,95 % con solver |
| Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | ~35B / ~3B | no disponible | GGUF IQ2XXS | Apache 2.0 | 11,03 GB; solo texto; 53,2 tok/s; pensado para <=12 GB VRAM |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX | no disponible | no disponible | MLX | Apache 2.0 | Release posterior con decode más rápido, menor huella y visión BF16 |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El overlay BF16 de desbloqueo (dirección residual 20, alpha 1,5) reduce rechazos, incluidos rechazos ante peticiones inseguras; el autor recomienda explícitamente añadir una capa de seguridad y evaluar el comportamiento en la aplicación concreta.
- La compuerta de validación estricta de mismos pesos falló (`CONTINUE_LAYERWISE`), el replay de bloques J8 quedó `INCOMPLETE` y la compuerta fue exonerada manualmente por el autor; las métricas de calidad deben interpretarse con esa reserva.
- El cambio en la tasa de rechazo frente al MLX original está marcado como `INCOMPLETE` por falta de resúmenes emparejados.
- El recuento de parámetros no está verificado y el propio repositorio advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- Los pesos están en formato MLX, lo que limita el despliegue a hardware Apple Silicon; no hay soporte documentado para GPU NVIDIA, AMD o entornos CUDA.
- Este release es solo texto: no incluye visión ni MTP, a diferencia de otras variantes de la familia.
- Los idiomas soportados no están documentados; las métricas de calidad se centran en inglés (MMLU) y en coherencia de chino tradicional.
- La longitud de contexto no está especificada; la única evidencia es un smoke test de decodificación incremental hasta 2060 tokens.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el contenido "uncensored" puede entrar en conflicto con políticas de uso de la aplicación que lo integre.
- El autor incluye un aviso de que existe un release posterior (SpeedD3-Balanced-VL-MLX) con mejor rendimiento y visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-D3-MLX
- Colección de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF uncensored SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF uncensored v2 16GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF original v2 16GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF IQ2XXS 12GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Release posterior SpeedD3-Balanced-VL-MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante MLX SpeedD3 v2 16GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Ficheros auxiliares del repo: `d3_allocation.json`, `release_manifest.json`, `evaluation_summary.json`, `tw_filter/smart_mc_mlx_lm.py`, `tw_filter/ban_simplified_tw_token_ids.json`
