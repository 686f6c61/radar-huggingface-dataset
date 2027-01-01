# maxhuangmax/Qwen4-35B-A3B-ApexRL-Max

## Resumen

Qwen4-35B-A3B-ApexRL-Max es un ajuste fino (post-entrenamiento con refuerzo, RLVR) del modelo oficial Qwen/Qwen4-35B-A3B, publicado por el usuario maxhuangmax bajo el paraguas del proyecto ModelBank. Mantiene la arquitectura MoE original de 35 000 millones de parámetros totales con aproximadamente 3000 millones activos por token, y añade un entrenamiento con recompensas verificables orientado a razonamiento matemático, ciencia de nivel doctorado, código y agentes.

El modelo está pensado como un "flagship" BF16 para investigación y fine-tuning, con variantes derivadas del mismo autor en FP8, GGUF y un formato propietario denominado Strata v3. Según la model card, declara 92,50 % en AIME 2025 completo (avg@4), 86,87 % en GPQA-Diamond y 82,90 % en su propio benchmark ejecutable ApexRL-Eval-Bench de 42 tareas, con una media de cuatro suites de 80,25 % frente a 77,71 % del modelo base.

Su relevancia radica en que combina multimodalidad (imagen y vídeo), una ventana de contexto nativa de 1M tokens, salida de 128K y cuatro niveles seleccionables de esfuerzo de razonamiento, todo con licencia Apache-2.0 y un tamaño activo de 3B que permite velocidades de inferencia propias de modelos mucho menores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4, multimodal image-text-to-text, con atención estándar (no se detalla variante híbrida/SSM) |
| Parametros totales | 56 823 261 843 (metadatos del Hub); la model card indica "35B total" en la nomenclatura |
| Parametros activos | 3B (aproximadamente, según la nomenclatura 35B-A3B) |
| Longitud de contexto | 1 000 000 tokens nativos (contexto nativo 1M) |
| Tipos de cuantizacion | BF16 (este repo); variantes oficiales FP8, GGUF dinámico 2.0 (UD-Q4_K_XL, etc.) y Strata v3 (Compact, Balanced, Ultra) en repos separados |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) en este repo; GGUF y Strata en repos derivados |

Datos adicionales del Hub: tamaño del repositorio 113,7 GB, 154 descargas, 1 like, creado el 2026-12-29 y actualizado el 2026-12-31.

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos, diseñada para procesar texto, imágenes y vídeo (pipeline `image-text-to-text`). La model card menciona contexto nativo de 1M tokens, salida nativa de 128K y cuatro niveles de esfuerzo de razonamiento (`off`, `low`, `high`, `xhigh`) seleccionables por petición mediante `chat_template_kwargs`.

El entrenamiento consiste en un post-entrenamiento con RLVR (reinforcement learning with verifiable rewards) sobre el modelo base oficial Qwen4-35B-A3B, orientado a matemáticas de olimpiada, ciencia de nivel doctorado, ingeniería real (Python, Rust, SQL, GLSL/WebGL, SVG estricto, OpenSCAD, etc.), agentes multi-turno y tareas generalizadas no vistas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni los algoritmos concretos (RLHF, DPO, GRPO, etc.), por lo que esos datos se consideran no disponibles.

## Capacidades

- Generación de texto, razonamiento matemático de nivel olimpiada (AIME) y científico de nivel doctorado (GPQA-Diamond), según los resultados declarados por el autor.
- Generación de código y tareas de ingeniería con restricciones estrictas (Python, Rust, SQL, GLSL/WebGL2, Canvas, OpenSCAD, SVG).
- Capacidades multimodales: entrada de imagen y vídeo (pipeline `image-text-to-text`).
- Modos de razonamiento seleccionables por petición: `off`, `low`, `high` y `xhigh`.
- Tool calling y function calling (se muestra configuración de vLLM con `--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Soporte de agentes y razonamiento multi-paso, incluidos escenarios multi-turno con herramientas.
- Multilingüe limitado a inglés y chino.
- Ventana de contexto de 1M tokens y salida de 128K.
- No se mencionan capacidades de audio.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo declara 92,50 % en AIME 2025 completo en modo de alto esfuerzo, lo que lo hace adecuado como asistente interno de verificación de problemas de olimpiada o como generador de soluciones con pasos intermedios.
- Asistencia a investigación científica: con 86,87 % en GPQA-Diamond, puede usarse para preparar borradores de explicaciones técnicas, revisar argumentos o apoyar estudios exploratorios de química, física y biología.
- Generación de código en producción: soporta tool calling y se integra con vLLM mediante `--enable-auto-tool-choice --tool-call-parser qwen4`, lo que facilita su uso en pipelines de CI/CD, revisión automática de código o generación de pruebas.
- Agentes multi-turno con herramientas: la combinación de contexto de 1M tokens, salida de 128K y modo de razonamiento configurable permite construir flujos de agentes que mantienen el estado de la conversación durante muchas interacciones.
- Análisis de imágenes y vídeo: al procesar `image-text-to-text`, puede usarse para inspección de capturas, extracción de información de documentos escaneados o descripción técnica de fotogramas de vídeo.
- Ingeniería con restricciones formales: la model card destaca tareas con restricciones estrictas de SVG, OpenSCAD, GLSL/WebGL2 y Canvas, útiles para generación procedimental de gráficos y modelos 3D.
- Despliegue local en equipos de gama alta: la variante BF16 está pensada para GPUs de 80-96 GB o Mac de 128 GB, y las variantes Strata/GGUF permiten ejecutar el modelo en GPUs de 12-32 GB.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (todos son cifras declaradas por el autor, no verificadas de forma independiente):

| Modelo | Runtime | Velocidad | AIME 2025 (30Q) | GPQA-Diamond | Eval-42 | LiveCodeBench v6 | Media 4 suites |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B base (FP8) | vLLM 0.36.0 | 158,0 tok/s | 88,33 % (avg@4) | 85,86 % (170/198) | 74,15 % | 62,50 % (50/80) | 77,71 % |
| ApexRL-1228 BF16 (gen. anterior) | vLLM 0.36.0 | 159,0 tok/s | 88,33 % (avg@4) | 84,34 % (167/198) | 80,83 % | 48,75 % (39/80) | 75,56 % |
| ApexRL-Max v3 (este modelo) | BF16 | 160,0 tok/s | 92,50 % (avg@4, cons@4 93,33 %, pass@4 96,67 %) | 86,87 % (172/198) | 82,90 % | no disponible en la tabla | 80,25 % (+2,54) |

Otros datos mencionados textualmente en la model card: 12/12 en tareas retenidas de código y agentes, 10/12 en una prueba de frontera de cinco ejes, restricciones estrictas en chino 58,3 % frente a 33,3 % del base y Python 90,0 % frente a 80,0 %.

## Requisitos de hardware

- Este repositorio (BF16) ocupa 113,65 GB y está pensado para GPUs de 96 GB (por ejemplo H100/A100 de 80 GB no bastarían en una sola tarjeta; la model card indica "96 GB GPU") o Mac de 128 GB (69,1 GB de GPU activa + PLE, según la model card).
- Variante FP8 oficial (repo separado): 60,17 GB, orientada a servidores vLLM con GPU de 80-96 GB.
- Variante GGUF dinámico 2.0: 25,37-59,98 GB; `UD-Q4_K_XL` de 38,24 GB para GPUs de 24-32 GB.
- Variante Strata v3: `Compact-v3` 15,26 GB (GPU de 12 GB o Mac de 16 GB+), `Balanced-v3` 24,87 GB (recomendada, GPU de 24 GB o Mac de 32 GB) y `Ultra` 28,08 GB (GPU de 32 GB o Mac de 48 GB+).
- Rendimiento de inferencia declarado: 160,0 tok/s en BF16 en un solo flujo, con vLLM 0.36.0; el modelo base FP8 declara 158,0 tok/s.
- Opciones de despliegue citadas: vLLM (comando de ejemplo con `--max-model-len 131072`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`, `--trust-remote-code`), llama.cpp, LM Studio, Ollama y el motor Strata; además, la aplicación ModelBank Desktop como interfaz local.
- Latencia absoluta no disponible; solo se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento destacado (declarado) | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-Max | 35B / 3B | 1M | Apache-2.0 | AIME 2025 92,50 % (avg@4), GPQA-Diamond 86,87 %, Eval-42 82,90 % | Hugging Face + variantes FP8/GGUF/Strata |
| Qwen4-35B-A3B (base) | 35B / 3B | 1M | Apache-2.0 | AIME 2025 88,33 %, GPQA-Diamond 85,86 %, Eval-42 74,15 %, LiveCodeBench v6 62,50 % | Hugging Face oficial Qwen |
| ApexRL-1228 BF16 (generación anterior del mismo autor) | 35B / 3B | no disponible | no disponible en la información | AIME 2025 88,33 %, GPQA-Diamond 84,34 %, Eval-42 80,83 %, LiveCodeBench v6 48,75 % | Hugging Face |
| ModelBank-MB1-Ultra | no disponible | no disponible | no disponible | no disponible | Anunciado por el autor como próximo modelo |

No se han aportado datos de otras familias comparables (Llama, DeepSeek, Mistral, etc.) en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declaraciones del autor no verificadas de forma independiente; conviene reproducirlos con el harness ApexRL-Eval-Bench antes de tomar decisiones de producción.
- El modelo está entrenado mediante RLVR sobre un conjunto cerrado de tareas verificables; el riesgo de sobreajuste a esos dominios y de alucinación fuera de ellos no está cuantificado en la información disponible.
- Idiomas soportados únicamente inglés y chino; no se declara cobertura de otros idiomas, incluido el español.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva del base Qwen4-35B-A3B, cuyos términos y avisos deben cumplirse en cascada.
- El repositorio BF16 ocupa 113,7 GB y requiere hardware de gama alta (96 GB de GPU o Mac de 128 GB) para inferencia cómoda; en GPUs de consumo es necesario recurrir a las variantes GGUF o Strata.
- El formato Strata v3 es propietario del proyecto ModelBank y no se ha detallado su soporte fuera de su propio motor, por lo que introduce dependencia de herramientas.
- La model card recomienda `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio; conviene revisarlo antes de desplegar en entornos sensibles.
- Profundidad del contexto de 1M tokens no está respaldada por benchmarks públicos en la información disponible; el rendimiento puede degradarse a longitudes muy grandes.
- Sesgos conocidos del modelo base no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Variante FP8: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-FP8
- Variante GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-GGUF
- Variante Strata v3: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-Strata
- Dataset de evaluación: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
- Organización ModelBank en Hugging Face: https://huggingface.co/ModelBank
- Repositorio ModelBank Desktop & Engine: https://github.com/modelbank-ai/modelbank
- Web del proyecto: https://modelbank.ai
- Perfil del autor en X: https://x.com/MaxChinaMax
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
