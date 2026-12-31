# EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B-assistant

## Resumen

Muse Glimmer 1.5 Assistant es el artefacto de decodificación especulativa (drafter DFlash-2 en BF16) publicado por la organización EthicalSecurity-Agency-ceo para el modelo base Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. No es un modelo generativo autónomo, sino un componente auxiliar: un drafter de aproximadamente 2,8 mil millones de parámetros y 5 capas que propone tokens candidatos que el modelo de 29,6B verifica, acelerando la inferencia en hardware local sin degradar la calidad de la salida.

El modelo base es un transformer causal denso con un codificador de percepción ViT-G/14 de unos 1,8B parámetros, pensado para flujos agénticos, programación y despliegue local. Soporta entradas de texto, imagen y vídeo, con una longitud de contexto superior a 1 millón de tokens. Su relevancia radica en la combinación de arquitectura híbrida local/global, cuantización consciente de cuantización (QAD) en NVFP4 e INT4, y decodificación especulativa como estrategia para hacer viable un modelo de 30B en hardware de consumo.

El repositorio ocupa 5,5 GB y distribuye los pesos del drafter en formato safetensors con licencia Apache 2.0. Las etiquetas del Hub incluyen `speculative-decoding` y `dflash`, y el modelo base declarado es `meta-models/Muse-Glimmer-1.5-30B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (transformer auxiliar de 5 capas) para decodificacion especulativa del modelo base denso causal con Perception Encoder |
| Parametros totales | 2.772.159.744 (drafter); modelo base: ~29,6B (incluye codificador visual) |
| Parametros activos | No aplica (el modelo base es denso, no MoE) |
| Longitud de contexto | 1M+ tokens (especificacion del modelo base) |
| Tipos de cuantizacion | Drafter en BF16 (repo); el modelo base ofrece NVFP4 e INT4 (INT4w/INT8a); el drafter cuantizado asociado usa W4A16 NVFP4 o W4A16 INT4 (grupo 256) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta (base) | 6656 |
| Capas (base) | 52, patron de atencion [Local, Local, Local, Global] con ventana deslizante de 2048 |
| Cabezas de atencion (base) | 32 Q / 2 KV (GQA 16:1), head dimension 128 |
| FFN (base) | SwiGLU, dimension intermedia 19.968 |
| Codificador de percepcion | ViT-G/14 de ~1,8B, 50 capas, anchura 1536, patch 14 |
| Vocabulario / tokenizador | 202.048 (200.000 BPE + 2.048 especiales) |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Knowledge cutoff | 2026-02-28 |
| Tamano del repo | 5,5 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El drafter DFlash-2 es un transformer de 5 capas y aproximadamente 2,8B parámetros que se apoya en el modelo base Muse-Glimmer-1.5-30B para decodificación especulativa. Su función es generar secuencias de tokens candidatas que el modelo principal valida en paralelo, reduciendo el número de pasos de decodificación secuencial. El modelo base emplea una arquitectura de atención híbrida que alterna tres capas locales con ventana deslizante de 2048 y una capa global, codificación posicional RoPE (theta = 500.000) aplicada solo en las capas locales, y atención con compuertas. La codificación multivariable se delega a un ViT-G/14 de 50 capas con 4.096 tokens visuales máximos por imagen.

Según la model card, el modelo base se entrena sobre datos multimodales de fuentes públicas, de terceros y de productos de Meta, con curación de proveedores externos y personal de Meta. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Las variantes cuantizadas del modelo base se obtienen mediante destilación consciente de cuantización (QAD) desde BF16, y las versiones cuantizadas del drafter emplean cuantización consciente de cuantización en pesos (QAT W4A16) con precisión mixta para el codificador de percepción.

## Capacidades

- Generación de texto, razonamiento, programación y tareas matemáticas delegadas al modelo base; el drafter solo acelera la decodificación de esas salidas.
- Comprensión de entradas de imagen y vídeo mediante el Perception Encoder del modelo base (4.096 tokens visuales por imagen).
- Soporte de tool calling y function calling, gestionado por el modelo base y el motor `muse-inference`.
- Flujos agénticos multi-paso con trazas de razonamiento más cortas y secuencias de llamadas a herramientas más concisas, según la model card.
- Contexto de más de 1 millón de tokens para tareas de programación y agentes de larga duración.
- Decodificación especulativa mediante DFlash-2 para reducir la latencia de generación en hardware local.
- Compatibilidad con el motor `muse-inference` (PyTorch, ExecuTorch y Helion), con soporte de servidor HTTP local y multi-sesión.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación local en IDE: el modelo base de 30B con el drafter DFlash-2 permite autocompletado y generación de parches con latencia reducida en equipos con GPU de consumo o Apple Silicon, manteniendo contexto de 1M+ tokens para repositorios completos.
- Agentes autónomos de larga ejecución: las secuencias de tool calls más concisas y el contexto extendido permiten planificar y ejecutar tareas de varios pasos sin truncar el historial ni saturar el presupuesto de tokens.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno extensas gracias a la ventana de más de 1M de tokens, y el drafter reduce el coste por token generado en despliegues self-hosted.
- Revisión de código en pipelines de CI/CD: el soporte de tool calling permite invocar linters, ejecutar tests y agregar informes dentro de un flujo automatizado, con el modelo servido mediante `muse-inference` o motores compatibles.
- Análisis de vídeo y documentos escaneados: la entrada multimodal con 4.096 tokens visuales por imagen permite extraer información de capturas y grabaciones dentro de un mismo pipeline de razonamiento.
- Despliegue en hardware no Blackwell: las variantes INT4w/INT8a del modelo base y su drafter W4A16 funcionan en CPU, GPU AMD/Intel y NVIDIA pre-Blackwell, con degradación media declarada de 2,0% frente a BF16, lo que habilita prototipos en estaciones sin GPU dedicada.
- Evaluación de seguridad y agentes de confianza: el repositorio de una agencia de seguridad puede servir como referencia para auditar comportamiento de drafters especulativos y verificar consistencia frente al modelo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente declara pérdidas medias de precisión de las variantes cuantizadas del modelo base frente a BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM estimada del drafter en BF16: ~5,5 GB de pesos (2,77B parámetros), más caché de activaciones; el modelo base añade ~29,6B parámetros, por lo que el despliegue conjunto requiere hardware de alta capacidad o variantes cuantizadas.
- Modelo base cuantizado: NVFP4 para GPU NVIDIA Blackwell con Tensor Cores NVFP4; INT4w/INT8a para hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPU AMD/Intel y CPU).
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPU Apple M5 o superiores para INT8/INT4; GPU NVIDIA pre-Blackwell y AMD/Intel para W4A16.
- Encaje en GPU de consumo: no disponible; no se especifican modelos concretos ni cifras de VRAM total para el conjunto base + drafter.
- Opciones de despliegue: motor `muse-inference` (PyTorch, ExecuTorch, Helion) con servidor HTTP local; el ecosistema de motores upstream aún no dispone de soporte nativo según la guía de inicio del modelo base.
- Latencia y throughput: no se publican cifras numéricas; la model card afirma aceleración de la inferencia local mediante decodificación especulativa y combinación de kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant (este repo) | 2,77B (drafter) | 1M+ (modelo base) | Texto, imagen y video como entrada en el base | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (modelo base) | ~29,6B | 1M+ | Texto, imagen y video | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.0 | No disponible | No disponible | No disponible | No disponible | Colección Muse Glimmer 1.5 |
| Drafters especulativos de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría con datos verificables en la información proporcionada; las comparativas cuantitativas de rendimiento no están disponibles.

## Limitaciones y advertencias

- El repositorio contiene únicamente el drafter DFlash-2; no es un modelo generativo autónomo y no produce salidas sin el modelo base Muse-Glimmer-1.5-30B.
- El soporte nativo en motores upstream no está disponible todavía; la guía temporal de inicio del modelo base puede implicar pasos manuales y riesgo de incompatibilidades.
- Riesgo de alucinación: no se publican evaluaciones de factualidad ni de tasas de alucinación del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura idiomática.
- La decodificación especulativa no es neutral en calidad: las variantes cuantizadas del base presentan pérdidas medias declaradas de 1,3% (NVFP4) y 2,0% (INT4) frente a BF16.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; el contenido entrenado con datos de productos de Meta puede conllevar obligaciones adicionales no detalladas.
- No se publican latencias ni throughputs medidos, por lo que las afirmaciones de aceleración deben validarse en el hardware objetivo.
- El repositorio y el modelo base proceden de una organización de terceros y de un modelo base de Meta; la trazabilidad de entrenamiento del drafter no está documentada más allá de los metadatos.

## Enlaces

- Repositorio del drafter: https://huggingface.co/EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper del Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de KV cache: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Artículo sobre QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
