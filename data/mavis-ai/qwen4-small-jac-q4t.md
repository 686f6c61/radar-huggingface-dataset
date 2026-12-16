# mavis-ai/Qwen4-Small-JAC-Q4T

## Resumen
mavis-ai/Qwen4-Small-JAC-Q4T es una cuantizacion de 4 bits (formato Q4T con codificacion trellis) del checkpoint Qwen4-35B-A3B-ja-clean de SkillBridge Inc., a su vez un fine-tune del modelo multimodal de mezcla de expertos Qwen4-35B-A3B del equipo Qwen (Alibaba). El fine-tune de SkillBridge busca mantener las respuestas en japones libres de fragmentos mezclados en chino, hangul e ingles. mavis-ai no ha realizado ningun entrenamiento: es un derivado cuantizado sin datos ("data-free") del checkpoint original, distribuido bajo licencia Apache 2.0.

El modelo combina una arquitectura hibrida de 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention, cada una seguida de una mezcla de expertos) con 35B parametros totales y 3B activos por token, ademas de una tabla de embeddings de n-gramas de 20B parametros leida en la capa 2 y un modulo MTP (multi-token prediction) de 2B que actua como drafter para decodificacion especulativa. La longitud de contexto nativa es de 1.048.576 tokens y el pipeline es image-text-to-text (multimodal).

La relevancia de este paquete es de nicho: esta disenado para R.E.V.I.S., un sistema operativo cognitivo local para Mac con Apple silicon, y solo funciona en su motor de inferencia Q.E.L.V.A.R.I. (macOS 27 o superior). No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM. Ademas, requiere descargar por separado una tabla de n-gramas (repositorio Qwen4-Small-NGram-Q8 o Qwen4-Small-NGram) colocada junto al directorio del modelo; sin ella, la carga se rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; 256 expertos enrutados con 8 activos por token mas 1 experto compartido; tamano oculto 2048; tamano intermedio de experto 512; vocabulario 248.320 |
| Parametros totales | 35B (modelo base); mas 20B de embeddings de n-gramas y 2B del modulo MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Q4T (4 bits, tensores con codificacion trellis); tabla de n-gramas en Q8 (8 bits afines, grupo 32) o BF16 completa |
| Idiomas soportados | Japones (objetivo del fine-tune); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores trellis-coded); libreria trellis; tamano del repo 21,4 GB |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE multimodal con 35B parametros totales y 3B activos, 40 capas hibridas que alternan 30 capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas Qwen Sparse Attention, cada una seguida de una mezcla de expertos con 256 expertos enrutados (8 activos por token) mas un experto compartido, tamano oculto 2048 y vocabulario de 248.320 tokens. Incorpora una tabla de embeddings de n-gramas de 20B parametros (bigramas y trigramas, 160.003.584 filas de 128 valores) leida en la capa 2, y un modulo MTP de 2B para decodificacion especulativa.

El fine-tune Qwen4-35B-A3B-ja-clean de SkillBridge Inc. (equipo Aile AI) se entreno para eliminar fragmentos de chino, hangul e ingles mezclados en respuestas en japones. Segun su model card, obtiene 0,7613 en pfgen-bench frente a 0,7320 del modelo base, y reduce el chino simplificado mezclado a 5 de 300 respuestas en japones frente a 138 de 300 del base (sin modo thinking, presence penalty 1,5), manteniendo puntuaciones cercanas al base en conocimiento, matematicas, codigo y seguimiento de instrucciones. mavis-ai no ha reproducido estas cifras. La cuantizacion Q4T de mavis-ai no implica entrenamiento adicional; los expertos enrutados se almacenan como tensores trellis-coded que requieren los kernels de decodificacion trellis de Q.E.L.V.A.R.I.

## Capacidades
- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes junto con texto como entrada.
- Razonamiento matematico, generacion de codigo y seguimiento de instrucciones (heredados del modelo base, segun datos de SkillBridge).
- Respuestas en japones sin fragmentos mezclados de chino, hangul o ingles (objetivo del fine-tune).
- Decodificacion especulativa mediante el modulo MTP incluido (2B parametros).
- Uso de tabla de n-gramas para mejorar la prediccion de tokens (leida en la capa 2).
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (las cifras de SkillBridge se midieron sin thinking).

## Casos de uso
- Asistente local en japones en Mac con Apple silicon: el modelo esta empaquetado para R.E.V.I.S. (v1.3.6 o superior) en macOS 27+, pensado para despliegue 100% local sin nube, con respuestas en japones limpias de mezclas de otros idiomas.
- Sistemas multiagente locales: R.E.V.I.S. se describe como un sistema operativo cognitivo para IA multiagente en Mac; el modelo puede actuar como motor de razonamiento de agentes con contexto de hasta 1.048.576 tokens.
- Analisis de documentos e imagenes en japones: el pipeline image-text-to-text permite procesar capturas, formularios o imagenes junto con texto en un flujo local.
- Generacion de codigo y soporte tecnico en japones: el fine-tune conserva puntuaciones cercanas al base en codigo y seguimiento de instrucciones, util para entornos de desarrollo en japones.
- Investigacion sobre cuantizacion trellis y decodificacion especulativa: el paquete sirve como referencia practica de cuantizacion Q4T con MTP drafter y tabla de n-gramas separada.
- Evaluacion comparativa de fine-tunes para limpieza linguistica: util para reproducir o auditar las metricas de pfgen-bench reportadas por SkillBridge en un entorno local.
- Prototipado de inferencia multimodal de contexto largo: la ventana nativa de 1M tokens permite experimentar con tareas de contexto extenso (resumen de corpus, analisis de repositorios) en hardware Apple.

## Benchmarks y rendimiento
Datos reportados por SkillBridge Inc. para el fine-tune Qwen4-35B-A3B-ja-clean (no reproducidos por mavis-ai; medidos en NVIDIA H200 con vLLM, sin thinking, presence penalty 1,5):

| Metrica | Qwen4-35B-A3B-ja-clean | Qwen4-35B-A3B (base) |
|---|---|---|
| pfgen-bench | 0,7613 | 0,7320 |
| Respuestas en japones con chino simplificado mezclado | 5 de 300 | 138 de 300 |
| Conocimiento, matematicas, codigo, seguimiento de instrucciones | Cercanas al base | Referencia |

No se han publicado resultados de benchmarks especificos de la cuantizacion Q4T en la informacion disponible.

## Requisitos de hardware
- VRAM/almacenamiento: el repo del modelo ocupa 21,4 GB; la tabla de n-gramas Q8 ocupa 23,04 GB (21,5 GiB) y la version BF16 completa 40,96 GB (38,1 GiB). El total en disco es de aproximadamente 44,4 GB con la tabla Q8.
- Plataforma: exclusivamente Apple silicon con macOS 27 o superior, mediante el motor Q.E.L.V.A.R.I. integrado en R.E.V.I.S. v1.3.6 o posterior.
- GPU: no disponible; no se especifican modelos de GPU compatibles.
- Compatibilidad con GPU consumer (NVIDIA, AMD): no disponible; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Opciones de despliegue: unicamente Q.E.L.V.A.R.I. dentro de R.E.V.I.S.; requiere colocar el repositorio de n-gramas junto al directorio del modelo (no dentro).
- Latencia y throughput: no disponibles; las cifras de velocidad del model card se midieron con la tabla Q8, pero no se publican valores numericos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|
| mavis-ai/Qwen4-Small-JAC-Q4T | 35B totales / 3B activos (+20B n-gramas, +2B MTP) | 1.048.576 | Apache 2.0 | Solo Q.E.L.V.A.R.I. (R.E.V.I.S., macOS 27+, Apple silicon) |
| satost112/Qwen4-35B-A3B-ja-clean | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | vLLM, transformers (segun model card) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Ecosistema Qwen estandar |
| mavis-ai/Qwen4-Small-NGram-Q8 | 20B (tabla de n-gramas) | No aplica | Apache 2.0 | Complemento obligatorio del paquete Q4T |

No hay datos de benchmarks del paquete Q4T frente a las alternativas; las unicas cifras disponibles son las de SkillBridge para el fine-tune en su formato original.

## Limitaciones y advertencias
- Compatibilidad muy restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere Q.E.L.V.A.R.I. en R.E.V.I.S. v1.3.6+ sobre macOS 27+ y Apple silicon.
- Dependencia obligatoria de una tabla de n-gramas externa (Qwen4-Small-NGram-Q8 o Qwen4-Small-NGram) colocada junto al directorio del modelo; si falta o esta dentro del directorio, la carga se rechaza.
- La cuantizacion Q4T puede degradar la calidad respecto al checkpoint original en BF16; no hay evaluaciones publicadas del impacto de la cuantizacion.
- El fine-tune esta orientado al japones; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones especificas de fidelidad del paquete cuantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero los derechos subyacentes pertenecen a SkillBridge Inc. y al equipo Qwen; mavis-ai no reclama propiedad.
- Las cifras de SkillBridge (pfgen-bench, mezcla de idiomas) no han sido reproducidas por mavis-ai y se midieron en H200 con vLLM, no en el entorno Q4T/Q.E.L.V.A.R.I.
- El paquete no incluye la tabla de n-gramas ni el modulo MTP como archivos propios: el MTP se hereda del modelo original y la tabla debe descargarse aparte.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-JAC-Q4T
- Modelo base (fine-tune): https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla de n-gramas Q8 (estandar): https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla de n-gramas completa: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- R.E.V.I.S. (sitio oficial): https://mavis-ai.co.jp/revis/
- R.E.V.I.S. en X: https://x.com/mavis_ai_jp
