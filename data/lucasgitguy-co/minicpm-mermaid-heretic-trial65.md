# Lucasgitguy-co/minicpm-mermaid-heretic-trial65

## Resumen

MiniCPM-V 4.7 1B Mermaid Heretic — Trial 65 BF16 es un modelo vision-lenguaje de 1.554 millones de parámetros publicado por el usuario Lucasgitguy-co en Hugging Face. Se trata de un ajuste fino (o variante experimental) sobre la arquitectura MiniCPM-V 4.7, orientado a la conversión de diagramas e imágenes en código Mermaid, es decir, la generación de diagramas textuales a partir de representaciones visuales. El pipeline declarado es `image-text-to-text` y los pesos se distribuyen en formato safetensors en BF16.

El modelo se enmarca en una colección de modelos denominados "Mermaid models" del mismo autor, e incorpora la etiqueta "heretic", que en la práctica habitual de la comunidad indica un proceso de desalineación o reducción de restricciones de seguridad respecto al modelo base. El repositorio incluye pesos, tokenizador, plantilla de chat y configuración del procesador, y existe una variante GGUF publicada por separado.

La relevancia de este checkpoint es limitada y experimental: la propia model card indica que no documenta datos de entrenamiento, procedimiento ni resultados de benchmarks, y que los ejemplos de uso son orientativos y no una medida de calidad. Con 103 descargas y ningún "like", debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-V 4.7 (`MiniCPMV4_7ForConditionalGeneration`), vision-lenguaje |
| Parametros totales | 1.554.476.272 (aprox. 1,55 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; variante GGUF publicada aparte (niveles no especificados) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La configuración declara la clase `MiniCPMV4_7ForConditionalGeneration`, propia de la familia MiniCPM-V 4.7, que combina un codificador visual con un modelo de lenguaje para tareas de imagen-a-texto. El checkpoint se distribuye en BF16 y requiere una versión de Transformers que incluya dicha arquitectura (la model card menciona Transformers 5.18.0). No se especifican detalles del componente de visión, del número de capas ni del mecanismo de atención en la información disponible.

En cuanto al entrenamiento, la model card es explícita: los datos de entrenamiento, el procedimiento y los resultados de evaluación no están documentados en los artefactos inspeccionados. Se enlazan dos conjuntos de datos relacionados del mismo autor (`mermaid-diagram-text-images` y `mermaid-text-en-nl`), pero la propia tarjeta advierte que estos enlaces no establecen el split exacto de entrenamiento de cada checkpoint. La etiqueta "heretic" sugiere un proceso de reducción de restricciones de alineación, aunque no se detalla la metodología.

## Capacidades

- Generación de código Mermaid a partir de diagramas o imágenes (caso de uso principal declarado).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`).
- Conversación multi-turno mediante plantilla de chat incluida en el repositorio.
- Procesamiento de instrucciones en inglés.
- Capacidad de razonamiento visual básica derivada del modelo base MiniCPM-V.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documentan capacidades de audio ni modo "thinking" explícito.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Conversión de diagramas a Mermaid en documentación técnica: el modelo recibe una captura de un diagrama de flujo o de clases y devuelve código Mermaid que el equipo puede insertar en Markdown; la model card recomienda validar siempre el resultado antes de usarlo.
- Digitalización de pizarras y bocetos de arquitectura: a partir de una foto de una pizarra con un esquema, generar una primera versión en Mermaid que sirva como borrador para el equipo de ingeniería.
- Generación de diagramas de secuencia a partir de capturas de herramientas de modelado: útil para migrar documentación heredada a formato texto versionable en Git.
- Apoyo a pipelines de documentación como código: integración en un flujo que reciba imágenes de diagramas y produzca fragmentos Mermaid para revisión humana antes de fusionar.
- Prototipado rápido de diagramas de entidad-relación: el modelo puede proponer un esquema Mermaid a partir de una imagen de un modelo de datos, acelerando la iteración inicial.
- Experimentación académica sobre modelos pequeños vision-lenguaje: con 1,55 mil millones de parámetros, sirve como banco de pruebas de bajo coste para estudiar ajuste fino en tareas de imagen-a-código.
- Evaluación de técnicas de desalineación ("heretic"): útil para investigadores que estudien el efecto de estos procesos sobre modelos multimodales pequeños, siempre en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación no están documentados en los artefactos inspeccionados y que los ejemplos de carga son orientativos, no una medida de calidad medida.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y del codificador visual; en la práctica, entre 4 y 6 GB según longitud de contexto y lote.
- En cuantización GGUF de 8 bits, los pesos bajan a unos 1,6 GB; en 4 bits, a unos 0,9 GB, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 solo si se necesita servir en lote a gran escala.
- Cabe en GPUs de consumo: sí, en modelos con 6 GB o más en BF16 y prácticamente cualquier GPU moderna con la variante GGUF cuantizada.
- Opciones de despliegue: Transformers (versión que incluya `MiniCPMV4_7ForConditionalGeneration`), llama.cpp u Ollama mediante la variante GGUF, y servidores compatibles con endpoints según la etiqueta `endpoints_compatible`. vLLM y TGI no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B Mermaid Heretic (este) | 1,55 B | no disponible | Apache 2.0 | Hugging Face | Ajuste específico para Mermaid, sin benchmarks |
| MiniCPM-V 4.7 base (OpenBMB) | ~1 B (variante) | no disponible en esta ficha | no disponible | Hugging Face | Modelo base multimodal; referencia de partida |
| Qwen2.5-VL 3B | ~3 B | 32k (según familia) | Apache 2.0 | Hugging Face | Alternativa multimodal de tamaño similar con benchmarks publicados |
| SmolVLM 2B | ~2 B | 8k (según variante) | Apache 2.0 | Hugging Face | Modelo vision-lenguaje pequeño orientado a eficiencia |

La comparación directa es difícil porque este checkpoint no publica métricas; los modelos alternativos de la tabla cuentan con evaluaciones públicas, mientras que aquí no hay datos verificables de rendimiento en tareas Mermaid ni en benchmarks multimodales generales.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentación del entrenamiento: no hay evidencia publicada de calidad en la tarea declarada.
- La etiqueta "heretic" implica un proceso de reducción de restricciones de seguridad; el modelo puede producir contenido que el modelo base rechazaría, con riesgo para despliegues en producción.
- Riesgo de alucinación en la generación de Mermaid: el código puede ser sintácticamente inválido o representar un diagrama distinto del de la imagen; la model card recomienda validar siempre la salida.
- Soporte de idioma limitado al inglés según la etiqueta `language: en`.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con entradas largas.
- Repositorio con muy poca tracción (103 descargas, 0 likes) y autor individual; no hay garantía de mantenimiento ni soporte.
- Aunque la licencia es Apache 2.0, deben conservarse los avisos de atribución de terceros y del proyecto upstream; la licencia de la herramienta Heretic es independiente de la de los pesos.
- Requiere una versión de Transformers que incluya la arquitectura `MiniCPMV4_7ForConditionalGeneration`; versiones anteriores fallarán al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-gguf
- Colección de modelos Mermaid: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Dataset de diagramas texto-imagen: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Dataset de texto original inglés/neerlandés: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-text-en-nl
- Informe técnico (referenciado en la model card): docs/paper.md, docs/paper.pdf y docs/citation.bib dentro del repositorio
- Guía de uso (Windows, Linux, macOS): docs/USAGE.md dentro del repositorio
