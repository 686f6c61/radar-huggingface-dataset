# EryriLabs/EryriLabs-TreigladLoop-4B-GGUF

## Resumen

EryriLabs-TreigladLoop-4B (GGUF) es la exportación cuantizada en formato GGUF del modelo base EryriLabs/EryriLabs-TreigladLoop-4B, el primer modelo de lenguaje autorregresivo galés (cymræg) con arquitectura de transformer en bucle (looped transformer) desarrollado por EryriLabs. Se construye sobre NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (arXiv:2612.47240) y se ha sometido a preentrenamiento continuado con 65,4 millones de tokens de texto galés con licencias permisivas para uso comercial, además de especialización en corrección de mutaciones consonánticas iniciales galesas (treiglad).

El modelo resuelve un problema muy concreto: la corrección automática y estructural de las mutaciones en galés, una regla gramatical compleja que ni los modelos multilingües genéricos ni los traductores cubren con fiabilidad. Con 4.116.202.816 parámetros totales, la variante GGUF permite ejecutar inferencia en CPU, portátiles y espacios de Hugging Face sin GPU, manteniendo la capacidad de controlar el número de iteraciones del bucle (k ∈ {1,2,3,4}) en tiempo de ejecución.

Su relevancia actual reside en combinar tres elementos poco habituales: arquitectura híbrida Gated DeltaProduct con bucles recurrentes, foco en una lengua minoritaria con datos verificados de procedencia limpia (sin filas CC-BY-NC ni SA) y un empaquetado GGUF listo para herramientas de llama.cpp con rama específica para Dory2. La licencia OpenMDW-1.1 y la cadena de datos permisivos lo hacen apto para despliegues comerciales, con las advertencias legales explícitas del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer en bucle híbrido Gated DeltaProduct (Dory2) |
| Parámetros totales | 4.116.202.816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card no indica ventana máxima; los ejemplos usan -n 96) |
| Tipos de cuantización | Q4_K_M (~2,7 GB), Q8_0 (~4,4 GB) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamaño total del repo 7,1 GB, incluido un paquete precompilado `tools/llama-cpp-dory2-linux-x64-cpu.tar.gz` (~15 MB) con `llama-server` y `llama-cli` para CPU Linux x64. El modelo base de referencia es EryriLabs/EryriLabs-TreigladLoop-4B y el ascendiente es nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura híbrida Gated DeltaProduct de NVIDIA Dory2.0-4B, que combina capas de atención con mecanismos de estado lineal y un bucle recurrente controlado en tiempo de ejecución. El número de bucles k se pasa con `--override-kv dory2.num_loops=int:2`; con k=2 el modelo ejecuta 76 pasadas de capa y obtiene un 93,0 % de corrección exacta sobre galés orgánico en held-out y un 56,2 % sobre plantillas no vistas. Este diseño reduce el coste de memoria frente a un transformer denso de parámetros equivalentes y permite ajustar el equilibrio calidad/latencia en inferencia sin reentrenar.

El entrenamiento parte de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 y añade 65,4 millones de tokens de preentrenamiento continuado con corpus 100 % permisivos para uso comercial: cymen-arfor/lleisiau-arfor (CC0-1.0), techiaith/llyw-cymru-cy-ogl y techiaith/cofnodycynulliad_en-cy (OGL-UK-3.0), techiaith/cardiff-university-tm-en-cy (CC-BY-4.0), HuggingFaceFW/fineweb-2 cym_Latn (ODC-BY-1.0), HuggingFaceTB/smoltalk (Apache-2.0) y techiaith/lecsicon-cymraeg-bangor (CC0-1.0). Se excluyen explícitamente filas CC-BY-NC, Share-Alike y CymraegBench. La especialización en treiglad se plantea como tarea de proofing estructurado con salida JSON (claves `has_error`, `error_word`, `corrected_word`, `radical`, `mutation_type`, `trigger_word`). La model card no detalla si hubo RLHF, DPO ni otras etapas de alineamiento.

## Capacidades

- Generación de texto en galés e inglés, con salida conversacional y modo de razonamiento opcional.
- Corrección de mutaciones consonánticas iniciales galesas (treiglad): identifica el error, la palabra corregida, la radical subyacente, el tipo de mutación (soft, nasal, aspirate, none) y la palabra disparadora.
- Salida estructurada en JSON apta para pipelines de proofing automático.
- Control dinámico del número de bucles (k ∈ {1,2,3,4}) para ajustar calidad frente a coste computacional.
- Modo de razonamiento con etiquetas think; se puede desactivar con `--reasoning-budget 0` o enviando la petición a `/completion` para proofing JSON directo.
- Compatibilidad con endpoints tipo OpenAI mediante `llama-server` (opción `--host 0.0.0.0 --port 7860`).
- Soporte de ejecución en CPU sin repacking (`--no-repack`), pensado para Spaces de Hugging Face.
- Capacidades de tool calling y agentes multi-paso: no documentadas en la información disponible.

## Casos de uso

- Corrección automática de textos en galés en plataformas editoriales y educativas: el modelo valida mutaciones consonánticas en frases como "Roedd hi'n mynd i Caerdydd ddoe" y devuelve un JSON con la corrección, lo que permite integrarlo en editores CMS o herramientas de revisión.
- Proofing de documentos oficiales bilingües (cy/en) en administraciones públicas de Gales: con salida estructurada se puede señalar la palabra errónea y su radical, facilitando informes de revisión auditables.
- Asistentes conversacionales en galés para servicios públicos o atención ciudadana en CPU, usando la variante Q4_K_M (~2,7 GB) en servidores sin GPU.
- Herramientas de aprendizaje de galés para estudiantes: la identificación del tipo de mutación (soft, nasal, aspirate) y la palabra disparadora permite generar explicaciones didácticas por capa gramatical.
- Generación de ejercicios y plantillas de evaluación sobre treiglad, validando automáticamente las respuestas de alumnos mediante el modo JSON.
- Despliegue en Spaces de Hugging Face o entornos edge: el binario precompilado `llama-cpp-dory2-linux-x64-cpu.tar.gz` y la cuantización Q4_K_M permiten levantar un `llama-server` con API compatible OpenAI en CPU Linux x64.
- Integración en pipelines de moderación o control de calidad lingüística en entornos de publicación: el modelo es adecuado por la trazabilidad de datos permisivos y su licencia OpenMDW-1.1.

## Benchmarks y rendimiento

Los únicos datos de rendimiento facilitados en la model card son métricas internas de la tarea de proofing de treiglad:

| Métrica | Valor | Condiciones |
|---|---|---|
| Corrección exacta sobre galés orgánico (held-out) | 93,0 % | k=2, 76 pasadas de capa |
| Corrección exacta sobre plantillas no vistas | 56,2 % | k=2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se ofrecen datos de comparación con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (~2,7 GB) cabe en GPUs de 4 GB o menos; Q8_0 (~4,4 GB) requiere ~5 GB de VRAM. Ambos formatos están diseñados también para ejecución en CPU.
- GPU recomendadas: no se especifican en la model card; por tamaño, el modelo es apto para RTX 3060, RTX 4060, RTX 4090, A100, H100 y cualquier GPU consumer con al menos 4-5 GB libres.
- Ejecución en CPU: soportada explícitamente con `--no-repack`; paquete precompilado para Linux x64 (`llama-cpp-dory2-linux-x64-cpu.tar.gz`).
- Opciones de despliegue: `llama.cpp` en la rama `nemotron-academia` de `shan18/llama.cpp` (necesaria para arquitectura `dory2`), `llama-cli` y `llama-server` con API compatible OpenAI. vLLM, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles. La ejecución con k=2 (76 pasadas) implica más coste que k=1; el autor recomienda k=2 como compromiso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs-TreigladLoop-4B-GGUF | 4.116.202.816 | no disponible | Galés, treiglad, looped transformer | OpenMDW-1.1 | Hub (GGUF) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | no disponible | no disponible | Base multilingüe Dory2 | OpenMDW-1.1 | Hub (BF16) |
| EryriLabs/EryriLabs-TreigladLoop-4B | 4.116.202.816 (según metadatos del GGUF) | no disponible | Galés, treiglad, pesos completos | OpenMDW-1.1 | Hub |

No se conocen en la información disponible otros modelos exponencialmente comparables especializados en mutación galesa ni alternativas GGUF de la misma categoría.

## Limitaciones y advertencias

- Estado del modelo: el repositorio tiene 0 descargas y 0 likes; su validación comunitaria es nula.
- Dependencia de un fork de llama.cpp: los GGUF solo funcionan correctamente con la rama `nemotron-academia` de `shan18/llama.cpp`; mainline de llama.cpp puede no soportar la arquitectura `dory2`.
- Sesgos: no se documenta análisis de sesgos; el entrenamiento se centra en galés e inglés y puede tener cobertura reducida en dialectos o registros no presentes en los corpus.
- Riesgo de alucinación: no se aportan evaluaciones; en tareas de proofing, la salida JSON debe validarse contra esquemas.
- Contexto: la longitud máxima no está documentada; los ejemplos usan `-n 96` y `--single-turn`, lo que sugiere contextos cortos en la práctica.
- Licencia: OpenMDW-1.1, con modelos de otros proveedores (ODC-BY, CC-BY, Apache-2.0, CC0, OGL-UK-3.0) que obligan a mantener atribuciones y avisos de paso.
- Descargo legal: el modelo se entrega "AS IS"; EryriLabs declina responsabilidad por salidas y usos derivados. Uso prohibido para fraude, suplantación, acoso, daño y actividades ilegales.
- Compatibilidad: no se ha verificado con vLLM, Ollama, TGI ni cuantizaciones distintas de Q4_K_M y Q8_0.
- Fecha del repositorio: creado el 2026-12-31 y actualizado minutos después (10:11 UTC); puede tratarse de un lanzamiento reciente o de metadatos preliminares.
- Evaluación sobre plantillas no vistas (56,2 %) es notablemente inferior al 93,0 % de galés orgánico, lo que indica baja generalización fuera de la distribución de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/EryriLabs-TreigladLoop-4B-GGUF
- Modelo base EryriLabs: https://huggingface.co/EryriLabs/EryriLabs-TreigladLoop-4B
- Modelo ascendiente NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper Dory2: https://arxiv.org/abs/2612.47240
- Fork llama.cpp con soporte dory2: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
- Licencia OpenMDW-1.1: https://openmdw.ai/
- Corpus citados: https://huggingface.co/cymen-arfor/lleisiau-arfor, https://huggingface.co/techiaith/llyw-cymru-cy-ogl, https://huggingface.co/techiaith/cofnodycynulliad_en-cy, https://huggingface.co/techiaith/cardiff-university-tm-en-cy, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/techiaith/lecsicon-cymraeg-bangor
