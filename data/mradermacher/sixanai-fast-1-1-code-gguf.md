# mradermacher/SixanAI-Fast-1.1-CODE-GGUF

## Resumen

SixanAI-Fast-1.1-CODE es un modelo de generación de código multilingüe desarrollado por SixanAI, distribuido en formato GGUF por mradermacher para su uso con llama.cpp y herramientas compatibles. La etiqueta del repositorio indica que deriva de la arquitectura Gemma 4 y que se ha ajustado mediante PEFT y TRL, lo que apunta a un fine-tuning de instrucciones sobre una base preconfeccionada. El modelo está orientado a tareas de programación y generación de código conversacional.

La ficha que nos ocupa corresponde a la versión cuantizada del modelo base `SixanAI/SixanAI-Fast-1.1-CODE`, publicada bajo licencia Apache 2.0. El repositorio incluye 16 archivos GGUF con cuantizaciones que van desde Q2_K (3,1 GB) hasta f16 (9,4 GB), además de dos suplementos multimodales `mmproj` (Q8_0 y f16), lo que sugiere soporte de entrada de imagen en el modelo base.

Es relevante para desarrolladores que quieran ejecutar un modelo de código en hardware local o con presupuesto limitado: las cuantizaciones Q4_K_S y Q4_K_M (3,5 GB) permiten inferencia en GPUs de consumo, y el conjunto de 16 variantes oferta flexibilidad entre calidad y huella de memoria. La disponibilidad de etiquetas `endpoints_compatible` indica compatibilidad con Text Generation Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (fine-tuning con PEFT/TRL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, y mmproj en Q8_0 y f16 |
| Idiomas soportados | multilingüe (sin desglose disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la familia Gemma 4 según las etiquetas del repositorio, y ha sido ajustado mediante PEFT y TRL, lo que indica un proceso de fine-tuning supervisado o de preferencias sobre una base ya entrenada. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

La variante GGUF conserva los suplementos multimodales `mmproj`, lo que sugiere que el modelo base acepta entrada visual además de texto. La cuantización fue realizada por mradermacher mediante el flujo habitual de `convert_type: hf` y `output_tensor_quantised: 1`, generando cuantizaciones estáticas sin imatrix (según indica la propia model card, las cuantizaciones ponderadas no estaban disponibles en el momento de la publicación).

## Capacidades

- Generación de código y tareas de programación (etiquetas `coding` y `code-generation`).
- Generación de texto conversacional (etiqueta `conversational`).
- Soporte multilingüe.
- Entrada multimodal a través de los archivos `mmproj` (Q8_0 y f16).
- Compatibilidad con Text Generation Inference (`endpoints_compatible`).
- Compatibilidad con llama.cpp y ecosistemas que consumen GGUF.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Autocompletado de código en IDE: la cuantización Q4_K_M (3,5 GB) puede ejecutarse en una GPU de consumo (por ejemplo, RTX 4060 Ti de 16 GB o superior) y servir como backend local para extensiones tipo Continue o similares.
- Generación de funciones y tests unitarios en pipelines de CI: el modelo puede invocarse mediante llama.cpp o TGI para producir borradores de tests a partir de descripciones o firmas de funciones.
- Asistente de documentación técnica: generar docstrings y documentación a partir de código fuente en múltiples lenguajes, aprovechando las capacidades multilingües.
- Revisión y refactorización de código en entornos con requisitos de privacidad: al ejecutarse en local con GGUF no requiere enviar código a servicios externos, lo que encaja en entornos regulados.
- Generación de código a partir de capturas o diagramas: los archivos `mmproj` habilitan entrada visual, útil para convertir maquetas o diagramas de arquitectura en esqueletos de código.
- Prototipado rápido en notebooks: la variante Q3_K_S (3,2 GB) permite cargar el modelo en máquinas con 8 GB de RAM/VRAM para pruebas exploratorias.
- Chat técnico multilingüe: atención a desarrolladores en distintos idiomas sobre dudas de programación, gracias a la etiqueta `conversational` y al soporte multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según la cuantización (tamaño del archivo + overhead de contexto y KV cache):
  - Q2_K (3,1 GB): ~4 GB.
  - Q3_K_M (3,3 GB): ~4,5 GB.
  - Q4_K_S / Q4_K_M (3,5 GB): ~5 GB.
  - Q5_K_M (3,7 GB): ~5,5 GB.
  - Q6_K (3,9 GB): ~6 GB.
  - Q8_0 (5,1 GB): ~7 GB.
  - f16 (9,4 GB): ~12 GB.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, así como en Apple Silicon con 16 GB o más de memoria unificada.
- GPUs de centro de datos recomendadas para producción: A100, H100, L40S; T4 también es viable para cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), Text Generation Inference (etiqueta `endpoints_compatible`), vLLM (con soporte GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SixanAI-Fast-1.1-CODE (GGUF) | no disponible | no disponible | Apache 2.0 | GGUF en HF, base en HF |
| Gemma 4 (base de la que deriva) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de código abierto de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas concretas sin incurrir en invenciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: intrínseco a modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad de código.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se declara pero sin desglose de idiomas.
- La cuantización Q3_K_M se marca en la model card como de calidad inferior; para producción se recomienda Q4_K_M o superior.
- La model card indica que las cuantizaciones ponderadas (imatrix) no estaban disponibles en el momento de la publicación; puede haber diferencias de calidad frente a versiones futuras.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base `SixanAI/SixanAI-Fast-1.1-CODE` por si impone condiciones adicionales.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de peso ni VRAM a partir de las etiquetas.
- La model card advierte explícitamente sobre no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SixanAI-Fast-1.1-CODE-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- Página de descarga del autor: https://hf.tst.eu/model#SixanAI-Fast-1.1-CODE-GGUF
- README de referencia de TheBloke (uso de GGUF): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
