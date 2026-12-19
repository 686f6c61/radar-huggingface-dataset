# meta-models/Muse-Glimmer-1.5-30B-INT4

## Resumen

Muse Glimmer 1.5 30B INT4 es la variante cuantizada a 4 bits del modelo multimodal de Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parametros (incluyendo un encoder de percepcion ViT-G/14 de unos 1,8B) disenado para flujos de trabajo agenticos y generacion de codigo, con soporte nativo de entradas de texto, imagen y video y una ventana de contexto de mas de 1 millon de tokens.

La relevancia de esta version concreta reside en su esquema de cuantizacion: los pesos se han entrenado mediante destilacion con conciencia de cuantizacion (QAD) en formato INT4 asimetrico (grupo de 256, escalas y puntos cero en FP16) para pesos del LLM, con activaciones INT8 dinamicas por token y un encoder de percepcion tambien cuantizado en precision mixta. Segun la model card, esta variante pierde un 2,0% de precision media frente al modelo BF16, frente al 1,3% de la variante NVFP4, con un consumo de memoria similar.

El modelo se distribuye en formato safetensors empaquetado (34,3 GB de repositorio) y esta pensado para despliegue local en hardware con operaciones INT8 nativas (Apple M5+, NVIDIA pre-Blackwell, GPU AMD/Intel y CPU), acompanado de un drafter DFlash-2 de unos 2,8B para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye ~1,8B del encoder de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | INT4 asimetrico (grupo 256, INT4w/INT8a) con QAD; variante NVFP4; GGUF disponible en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (layout en `packed_quant_config.json`); GGUF en repositorio separado |

Detalles adicionales de arquitectura del LLM: dimension oculta 6656, 52 capas, patron de atencion `[Local, Local, Local, Global]` repetido con ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE (θ = 500.000) solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen. Fecha de corte de conocimiento: 2026-02-28.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con un encoder de percepcion dedicado (ViT-G/14 de 50 capas, anchura 1536, patch de 14) que aporta unos 1,8B de parametros. La atencion alterna tres capas locales con ventana deslizante de 2048 y una capa global, un patron que combina eficiencia de memoria en contexto largo con acceso global periodico. El codificado posicional RoPE se aplica unicamente en las capas locales, con θ = 500.000.

El entrenamiento parte del modelo base BF16 `Muse-Glimmer-1.5-30B` y las variantes cuantizadas se obtienen mediante destilacion con conciencia de cuantizacion (QAD), no mediante cuantizacion post-entrenamiento simple. En esta variante INT4, los pesos lineales, embeddings y `lm_head` usan INT4 asimetrico con grupo 256, las activaciones de todas las capas lineales usan INT8 simetrico dinamico por token, la cache KV global se cuantiza a INT4 asimetrico (grupo 32) y la local permanece en BF16/FP16. El encoder de percepcion se cuantiza en precision mixta (INT4 en `q, k, o` y proyeccion ascendente del MLP; INT8 en `v` y proyeccion descendente). Se acompana de un drafter DFlash-2 de ~2,8B y 5 capas con QAT W4A16 para decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, solo que procede de datos multimodales publicos, de terceros y de productos de Meta.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con trazas de razonamiento mas concisas que la version 1.0 segun el autor.
- Generacion y edicion de codigo, con enfasis declarado en tareas agenticas de multiples pasos.
- Uso de herramientas (tool calling / function calling) con secuencias de llamadas mas breves.
- Razonamiento multi-paso y flujos agenticos de larga duracion gracias a contexto de 1M+ tokens.
- Entrada multimodal nativa: texto, imagen y video (salida exclusivamente de texto); hasta 4.096 tokens visuales por imagen.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion proporcionada).
- Decodificacion especulativa mediante el drafter DFlash-2 para acelerar la inferencia local.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Asistente de programacion en local: el modelo puede mantener sesiones de refactorizacion sobre repositorios grandes gracias a la ventana de 1M+ tokens y a la cuantizacion INT4, que reduce los requisitos de memoria para ejecucion en estaciones de trabajo.
- Agentes autonomos de multiples pasos: la combinacion de tool calling conciso y contexto largo permite encadenar llamadas a herramientas en tareas de automatizacion de desarrollo (ejecucion de tests, analisis de logs, parcheo de codigo).
- Analisis de documentacion tecnica con imagenes: el encoder ViT-G/14 permite procesar capturas de pantalla, diagramas de arquitectura o paginas escaneadas junto a texto de referencia, util en soporte tecnico interno.
- Revision de video para extraccion de informacion: al aceptar video como entrada, puede resumir o responder preguntas sobre grabaciones de producto, demos o sesiones de depuracion.
- Atencion al cliente con contexto extenso: conversaciones multi-turno con historial largo e imagenes adjuntas (capturas de error, facturas), manteniendo coherencia gracias al contexto de 1M+ tokens.
- Generacion de codigo en pipelines de CI/CD: integrable via tool calling para proponer parches o explicar fallos de compilacion a partir de logs y fragmentos de codigo.
- Despliegue en portatiles Apple Silicon: el esquema INT4w/INT8a esta disenado para aceleradores neurales de M5+ y hardware con operaciones INT8 nativas, lo que permite inferencia local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa aportada por el autor es la degradacion media de precision frente al modelo BF16: 2,0% para INT4 frente a 1,3% para NVFP4.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 34,3 GB en safetensors empaquetados; el autor indica que INT4 y NVFP4 tienen un consumo de memoria similar. No se proporciona una cifra de VRAM de inferencia en la informacion disponible.
- Hardware objetivo declarado para esta variante: aceleradores neurales Apple M5+, NVIDIA pre-Blackwell, GPU AMD/Intel y CPU con operaciones INT8 nativas.
- Hardware objetivo de la variante NVFP4 (no esta): NVIDIA Blackwell con Tensor Cores NVFP4 nativos.
- En runtimes sin aceleracion nativa de activaciones NVFP4 o INT8, ambas variantes pueden servirse en modo W4A16 (activaciones BF16/FP16).
- Cabe en GPU de consumo: no se especifica que modelos concretos; la model card menciona "hardware de consumo compatible" para la decodificacion especulativa.
- Opciones de despliegue: motor propio `muse-inference` (basado en PyTorch, ExecuTorch y Helion); para llama.cpp existe el repositorio `Muse-Glimmer-1.5-30B-GGUF`; la model card indica que el soporte nativo en motores upstream aun no estaba disponible en el momento de la publicacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables ni resultados de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al entrenarse con datos de productos y servicios de Meta, cabe esperar sesgos no analizados en la model card.
- Riesgo de alucinacion: no se cuantifica; como en todo LLM de 30B, es relevante en tareas factuales y de codigo sin verificacion.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas mayoritarios del entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y avisos de licencia.
- Cuantizacion: la variante INT4 pierde un 2,0% de precision media frente a BF16 segun el autor; para tareas sensibles a precision puede ser preferible BF16 o NVFP4.
- Soporte de motores: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream era temporalmente inexistente, requiriendo la guia de inicio o el motor `muse-inference`.
- Alcance del recuento de parametros sin verificar: el tamano de pesos y la VRAM no deben inferirse del recuento de parametros.
- El repositorio tiene muy pocas descargas y likes en el momento de la consulta, lo que no aporta evidencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante GGUF para llama.cpp: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cache KV sin escala global: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
