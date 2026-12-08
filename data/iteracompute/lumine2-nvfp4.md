# IteraCompute/Lumine2-NVFP4

## Resumen

Lumine2-NVFP4 es una versión cuantizada en precisión mixta NVFP4 del modelo multimodal LumineResearch/Lumine2, publicada por IteraCompute. Se trata de un modelo de tipo image-text-to-text orientado a actuar como agente generalista en videojuegos de PC, capaz de procesar capturas de pantalla a 720p y emitir comandos de teclado y ratón en tiempo real. El modelo base es una implementación Qwen3_5ForConditionalGeneration con 9.653.104.368 parámetros totales, arquitectura híbrida que combina bloques de atención completa con capas Gated DeltaNet recurrentes.

La relevancia de esta ficha radica en el proceso de cuantización: reduce el peso de los pesos de 17,98 GiB en BF16 a 8,73 GiB, un 51,5% menos, lo que permite compartir GPU con juegos AAA exigentes o desplegar el agente en tarjetas de 16 GB. La cuantización se aplica únicamente a las 200 matrices lineales 2D del backbone lingüístico, mientras que el codificador de visión, las compuertas de estado recurrente, los embeddings, el lm_head y la cabeza de decodificación especulativa MTP permanecen en BF16 nativo.

El modelo soporta inglés y chino, se distribuye bajo licencia Apache 2.0 y está empaquetado en formato compressed-tensors W4A16 para su uso con vLLM en GPUs NVIDIA Blackwell (RTX 5090, RTX 5080, RTX PRO 6000, B200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3_5ForConditionalGeneration) con 32 bloques MLP, 24 capas Gated DeltaNet y 8 capas de atención completa; codificador de visión de 27 bloques |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (group_size=16) con escalas de bloque FP8-E4M3, esquema W4A16; tensores protegidos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2 shards; 9,4 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base Lumine2 emplea una arquitectura híbrida dentro de la familia Qwen3_5: 32 bloques MLP, 24 capas Gated DeltaNet con estado recurrente (que incluyen proyecciones in_proj_qkv, in_proj_z, out_proj, además de in_proj_a, in_proj_b, conv1d, A_log y dt_bias) y 8 capas de atención completa con proyecciones q/k/v/o. Incorpora un codificador de visión de 27 bloques con merger para el procesamiento de capturas de pantalla, un lm_head de 248.320 × 4.096 entradas y una cabeza de decodificación especulativa MTP (multi-token prediction) orientada a reducir la latencia por paso por debajo de 200 ms.

La variante NVFP4 cuantiza exclusivamente las 200 matrices lineales 2D pesadas del backbone lingüístico, con escalas globales compartidas alineadas con vLLM para los pares (gate_proj, up_proj), (q_proj, k_proj, v_proj) e (in_proj_qkv, in_proj_z). El resto de tensores críticos se mantienen byte a byte en BF16: el codificador visual completo, las compuertas de estado recurrente Gated DeltaNet, los embeddings, el lm_head y la cabeza MTP. El proceso se construyó desde el commit fijado 64536d015fde3c5b519b05b314ada4c64beb646f del modelo base, con scripts abiertos y verificación SHA256. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes (capturas de pantalla de juego) junto con texto para producir respuestas y decisiones.
- Control de teclado y ratón: emite comandos sobre 85 teclas y movimientos de ratón, con una frecuencia de control de 30 Hz según la model card.
- Procesamiento visual a 720p y 5 Hz de captura de pantalla, incluyendo lectura de HUD, minimapa, iconos, miras y marcadores de misión.
- Modo de pensamiento adaptativo con transiciones mediante etiquetas think y etiquetas de acción (thought_start y action_start).
- Memoria de sesión SASH: ventana inferior de 120 fotogramas y ventana superior de 15 episodios para mantener coherencia en sesiones de varias horas.
- Decodificación especulativa mediante cabeza MTP para reducir latencia por paso.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Agentes de juego en tiempo real: el modelo puede controlar un personaje en títulos AAA (Cyberpunk 2077, Spider-Man 2, Genshin Impact, World of Warcraft) procesando capturas a 720p y emitiendo entradas de teclado y ratón a 30 Hz, gracias a su baja huella de VRAM que permite co-residencia con el juego en la misma GPU.
- Investigación en agentes generalistas: sirve como banco de pruebas para estudiar planificación multi-paso, memoria a largo plazo y toma de decisiones visuales en entornos dinámicos, aprovechando las ventanas SASH de 120 fotogramas y 15 episodios.
- Automatización de pruebas de videojuegos: un pipeline de QA puede usar el agente para recorrer menús, validar HUD y detectar regresiones visuales de forma automatizada, con el codificador de visión en BF16 que preserva la legibilidad del texto en pantalla.
- Despliegue en estaciones de trabajo con GPU de 16 GB: la reducción a 8,73 GiB permite ejecutar el agente en RTX 5080, 5070 Ti o 4080, habilitando prototipado en hardware de consumo.
- Asistentes de accesibilidad y supervisión: el modelo puede describir el estado de una partida o entorno visual y sugerir acciones, útil en herramientas de asistencia o análisis de gameplay.
- Investigación en cuantización: al publicarse con scripts abiertos, métricas SQNR y sumas SHA256, sirve como referencia reproducible para evaluar el impacto de NVFP4 frente a MXFP4 en modelos multimodales.
- Evaluación comparativa de latencia: la cabeza MTP en BF16 permite medir el rendimiento de decodificación especulativa en escenarios de control en tiempo real con requisitos por debajo de 200 ms por paso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SQNR medio (matrices lineales cuantizadas) | 20,469 dB |
| RMSE aproximado | 9,47% |
| Tamaño de pesos BF16 (base) | 17,98 GiB (19,31 GB) |
| Tamaño de pesos NVFP4 (esta version) | 8,73 GiB (9,37 GB) |
| Reduccion de VRAM de pesos | -51,5% |
| Desglose: FP4 + escalas | 3,62 GiB |
| Desglose: tensores BF16 protegidos | 5,11 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: 8,73 GiB en NVFP4, frente a 17,98 GiB en BF16 del modelo base.
- GPU objetivo: NVIDIA Blackwell (RTX 5090, RTX 5080, RTX 5070 Ti, RTX PRO 6000, B200) para el kernel NVFP4A16 de vLLM.
- Cabe en GPUs de consumo de 16 GB (RTX 5080, 5070 Ti, 4080), lo que habilita despliegue en hardware no profesional.
- Para co-residencia con juegos AAA se recomienda una GPU de 24-32 GB (por ejemplo RTX 5090 o RTX PRO 6000).
- Despliegue principal mediante vLLM con el flag de cuantización NVFP4A16 (CompressedTensorsW4A4Fp4 con use_a16=True).
- Alternativa cross-architecture: la variante MXFP4 del mismo autor para Marlin W4A16 en Ampere/Hopper, W4A4 FlashInfer en Blackwell y ROCm.
- Latencia objetivo declarada: menos de 200 ms por paso gracias a la cabeza MTP en BF16; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | VRAM de pesos | Licencia |
|---|---|---|---|---|---|
| IteraCompute/Lumine2-NVFP4 | 9,65 B | no disponible | NVFP4 W4A16, compressed-tensors | 8,73 GiB | Apache 2.0 |
| LumineResearch/Lumine2 (base) | 9,65 B | no disponible | BF16, safetensors | 17,98 GiB | Apache 2.0 |
| IteraCompute/Lumine2-MXFP4 | 9,65 B | no disponible | MXFP4 (group_size=32, E8M0) | ~8,5 GiB | Apache 2.0 |

Las tres variantes comparten arquitectura y capacidades; difieren en el esquema de cuantización, la fidelidad de pesos y la compatibilidad de hardware. No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo entre ellas ni frente a modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse para videojuegos, puede presentar sesgos hacia títulos, géneros o interfaces concretas.
- Riesgo de alucinación: no evaluado en la model card; en entornos visuales la interpretación errónea de HUD o minimapa puede traducirse en acciones incorrectas.
- La cuantización NVFP4 introduce un error de pesos con RMSE aproximado del 9,47%; puede afectar a tareas sensibles a precisión fina pese a proteger visión, embeddings y lm_head en BF16.
- Cobertura lingüística limitada a inglés y chino; no se garantiza un comportamiento correcto en castellano.
- Compatibilidad de hardware restringida: el kernel NVFP4A16 está orientado a NVIDIA Blackwell; en arquitecturas anteriores debe usarse la variante MXFP4.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar despliegues con prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de los datasets originales no detallados.
- El uso como agente de control en juegos puede contravenir los términos de servicio de algunas plataformas o implicar riesgos de automatización no supervisada.
- No se documentan mecanismos de seguridad, filtrado de salidas ni evaluaciones de robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Lumine2-NVFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Variante MXFP4: https://huggingface.co/IteraCompute/Lumine2-MXFP4
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
