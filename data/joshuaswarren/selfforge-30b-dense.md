# joshuaswarren/SelfForge-30B-Dense

## Resumen

SelfForge-30B-Dense es un adaptador LoRA publicado por el usuario joshuaswarren sobre el modelo base joshuaswarren/Muse-Glimmer-1.5-30B-Heretic (revisión `fdafc22b83f1f66c0e238e76bdf3e1133d45b666`). Aunque el nombre comercial indica "30B-Dense", el repositorio contiene pesos de adaptador y formatos derivados (PEFT en safetensors, MLX y GGUF LoRA), no un modelo completo independiente: es necesario descargar el modelo base para la inferencia. El entrenamiento se realizó mediante SFT con LoRA de rango 32 y alpha 64 sobre 52 proyecciones de atención, según la model card.

El foco declarado del modelo es la generación y optimización de kernels CUDA, con evaluaciones específicas en tarjetas NVIDIA RTX PRO 6000 (Blackwell) y Apple Silicon vía MPS. La model card reporta 47/50 en un canario de programación, 51/60 en OptBench-v4, 41/42 en OptBench-v5h y 144/157 tareas resueltas tras un intento de reparación guiada por verificador.

Es relevante ahora por su enfoque muy especializado en código de bajo nivel para GPU, su disponibilidad en múltiples formatos (PEFT, MLX-LM, GGUF LoRA para llama.cpp) y su licencia personalizada de reciprocidad para investigadores, que condiciona el uso comercial y la redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Muse-Glimmer (rango 32, alpha 64, 52 proyecciones de atención) |
| Parámetros totales | No disponible (el recuento del Hub no está verificado y el repo contiene adaptadores) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (etiqueta), GGUF F16 LoRA, PEFT BF16, MLX; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | researcher-reciprocity-license-1.0 (etiqueta `other`) |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA F16), MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT sobre el modelo base Muse-Glimmer-1.5-30B-Heretic, con rango 32, alpha 64 y actualización de 52 proyecciones de atención. La model card no detalla la arquitectura interna del base (tipo de atención, número de capas o dimensión oculta), ni el volumen o composición del dataset de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento ni la duración del ajuste.

La evaluación se realizó con PEFT en BF16 y SDPA sobre NVIDIA RTX PRO 6000 (Blackwell), además de pruebas en Apple Silicon con MPS. La model card menciona un bucle de reparación: las tareas de kernel fallidas reciben un intento adicional con retroalimentación del verificador, lo que mejora el resultado global de 139/157 a 144/157. También se reportan aceleraciones de 2,17× a 3,39× en OptBench-Apple (MPS) respecto a una línea base no especificada.

## Capacidades

- Generación de texto en inglés orientada a código de bajo nivel, especialmente kernels CUDA.
- Optimización de kernels y tareas técnicas evaluadas en OptBench-v4 y OptBench-v5h.
- Resolución de tareas de programación con reparación guiada por verificador (un intento adicional).
- Ejecución en Apple Silicon mediante MLX-LM con soporte completo de rutas de módulo.
- Inferencia con llama.cpp usando GGUF LoRA sobre el base en GGUF.
- Soporte de tool calling, function calling, agentes, razonamiento multietapa, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de kernels CUDA para reducciones y operaciones de memoria: el adaptador está entrenado específicamente para este dominio y la model card incluye ejemplos de prompt para kernels de reducción.
- Optimización de kernels existentes en proyectos de HPC o ML: los resultados en OptBench-v4 (51/60) y OptBench-v5h (41/42) indican capacidad para proponer variantes optimizadas.
- Integración en flujos de desarrollo con verificación automática: el esquema de un intento de reparación con retroalimentación del verificador encaja en pipelines donde se compila y valida el kernel generado.
- Prototipado en Apple Silicon: el formato MLX-LM permite ejecutar el adaptador en Mac con aceleraciones reportadas de 2,17× a 3,39× en OptBench-Apple.
- Despliegue local con llama.cpp: el GGUF LoRA F16 permite aplicar el adaptador sobre el base en entornos sin CUDA o con recursos limitados.
- Investigación académica sobre ajuste fino de modelos de código: el adaptador sirve como caso de estudio reproducible de SFT con LoRA de rango 32 sobre 52 proyecciones.
- Evaluación comparativa de estrategias de reparación: el par de resultados 139/157 y 144/157 permite estudiar el impacto del feedback de verificador en tareas de programación.

## Benchmarks y rendimiento

| Evaluación | Entorno | Resultado |
|---|---|---|
| General | NVIDIA RTX PRO 6000, PEFT BF16, SDPA | 5/5 |
| Coding canary | NVIDIA RTX PRO 6000 | 47/50 |
| OptBench-v4 | NVIDIA RTX PRO 6000 | 51/60 |
| OptBench-v5h | NVIDIA RTX PRO 6000 | 41/42 |
| Tareas totales, primer intento | NVIDIA RTX PRO 6000 | 139/157 |
| Tareas totales, con reparaciones | NVIDIA RTX PRO 6000 | 144/157 |
| Coding canary | Apple Silicon | 47/50 |
| OptBench-Apple (MPS) | Apple Silicon | 3/3 (2,17×–3,39× de aceleración) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 156,3 GB e incluye adaptadores y artefactos derivados, pero el tamaño real de los pesos del base no se especifica; no debe inferirse del recuento de parámetros del Hub.
- GPU recomendadas: NVIDIA RTX PRO 6000 (Blackwell), entorno usado para las evaluaciones publicadas.
- Apple Silicon: soporte vía MLX-LM y MPS, con resultados reportados en OptBench-Apple.
- Cabe en GPU de consumo: no disponible (depende del base Muse-Glimmer-1.5-30B-Heretic, cuyos requisitos no se detallan).
- Opciones de despliegue: PEFT con transformers, MLX-LM, llama.cpp con GGUF LoRA.
- Latencia y throughput: no disponibles; solo se reportan aceleraciones relativas en Apple Silicon (2,17×–3,39×) sin línea base detallada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA especializados en generación de kernels CUDA) ni datos de referencia para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: requiere el base joshuaswarren/Muse-Glimmer-1.5-30B-Heretic en la revisión `fdafc22b83f1f66c0e238e76bdf3e1133d45b666`.
- Solo soporta inglés según la etiqueta de idioma; el rendimiento en otros idiomas no está documentado.
- La licencia researcher-reciprocity-license-1.0 es personalizada y puede imponer condiciones de reciprocidad para uso comercial o redistribución; conviene revisar el texto completo antes de producción.
- Los benchmarks publicados son internos (OptBench-v4, OptBench-v5h, coding canary) y no equivalen a evaluaciones estándar de la comunidad; no hay datos de MMLU, HumanEval ni GSM8K.
- Riesgo de alucinación en código generado: aunque hay verificación en la evaluación, en producción es necesario compilar y validar los kernels.
- El recuento de parámetros del Hub no está verificado y no debe usarse para dimensionar hardware.
- No hay información sobre sesgos, longitud de contexto efectiva ni comportamiento fuera del dominio de programación CUDA.
- La evaluación con reparaciones (144/157) asume un verificador externo; sin ese componente, el rendimiento esperado es el del primer intento (139/157).

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense
- Modelo base: https://huggingface.co/joshuaswarren/Muse-Glimmer-1.5-30B-Heretic
- Revisión del base: https://huggingface.co/joshuaswarren/Muse-Glimmer-1.5-30B-Heretic/tree/fdafc22b83f1f66c0e238e76bdf3e1133d45b666
- Licencia: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/blob/main/researcher-reciprocity-license-1.0.txt
- Recibo de evaluación (Blackwell CUDA): https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/blob/gen-8.2/gen8.2/eval_receipt.json
- Adaptador PEFT: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/tree/gen-8.2/gen8.2
- Adaptador MLX-LM: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/tree/gen-8.2/gen8.2/mlx
- GGUF LoRA F16: https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/blob/gen-8.2/SelfForge-30B-Dense-Gen8.2-F16-LoRA.gguf
