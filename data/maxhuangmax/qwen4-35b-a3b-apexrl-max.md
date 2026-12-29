# maxhuangmax/Qwen4-35B-A3B-ApexRL-Max

## Resumen
Qwen4-35B-A3B-ApexRL-Max (v3) es un ajuste fino de tipo post-entrenamiento con refuerzo (RL) sobre el modelo oficial Qwen/Qwen4-35B-A3B, publicado por el usuario maxhuangmax en Hugging Face. El modelo base es un transformer MoE de arquitectura qwen4_moe con 35B de parámetros totales y 3B activos, ventana de contexto de 1M de tokens y capacidad multimodal de visión y vídeo con pipeline image-text-to-text.

El ajuste se centra en mejorar capacidades de razonamiento, código, matemáticas y uso de agentes mediante RLVR (refuerzo con recompensas verificables), manteniendo aparentemente intactos los pesos de visión, MTP y embeddings por capa del modelo oficial. Los metadatos del Hub indican 56.823.261.843 parámetros en los pesos guardados y un repositorio de 113,7 GB en formato safetensors BF16.

Es relevante porque combina una arquitectura MoE de activación esparsa (3B activos) con contexto de 1M y modalidad nativa multimodal, y el autor publica además variantes cuantizadas (Strata v3, FP8 y GGUF en construcción) para desplegarlo en GPUs desde 12 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE) |
| Parámetros totales | 35B (56.823.261.843 en los pesos del Hub) |
| Parámetros activos | 3B |
| Longitud de contexto | 1M de tokens (salida nativa larga de 128K según la model card) |
| Tipos de cuantización | BF16 (repo principal); variantes anunciadas: Strata v3 (Compact-v3 15,26 GB / Balanced-v3 24,87 GB / Ultra 28,08 GB), FP8 (en construcción) y GGUF (en construcción) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y Strata v3 anunciados |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 35B de parámetros totales y 3B activos por token, con atención de contexto largo de hasta 1M de tokens, capacidad multimodal de visión y vídeo, y cuatro niveles nativos de esfuerzo de razonamiento (off / low / high / xhigh). El pipeline declarado es image-text-to-text.

El ajuste ApexRL-Max v3 es un post-entrenamiento con RLVR centrado en código, agentes y razonamiento. Según la model card, solo se actualizan los pesos de atención y MLP/MoE, dejando bit-idénticos los pesos de visión, MTP (multi-token prediction) y embeddings por capa, lo que permite reutilizar los ficheros complementarios oficiales (PLE-Q4, PLE-Q8_0, Vision.strata, MTP.strata y tokenizer). No se detalla en la información disponible el número de tokens de entrenamiento, la composición de los datos ni el uso de RLHF/DPO específico.

## Capacidades
- Generación de texto y razonamiento en múltiples niveles de esfuerzo mediante cuatro niveles nativos de reasoning_effort y etiquetas think.
- Capacidades multimodales de visión y vídeo (entrada de imagen y texto, y vídeo, según la model card).
- Generación de código en lenguajes como Python, Rust, SQL, GLSL, WebGL2, Canvas y OpenSCAD CAD.
- Uso de agentes y flujos multi-turno con tool calling según las tareas evaluadas en el harness del autor.
- Matemáticas y STEM avanzado (AIME 2025, GPQA-Diamond) .
- Contexto largo de 1M de tokens y salida larga nativa de 128K.
- Multilingüe limitado a inglés y chino.
- Capacidad de predicción multi-token (MTP) heredada del modelo base para decodificación acelerada.

## Casos de uso
- Asistentes de código con razonamiento multi-paso: el modelo soporta tool calling y razonamiento configurable por esfuerzo, por lo que puede usarse para resolver tareas de ingeniería con pasos intermedios verificables en pipelines de desarrollo.
- Análisis de documentación técnica con imágenes y diagramas: al aceptar entrada image-text-to-text, puede interpretar diagramas de arquitectura, esquemas de bases de datos o capturas de ficheros CAD y devolver explicaciones o código.
- Agentes sobre repositorios: las evaluaciones del autor incluyen SWE-bench Pro y Terminal-Bench con 100% de éxito en su sonda, lo que sugiere su uso en tareas de parcheo y gestión de comandos en entornos de shell.
- Generación de código gráfico y 3D: las tareas WebGL2, GLSL, canvas y OpenSCAD de la model card indican su uso para generar visualizaciones interactivas y modelos CAD desde especificaciones en lenguaje natural.
- Resolución de problemas matemáticos y científicos: con 92,5% en AIME 2025 y 86,87% en GPQA-Diamond medidos por el autor, puede usarse como tutor de razonamiento STEM en nivel avanzado.
- Atención al cliente bilingüe inglés-chino con historial extenso: la ventana de 1M de tokens permite mantener sesiones largas o incluir grandes bloques de documentación de producto como contexto.
- Evaluación y benchmarking interno: el autor publica ApexRL-Eval-Bench con 42 tareas ejecutables, reutilizable como suite para validar modelos derivados.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre vLLM 0.36.0 en Blackwell G4:

| Modelo | AIME 2025 (30Q) | GPQA-Diamond | ApexRL-Eval-Bench (42Q) | LiveCodeBench v6 | Media 4 suites |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Base (FP8) | 88,33% | 85,86% | 74,15% | 62,50% | 77,71% |
| ApexRL-1228 BF16 | 88,33% | 84,34% | 80,83% | 48,75% | 75,56% |
| ApexRL-Max v3 BF16 | 92,50% | 86,87% | 82,90% | 58,75% | 80,25% |

Otros datos declarados en la model card: 86,87% en GPQA-Diamond completo (172/198), 92,50% en AIME 2025 con avg@4 (111/120, cons@4 93,33%, pass@4 96,67%), y 100% (12/12) en una prueba de código generalizada no vista que incluye WebGL2, GLSL, 3D, canvas, OpenSCAD CAD, SVG XML, agentes multi-turno y Rust/SQL/Python. En la sonda de cinco ejes anunciada se reporta 83,3% (10/12) con Terminal-Bench, SWE-bench Pro y OSWorld al 100% en sus tareas. Se trata de mediciones autoinformadas, no de una evaluación independiente.

## Requisitos de hardware
- VRAM estimada: BF16 en vLLM 0.36.0 ocupa 69,1 GB de GPU más embeddings por capa (113,65 GB en disco según la tabla del autor); la variante Strata Balanced-v3 se recomienda para 24 GB de GPU y Compact-v3 para 12 GB.
- GPU recomendadas: Blackwell G4 para las cifras publicadas; también es viable en A100/H100 de 80 GB en BF16 con vLLM.
- En GPU de consumo: el BF16 no cabe, pero las variantes Strata v3 o la GGUF anunciada permiten ejecución en tarjetas de 16 a 24 GB; en Mac de 32 GB o 48 GB según el paquete.
- Despliegue: vLLM 0.36.0 (runtime con el que están validadas las métricas), llama.cpp/Ollama con los GGUF en preparación, y los paquetes Strata v3 propios del autor.
- Rendimiento: 160 tok/s a 1x en Blackwell G4 según la model card, frente a 158 tok/s del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Base | 35B / 3B activos | 1M | 77,71% media 4 suites | Apache-2.0 (según repo) | Hugging Face oficial |
| ApexRL-1228 | 35B / 3B activos | 1M | 75,56% media 4 suites | Apache-2.0 | Hugging Face |
| ApexRL-Max v3 | 35B / 3B activos | 1M | 80,25% media 4 suites | Apache-2.0 | Hugging Face |
| ApexRL-Max Strata v3 | 35B / 3B activos | 1M | Paridad no especificada (~96,8–97,6% según paquete) | Apache-2.0 | Hugging Face |

Alternativas externas con cifras publicadas en la información disponible: no disponible.

## Limitaciones y advertencias
- Los benchmarks son autoinformados por el autor y no hay evaluación independiente publicada; hay que tratarlos con cautela.
- Solo se soportan inglés y chino; no hay evidencia de rendimiento en castellano.
- El modelo es multimodal, por lo que existen riesgos de sesgo en la interpretación de imágenes y contenido.
- Riesgo de alucinación propio de un modelo generativo con razonamiento extensible; conviene validar salidas en producción.
- No se documenta la composición del dataset RL ni la procedencia de las recompensas verificables, lo que limita la auditoría del ajuste.
- La licencia apache-2.0 consta en los metadatos, pero el repo es un ajuste no oficial: verificar la licencia del modelo base antes de uso comercial.
- Los ficheros FP8 y GGUF están en construcción, por lo que no hay pesos cuantizados oficiales listos en el momento consultado.
- No se ofrecen métricas de seguridad, red-teaming ni robustez frente a prompt injection.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Strata v3: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-Strata
- Variante FP8 (en construcción): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-FP8
- Variante GGUF (en construcción): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-GGUF
- Dataset y harness ApexRL-Eval-Bench: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
