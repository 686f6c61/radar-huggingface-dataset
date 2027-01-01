# Lmoore78/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal multimodal de aproximadamente 30.000 millones de parametros desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Combina un transformer causal denso de 29,6B parametros (incluyendo el codificador visual) con un codificador de percepcion ViT-G/14 de unos 1,8B de parametros, lo que le permite aceptar entradas de texto, imagen y video y producir texto.

El modelo esta disenado especificamente para flujos de trabajo agenticos y generacion de codigo, con enfasis en despliegue local eficiente. Frente a la version 1.0 mantiene el mismo tamano pero mejora las capacidades agenticas y de programacion, reduce la longitud de las trazas de razonamiento y las secuencias de tool calling, amplia la ventana de contexto por encima de 1M de tokens y acelera la inferencia local mediante destilacion con conciencia de cuantizacion (QAD) y decodificacion especulativa con los drafters DFlash-2.

Su relevancia actual radica en que ofrece contexto de mas de un millon de tokens, soporte multimodal nativo y cuantizaciones (NVFP4 e INT4w/INT8a) optimizadas para hardware de consumo y aceleradores no Blackwell, todo con licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub, incluyendo el codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 completo; NVFP4 (W4A16/A4 en FFN) e INT4w/INT8a (asimétrico, grupo 256); drafters DFlash-2 en W4A16 (NVFP4 o INT4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 59,6 GB); variantes GGUF para INT4/INT8 disponibles segun la model card |

Detalles adicionales de arquitectura: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas de query y 2 de KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 aplicado solo en capas locales. Vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales). Maximo de 4.096 tokens visuales por imagen. Codificador de percepcion: ViT-G/14 de ~1,8B, 50 capas, ancho 1536, patch 14. Corte de conocimiento: 2026-02-28.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 se construye sobre la arquitectura de Muse Glimmer 1.0: un transformer causal denso con atencion hibrida que alterna tres capas locales (ventana deslizante de 2048 tokens) por cada capa global, lo que reduce el coste computacional de atencion en contextos muy largos. La codificacion posicional RoPE se aplica solo en las capas locales, y el modelo usa atencion con compuerta y GQA con ratio 16:1. El codificador de percepcion ViT-G/14 procesa imagen y video y genera hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento provienen de contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado por redes de proveedores externos y personal de Meta. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. Como innovaciones tecnicas destacadas, el modelo distribuye dos esquemas cuantizados entrenados mediante destilacion con conciencia de cuantizacion (QAD) a partir del modelo BF16, cada uno acompanado de drafters DFlash-2 de ~2,8B parametros y 5 capas en W4A16 para decodificacion especulativa, y de codificadores de percepcion con PTQ de precision mixta. Segun la model card, la perdida media de precision es del 1,3% con NVFP4 y del 2,0% con INT4 respecto al modelo de precision completa.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con trazas de razonamiento mas cortas que en la version 1.0.
- Generacion y edicion de codigo orientada a tareas complejas, incluida la resolucion de tareas agenticas de varios pasos.
- Comprension multimodal nativa de imagen y video (entrada), con salida exclusivamente de texto.
- Tool calling y function calling, con secuencias de llamadas mas concisas.
- Soporte para agentes: la model card indica que la ingenieria muse-inference soporta tool calling y multi-sesiones.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido, para flujos de trabajo de programacion y agentes de larga duracion.
- Decodificacion especulativa mediante drafters DFlash-2 para acelerar la inferencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de programacion en produccion: con 1M+ tokens de contexto y entrenamiento en contexto extendido, el modelo puede cargar un repositorio completo o una base de codigo grande y mantener coherencia entre ficheros durante sesiones de refactorizacion prolongadas.
- Agentes de automatizacion con tool calling: gracias a tool calling nativo y secuencias de llamadas mas concisas, encaja en pipelines de CI/CD, orquestacion de tareas de desarrollo o agentes que consultan APIs y ejecutan acciones encadenadas con menor coste de computo.
- Analisis de documentacion visual tecnica: el codificador ViT-G/14 permite interpretar diagramas de arquitectura, capturas de pantalla de errores, esquemas de circuitos o planos junto a texto, por ejemplo para diagnosticar fallos a partir de capturas y logs.
- Revision de video para tareas de accesibilidad o moderacion: la entrada de video combinada con contexto largo permite resumir grabaciones, extraer instrucciones o generar descripciones indexables en flujos internos.
- Despliegue local en estaciones de trabajo: las variantes INT4 (INT4w/INT8a) y GGUF estan pensadas para Apple M5+ Neural Accelerators, GPUs NVIDIA anteriores a Blackwell, GPUs AMD/Intel y CPUs, lo que permite ofrecer un asistente privado en portatiles o servidores sin GPU Blackwell.
- Razonamiento sobre bases documentales extensas: el contexto de 1M+ tokens hace viable ingerir contratos, normativa o informes completos sin trocear y responder preguntas con referencias cruzadas.
- Inferencia acelerada en GPUs Blackwell con NVFP4: en entornos con GPUs Blackwell, la variante NVFP4 aprovecha los Tensor Cores nativos de NVFP4 con KV-cache global cuantizado, reduciendo consumo de memoria y latencia en cargas de agentes concurrentes servidas con muse-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa de rendimiento es la perdida media de precision de las cuantizaciones frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo de pesos completos ocupa 59,6 GB, por lo que se necesita al menos una GPU con 60-80 GB (A100 80GB, H100 80GB) o repartir entre varias GPU.
- VRAM estimada con cuantizacion INT4/NVFP4: la model card indica que ambos esquemas tienen un consumo de memoria similar y sustancialmente menor que BF16, aunque no aporta cifras exactas; con ~30B parametros en 4 bits los pesos rondan los 15-18 GB, a lo que hay que sumar KV-cache y el codificador de percepcion.
- GPU recomendadas: NVIDIA Blackwell (B100/B200/RTX 50xx) para NVFP4 nativo; NVIDIA anteriores a Blackwell, AMD/Intel y Apple M5+ para INT4w/INT8a; A100/H100 para BF16.
- Posibilidad en GPU de consumo: si, gracias a las variantes INT4 y GGUF, en GPUs de consumo con suficiente VRAM (gama alta tipo 24 GB o superior) y en Apple Silicon a partir de M5; el fabricante no publica requisitos minimos exactos.
- Opciones de despliegue: el motor propio muse-inference (PyTorch, ExecuTorch y Helion) con servidor HTTP local; el modelo usa la libreria transformers y expone etiqueta endpoints_compatible; la model card advierte de que el soporte nativo en motores upstream aun no ha llegado y remite a la guia GETTING_STARTED.
- Latencia y throughput: no disponibles; la model card solo indica aceleracion mediante decodificacion especulativa con DFlash-2 sin cifras.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de benchmarks ni comparaciones con modelos de la misma categoria.

| Modelo | Parametros | Contexto | Modalidad de entrada | Licencia |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B | 1M+ | texto, imagen, video | Apache 2.0 |
| Muse Glimmer 1.0 | ~30B (segun la model card, sin cambios de tamano en 1.5) | No disponible | No disponible | No disponible |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni resultados de evaluacion de seguridad; el comportamiento en dominios sensibles no esta documentado.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion ni sobre mecanismos de salvaguarda; el modo de salida es solo texto y se recomienda verificacion humana en tareas criticas.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera del idioma o idiomas de entrenamiento, que tampoco se especifican.
- Aunque el contexto es de 1M+ tokens, no hay garantia de recuperacion fiable de informacion en todos los puntos de la ventana; la mayor parte de capas son locales con ventana de 2048 y solo 13 capas son globales.
- La cuantizacion introduce perdida de precision medida (1,3% en NVFP4 y 2,0% en INT4 respecto a BF16); en tareas de codigo o agentes de varios pasos esa degradacion puede acumularse.
- Dependencia de un motor de inferencia propio (muse-inference) mientras no exista soporte nativo en motores upstream; la model card describe la guia como temporal.
- Licencia Apache 2.0: permisiva para uso comercial, pero el fabricante no describe condiciones adicionales sobre datos de entrenamiento que pudieran afectar a reclamaciones de terceros.
- El codificador de percepcion esta cuantizado con PTQ de precision mixta incluso en las variantes optimizadas, lo que puede degradar la fidelidad visual en entradas de baja calidad.
- Corte de conocimiento el 2026-02-28: el modelo no conoce eventos posteriores a esa fecha salvo que se le aporten en contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lmoore78/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5 (referenciada en la model card): https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio (GitHub de muse-inference): https://github.com/meta-models/muse-inference
- Guia de inicio de Muse Glimmer 1.5 (referenciada en la model card): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre KV-cache cuantizado sin escala global (arXiv 2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion de quantization-aware training en NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
