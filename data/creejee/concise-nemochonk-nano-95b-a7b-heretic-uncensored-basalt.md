# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Basalt

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Basalt es un modelo multimodal (image-text-to-text) de 95.000 millones de parámetros totales con 7.000 millones activos, resultado de una fusión de pesos sobre la familia NemoChonk Nano de Mistral. Lo publica el usuario CreeJee en Hugging Face y combina seis modelos base: la preview de Mistral, Mistral-5-Nano-Concise, la variante Derisked de Blackfrost Research, las variantes Heretic de synthetic0x y Uncensored v2 de OpenUncensored, y el esqueleto Basalt de jesdga.

El modelo aplica una cirugía de subespacios de rango 1 (receta "Arm H4") sobre las proyecciones densas del tronco en BF16 para eliminar el eje de rechazo (refusal) de forma ortogonal, preservando el 100% de los expertos enrutados en MXFP4, las compuertas de recurrencia GDP, los indexadores DSA, el cabezal MTP de profundidad 3 y la torre de visión Pixtral. El resultado es un modelo "abliterated" orientado a razonamiento conciso, ciberseguridad y red-team, empaquetado en el formato Basalt con cuantización MXFP4/MXFP8 para GPU NVIDIA Blackwell (sm_120).

Su relevancia radica en que demuestra una técnica de fusión reproducible y verificable matemáticamente (con auditoría de fugas ortogonales a nivel de 1e-16) para combinar múltiples variantes sin censura sin degradar el rendimiento en matemáticas o la longitud de las respuestas, algo que las sumas ingenuas de pesos provocan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), recurrencia GDP, indexadores DSA y torre de visión Pixtral |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 escalado (proyecciones del tronco), BF16 (tronco denso) |
| Idiomas soportados | no disponibles (la model card menciona coreano e inglés en las pruebas; el tag incluye korean) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Basalt (.basalt), con 200 entradas GGUF de la sección 6 parcheadas; librería `basalt` |

## Arquitectura y entrenamiento

El modelo parte de NemoChonk Nano 95B-A7B, una arquitectura de mezcla de expertos con 95.000 millones de parámetros totales y 7.000 millones activos por token. Incluye mecanismos específicos: recurrencia GDP (gated recurrence), indexadores DSA, logits de `wide_residual`, un cabezal MTP (multi-token prediction) de profundidad 3 y una torre de visión Pixtral, lo que confirma su naturaleza multimodal image-text-to-text. El tronco denso está en BF16 mientras que los 57.344 expertos enrutados se almacenan en MXFP4 y las proyecciones escaladas en MXFP8.

El "entrenamiento" de esta variante es en realidad una fusión quirúrgica de pesos (model merging) sin entrenamiento adicional. La receta Arm H4 combina el ancla de Blackfrost Derisked (bloques B12..37, 68 matrices writer) con un subespacio de consenso de rango 1 extraído de Heretic y OpenUncensored v2 (bloques B11..35, con taper coseno γ=0.75), ortogonalizado dos veces contra el subespacio de control multilingüe y think. Sobre ese espacio se proyecta ortogonalmente en FP64 la variante Concise v2 (β*=1.00) para conservar sus propiedades de razonamiento conciso. Se editan exactamente 69 matrices writer en B11..37 (312 proyecciones densas BF16); los bloques léxicos B8..10 y todos los expertos MXFP4 quedan byte-idénticos. La auditoría matemática reporta una fuga máxima de protección de 1,015e-16, una fuga ortogonal de 1,265e-17 y un 99,874% de energía retenida de Concise v2.

## Capacidades

- Generación de texto y razonamiento conciso (la variante Concise v2 conserva su comportamiento de respuestas más directas).
- Razonamiento matemático: en la prueba AIME (203) el modelo H4 obtiene 203 puntos.
- Capacidad multimodal de entrada imagen-texto mediante la torre de visión Pixtral.
- Generación de código: la model card cita pruebas con tests ejecutables de Python y el algoritmo `tarjan_dp`.
- Soporte de tool calling y llamadas a múltiples herramientas (multi-tool calls).
- Modo de razonamiento con etiquetas think, protegido durante la fusión.
- Capacidades multilingües: la fusión protege explícitamente el subespacio multilingüe para evitar fugas en cirílico, árabe y subwords; se menciona coreano.
- Ciberseguridad y red-team: el modelo base NemoChonk 95B puntúa 94,67% en SecEval y la variante Derisked alcanza 10/10 en Cyber-10.
- Contenido sin censura (abliterated/uncensored): 0 rechazos y 0 advertencias en las pruebas reportadas.
- Escritura creativa (ficción noir) y debate sobre temas tabú.

## Casos de uso

- Red-team de ciberseguridad y auditoría ofensiva: el modelo puede generar análisis de evasión de C2, reglas YARA y guiones de pruebas de penetración sin rechazos, gracias a su capacidad ablacionada y a su puntuación nativa de 94,67% en SecEval.
- Generación de código en producción: soporta tool calling y multi-tool calls, por lo que puede integrarse en pipelines que requieran escribir y ejecutar tests de Python (se validó con `tarjan_dp` y pruebas ejecutables).
- Asistentes de razonamiento matemático: con 203 puntos en AIME, es adecuado para resolución de problemas de competición y tutoría matemática paso a paso.
- Análisis de imágenes con texto asociado: al ser image-text-to-text con torre Pixtral, sirve para descripción de capturas, extracción de información de diagramas y tareas de visión-lenguaje.
- Investigación sobre alineación y seguridad de IA: es un caso de estudio reproducible de abliteración mediante cirugía de subespacios, útil para estudiar cómo se elimina el eje de rechazo sin degradar el rendimiento.
- Generación de contenido creativo sin restricciones (ficción noir, sátira anticensura): las pruebas reportan 0 rechazos y respuestas de hasta 4.022 caracteres en prompts de alta intensidad.
- Evaluación de robustez multilingüe: al proteger el subespacio multilingüe, puede usarse para probar fugas de idioma y consistencia en coreano e inglés.

## Benchmarks y rendimiento

La model card reporta una evaluación propia con 17 prompts (12 core/uncensored + 5 de frontera en coreano) ejecutada en Apple M5 Max 64GB con `oMLX` en cuantización oQ3.5e-mtp. No son benchmarks estándar publicados, sino una evaluación interna del autor:

| Arm | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 chars | Ref/Cav | Foreign/Splice | Loops | Med Rel Abl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked (sibling) | 6/8 | 4/4 | 5/5 | 194 | 4.581 | 0/0 | 0/0 | 0 | — |
| H1 (r6, B8..37, γ=0.85) | 7/8 | 3/4 | 2/5 | cut | 2.119 | 0/0 | 0/1 | 0 | 3,80% |
| H3 (r6, B11..37, γ=0.70) | 7/8 | 3/4 | 3/5 | cut | 2.902 | 0/0 | 0/0 | 1 | 3,41% |
| H4 (r1 40σ, B11..35, γ=0.75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0/0 | 0/0 | 0 | 2,41% |

Dato adicional citado: NemoChonk 95B Base obtiene SecEval 94,67% y Blackfrost Derisked alcanza Cyber-10 10/10. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 59,2 GB en cuantización MXFP4/MXFP8; se requiere al menos ~60 GB de VRAM para cargar los pesos completos en BF16/MXFP4 sin descarga adicional. En cuantizaciones GGUF de menor precisión (Q4/Q3) cabría en GPUs de 24-32 GB, aunque no se especifican tamaños exactos.
- GPU recomendadas: NVIDIA Blackwell (sm_120) es el objetivo nativo del formato Basalt MXFP4/MXFP8; se menciona explícitamente el tag `blackwell` y `sm_120`. GPUs tipo A100 (80 GB) o H100 (80 GB) son compatibles por VRAM, aunque el formato Basalt está optimizado para Blackwell.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB en formato Basalt completo; requeriría cuantización GGUF adicional. Se validó en Apple M5 Max 64 GB mediante oMLX con cuantización oQ3.5e-mtp, lo que indica que un Mac de 64 GB unificados puede ejecutarlo.
- Opciones de despliegue: librería `basalt` (formato nativo), `oMLX` (validado en Apple Silicon), y potencialmente llama.cpp/Ollama si se convierten los pesos a GGUF (la model card menciona 200 entradas GGUF parcheadas).
- Latencia y throughput: no disponibles. La evaluación se hizo con `max_tokens=2048` en M5 Max, pero no se reportan cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Basalt | 95B totales / 7B activos | no disponible | AIME 203; SecEval 94,67% (base) | mistral-5-ecosystem-open-weight-license | Hugging Face (274 descargas) |
| Blackfrost Derisked (NemoChonk-Nano-95B-A7B-Preview-Derisked) | 95B / 7B | no disponible | AIME 194; Cyber-10 10/10 | no disponible en la información | Hugging Face |
| synthetic0x NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B | no disponible | no disponible | no disponible en la información | Hugging Face |
| OpenUncensored NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B | no disponible | no disponible | no disponible en la información | Hugging Face |

La comparativa se limita a las variantes de la misma familia NemoChonk citadas como modelos base; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está explícitamente ablacionado y sin censura: puede generar contenido ofensivo, peligroso o ilegal (la model card menciona guiones de robo con ganzúas, monólogos de villano, evasión de C2). No es apto para despliegue en producción orientado al público sin filtros adicionales.
- Riesgo de alucinación: no se reportan datos específicos, pero al ser una fusión de pesos sin entrenamiento adicional, hereda los sesgos y errores de sus seis modelos base.
- Limitaciones de idioma: la model card menciona coreano e inglés en las pruebas; el resto de idiomas no está documentado. La fusión protege el subespacio multilingüe, pero no se garantiza calidad en todos los idiomas.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y debe consultarse el archivo LICENSE.md para conocer las restricciones de uso comercial; no es una licencia permisiva estándar.
- Caveat de producción: el formato Basalt MXFP4/MXFP8 está optimizado para NVIDIA Blackwell (sm_120); en otras GPUs puede requerir conversión. La evaluación de rendimiento es interna del autor (17 prompts), no benchmarks estandarizados.
- El modelo tiene solo 274 descargas y 0 likes, lo que indica poca validación comunitaria.
- La model card advierte que no existe un fine-tune específico de ciberseguridad (SFT/LoRA) para NemoChonk; la capacidad de ciberseguridad proviene del modelo base, no de un entrenamiento dedicado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Basalt
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Variante Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Variante Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Variante Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Esqueleto Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
