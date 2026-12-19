# ml-resources/Muse-Glimmer-1.5-30B

## Resumen
Muse Glimmer 1.5 30B es un modelo de lenguaje causal multimodal de 29,6 mil millones de parámetros (29.776.626.688 pesos en el repositorio del Hub) desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Combina un transformer causal denso de 52 capas con un encoder de percepción ViT-G/14 de unos 1,8B de parámetros, lo que le permite aceptar entradas de texto, imagen y vídeo y producir salida textual.

El modelo está orientado a flujos de trabajo agénticos y a generación de código, con énfasis explícito en despliegue local eficiente. Frente a Muse Glimmer 1.0 mantiene el tamaño pero mejora las capacidades de codificación y de uso de herramientas, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplía el contexto hasta más de 1 millón de tokens mediante entrenamiento en contexto extendido.

Su relevancia práctica está en la combinación de contexto muy largo, multimodalidad nativa y dos esquemas de cuantización (NVFP4 e INT4) obtenidos por destilación consciente de cuantización (QAD) y acompañados de drafters DFlash-2 para decodificación especulativa, lo que facilita su ejecución en hardware de consumo y en GPUs Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 pesos en el Hub, incluyendo encoder visual) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4, INT4 (INT4w/INT8a) con QAD; encoder de percepción en PTQ mixto (NVFP4/MXFP8 e INT4/INT8, Q4_1/Q8_0 en GGUF); drafter DFlash-2 en W4A16 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); cuantizaciones GGUF mencionadas para el encoder de percepción |

Detalles adicionales de arquitectura declarados por el autor:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Tamano de ventana deslizante | 2048 |
| Atencion con compuerta (gated attention) | Si |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia del FFN | 19.968 |
| Codificacion posicional | RoPE (θ = 500.000), solo en capas locales |
| Encoder de percepcion | ~1,8B, ViT-G/14, 50 capas, anchura 1536, patch 14 |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |
| Tamano del repositorio | 59,6 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer causal denso con un patrón de atención híbrido que alterna tres capas locales con ventana deslizante de 2048 tokens por cada capa global, repitiendo el ciclo [Local, Local, Local, Global]. La atención usa GQA con relación 16:1 (32 cabezas de consulta y 2 de clave/valor), gated attention y RoPE con θ = 500.000 aplicado únicamente en las capas locales. El FFN es SwiGLU con dimensión intermedia de 19.968. El encoder de percepción es un ViT-G/14 de 50 capas y anchura 1536, con un máximo de 4.096 tokens visuales por imagen.

Los datos de entrenamiento proceden de contenido multimodal de fuentes públicas, datos provistos por terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La model card no indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se documenta el uso de destilación consciente de cuantización (QAD) para producir los esquemas NVFP4 e INT4 a partir del modelo BF16, y el emparejamiento con drafters DFlash-2 (unos 2,8B de parámetros, 5 capas, QAT W4A16) para decodificación especulativa.

En cuanto a cuantización, el esquema NVFP4 usa bloques 1x16 con escalas de bloque FP8 y escala de tensor FP32 en pesos, activaciones NVFP4 solo en capas FFN (proyecciones de atención y lm_head en BF16) y caché KV global en NVFP4 sin escala global; el esquema INT4 usa cuantización asimétrica con grupo 256 y escalas/zero-points FP16 en pesos, activaciones INT8 simétricas por token dinámicas en todas las capas lineales y caché KV global en INT4 asimétrico con grupo 32. El autor reporta una pérdida media de precisión del 1,3 % para NVFP4 frente al 2,0 % para INT4.

## Capacidades
- Generación de texto y razonamiento en modo conversacional (pipeline `image-text-to-text`).
- Comprensión multimodal nativa de imagen y vídeo como entrada, con salida textual.
- Generación y edición de código, con mejoras específicas en tareas de programación complejas respecto a la versión 1.0.
- Soporte de tool calling y function calling, con secuencias de llamadas más concisas que en la versión anterior.
- Capacidades agénticas: ejecución de tareas multi-paso y flujos de trabajo de larga duración.
- Manejo de contexto largo de más de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Modo de razonamiento eficiente: el autor indica trazas de razonamiento más cortas para reducir sobrecoste computacional (etiquetas think en la model card).
- Decodificación especulativa mediante drafters DFlash-2 para acelerar la inferencia local.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistentes de programación en IDE: el modelo puede mantener sesiones largas de refactorización sobre repositorios completos gracias al contexto de 1M+ tokens y a su soporte de tool calling, invocando herramientas de búsqueda, edición y ejecución de tests dentro del bucle agéntico.
- Agentes autónomos de resolución de incidencias: con decodificación especulativa y trazas de razonamiento más cortas, resulta adecuado para agentes que encadenan varios pasos (leer logs, localizar el fallo, proponer parche, validar) con coste por tarea reducido.
- Análisis de documentación técnica con imágenes: al aceptar imagen y vídeo, puede extraer información de diagramas de arquitectura, capturas de pantalla de errores o esquemas de circuitos junto con el texto que los acompaña.
- Automatización de soporte técnico multi-turno: la ventana de 1M+ tokens permite arrastrar historiales extensos y adjuntos visuales sin truncar el contexto de conversaciones largas.
- Revisión de código en pipelines de CI/CD: integrado mediante el servidor HTTP local de `muse-inference`, puede recibir diffs y ficheros de contexto y emitir revisiones o sugerencias de parche como paso adicional del pipeline.
- Despliegue local en estaciones de trabajo: las variantes NVFP4 e INT4 con QAD permiten ejecutar el modelo en GPUs Blackwell o en hardware con operaciones INT8 nativas (Apple M5+, GPUs NVIDIA pre-Blackwell, AMD/Intel y CPU) sin salir del equipo del desarrollador.
- Procesado de vídeo para extracción de eventos: con hasta 4.096 tokens visuales por imagen y entrada de vídeo, puede resumir o etiquetar contenido audiovisual en flujos de catalogación.
- Generación de documentación técnica a partir de capturas y especificaciones: combina la entrada de imagen con generación de texto estructurado para producir manuales o notas de versión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card se interrumpe en la sección "Benchmarks" sin incluir la tabla de resultados. El único dato cuantitativo de rendimiento disponible es la pérdida media de precisión por cuantización reportada por el autor: 1,3 % para NVFP4 y 2,0 % para INT4 frente al modelo en precisión completa.

## Requisitos de hardware
- VRAM estimada en BF16: el repositorio ocupa 59,6 GB, por lo que la inferencia en BF16 requiere del orden de 60 GB de VRAM solo para pesos, más caché KV y activaciones; no cabe en GPUs de consumo.
- VRAM estimada en NVFP4 o INT4: el autor indica que ambos esquemas tienen un consumo de memoria similar; no se proporciona la cifra exacta en la información disponible. Como referencia, la cuantización a 4 bits de unos 29,6B de parámetros sitúa los pesos en torno a 15-18 GB, sin contar el encoder de percepción, el drafter DFlash-2 (~2,8B) y la caché KV.
- GPU recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 nativos para el esquema NVFP4; hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel y CPU) para el esquema INT4. Para BF16 se requiere hardware de centro de datos con ~60 GB o más de VRAM (no se especifican modelos concretos en la documentación).
- Cabe en GPU de consumo: sí, en las variantes cuantizadas NVFP4/INT4, siempre que se disponga de suficiente memoria para pesos más caché KV; el autor no publica la cifra mínima de VRAM por GPU concreta.
- Opciones de despliegue: motor propio `muse-inference` (basado en PyTorch, ExecuTorch y Helion), que expone un servidor HTTP local con soporte de tool calling y multi-sesión; librería `transformers` para los pesos safetensors; GGUF mencionado para el encoder de percepción (Q4_1/Q8_0). No se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El autor afirma aceleración mediante decodificación especulativa con DFlash-2 y mayor utilización de cómputo por fusión de kernels, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Los únicos puntos de referencia internos son:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B (denso) | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | QAD NVFP4/INT4, drafter DFlash-2, motor muse-inference |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible | Arquitectura base; 1.5 mejora agéntica, código, razonamiento y contexto sin aumentar tamaño |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card. Los datos de entrenamiento incluyen contenido de productos y servicios de Meta y de proveedores externos, cuya composición no se detalla.
- Riesgo de alucinación: no se cuantifica; como modelo generativo de 29,6B sin datos de benchmarks publicados, no hay evidencia en la información disponible sobre su tasa de errores factuales.
- Limitaciones de contexto: aunque se declara soporte de 1M+ tokens, las capas locales usan ventana deslizante de 2048 y solo las capas globales (13 de 52) atienden a todo el contexto; el comportamiento efectivo en el extremo de la ventana no está medido en la documentación.
- Limitaciones de idioma: la lista de idiomas soportados no está disponible, por lo que no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se declaran restricciones adicionales en la información disponible.
- Caveats de producción: los pesos BF16 requieren ~60 GB de VRAM; las variantes cuantizadas pierden precisión (1,3 % NVFP4, 2,0 % INT4 según el autor) y el esquema NVFP4 depende de Tensor Cores Blackwell para su aceleración nativa. El motor `muse-inference` es el único runtime documentado por el autor y no se confirma soporte en vLLM, TGI o llama.cpp.
- El repositorio del Hub procede de la cuenta `ml-resources` y no de la cuenta oficial de Meta, con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El corte de conocimiento declarado es 2026-02-28, por lo que el modelo no conoce información posterior a esa fecha.
- La model card está truncada en la sección de benchmarks, lo que impide validar las afirmaciones de mejora frente a Muse Glimmer 1.0 con datos públicos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ml-resources/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio (GETTING_STARTED.md): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor de inferencia muse-inference: https://github.com/meta-models/muse-inference
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de caché KV (referencia 2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentación de quantization-aware training de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
