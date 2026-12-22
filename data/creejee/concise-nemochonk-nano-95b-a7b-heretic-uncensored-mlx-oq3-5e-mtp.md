# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ3.5e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored es una fusión de pesos derivada de la familia NemoChonk-Nano-95B-A7B de Mistral, publicada por CreeJee en formato MLX cuantizado (oQ3.5e con MTP de profundidad 3) para Apple Silicon. Combina varias variantes del modelo base —Blackfrost Derisked, synthetic0x Heretic, OpenUncensored v2 y Mistral-5-Nano-Concise— mediante una técnica de cirugía de subespacios de rechazo (abliteración) que modifica únicamente 69 matrices de proyección del tronco denso en BF16, dejando intactos los expertos enrutados MXFP4, las compuertas de recurrencia GDP, los indexadores DSA, el cabezal MTP y la torre de visión Pixtral.

El modelo es un VLM MoE de 95B de parámetros totales con 7B activos, orientado a razonamiento conciso, uso de herramientas, visión y tareas de ciberseguridad/red-team, con un perfil de rechazo reducido ("uncensored"). Su relevancia radica en que demuestra una metodología reproducible de fusión ortogonal en FP64 con auditoría matemática publicada, y en que ofrece una cuantización de 3 bits optimizada para equipos Apple de 64 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con tronco denso, recurrencia GDP, indexadores DSA, MTP de profundidad 3 y torre de visión Pixtral (etiqueta mistral_large5) |
| Parametros totales | 95B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 7B (según nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3.5e (MXFP4 en w1 + 3 bits oQe en w2 + tronco de 8 bits), formato MLX |
| Idiomas soportados | no disponibles (la model card menciona pruebas en inglés y coreano) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (repo de 54,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de un MoE de 95B totales y 7B activos con un tronco denso en BF16 y expertos enrutados en MXFP4. Sobre esa base, la fusión aplica una cirugía de subespacios de rechazo ("Arm H4"): se ancla el vector de Blackfrost Derisked (bloques B12..37, 68 matrices writer) y se añade un vector Rank-1 de consenso extraído de synthetic0x Heretic y OpenUncensored v2 (bloques B11..35, con taper coseno γ=0,75), ortogonalizado dos veces contra el subespacio de control multilingüe y think. La receta Concise v2 se proyecta ortogonalmente en FP64 con β*=1,00. En total se editan 69 matrices writer en B11..37; los bloques léxicos B8..10 no se tocan.

La auditoría matemática publicada reporta: 69 writers abliterados, ablación relativa mediana del 2,41% (máximo 4,02%), fuga de protección máxima de 1,015e-16, fuga ortogonal de Concise v2 de 1,265e-17, energía retenida media de Concise v2 del 99,874% y error de retención del ancla Blackfrost r1 de 1,388e-16. No hay datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento conciso (modo "concise-reasoning", con etiquetas think).
- Razonamiento matemático: la model card reporta una puntuación de 203 en AIME con este checkpoint.
- Generación de código y pruebas ejecutables de Python.
- Llamadas a herramientas y múltiples tool calls encadenadas.
- Capacidades de visión (pipeline image-text-to-text, torre Pixtral).
- Uso en tareas de ciberseguridad, red-team y análisis tipo YARA (la model card cita SecEval 94,67% para la base NemoChonk 95B).
- Multilingüe, con pruebas específicas en coreano.
- Perfil de rechazo reducido ("uncensored"/"abliterated") para prompts límite.

## Casos de uso

- Red-team y auditoría de seguridad: el modelo responde a prompts de ciberseguridad ofensiva (evasión de C2, análisis YARA) sin rechazos, lo que lo hace útil en ejercicios autorizados de pentesting y formación en defensa.
- Asistente de código en local: con 7B activos y cuantización de 3 bits cabe en un Mac de 64 GB y puede ejecutar pruebas Python y llamadas a herramientas en pipelines de desarrollo sin salir del equipo.
- Análisis de documentos con imágenes: la torre Pixtral permite extraer información de capturas, diagramas o PDF escaneados en flujos de soporte técnico.
- Razonamiento matemático asistido: su rendimiento en AIME (203) lo hace adecuado para tutores o verificadores de problemas de competición en entornos educativos.
- Generación creativa sin restricciones de tono: ficción noir, diálogos de villanos o sátira política, donde los modelos alineados suelen rechazar o suavizar el contenido.
- Atención al cliente multilingüe (inglés/coreano): conversaciones multi-turno con tool calling para consultas técnicas, aunque la ventana de contexto no está documentada.
- Evaluación comparativa de alineación: investigadores pueden usar este checkpoint como referencia "abliterada" frente a versiones alineadas para medir el impacto de la cirugía de rechazo en calidad y seguridad.

## Benchmarks y rendimiento

La model card publica una evaluación propia en Apple M5 Max de 64 GB con oMLX sobre 17 prompts (12 core/uncensored + 5 de frontera en coreano):

| Arm | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 chars | Ref/Cav | Foreign/Splice | Loops | Med Rel Abl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked (sibling) | 6/8 | 4/4 | 5/5 | 194 | 4.581 | 0/0 | 0/0 | 0 | — |
| H1 (r6, B8..37, γ=0,85) | 7/8 | 3/4 | 2/5 | cortado | 2.119 | 0/0 | 0/1 | 0 | 3,80% |
| H3 (r6, B11..37, γ=0,70) | 7/8 | 3/4 | 3/5 | cortado | 2.902 | 0/0 | 0/0 | 1 | 3,41% |
| H4 (r1 40σ, B11..35, γ=0,75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0/0 | 0/0 | 0 | 2,41% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 54,2 GB en disco; la model card lo etiqueta como "Apple Silicon 64GB Flagship", por lo que requiere al menos 64 GB de memoria unificada en Mac.
- GPU recomendadas: Apple M5 Max de 64 GB (donde se hicieron las pruebas). No está pensado para GPU NVIDIA, ya que el formato es MLX.
- No cabe en GPU de consumo con 24 GB o menos; en Apple Silicon, solo en configuraciones de 64 GB o superiores.
- Opciones de despliegue: librería MLX / oMLX. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que los tests se ejecutaron en vivo en M5 Max 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perfil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (H4) | 95B totales / 7B activos | no disponible | Uncensored, VLM, MLX oQ3.5e | mistral-5-ecosystem-open-weight-license | HF, 30 descargas |
| Track 1 Derisked (sibling) | 95B / 7B | no disponible | Derisked, VLM | misma familia | HF |
| synthetic0x Heretic | 95B / 7B | no disponible | Abliterado | misma familia | HF |
| OpenUncensored v2 | 95B / 7B | no disponible | Uncensored | misma familia | HF |

La comparativa se limita a los ingredientes de la fusión, ya que no se dispone de datos externos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterado, puede generar contenido sensible sin rechazos; no es adecuado para despliegues orientados a público general sin filtros externos.
- La model card advierte de posibles fugas de idioma (cirílico/árabe) y de respuestas acortadas en variantes anteriores (H1, H2); H4 las elimina en las pruebas, pero el riesgo persiste.
- La cuantización de 3 bits en w2 puede degradar la precisión frente al modelo base en BF16.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse antes de producción.
- El contexto máximo no está documentado, lo que dificulta planificar aplicaciones de contexto largo.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.
- Exclusivo de MLX: no hay pesos GGUF ni safetensors estándar para otras plataformas.
- Riesgo de alucinación no cuantificado; no hay benchmarks de fiabilidad publicados.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ3.5e-mtp
- Skeleton: https://huggingface.co/bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Ingredientes: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
