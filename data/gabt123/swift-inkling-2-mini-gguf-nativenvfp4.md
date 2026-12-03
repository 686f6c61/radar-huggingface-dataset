# Gabt123/Swift-Inkling-2-Mini-GGUF-nativeNVFP4

## Resumen

Swift-Inkling-2-Mini en formato GGUF native-NVFP4 es una conversión del modelo base ukisai/Swift-Inkling-2-Mini, un post-entrenamiento de razonamiento corto sobre Inkling-2-Mini de Thinking Machines Lab. El repositorio lo publica el usuario Gabt123 y su particularidad es que preserva los pesos NVFP4 originales del checkpoint en las capas de expertos enrutados (capas 0-19), en lugar de recuantizarlos, mientras que los tensores densos se almacenan en BF16. El resultado son tres ficheros GGUF: el torre de texto (21,30 GiB), el proyector multimodal (0,60 GiB) y un drafter DSpark para decodificación especulativa (0,60 GiB).

El modelo totaliza 26.070.390.272 parámetros según los safetensors del checkpoint base, lo que lo sitúa en la categoría de modelos de ~26B. La arquitectura es de tipo Mixture of Experts con capas de expertos enrutados, atención densa y un mecanismo de bucle ("looped architecture") que el conversor de referencia reconoce. La motivación del formato es práctica: mantener un modelo de clase Inkling dentro de una tarjeta de 24 GB (RTX 3090) sin perder la codificación NVFP4 que el publicador ya aplicó.

Es relevante ahora porque demuestra una ruta de conversión funcional hacia el motor NInfer-3090 (receta `inkling2_gguf` para sm_70/sm_80/sm_86/sm_89) y porque valida que el reapack de pesos NVFP4 es lossless: la verificación reportada da `max|diff| = 0` en la capa 0, experto 0. No obstante, no es un fichero para llama.cpp estándar: requiere el fork unslothai/llama.cpp en la rama `mtp-fixes`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts con atencion densa y controladores de bucle (Inkling-2) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo (capas 0-19 expertos), MXFP8 ampliado a BF16 (capas 20-23), BF16 denso, F32 en routers/norms/controles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (3 ficheros: texto, mmproj, DSpark) |

## Arquitectura y entrenamiento

El modelo base es un post-entrenamiento de razonamiento corto ("shorter-reasoning") sobre Inkling-2-Mini de Thinking Machines Lab, realizado por UkisAI. La arquitectura Inkling-2 combina bancos de expertos enrutados (`ffn_gate_up_exps`, `ffn_down_exps`) con atención densa, routers, normas, controladores de bucle, "conv taps" y escalas de recorte. En esta conversión concreta, las capas 0-19 conservan los expertos en NVFP4 (códigos E2M1, una escala de bloque E4M3 por cada 16 valores y un multiplicador FP32 por experto), mientras que las capas 20-23 almacenan los expertos en BF16, resultado de ampliar exactamente los valores MXFP8 del checkpoint. Los tensores densos de atención y embedding van en BF16; routers, normas, controladores de bucle, conv taps y escalas de recorte van en F32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta ficha es la preservación lossless de los pesos NVFP4 del publicador: el reapack mantiene la codificación original en lugar de recuantizar, y la verificación reportada confirma coincidencia exacta (`max|diff| = 0`, 100%) incluyendo el de-interleave gate/up y el multiplicador por experto (`amax / 2688`). Además, el repositorio incluye un drafter DSpark (54 tensores) que habilita decodificación especulativa en el motor NInfer-3090.

## Capacidades

- Generación de texto conversacional: el fichero responde correctamente a prompts de chat headless (verificado con "What is 17*23?" → `391`, finish `stop`).
- Razonamiento aritmético básico y de sentido común, con post-entrenamiento orientado a razonamiento más corto que el modelo base.
- Capacidades multimodales: incluye torre de visión (`mmproj-Swift-Inkling-2-Mini-BF16.gguf`, 422 tensores, 140 BF16 y 282 F32).
- Decodificación especulativa mediante el drafter DSpark incluido como fichero separado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés (`en`) según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en RTX 3090 para inferencia local de un modelo de ~26B: el formato native-NVFP4 mantiene el modelo dentro de los 24 GB de VRAM de una tarjeta consumer, lo que permite ejecutar un modelo de clase Inkling en hardware de gama alta doméstica sin renunciar a la codificación original de los expertos.
- Investigación sobre cuantización NVFP4: el repositorio sirve como artefacto de referencia para estudiar reapack lossless de pesos NVFP4 (E2M1 con escalas E4M3 por bloque de 16 y multiplicador FP32 por experto) y comparar con recuantizaciones Q4_K/IQ.
- Evaluación de motores de inferencia alternativos: útil para probar la receta `inkling2_gguf` de NInfer-3090 en arquitecturas sm_70/sm_80/sm_86/sm_89 y comparar latencia y throughput frente al fork de llama.cpp.
- Pruebas de decodificación especulativa: el drafter DSpark permite medir la aceleración de decodificación especulativa en un modelo MoE con expertos en NVFP4.
- Prototipado de asistentes conversacionales en inglés: el modelo responde a chat multi-turno en inglés y puede integrarse en un servidor compatible con la API de endpoints (`endpoints_compatible` en los tags).
- Experimentación multimodal: el proyector `mmproj` habilita entrada de imagen en el motor NInfer-3090, útil para validar pipelines visión-lenguaje sobre arquitecturas Inkling-2.
- Reproducibilidad de conversiones: los comandos de conversión documentados (`convert_hf_to_gguf.py` con `INKLING2_NVFP4_NATIVE=1`, `--mmproj` y `--dspark`) permiten replicar el artefacto y auditar la cadena de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa y de corrección: coincidencia exacta en el reapack de la capa 0, experto 0, y respuesta correcta a "What is 17*23?" tanto en el fork de llama.cpp como en el motor NInfer-3090.

## Requisitos de hardware

- VRAM estimada: el fichero de texto ocupa 21,30 GiB; sumando el proyector multimodal (0,60 GiB) y el drafter DSpark (0,60 GiB) se superan los 22,5 GiB, por lo que encaja ajustadamente en una GPU de 24 GB.
- GPU recomendadas: RTX 3090 (24 GB, sm_86) es el objetivo declarado del repositorio; la receta `inkling2_gguf` cubre sm_70, sm_80, sm_86 y sm_89, lo que incluye A100 (sm_80) y L40/L4 (sm_89). H100 no se menciona explícitamente.
- Cabe en GPU consumer: sí, en RTX 3090 de 24 GB; en tarjetas de 16 GB o menos no cabe en esta representación BF16-densa.
- Opciones de despliegue: fork unslothai/llama.cpp rama `mtp-fixes` (commit `8aa2f23f6bbe0b2d23eb3ff676f318f96111d591`, PR #390) con `llama-server`, o el motor NInfer-3090 mediante el conversor `tools.convert` con receta `inkling2_gguf`. No es compatible con llama.cpp estándar ni con Ollama/vLLM/TGI según la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini native-NVFP4 (este) | 26,07B | no disponible | GGUF NVFP4/BF16 | apache-2.0 | Requiere fork de llama.cpp o NInfer-3090 |
| ukisai/Swift-Inkling-2-Mini (base) | 26,07B | no disponible | safetensors | apache-2.0 | Checkpoint original en NVFP4/MXFP8 |
| Inkling-2-Mini (Thinking Machines Lab) | no disponible | no disponible | no disponible | no disponible | Modelo original sin post-entrenamiento de razonamiento corto |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No es un fichero compatible con llama.cpp estándar: la arquitectura Inkling-2 no está reconocida y los bancos de expertos usan bloques NVFP4 (tipo 40). Es obligatorio usar el fork unslothai/llama.cpp en la rama `mtp-fixes` (commit concreto) o el conversor de NInfer-3090.
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- No es un barrido de cuantizaciones: ofrece una única representación densa (BF16) más los bloques de expertos del checkpoint. No hay variantes Q4_K, IQ ni Q8_0.
- El tamaño de 21,30 GiB del fichero de texto más los auxiliares deja muy poco margen en una GPU de 24 GB; el contexto y el batch efectivos pueden verse limitados por la memoria restante.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de modelos generativos sin benchmarks publicados.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (ukisai/Swift-Inkling-2-Mini) y del original de Thinking Machines Lab antes de producción.
- La validación reportada es limitada (una pregunta aritmética y una comprobación de reapack en una única capa/experto); no sustituye a una evaluación sistemática.
- El modelo tiene 54 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Swift-Inkling-2-Mini-GGUF-nativeNVFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Fork de llama.cpp (rama mtp-fixes): https://github.com/unslothai/llama.cpp/tree/mtp-fixes
- Commit de referencia: https://github.com/unslothai/llama.cpp/commit/8aa2f23f6bbe0b2d23eb3ff676f318f96111d591
- Pull request #390: https://github.com/unslothai/llama.cpp/pull/390
- Motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
