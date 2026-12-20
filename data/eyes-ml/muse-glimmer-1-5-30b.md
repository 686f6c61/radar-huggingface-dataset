# eyes-ml/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion dedicado (ViT-G/14 de unos 1,8B), desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Esta disenado para flujos de trabajo agenticos y generacion de codigo, con enfasis en despliegue local eficiente, y es la evolucion de la arquitectura Muse Glimmer 1.0 sin aumentar el tamano del modelo.

Frente a la version anterior, la 1.5 refuerza las capacidades agenticas y de codigo, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, amplia la ventana de contexto hasta mas de 1M de tokens y anade soporte nativo de imagen y video como entrada. Incorpora destilacion con conciencia de cuantizacion (QAD) y decodificacion especulativa mediante borradores DFlash-2, lo que acelera la inferencia en hardware de consumo compatible.

Su relevancia actual radica en que combina contexto de un millon de tokens, multimodalidad y cuantizacion de 4 bits entrenada especificamente para preservar precision, todo con licencia permisiva y un motor de inferencia propio (muse-inference) que expone un servidor HTTP local compatible con aplicaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador visual; metadatos del Hub: 29.776.626.688) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4, INT4 asimetrico (INT4w / INT8a), W4A16, GGUF Q4_1 / Q8_0 para el codificador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); variantes cuantizadas NVFP4 e INT4; GGUF para el codificador visual |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido; ventana deslizante de 2048 |
| Atencion con compuerta (gated attention) | Si |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Codificador de percepcion | ~1,8B, ViT-G/14, 50 capas, ancho 1536, patch 14 |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |
| Fecha de publicacion | Diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimension oculta 6656 y FFN SwiGLU de dimension intermedia 19.968. La atencion alterna un patron de tres capas locales seguidas de una global, con ventana deslizante de 2048 tokens en las locales; la codificacion RoPE con theta 500.000 se aplica unicamente en las capas locales. Usa atencion con compuerta y GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave/valor). El codificador de percepcion es un ViT-G/14 de unos 1,8B de parametros, 50 capas, ancho 1536 y patch de 14, que admite hasta 4096 tokens visuales por imagen.

Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el uso de destilacion con conciencia de cuantizacion (QAD) para generar los esquemas NVFP4 e INT4 a partir del modelo BF16, y el emparejamiento de cada esquema con borradores DFlash-2 (~2,8B, 5 capas, QAT W4A16) para decodificacion especulativa.

Las innovaciones tecnicas destacables incluyen el patron de atencion hibrida local/global que permite contexto de 1M+ tokens con coste reducido, el uso de cuantizacion NVFP4 con bloques 1x16 y escalas FP8, la cuantizacion asimetrica INT4 con grupo 256 para pesos y INT8 dinamico por token para activaciones, y el motor muse-inference basado en PyTorch, ExecuTorch y Helion que aprovecha fusion de kernels para aumentar la utilizacion de computo en inferencia local.

## Capacidades

- Generacion de texto, razonamiento y codigo en tareas de un solo turno y multi-turno.
- Razonamiento agentico multi-paso con trazas de razonamiento mas concisas que en la version 1.0.
- Soporte de tool calling y function calling, con secuencias de llamadas mas breves.
- Comprension multimodal: entrada de imagen y video, con hasta 4096 tokens visuales por imagen.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido.
- Capacidades multilingues: no se detallan los idiomas soportados en la informacion disponible.
- Decodificacion especulativa con borradores DFlash-2 para acelerar la generacion.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue via servidor HTTP local con muse-inference.
- Modo de razonamiento con etiquetas think (segun se desprende del enfasis en trazas de razonamiento eficientes; no se detalla en la informacion disponible).

## Casos de uso

- Agentes de codigo autonomos: el modelo puede ejecutar tareas de programacion de varios pasos con contexto de 1M+ tokens, lo que permite mantener en memoria repositorios completos y cadenas largas de edicion sin truncar el historial.
- Asistentes de desarrollo integrados en IDE: con soporte de tool calling y trazas de razonamiento breves, se integra en flujos de edicion asistida y revision de codigo con latencia reducida gracias a la decodificacion especulativa.
- Analisis de documentos tecnicos con imagenes: al aceptar texto e imagen, puede procesar diagramas de arquitectura, capturas de pantalla de errores y documentacion escaneada junto con el texto del repositorio.
- Procesamiento de video para soporte tecnico: la entrada de video permite analizar grabaciones de errores o demos de producto y generar diagnosticos o pasos de resolucion.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y llamadas a herramientas para consultar sistemas internos, manteniendo coherencia en sesiones extensas.
- Despliegue local en estaciones de trabajo: las variantes NVFP4 e INT4 con QAD permiten ejecutar el modelo en GPUs de consumo y hardware con aceleracion INT8, con el servidor local de muse-inference exponiendo una API compatible con aplicaciones existentes.
- Pipelines de CI/CD con agentes de revision: puede actuar como revisor automatizado de cambios, invocando herramientas para ejecutar tests y analizar resultados dentro de un flujo multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la perdida de precision de las variantes cuantizadas frente al modelo BF16: 1,3 % de perdida media de precision para NVFP4 y 2,0 % para INT4, con consumo de memoria similar entre ambos esquemas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos (el repositorio ocupa 59,6 GB), por lo que requiere GPUs de gama alta o multiples GPUs.
- VRAM estimada en cuantizacion de 4 bits (NVFP4 o INT4): alrededor de 15-20 GB para pesos, mas cache KV; el cache KV global usa NVFP4 o INT4 y el local BF16/FP16, lo que reduce el consumo frente a BF16.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo (Tensor Cores NVFP4); GPUs NVIDIA pre-Blackwell, AMD, Intel y Apple M5+ con Neural Accelerators para INT4/INT8; CPUs para el esquema INT4.
- Cabe en GPU de consumo en cuantizacion de 4 bits, aunque el contexto de 1M+ tokens incrementa significativamente el consumo de cache KV; no se detallan cifras exactas de VRAM por configuracion.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch, Helion) con servidor HTTP local; GGUF para el codificador visual (Q4_1 / Q8_0); soporte nativo en upstream pendiente segun la guia de inicio temporal.
- Latencia y throughput: no disponibles; se indica aceleracion mediante decodificacion especulativa con DFlash-2 y fusion de kernels, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria. Los unicos puntos de comparacion documentados son internos: frente a Muse Glimmer 1.0, la version 1.5 mantiene el tamano (~29,6B) y mejora capacidades agenticas, eficiencia de razonamiento, contexto (1M+) e inferencia local.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos de productos y servicios de Meta y fuentes publicas, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de 30B, puede producir contenido incorrecto, especialmente en tareas de codigo o agenticas sin verificacion.
- Limitaciones de contexto o idioma: aunque soporta 1M+ tokens, el uso de ventana deslizante de 2048 en capas locales implica que la recuperacion de informacion lejana depende de las capas globales; los idiomas soportados no estan detallados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveats para produccion: el soporte nativo en motores upstream (vLLM, TGI, llama.cpp) aun no estaba disponible en el momento de la publicacion, requiriendo la guia de inicio temporal o muse-inference; las variantes cuantizadas introducen perdidas de precision de 1,3 % (NVFP4) y 2,0 % (INT4); el codificador visual en GGUF usa cuantizacion mixta Q4_1/Q8_0 que puede afectar tareas de percepcion fina.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion muy reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/eyes-ml/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio (GETTING_STARTED.md): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion NVFP4 sin escala global: https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
