# jesdga/Hy4-flash-Basalt

## Resumen

Hy4-flash-Basalt es un paquete cuantizado y reempaquetado del modelo tencent/Hy4-flash, publicado por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo base es un transformer de tipo MoE (mezcla de expertos) de Tencent, con arquitectura MLA en la atención, un módulo Engram de 4 capas y 660 millones de filas, un codificador visual SigLIP2 y un drafter DFly2 para decodificación especulativa.

El paquete se distribuye como un único archivo autocontenido de 159 GB (`Hy4-flash-NVFP4.basalt`) que incluye pesos, tabla Engram, codificador visual, tokenizador y drafter, todo redondeado una sola vez desde el checkpoint BF16 original sin calibración sobre datos. La relevancia actual reside en que permite ejecutar un modelo MoE de gran escala con contexto de hasta 1.048.576 tokens en una sola tarjeta Blackwell, apoyándose en RAM del sistema para los expertos que no caben en VRAM.

El modelo está pensado para despliegue local con un motor especializado (Basalt 0.5.0 o superior) y no es una release oficial de Tencent. Su licencia es la Tencent Hy License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, 41 capas MoE con 512 expertos enrutados, módulo Engram de 4 capas, codificador visual SigLIP2 y drafter DFly2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), E4M3 (tabla Engram), Q8_0 (atención, proyecciones MoE latentes, experto compartido, MLP denso de capa 0, indexer, proyecciones Engram, embedding), BF16 (cabeza de salida, codificador visual, drafter), F32 (router, normas, hyper-connections, sesgos) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license-1.0 (Tencent Hy License, Version 1.0) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, archivo único de 159 GB) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura MoE con atención multiquery latente (MLA) y 41 capas de mezcla de expertos, cada una con 512 expertos enrutados con proyecciones gate/up/down. Adicionalmente incorpora un módulo Engram de 4 capas con 660 millones de filas de dimensión 96 (63,4 GB en E4M3), un experto compartido, un MLP denso en la capa 0, un indexer y hyper-connections. El paquete Basalt añade un codificador visual SigLIP2 con proyector (1,0 GB en BF16) y un drafter DFly2 (1,7 GB en BF16) para decodificación especulativa verificada.

El proceso de cuantización de este paquete redondea cada componente una sola vez desde los pesos BF16 de Tencent, sin calibración sobre datos. Los expertos enrutados usan NVFP4 con códigos E2M1 y una escala UE4M3 por cada 16 valores elegida por mínimo error cuadrático, más una escala FP32 por proyección (83,6 GB). El resto de componentes usa Q8_0, BF16 o F32 según su sensibilidad. La decodificación especulativa con DFly2 está activada por defecto y los tokens borrador se verifican, de modo que la salida es la del propio modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo chat, con soporte de conmutador de pensamiento ("thinking switch") leído desde el archivo del modelo.
- Procesamiento de imágenes mediante el codificador SigLIP2 integrado, activable con `--vision dynamic`.
- Soporte de tool calling y sintaxis de llamadas a herramientas, leída desde el formato de chat del modelo.
- Contexto muy largo de hasta 1.048.576 tokens, con caché KV que crece bajo demanda desde la caché de expertos; opción `--kv fp8` para reducirla a la mitad.
- Recuperación needle-in-a-haystack verificada a 256K (profundidades 10 %, 50 % y 90 %, caché FP16 y FP8) y a 1M (50 % de profundidad, caché FP8).
- Decodificación especulativa con DFly2 activada por defecto (`--spec 0` para desactivarla).
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar prompts de hasta 1M de tokens, lo que permite resumir, extraer información o responder preguntas sobre libros completos, expedientes o bases de código en una sola ventana sin fragmentación.
- Asistente de código local con tool calling: la sintaxis de llamadas a herramientas integrada permite conectar el modelo a editores, terminales y pipelines de CI/CD en un entorno local con API compatible con OpenAI y Anthropic.
- Atención al cliente multi-turno: la ventana de contexto larga y el modo chat con conmutador de pensamiento permiten mantener conversaciones extensas con historial completo y razonamiento intermedio.
- Análisis de imágenes en flujo local: con `--vision dynamic`, el modelo puede describir capturas, extraer texto de documentos escaneados o interpretar diagramas sin enviar datos a servicios externos.
- Investigación sobre cuantización y evaluación de motores: el paquete incluye métricas de calidad (PPL, KLD, coincidencia top-1) frente a una referencia BF16, útil para estudiar el impacto de NVFP4 en modelos MoE de gran escala.
- Despliegue en estación de trabajo con una o dos GPU Blackwell: el motor usa VRAM para los expertos que caben y RAM del sistema para el resto, lo que permite servir el modelo en hardware de escritorio de gama alta en lugar de clústeres.
- Recuperación de información a muy largo plazo (RAG de gran escala): el rendimiento needle-in-a-haystack a 256K y 1M lo hace adecuado para búsqueda sobre corpus masivos con contexto completo.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 (512 tokens cada uno), frente a una referencia llama.cpp BF16 del modelo original (PPL de referencia 18,572 en las filas evaluadas):

| Paquete | PPL | KLD media | Mismo top-1 |
|---|---:|---:|---:|
| NVFP4 (este paquete) | 17,55 | 0,201 | 86,09 % |
| Q4_K_M (GGUF de AngelSlim, no incluido) | 19,82 | 0,176 | 86,96 % |

Ambas mediciones se realizaron del mismo modo y en la misma máquina.

Rendimiento de velocidad en un solo flujo con RTX 5090 a 400 W y RTX 5060 Ti a 180 W como peer, 121 GiB de RAM, en tokens/s:

| Prosa | Estructurado | Chat | Prefill, prompt de 14K |
|---:|---:|---:|---:|
| 84 | 172 | 92 | 3.454 |

Con DFly2 activado (por defecto). Los prompts largos se leen a unos 3.500 tok/s a 128K y 2.090 tok/s a 1M; la decodificación tras un prompt de 116K rinde unos 70 tok/s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo completo ocupa 159 GB; el motor carga en VRAM lo que cabe y usa RAM del sistema para los expertos restantes. La caché KV es de 14,3 GiB a 1M de contexto en FP16 y de 8,4 GiB con `--kv fp8`.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como RTX 5090 o RTX 5060 Ti; el motor está diseñado para una tarjeta Blackwell con opción de una segunda como peer expert tier (`--gpu 0,1`).
- Memoria del sistema: el ejemplo de referencia usa 121 GiB de RAM.
- Cabe en GPU de consumo: sí, en RTX 5090 (y RTX 5060 Ti como segunda tarjeta), siempre que se disponga de RAM suficiente para los expertos que no entran en VRAM.
- Opciones de despliegue: motor Basalt 0.5.0 o superior (API compatible con OpenAI y Anthropic); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato `.basalt`.
- Latencia y throughput: 84 tok/s en prosa, 172 tok/s en salida estructurada, 92 tok/s en chat y 3.454 tok/s de prefill con prompt de 14K; unos 70 tok/s de decodificación tras un prompt de 116K.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Calidad (PPL wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-Basalt (NVFP4) | `.basalt` | 1.048.576 tokens | 17,55 (KLD 0,201) | Tencent Hy License 1.0 | Hugging Face, requiere motor Basalt |
| Hy4-flash GGUF Q4_K_M (AngelSlim) | GGUF | no disponible | 19,82 (KLD 0,176) | Tencent Hy License 1.0 | Hugging Face, motor llama.cpp |
| tencent/Hy4-flash (BF16) | BF16 | no disponible | 18,572 (referencia) | Tencent Hy License 1.0 | Hugging Face, release oficial |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Este paquete no es una release oficial de Tencent; es una modificación cuantizada y reempaquetada de los pesos originales.
- Requiere el motor Basalt 0.5.0 o superior y GPU NVIDIA Blackwell (sm_120); no es utilizable con motores estándar como llama.cpp, vLLM u Ollama.
- La licencia Tencent Hy License 1.0 impone restricciones de uso comercial que deben revisarse antes de producción; el motor Basalt es MIT, pero la licencia del modelo es independiente.
- La cuantización NVFP4 introduce divergencia respecto al BF16 original: KLD media de 0,201 y coincidencia top-1 del 86,09 %, con un PPL ligeramente inferior a la referencia en las filas evaluadas.
- El contexto de 1M exige caché KV grande (14,3 GiB en FP16, 8,4 GiB en FP8) y la caché crece desde la caché de expertos, lo que puede reducir el espacio disponible para expertos en VRAM.
- La evaluación needle-in-a-haystack a 1M solo se verificó al 50 % de profundidad y con caché FP8, no en todas las profundidades.
- Idiomas soportados y sesgos conocidos: no disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md
- Documentación de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Web de Basalt: https://basaltllm.com
- Dataset de referencias KLD: https://huggingface.co/datasets/jesdga/basalt-kld-bases
- GGUF de comparación (AngelSlim): https://huggingface.co/AngelSlim/Hy4-flash-GGUF
