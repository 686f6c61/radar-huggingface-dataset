# haosencomputer/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se presenta como una evolución de Muse Glimmer 1.0 orientada a flujos de trabajo agénticos y a la generación de código, con énfasis en el despliegue local eficiente. Incorpora un codificador de percepción de unos 1,8 mil millones de parámetros (ViT-G/14, 50 capas, patch size 14), lo que le permite procesar entradas de texto, imagen y vídeo y generar únicamente texto.

El modelo mantiene el tamaño de su predecesor pero mejora las capacidades agénticas y de programación, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplía la ventana de contexto hasta más de 1 millón de tokens mediante entrenamiento de contexto extendido. Usa una arquitectura transformer causal densa con patrón de atención alterno local/global y atención agrupada (GQA) con ratio 16:1.

Su relevancia actual radica en que combina contexto largo, multimodalidad y dos esquemas de cuantización entrenados por destilación con conciencia de cuantización (QAD), junto con borradores de decodificación especulativa DFlash-2 y el motor de inferencia *muse-inference*, orientados a ejecución en hardware de consumo. No obstante, el repositorio de Hugging Face asociado aún no registra descargas ni valoraciones, y la model card remite a guías y colecciones de otro espacio de publicación, lo que conviene verificar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluido el codificador de visión); 29.776.626.688 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (este repositorio); NVFP4 y INT4 (INT4w/INT8a) publicados en la colección; GGUF Q4_1/Q8_0 para el codificador de percepción |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); tamaño del repositorio 59,6 GB |

Otros datos técnicos de la model card:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | Local, Local, Local, Global (repetido) |
| Ventana deslizante | 2048 |
| Atencion con compuerta (gated attention) | Si |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia del FFN | 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Codificador de percepcion | ~1,8B, ViT-G/14, 50 capas, ancho 1536, patch 14 |
| Tamano de vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4096 |
| Modalidades soportadas | Entrada: texto + imagen + video; salida: texto |
| Corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimension oculta de 6656 y FFN SwiGLU de dimension intermedia 19.968. La atención sigue un patrón repetido de tres capas locales con ventana deslizante de 2048 y una capa global, con compuertas de atención, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1). La codificación posicional RoPE con theta de 500.000 se aplica únicamente en las capas locales. El codificador de percepción es un ViT-G/14 de 50 capas y ancho 1536 que admite hasta 4096 tokens visuales por imagen y se describe en el artículo arXiv:2504.13181.

Los datos de entrenamiento proceden de contenido multimodal de fuentes públicas, datos aportados por terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta; no se detalla el número de tokens ni la composición exacta del dataset. Sí se indica que hubo entrenamiento de contexto extendido para superar el millón de tokens y que las mejoras en razonamiento y uso de herramientas buscan trazas más cortas y secuencias de llamadas más concisas. Se publican dos esquemas cuantizados (NVFP4 para Blackwell y INT4/INT8 activaciones) obtenidos mediante QAD desde el modelo BF16, emparejados con borradores DFlash-2 de unos 2,8B y 5 capas entrenados con QAT W4A16. Según la model card, la pérdida media de precisión es del 1,3 % para NVFP4 y del 2,0 % para INT4.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos orientado a agentes.
- Generación y edición de código en tareas complejas de programación.
- Entradas multimodales de imagen y video con salida de texto.
- Comprensión de contexto muy largo (1 M+ tokens) para sesiones extensas de código y agentes.
- Uso de herramientas (*tool calling*) con secuencias de llamadas más concisas.
- Capacidades agénticas en escenarios de varios pasos.
- Inferencia local acelerada mediante cuantización QAD y decodificación especulativa con borradores DFlash-2.
- El motor *muse-inference* expone un servidor HTTP local con soporte de tool calling y múltiples sesiones.
- Idiomas concretos soportados: no disponible.

## Casos de uso

- **Automatización de revisión de código en repositorios grandes**: con 1 M+ tokens de contexto, el modelo puede cargar módulos completos o múltiples ficheros y señalar regresiones, dependencias rotas o problemas de seguridad sin trocear el código en llamadas parciales.
- **Agentes de ingeniería de software multi-paso**: su entrenamiento específico en trazas de razonamiento cortas y llamadas a herramientas concisas reduce el número de turnos y el coste computacional en bucles de planificación-ejecución-verificación.
- **Asistencia al desarrollador en IDE con contexto local**: el despliegue con NVFP4 o INT4 en GPUs de consumo, junto con la decodificación especulativa, permite autocompletado y explicación de código sin enviar datos a la nube.
- **Procesado documental multimodal**: extracción de información de capturas, diagramas, planos e imágenes con hasta 4096 tokens visuales por imagen, útil en flujos de gestión documental y auditoría.
- **Análisis de video para vigilancia y control de calidad**: el codificador de percepción admite entradas de video y permite describir secuencias, localizar eventos o resumir clips en aplicaciones industriales.
- **Atención al cliente con historial extenso**: la ventana de 1 M+ tokens permite mantener conversaciones multi-turno muy largas sin resumir ni perder contexto.
- **Generación de código integrada en CI/CD**: mediante tool calling y el servidor HTTP local de *muse-inference*, puede conectarse a pipelines para proponer parches, explicar fallos de compilación o generar pruebas.
- **Copiloto multimodal de soporte técnico**: combinación de texto e imágenes de errores o pantallas en un mismo hilo de diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comparativas de degradación por cuantización: pérdida media de precisión del 1,3 % con NVFP4 y del 2,0 % con INT4 respecto al modelo BF16.

## Requisitos de hardware

- **VRAM en BF16**: el repositorio completo ocupa 59,6 GB, por lo que la inferencia necesita aproximadamente 60 GB o más solo para pesos, a lo que se suman caché KV y activaciones.
- **VRAM en cuantización**: tanto NVFP4 como INT4 (INT4w/INT8a) reducen de forma sustancial el espacio de pesos; la model card indica que ambos esquemas tienen un consumo de memoria similar, aunque no ofrece cifras exactas.
- **GPU recomendadas**: NVIDIA Blackwell para NVFP4 con Tensor Cores nativos; NVIDIA pre-Blackwell, AMD Intel y aceleradores Apple M5+ para el esquema INT4/INT8; CPUs para INT8 nativo.
- **GPU de consumo**: la model card menciona explícitamente hardware de consumo como Apple M5+ y GPUs NVIDIA pre-Blackwell con los esquemas cuantizados. Para BF16 se requiere hardware de centro de datos (A100 80 GB, H100/H200) o partición entre varias GPUs.
- **Borrador especulativo**: DFlash-2 añade unos 2,8B parámetros en W4A16.
- **Opciones de despliegue**: el motor *muse-inference* (PyTorch, ExecuTorch y Helion) con servidor HTTP local; la model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream (transformers, vLLM, llama.cpp, TGI, Ollama) aún no está disponible y remite a una guía temporal de inicio.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B densos | 1M+ | Texto, imagen, video (entrada) | Apache 2.0 | Repositorio de 59,6 GB; 0 descargas, 0 likes; colección externa en meta-models |
| Muse Glimmer 1.0 | ~30B (según la model card) | No disponible | No disponible | No disponible en la ficha | Predecesor citado; variantes en la colección Muse Glimmer 1.5 |
| DFlash-2 (borrador) | ~2,8B, 5 capas | No aplica | Texto | No disponible | Se distribuye como borrador de decodificación especulativa del modelo |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones detalladas de terceros que permitan comparar el modelo con alternativas abiertas equivalentes de la misma categoría.

## Limitaciones y advertencias

- El repositorio de Hugging Face no registra descargas ni likes y fue creado el 29 de diciembre de 2026, el mismo día de su actualización; conviene verificar la autenticidad y la relación con la colección oficial antes de usarlo en producción.
- La model card remite a guías y colecciones alojadas en otro espacio (*meta-models*), lo que puede indicar un espejo o una réplica del repositorio original y no una publicación directa.
- El soporte en motores de inferencia upstream es aún incompleto según la propia model card, que pide usar una guía temporal de inicio.
- La degradación por cuantización es medible (1,3 % en NVFP4 y 2,0 % en INT4 de media), por lo que no conviene usar esquemas comprimidos en tareas sensibles sin evaluación propia.
- Idiomas soportados no disponibles, por lo que no se puede garantizar un rendimiento multilingüe adecuado fuera del inglés.
- Riesgo de alucinación y sesgos de los datos de entrenamiento no cuantificados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales de atribución ni restricciones de redistribución de los esquemas cuantizados.
- La información sobre datos de entrenamiento procede de productos y servicios de Meta, lo que puede implicar sesgos hacia ese dominio.
- No hay resultados de benchmarks públicos en la información disponible, por lo que no se puede verificar el rendimiento frente a los modelos de la competencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/haosencomputer/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Artículo sobre el codificador de percepción (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Artículo sobre NVFP4 sin escala global (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre QAT: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Motor muse-inference: https://github.com/meta-models/muse-inference
