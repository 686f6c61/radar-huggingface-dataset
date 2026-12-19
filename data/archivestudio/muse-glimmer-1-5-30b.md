# ArchiveStudio/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text: acepta entradas de texto, imagen y vídeo, y genera texto. Su diseño está orientado a flujos de trabajo agénticos y programación, con un énfasis explícito en el despliegue local eficiente.

El modelo se construye sobre la arquitectura de Muse Glimmer 1.0 e incorpora un codificador de percepción dedicado (ViT-G/14 de unos 1,8B parámetros). Frente a la versión anterior, mantiene el mismo tamaño pero mejora las capacidades agénticas y de código, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, amplía el contexto hasta más de 1 millón de tokens y acelera la inferencia local mediante destilación con conciencia de cuantización y decodificación especulativa.

Su relevancia actual radica en que combina contexto ultralargo, multimodalidad nativa y esquemas de cuantización optimizados (NVFP4 e INT4) pensados para hardware de consumo, junto con un motor de inferencia propio (muse-inference) y borradores DFlash-2 para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de vision; 29.776.626.688 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4 (QAD), INT4w/INT8a (QAD); W4A16 para runtimes sin aceleracion nativa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes cuantizadas NVFP4 e INT4; GGUF (Q4_1 / Q8_0 en el codificador de percepcion) |

Datos adicionales de arquitectura: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuertas (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, codificacion posicional RoPE (θ = 500.000) solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen. Fecha de corte de conocimiento: 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un patron de atencion hibrido que alterna tres capas locales (ventana deslizante de 2048) por cada capa global, lo que reduce el coste computacional del contexto largo. La codificacion posicional RoPE se aplica unicamente en las capas locales. La atencion usa GQA con una ratio 16:1 (32 cabezas de consulta frente a 2 de clave/valor), lo que disminuye el tamaño de la caché KV. El codificador de percepcion es un ViT-G/14 de unos 1,8B parámetros con 50 capas, anchura 1536 y tamaño de parche 14.

Los datos de entrenamiento proceden de contenido multimodal de fuentes publicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. No se especifica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Las innovaciones técnicas destacables incluyen la destilación con conciencia de cuantización (QAD) para generar los esquemas NVFP4 e INT4 a partir del modelo BF16, la decodificación especulativa mediante borradores DFlash-2 (unos 2,8B parámetros, 5 capas, QAT W4A16) y el motor muse-inference basado en PyTorch, ExecuTorch y Helion, que aprovecha la fusión de kernels para mejorar la utilización de cómputo en inferencia local.

## Capacidades

- Generacion de texto y razonamiento en tareas complejas de multiples pasos.
- Programacion y tareas de codigo, con enfasis declarado en flujos agénticos.
- Comprension multimodal: entrada de texto, imagen y video; salida de texto.
- Soporte de tool calling y function calling, con secuencias de llamadas a herramientas mas concisas.
- Soporte de agentes y razonamiento multi-paso con trazas de razonamiento mas cortas.
- Manejo de contexto ultralargo (1M+ tokens) para tareas de codigo y agentes de larga duracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes autonomos de programacion: el modelo puede ejecutar tareas de codigo de multiples pasos con llamadas a herramientas y mantener el estado a lo largo de sesiones largas gracias a su contexto de 1M+ tokens, lo que permite trabajar sobre repositorios completos sin truncar.
- Asistentes de desarrollo integrados en CI/CD: con soporte de tool calling, puede invocarse desde pipelines para revisar cambios, generar parches o diagnosticar fallos de compilacion dentro de un flujo automatizado.
- Analisis de documentacion tecnica con imagenes: al aceptar entradas de imagen y video, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o esquemas y responder preguntas sobre ellos.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno con contexto largo y puede procesar imagenes enviadas por el usuario (capturas, fotos de productos) para resolver incidencias.
- Despliegue local en estaciones de trabajo: las variantes cuantizadas NVFP4 e INT4, junto con muse-inference, permiten servir el modelo en hardware de consumo con un servidor HTTP local al que apuntar aplicaciones existentes.
- Procesamiento de video para analisis de contenido: la entrada de video permite resumir o extraer informacion de grabaciones, con hasta 4.096 tokens visuales por imagen.
- Automatizacion de tareas ofimaticas con agentes: la combinacion de contexto largo y tool calling permite orquestar secuencias de acciones sobre herramientas externas con trazas de razonamiento reducidas, lo que baja el coste por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de precision media de las variantes cuantizadas frente al modelo BF16: 1,3 % para NVFP4 y 2,0 % para INT4.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explicita; el repositorio de pesos completos ocupa 59,6 GB, lo que da una referencia del espacio en disco necesario.
- Variantes cuantizadas: NVFP4 e INT4 tienen un consumo de memoria similar entre si y estan pensadas para reducir la huella frente a BF16.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 (Tensor Cores nativos); hardware con operaciones INT8 nativas para INT4, incluyendo Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPU de AMD e Intel y CPU.
- Runtimes sin aceleracion nativa de NVFP4 o INT8 pueden servir ambos formatos en W4A16 con activaciones BF16/FP16.
- Opciones de despliegue: motor muse-inference (servidor HTTP local con soporte de tool calling y multi-sesion), libreria transformers y formatos GGUF (Q4_1 / Q8_0 en el codificador de percepcion). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; debe asumirse el riesgo habitual de los modelos generativos.
- Limitaciones de contexto o idioma: el soporte multilingue no esta detallado; la longitud de contexto es de 1M+ tokens, pero no se especifica el rendimiento en el extremo de esa ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo se publica en diciembre de 2026 y, segun la propia model card, el soporte nativo en motores upstream aun no esta disponible; hasta entonces es necesario seguir la guia de inicio (GETTING_STARTED.md) y el motor muse-inference.
- Las variantes cuantizadas introducen una perdida de precision media de 1,3 % (NVFP4) y 2,0 % (INT4) frente a BF16.
- El repositorio aparece con 0 descargas y 0 likes en el Hub, y el autor listado es ArchiveStudio, mientras que la model card atribuye el modelo a Meta Superintelligence Labs; conviene verificar la procedencia antes de usarlo en produccion.
- La fecha de corte de conocimiento es 2026-02-28, por lo que no conoce eventos posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/ArchiveStudio/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de KV cache: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
