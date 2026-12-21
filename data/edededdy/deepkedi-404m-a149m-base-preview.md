# edededdy/DeepKedi-404M-A149M-Base-Preview

## Resumen

DeepKedi-404M-A149M-Base-Preview es un checkpoint de preentrenamiento "Stage 1" de un modelo de lenguaje de tipo Mixture-of-Experts con Multi-Head Latent Attention (MLA), entrenado desde cero por el autor independiente edededdy dentro del marco de investigación DeepKedi. Emplea una arquitectura inspirada en DeepSeek-V3: 18 capas con `d_model = 768`, dos capas densas SwiGLU iniciales y 16 capas MoE con 10 expertos enrutados (top-2) más un experto compartido. Tiene 375,68 millones de parámetros totales, de los cuales 149,19 millones están activos por token (39,7 %).

El checkpoint corresponde al paso 21.824 de entrenamiento, equivalente a 11,44 mil millones de tokens sobre un currículo V2 de 25.000 millones (1,52× respecto a la ley de Chinchilla), entrenado durante unas 51 horas en una única GPU NVIDIA Ada de 48 GB con un coste aproximado de 56 dólares. Es relevante porque demuestra que un MoE con MLA puede entrenarse desde cero con recursos muy modestos y sin expertos muertos (0 de 160), alcanzando un Open SLM Intelligence Index superior a 20 antes de completar el annealing.

Se trata de un modelo base en progreso: no sigue instrucciones de chat, no ha pasado por SFT ni RL, y el autor advierte explícitamente que no debe usarse en aplicaciones críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Head Latent Attention (MLA) y Mixture-of-Experts (DeepSeekMoE): 2 capas densas SwiGLU + 16 capas MoE |
| Parametros totales | 375,68 M (375.681.312 según metadatos del Hub) |
| Parametros activos | 149,19 M por token (39,7 %); 124,02 M excluyendo la tabla de embeddings/LM-head compartida (25,17 M) |
| Longitud de contexto | 2.048 tokens (soporte nativo de extensión YaRN) |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 7,5 GB) |

## Arquitectura y entrenamiento

La arquitectura combina MLA con DeepSeekMoE. La atención tiene 12 cabezas, rango latente KV de 192, dimensión de cabeza desacoplada para RoPE de 32 y `head_dim = 64` (`v_head_dim = 64`), con QK-Norm y RoPE con `theta = 100.000` preparado para YaRN. El caché KV almacena solo 224 elementos por capa (192 + 32), lo que equivale a 8.064 bytes por token en `bf16` y 15,75 MB para el contexto completo de 2.048 tokens. Las capas MoE usan 10 expertos SwiGLU enrutados de 768 dimensiones ocultas con top-2 más un experto compartido siempre activo, con gating sigmoide. El balanceo de carga emplea bias balancing sin pérdida auxiliar (`bias_update_speed = 0.001`), z-loss simétrico del router (`0.001`) y un ligero load balance sigmoide (`1e-4`), manteniendo los routers estrictamente en AdamW. En una auditoría de validación de 262.144 tokens sobre las 16 capas MoE se observaron 0 de 160 expertos muertos, con una carga mediana del experto más ocupado de 1,356× y un peor caso por capa de 1,685×. El despacho de expertos usa `torch.bmm` agrupado con padding de capacidad durante el entrenamiento y despacho exacto sin descarte en inferencia. Los embeddings de entrada y la cabeza de salida están atados (32.768 × 768) con logit softcap de 30,0.

El entrenamiento se realizó desde cero sobre un currículo V2 de 25.000 millones de tokens (21.000 millones en Stage 1 y 4.000 millones en Stage 2 de annealing). Este checkpoint se sitúa en el paso 21.824 (11,44 mil millones de tokens, 1,52× Chinchilla), todavía con la tasa de aprendizaje constante del pico WSD, antes del cooldown y del annealing. Los conjuntos de datos empleados son FineWeb-Edu, Wikipedia, SmolLM-Corpus, Cosmopedia, CodeParrot-Clean, NVIDIA OpenCodeInstruct, CodeFeedback-Filtered-Instruction y FineMath. El vocabulario es de 32.768 tokens e incluye soporte para system prompts, etiquetas think y etiquetas de tool call/tool response para SFT y RL posteriores. No se documenta RLHF ni DPO en este checkpoint.

## Capacidades

- Generación de texto en inglés: completado de prosa y código Python de forma coherente.
- Razonamiento básico y matemáticas elementales (ArithMark-3.0: 39,3 %).
- Conocimiento científico y de cultura general (SciQ 73,1 %, ARC-Easy 49,8 %, MMLU Cloze 28,66 %).
- Generación de código: Pass@1 de 14,0 % en OpenAI HumanEval (23/164) y 9/9 en sondas Python con pruebas unitarias.
- Tokenizador unificado con soporte para etiquetas think y etiquetas de tool call/tool response, pensado para SFT y RL posteriores (no activas en este checkpoint base).
- Capacidad multilingüe: solo inglés.
- No sigue instrucciones de chat ni mantiene conversaciones multi-turno.
- No dispone de visión, audio ni modalidades adicionales.

## Casos de uso

- Investigación en arquitecturas MoE y MLA: el modelo sirve como banco de pruebas reproducible para comparar MLA + MoE frente a densas GQA o híbridas GLA dentro del marco DeepKedi, con curvas de escalado verificables.
- Estudio de balanceo de carga en MoE: al no presentar expertos muertos (0/160) y documentar ratios de carga, es útil para validar técnicas de enrutamiento sin pérdida auxiliar en modelos pequeños.
- Completado de código en entornos de desarrollo: puede autocompletar fragmentos Python en editores o scripts, aunque con una tasa de acierto limitada (14 % Pass@1 en HumanEval).
- Generación de texto técnico y divulgativo en inglés: completado de prosa estilo libro de texto o artículo, aprovechando el entrenamiento sobre Cosmopedia y FineWeb-Edu.
- Base para fine-tuning posterior: al incluir etiquetas de tool call y think en el tokenizador, es un punto de partida para SFT orientado a agentes o razonamiento.
- Experimentos de extensión de contexto con YaRN: el modelo soporta nativamente el escalado de contexto de DeepSeek-V3, lo que permite probar ventanas superiores a 2.048 tokens con coste reducido de caché KV (8.064 bytes/token).
- Evaluación educativa de bajo coste: su entrenamiento en una sola GPU Ada de 48 GB por unos 56 dólares lo hace viable para laboratorios con presupuesto limitado que quieran reproducir pipelines de preentrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Open SLM Intelligence Index | 20,30 (3-comp) / 20,06 (AM3-proxy) | Antes de annealing |
| SciQ | 73,1 % (78,4 % raw acc) | — |
| ARC-Easy | 49,8 % (54,6 % raw acc) | — |
| ARC-Challenge | 27,1 % | — |
| HellaSwag | 36,2 % | — |
| PIQA | 64,0 % | — |
| ArithMark-3.0 | 39,3 % | — |
| MMLU Cloze (57 materias) | 28,66 % | Other 30,99 %, Social Sciences 30,71 %, Bio & Medicine 29,23 % |
| OpenAI HumanEval Pass@1 | 14,0 % (23/164) | Supera a Llama-2-7B (12,8 %) |
| Sondas Python con tests unitarios | 9/9 | — |
| Expertos MoE muertos | 0/160 | Auditoría de 262.144 tokens |
| Carga mediana del experto más ocupado | 1,356× | Peor capa: 1,685× |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,5 GB en safetensors, pero los pesos en `bf16` rondan 0,75 GB (375,68 M × 2 bytes); el tamaño del repositorio incluye checkpoints de entrenamiento u otros artefactos. Con cuantización a 8 bits o 4 bits cabría holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM en `bf16` para inferencia; el entrenamiento se realizó en una NVIDIA Ada de 48 GB (por ejemplo, RTX 6000 Ada o L40S).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, incluso en `bf16`.
- Opciones de despliegue: al ser un checkpoint base en safetensors con arquitectura MLA + MoE personalizada, no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; el despliegue de referencia es el repositorio DeepKedi (github.com/EdmundMartin/DeepKedi).
- Latencia y throughput: no disponible.
- Caché KV: 8.064 bytes por token en `bf16` (15,75 MB para 2.048 tokens), lo que reduce significativamente el consumo de memoria frente a atención estándar.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepKedi-404M-A149M-Base-Preview | 375,7 M / 149,2 M | 2.048 | Apache 2.0 | MLA + MoE, base sin SFT |
| DeepKedi-216M-A98M-base | 215,6 M / 97,6 M | no disponible | Apache 2.0 | MLA + MoE, 8 expertos top-2 + 1 compartido; 11/128 expertos muertos |
| DeepKedi-300m-dense | 282 M / 282 M | no disponible | Apache 2.0 | GQA denso |
| Llama-2-7B | 7.000 M / 7.000 M | 4.096 | Llama 2 | 12,8 % Pass@1 en HumanEval; el DeepKedi lo supera con 14,0 % |

No se dispone de comparativas con modelos de tamaño equivalente fuera de la familia DeepKedi en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint base en progreso: no sigue instrucciones de chat, no ha pasado por SFT ni RL, y el annealing y el cooldown de la tasa de aprendizaje están pendientes.
- Alucinación: el autor advierte que el modelo alucina en trivia difícil y matemáticas de varios pasos.
- Idiomas: solo inglés; no hay soporte multilingüe.
- Contexto limitado a 2.048 tokens nativos, aunque se puede extender con YaRN.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción según el propio autor ("Don't use it for anything that matters").
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento sobre corpus web (FineWeb-Edu, Wikipedia) puede heredar sesgos de esos datos.
- Arquitectura personalizada: la MLA + MoE con enrutamiento sigmoide y bias balancing puede no ser compatible con frameworks de inferencia estándar, lo que complica el despliegue en producción.
- No afiliado a DeepSeek: el modelo se inspira en DeepSeek-V3 pero es un proyecto independiente.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/DeepKedi-404M-A149M-Base-Preview
- Repositorio GitHub del marco DeepKedi: https://github.com/EdmundMartin/DeepKedi
- Modelo hermano DeepKedi-216M-A98M: https://huggingface.co/edededdy/DeepKedi-216M-A98M-base
- Conjuntos de datos empleados: HuggingFaceFW/fineweb-edu, wikimedia/wikipedia, HuggingFaceTB/smollm-corpus, HuggingFaceTB/cosmopedia, codeparrot/codeparrot-clean, nvidia/OpenCodeInstruct, m-a-p/CodeFeedback-Filtered-Instruction, HuggingFaceTB/finemath
