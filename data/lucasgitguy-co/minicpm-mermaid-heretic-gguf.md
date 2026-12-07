# Lucasgitguy-co/minicpm-mermaid-heretic-gguf

## Resumen

MiniCPM-V 4.7 1B Mermaid Heretic es un modelo de visión-lenguaje (image-text-to-text) derivado de la familia MiniCPM-V, especializado en la conversión de imágenes de diagramas a código Mermaid. El autor del checkpoint es Lucasgitguy-co, que parte de su propio modelo base `Lucasgitguy-co/minicpm-mermaid-heretic` y lo publica en formato GGUF para inferencia local. La variante "Heretic" hace referencia a un proceso de modificación (desabridging o supresión de rechazos) aplicado sobre el modelo original, aunque la model card no documenta los detalles del procedimiento.

El modelo tiene 1.780.767.040 parámetros totales (aproximadamente 1,78 mil millones) y se distribuye como un artefacto cuantizado Q4_K_M de 0,672 GB junto a un proyector de visión F16 de 1,109 GB. El repositorio ocupa 6,0 GB e incluye además cuantizaciones dinámicas Q3_K_M, Q4_K_M y Q5_K_M, un bundle de un solo archivo y material de calibración. Está pensado para ejecutarse en llama.cpp mediante `llama-mtmd-cli`, lo que permite inferencia multimodal en hardware de consumo.

Su relevancia práctica radica en el nicho: automatizar la transcripción de diagramas a Mermaid, un formato de texto muy extendido en documentación técnica, wikis y repositorios. Al ser un modelo de 1B cuantizado a 4 bits, el coste de despliegue es muy bajo, aunque la model card no aporta resultados de benchmarks ni detalles del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en MiniCPM-V 4.7 (transformer multimodal con proyector de visión); detalles no disponibles |
| Parametros totales | 1.780.767.040 (aprox. 1,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (principal); dinamicas Q3_K_M, Q4_K_M, Q5_K_M; proyector de visión en F16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; el repo GGUF incluye `model-Q4_K_M.gguf`, `mmproj-model-f16.gguf` y bundle de un archivo) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de un checkpoint MiniCPM-V, una familia de modelos de visión-lenguaje que combina un codificador visual con un modelo de lenguaje y un proyector que alinea ambos espacios. El repositorio separa explícitamente el modelo de lenguaje cuantizado (`model-Q4_K_M.gguf`, 0,672 GB) del proyector de visión en F16 (`mmproj-model-f16.gguf`, 1,109 GB), y ambos deben cargarse conjuntamente para procesar imágenes. No se documenta la arquitectura interna del codificador visual ni del transformer de lenguaje en los artefactos inspeccionados.

La model card indica explícitamente que los datos de entrenamiento, el procedimiento de entrenamiento y los resultados de benchmarks no están documentados en los artefactos inspeccionados. El autor remite a la carpeta `training/` del modelo base para explicar cómo se entrenó y cómo reajustarlo. La modificación "Heretic" (orientada a reducir rechazos) se menciona en el nombre y en la licencia, pero no se detalla su metodología. Sí se documenta el proceso de cuantización dinámica: se usó una importance matrix (`imatrix.gguf`) generada con el propio conjunto de calibración del modelo, asignando más bits a embeddings, salida, atención V, FFN down y bloques de borde. La divergencia KL frente a BF16 en texto reservado (no visto por la imatrix) mejora claramente respecto a cuantizaciones planas del mismo tipo (por ejemplo, Q4_K_M dinámico: 0,045069 frente a 0,096127 del plano). La calibración y la medición de KL se hicieron solo con texto, por lo que no se midió la calidad imagen-a-texto.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Conversión de imágenes de diagramas a código Mermaid, que es el propósito declarado del modelo.
- Procesamiento de imágenes mediante el proyector de visión F16 cargado junto al modelo de lenguaje.
- Ejecución local en llama.cpp con soporte para la arquitectura MiniCPM-V 4.7 y su proyector.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado (`en`).
- Modo thinking, visión, audio u otras capacidades especiales: no disponible (solo visión confirmada por el pipeline y los archivos mmproj).

## Casos de uso

- Documentación técnica automatizada: dado un diagrama de arquitectura o de flujo exportado como PNG, el modelo genera el bloque Mermaid correspondiente que se inserta directamente en un README o en una wiki, evitando la transcripción manual.
- Migración de diagramas heredados: convertir imágenes de diagramas de herramientas propietarias (Visio, draw.io exportado) a Mermaid versionable en Git, de modo que los cambios se revisen como diffs de texto.
- Generación de diagramas en pipelines de documentación: integrar el modelo en un script que recorra una carpeta de imágenes y produzca archivos `.mmd`, con revisión humana posterior dado que no hay benchmarks publicados.
- Asistencia en entornos educativos: profesores y alumnos convierten diagramas de apuntes o pizarras en código Mermaid editable para material docente.
- Prototipado en local sin GPU dedicada: al ocupar el modelo Q4_K_M unos 0,67 GB y el proyector 1,11 GB, puede ejecutarse en portátiles con llama.cpp, útil para pruebas rápidas de conversión de diagramas.
- Indexación y búsqueda de diagramas: transformar un repositorio de imágenes de diagramas en representaciones Mermaid indexables por texto, habilitando búsquedas semánticas sobre su contenido estructural.
- Automatización de informes técnicos: generar diagramas de secuencia o de clases a partir de capturas incluidas en tickets o informes, con el modelo como primer paso y validación humana del Mermaid resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks no están documentados en los artefactos inspeccionados. El único dato cuantitativo de calidad es la divergencia KL de las cuantizaciones dinámicas frente a BF16 en texto reservado:

| Archivo | MiB | KLD | Plano MiB | Plano KLD |
|---|---:|---:|---:|---:|
| `minicpm-mermaid-heretic-dyn-Q3_K_M.gguf` | 626,4 | 0,226672 | 553,8 | 0,372089 |
| `minicpm-mermaid-heretic-dyn-Q4_K_M.gguf` | 773,8 | 0,045069 | 646,0 | 0,096127 |
| `minicpm-mermaid-heretic-dyn-Q5_K_M.gguf` | 892,0 | 0,011142 | 720,3 | 0,023721 |

Estos valores miden solo la fidelidad de la cuantización respecto a BF16 en texto, no la calidad del modelo en su tarea objetivo (imagen a Mermaid).

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 0,672 GB y el proyector F16 1,109 GB; en total, alrededor de 1,8 GB de pesos, más overhead de contexto y runtime. Cabe holgadamente en GPUs de 4 GB o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, RTX 4090); también funciona en CPU, aunque la latencia será mayor.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs actuales con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (requiere una build que soporte MiniCPM-V 4.7 y su proyector); el autor indica que llama.cpp `-hf`, Ollama y LM Studio seleccionan los archivos separados, no el bundle. El bundle de un solo archivo no puede ejecutarse directamente en llama.cpp y debe desempaquetarse con `gguf_bundle.py`.
- Latencia y throughput: no disponibles; la model card no proporciona mediciones y el ejemplo de uso no fue probado como parte de la actualización de la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B Mermaid Heretic (este) | 1,78 B | no disponible | GGUF | Apache 2.0 | Diagramas a Mermaid, cuantizado |
| MiniCPM-V 4.7 1B (base upstream) | ~1,78 B | no disponible en esta ficha | safetensors/GGUF | según upstream | Vision-lenguaje general |
| Otros modelos visión-lenguaje de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de alternativas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados: la calidad en la tarea de imagen a Mermaid no está medida ni documentada.
- La calibración y la divergencia KL de las cuantizaciones se hicieron solo con texto; la calidad imagen-a-texto de las cuantizaciones dinámicas no se evaluó.
- El modelo solo declara inglés (`en`); no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La modificación "Heretic" (reducción de rechazos) puede aumentar la probabilidad de respuestas no deseadas o de contenido que el modelo original rechazaría; no se documenta su metodología ni sus efectos.
- Riesgo de alucinación inherente a los modelos de lenguaje: el Mermaid generado puede ser sintácticamente inválido o no corresponder al diagrama; se recomienda validación automática y revisión humana.
- La licencia Apache 2.0 se aplica a los artefactos del modelo, pero la model card advierte de que la licencia de la herramienta Heretic es independiente y de que deben conservarse las atribuciones upstream y los avisos de terceros al redistribuir.
- El bundle de un solo archivo no es ejecutable directamente por llama.cpp; requiere desempaquetado previo.
- El ejemplo de uso de `llama-mtmd-cli` no fue probado de extremo a extremo según la propia documentación; conviene verificar el soporte de MiniCPM-V 4.7 en la build de llama.cpp utilizada.
- Longitud de contexto no documentada: no se puede garantizar el manejo de diagramas muy grandes o conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-gguf
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Colección de modelos Mermaid: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Dataset de diagramas texto-imagen: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Dataset de texto original inglés/neerlandés: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-text-en-nl
- Carpeta de calibración del modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic/tree/main/calibration
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Informe técnico (referenciado en la model card): docs/paper.md y docs/paper.pdf dentro del repositorio
