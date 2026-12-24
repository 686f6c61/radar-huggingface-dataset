# CerebralCoding/Muse-Glimmer-1.5-30B-Refract-HINT8

## Resumen

Muse-Glimmer-1.5-30B-Refract-HINT8 es un checkpoint cuantizado a 8 bits puros en formato `RFRT v1` del modelo multimodal Muse-Glimmer-1.5-30B, elaborado por el usuario CerebralCoding a partir de los pesos oficiales BF16 de meta-models. El modelo combina un backbone de alrededor de 29,6B de parámetros con un codificador visual ViT-G/14 de 50 capas (1,8B) y un borrador de decodificación especulativa DFlash-2 de 5 capas (2,8B), todo empaquetado en un único archivo de 30,42 GiB.

Su propósito es ejecutar inferencia multimodal (texto e imagen) sobre Apple Silicon con el motor Refract, escrito en Zig y Metal 4, sin dependencias de Python, PyTorch, MLX ni llama.cpp. La cuantización emplea transformadas de Walsh-Hadamard de 256 puntos y pesos int8 con escalado simétrico por canal (esquema HINT8-PC), lo que permite kernels W8A8 nativos en los Neural Accelerators del M5. Declara soporte para contextos de hasta 1M de tokens mediante cuantización de KV, además de visión, tool calling y batching continuo.

La relevancia actual reside en que es una pre-release experimental (Refract 0.5.9) orientada a desarrolladores que quieran evaluar inferencia local de gran escala en Mac con memoria unificada de 48-64 GiB, aunque el propio autor advierte de que el formato, las CLI y las APIs no son estables ni aptas para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador visual ViT-G/14 (50 capas) y borrador DFlash-2 bloque-difusión (5 capas); inferencia sobre Metal 4 (Zig) |
| Parametros totales | ~29,6B en el modelo principal; ~1,8B en el vision encoder; ~2,8B en el drafter DFlash-2 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurable con `--max-context`); verificado hasta 73,8K con KV `Q4-G32` |
| Tipos de cuantizacion | Pesos HINT8-PC (int8 simétrico por canal con FWHT-256 y escala FP32); KV cache `q4`, `i8` o `f32` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `RFRT v1` (archivo único `.rfrt` de 30,42 GiB, 2.289 tensores) |

## Arquitectura y entrenamiento

El checkpoint parte de los pesos BF16 oficiales de meta-models/Muse-Glimmer-1.5-30B y de su variante assistant. Sobre el backbone multimodal se ha aplicado una cuantización pura a 8 bits denominada HINT8-PC: transformada de Walsh-Hadamard firmada de 256 puntos con matriz diagonal dependiente de semilla (`H_256 · D(seed)`) y cuantización int8 simétrica con escalas FP32 por canal. El vision encoder ViT-G/14 (50 capas) también está cuantizado al mismo esquema, con 1.112 tensores dedicados a visión y un total de 1.046 tensores de texto y 131 del drafter.

El motor de inferencia asociado, Refract, implementa kernels Metal 4 para Neural Accelerators Apple M5: GEMM `int8 × int8 → int32` (W8A8) con bloques `BK=128 SG=4` y `BK=64`, FlashAttention de prefill con tiles `BM=64×BN=64`, SDPA Split-K en modo `M=1`, FlashAttention de visión con cabeza `hd=96` y kernels fusionados para normalización residual, reducciones Split-K y aplicación de penalizaciones. Incorpora además decodificación especulativa DFlash-2 con ventana de vocabulario adaptativa en cuatro niveles, detección nativa de llamadas a herramientas mediante etiquetas XML `<atem:function_calls>`, batching continuo de 2 a 8 flujos concurrentes, caché de prefijo con rollback y aislación GuestScope. La carga en frío indicada por el autor es de aproximadamente 2,0-2,5 s en Apple M5 Max.

No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; el proceso de cuantización es responsabilidad del autor del checkpoint, no del modelo original.

## Capacidades

- Generación de texto multimodal: acepta entrada de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generación conversacional de múltiples turnos con contexto largo.
- Soporte de tool calling y function calling nativo mediante etiquetas XML, manteniendo activa la decodificación especulativa durante flujos de agentes.
- Decodificación especulativa con DFlash-2, también con muestreo estocástico (`T > 0`, `top_p`, `top_k`, `min_p`) y penalizaciones (`presence_penalty`, `frequency_penalty`, `repetition_penalty`).
- Batching continuo para servir entre 2 y 8 solicitudes concurrentes.
- Gestión de caché de prefijo con rollback en vivo y caché de ventana deslizante.
- Aislamiento de solicitudes *sidecar* mediante GuestScope.
- Contextos extensibles hasta 1M de tokens con cuantización de KV.
- Idiomas específicamente soportados: no disponibles.

## Casos de uso

- Análisis de documentos con imágenes en local: el modelo admite entrada de imagen y texto con ventanas de hasta 1M de tokens, lo que permite procesar informes extensos con gráficos en un Mac sin salida a la nube.
- Asistentes de desarrollo con tool calling: la detección nativa de `<atem:function_calls>` y la decodificación especulativa mantenida permiten integrar el modelo en flujos agénticos de edición de código y ejecución de herramientas dentro de un entorno local.
- Servicio de chat multiusuario en estaciones de trabajo Mac: con batching continuo de 2 a 8 flujos y 29,17 GiB de VRAM en contexto de 73,8K, se puede atender a varios usuarios concurrentes en un M5 Max de 64 GiB.
- Pipelines de visión por computador con descripción y razonamiento: el ViT-G/14 integrado permite tareas de descripción de imágenes, extracción de información de capturas y QA visual sin descargar modelos adicionales.
- Agentes autónomos con memoria larga: la caché de prefijo con rollback y la ventana de contexto de hasta 1M son adecuadas para agentes que reutilicen el mismo contexto entre pasos y requieran recuperar estados anteriores.
- Evaluación e investigación de cuantización: investigadores que analicen el impacto de W8A8 con Hadamard pueden usar este checkpoint como referencia experimental frente a los pesos BF16 originales.
- Despliegue de demostraciones aisladas: GuestScope permite servir solicitudes *sidecar* sin compartir estado, útil para bancos de pruebas y *sandboxes* de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de carga y memoria: 2,0-2,5 s de carga en frío en M5 Max, 31,05 GiB de pesos residentes en GPU, 32,31 GiB de pico con contexto de 32K y KV `i8`, y 29,17 GiB de VRAM con 73,8K de contexto activo y KV `Q4-G32`, con un sobrecoste de 2,39 ms de decodificación por KV. No se han facilitado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Memoria unificada mínima recomendada: 48 GiB; el autor recomienda Macs con Apple M5 para aprovechar los kernels NAX.
- Pesos residentes en GPU: 31,05 GiB; pico en contexto de 32K: 32,31 GiB con KV `i8` y visión + DFlash-2 activos.
- Contexto de 73,8K con KV `Q4-G32`: 29,17 GiB de VRAM y 2,39 ms adicionales por paso de decodificación.
- Contextos de 1M de tokens: configurables con `--kv-quant q4|i8|f32` y `--max-context 1048576`, sin cifras concretas de memoria reportadas para ese límite.
- Hardware certificado: Apple M5 Max sobre macOS 26.0+ arm64; no se indica soporte para GPU NVIDIA, AMD ni CPU genérica.
- Motores de despliegue: únicamente Refract (0.5.9-experimental); no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la carga en frío es de 2,0-2,5 s en M5 Max; no se reportan cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Refract-HINT8 (este) | ~29,6B + 1,8B visión + 2,8B drafter | hasta 1M | Apache 2.0 | RFRT v1 / Refract (Metal 4) | Mac Apple Silicon |
| meta-models/Muse-Glimmer-1.5-30B (BF16 original) | ~29,6B | no disponible en esta ficha | Apache 2.0 (según el checkpoint derivado) | safetensors (BF16) | Multiplataforma con frameworks habituales |
| meta-models/Muse-Glimmer-1.5-30B-assistant | ~2,8B (drafter) | no disponible | no disponible | no disponible | no disponible |
| Modelo alternativo equivalente en 8 bits para Mac | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no aporta referencias de otros modelos de 30B cuantizados a 8 bits para Apple Silicon, por lo que la comparativa con alternativas con nombre propio queda marcada como no disponible.

## Limitaciones y advertencias

- Pre-release experimental: Refract y el esquema `RFRT v1` están en desarrollo activo; según el propio autor no son aptos para producción y los binarios, flags y APIs pueden cambiar antes de la versión 1.0.
- Sin soporte fuera de Apple Silicon: los kernels dependen de Metal 4 y de los Neural Accelerators del Apple M5; no hay rutas de despliegue para NVIDIA, AMD ni CPU.
- Envases no estándar: el formato `.rfrt` no es compatible con ecosistemas comunes (vLLM, llama.cpp, Ollama, TGI), lo que limita su interoperabilidad.
- Idiomas soportados no documentados en esta información; no se garantiza calidad multilingüe.
- Sesgos y riesgo de alucinación no evaluados en la información proporcionada; cualquier despliegue real exige evaluaciones internas.
- Cuantización W8A8 aplicada sobre el modelo base: puede degradar precisión frente al BF16 original, especialmente en razonamiento y matemáticas; no se han publicado evaluaciones de la pérdida de calidad.
- Sin afiliación: el autor declara que el empaquetado es independiente y no está respaldado ni afiliado con Meta Superintelligence Labs ni con Apple.
- Número de descargas y likes en cero en el momento de la consulta, por lo que el ecosistema de validación externa es inexistente.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/CerebralCoding/Muse-Glimmer-1.5-30B-Refract-HINT8
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo assistant (drafter DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio del motor Refract: https://github.com/CerebralCoding/refract
