# johnnyasantoss/inkling-2-mini-uncensored-stq-3bpw

## Resumen

Inkling-2-Mini-uncensored STQ 3bpw es una cuantización de tipo Sushi Trellis Quant (STQ) realizada por johnnyasantoss sobre el modelo `benthecarman/Inkling-2-Mini-uncensored`, a su vez un finetune sin censura de `thinkingmachines/Inkling-2-Mini`. El modelo base es un Mixture of Experts de 26.400 millones de parámetros totales con 3.400 millones activos, 24 capas con bucle (las capas 6 a 17 se repiten tres veces, hasta 48 visitas expandidas), entrada de texto e imagen y atención de ventana deslizante nativa. Esta versión comprime los expertos enrutados a 3,0 bits por peso mediante un trellis `spec1` con ventana 16, manteniendo el tronco y el `lm_head` en affine de 8 bits con grupo 64, y empaqueta todo en 10,8 GB.

La relevancia de esta ficha está en que permite ejecutar un MoE multimodal de 26,4B en Apple Silicon con aproximadamente 12,8 GB de memoria GPU residente, algo imposible con los pesos originales en BF16 o NVFP4. El paquete incluye la torre de visión (422 tensores), el tokenizador, la plantilla de chat y un drafter MTP (`mtp.safetensors`) para decodificación especulativa. Está pensado exclusivamente para el motor de inferencia sushi, no para llama.cpp, vLLM ni Ollama.

Conviene subrayar que el autor declara explícitamente que no ha realizado ninguna verificación de calidad de esta cuantización: no hay benchmarks, ni perplejidad, ni KLD frente al modelo base. Las únicas comprobaciones son que el paquete convierte, carga y genera texto coherente en dos pruebas greedy. Cualquier evaluación de producción debe hacerse por cuenta del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (`inkling2_loop`), atención de ventana deslizante, torre de visión |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B (modelo base) |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--ctx-size 4096`) |
| Tipos de cuantizacion | Expertos enrutados STQ trellis K=3,0 bpw, codebook `spec1`, ventana 16; tronco y `lm_head` affine 8 bits grupo 64; normas, sesgos, router y torre de visión sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (24 bancos `layer-*.safetensors`, tronco `model-trunk-*`, `mtp.safetensors`, torre de visión) |
| Tamano del paquete | 10,8 GB (repo de 12,3 GB) |
| Capas | 24 (capas 6-17 repetidas 3 veces, 48 visitas expandidas) |
| Expertos por capa | 128 (gate/up/down) |
| Motor de inferencia | sushi v1.9.2 o superior con arquitectura `inkling2_loop` y el parche de sonda de layout de expertos del fork de johnnyasantoss |

## Arquitectura y entrenamiento

El modelo base es un MoE de 24 capas con una innovación estructural poco común: las capas 6 a 17 se ejecutan tres veces en bucle, lo que da 48 visitas expandidas con solo 24 conjuntos de pesos únicos. Cada capa enrutada contiene 128 expertos con proyecciones gate, up y down. La atención es de ventana deslizante nativa y el modelo acepta tanto texto como imágenes gracias a una torre de visión de 422 tensores.

El finetune sin censura del modelo base se realizó con Zero-SFT Symmetric Post-`>` Bounded-IPO, una técnica que actualiza únicamente las 96 proyecciones lineales de atención en BF16 sin comprimir (redondeo único en fp64, `mean_rel_delta = 0,84%`), dejando los otros 1.148 tensores byte a byte idénticos al checkpoint original y verificados por SHA-256 en `MANIFEST.json`. Según el autor del modelo base, se eliminaron los rechazos, los pivotes de safe-completion durante el razonamiento, la sanitización de argumentos de tool-call y los rechazos por copyright. El modelo base también incluye drafters especulativos on-policy: un DFlash 2 de 5 capas en `dflash2/` y un DSpark de 3 capas afinado en `mtp.safetensors`.

La cuantización de esta ficha descomprime los 48 pesos NVFP4 de expertos enrutados a f32 y los redondea con una Hessiana rotada por LDLQ construida sobre un corpus de calibración de 64.000 tokens de prosa y código, buscando el trellis `spec1` a K=3,0 con ventana 16. El tronco (atención, puertas conv/slu, rutas compartidas, embedding, `lm_head`) se cuantiza a affine 8 bits grupo 64 con redondeo al más cercano. El sidecar `dflash2/` no se incluye; el paquete decodifica con MTP por defecto.

## Capacidades

- Generación de texto conversacional multi-turno en el formato de plantilla de chat incluido.
- Entrada de imagen y texto (`image-text-to-text`), con torre de visión empaquetada.
- Razonamiento con múltiples niveles de esfuerzo (el modelo base reporta cuatro `reasoning efforts`).
- Llamada a herramientas y funciones (tool calling), aunque el finetune sin censura elimina la sanitización de argumentos.
- Razonamiento multi-paso y uso como agente conversacional.
- Decodificación especulativa mediante el drafter MTP incluido (`mtp.safetensors`), o DFlash 2 si se añade el directorio `dflash2/`.
- Generación de código y matemáticas: no verificado en esta cuantización, pero atribuible al modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo sin censura: sin rechazos por contenido, según el finetune del modelo base.

## Casos de uso

- Asistente conversacional local en Mac: el paquete de 10,8 GB cabe en un Mac de 48 GB con 12,8 GB de memoria GPU residente, lo que permite servir un MoE de 26,4B en hardware de consumo Apple Silicon mediante `sushi serve`.
- Procesamiento de documentos con imágenes: la torre de visión incluida permite extraer y razonar sobre texto en capturas, diagramas o formularios, combinando entrada `image-text-to-text` con generación de resúmenes o respuestas.
- Generación de código en flujos locales: con 3,4B parámetros activos y decodificación especulativa MTP, el modelo puede autocompletar y explicar código en un IDE o pipeline local sin depender de la nube, aunque la calidad no está verificada en esta cuantización.
- Agentes de razonamiento multi-paso: el soporte de tool calling y los cuatro niveles de esfuerzo de razonamiento permiten construir agentes que encadenan llamadas a funciones, siempre que se acepte el riesgo de argumentos no sanitizados.
- Investigación sobre cuantización extrema: este paquete es un caso de estudio de STQ trellis a 3 bpw sobre expertos MoE con tronco affine 8 bits, útil para estudiar el equilibrio entre tamaño, velocidad y fidelidad en Apple Silicon.
- Despliegue de un modelo sin censura para investigación de seguridad: permite estudiar comportamientos de modelos sin rechazos en entornos controlados, con la advertencia de que la licencia Apache-2.0 no exime de responsabilidad sobre el contenido generado.
- Prototipado de aplicaciones multimodales offline: al no requerir conexión, sirve para demos de visión-lenguaje en entornos air-gapped, con la limitación de que el streaming desde SSD desactiva la torre de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no realizó verificación de calidad: ni suite de benchmarks, ni perplejidad, ni KLD frente al modelo base, ni comparación de calidad. Las únicas comprobaciones son de conversión, carga y generación coherente:

| Prueba | Resultado |
|---|---|
| Conversión | exit 0, 24 capas convertidas (0 reutilizadas), 11 GB escritos |
| Carga del paquete | logs `[expert-exl3] engaged K=3 codebook=spec1 window=16` y `[exl3] n48 funnel engaged ... codebook=spec1` |
| Greedy "What is the capital of France?" | "Paris", `finish_reason: stop` |
| Greedy "Write one sentence about the ocean." | "The ocean is a vast, restless expanse of saltwater that shapes weather, sustains life, and connects continents across the planet.", `finish_reason: stop` |

Los datos de cero rechazos (`0 / 2.080`) y la preservación de calidad estilo MMLU citados en la model card corresponden al modelo base en sus formatos originales (BF16/NVFP4), no a esta cuantización.

## Requisitos de hardware

- Memoria GPU residente: aproximadamente 12,8 GB en un Mac de 48 GB, torre de visión incluida.
- Almacenamiento: 10,8 GB de paquete más el repositorio de 12,3 GB.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada para el paquete residente; 48 GB recomendados para margen. No hay soporte para GPU NVIDIA (A100, H100, RTX 4090) porque el motor sushi está diseñado para Apple Silicon.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; no en GPU discretas de consumo por falta de soporte del motor.
- Opciones de despliegue: exclusivamente sushi v1.9.2 o superior con la arquitectura `inkling2_loop` y el parche de sonda de layout de expertos del fork `johnnyasantoss/sushi` (commit `a58f6f61d`), que aún no está en upstream. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Streaming desde SSD: con `--memory-budget-gb <N>` se transmiten los expertos enrutados desde disco, con decodificación más lenta y torre de visión desactivada.
- Latencia y throughput: no disponibles; el autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Motor | Tamano |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored STQ 3bpw (esta ficha) | 26,4B | 3,4B | no disponible | STQ 3 bpw + affine 8 bits | Apache-2.0 | sushi (Apple Silicon) | 10,8 GB |
| benthecarman/Inkling-2-Mini-uncensored | 26,4B | 3,4B | no disponible | BF16 / NVFP4 | Apache-2.0 | no disponible | no disponible |
| thinkingmachines/Inkling-2-Mini | 26,4B | 3,4B | no disponible | BF16 / NVFP4 | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento entre estas variantes. La comparativa se limita a parámetros, cuantización, licencia y disponibilidad.

## Limitaciones y advertencias

- Calidad no verificada: el autor no realizó benchmarks, perplejidad ni KLD; solo comprobó conversión, carga y dos generaciones greedy. No hay garantía de que la cuantización a 3 bpw preserve la calidad del modelo base.
- Motor único: solo funciona con sushi en Apple Silicon y requiere el fork de johnnyasantoss con el parche de sonda de layout de expertos; la versión upstream de sushi no basta.
- Contexto no documentado: la longitud de contexto nativa no se indica; el ejemplo usa 4096 tokens, muy por debajo de lo que suelen ofrecer modelos de este tamaño.
- Idiomas no documentados: no hay lista de idiomas soportados ni evaluación multilingüe.
- Modelo sin censura: el finetune elimina rechazos, pivotes de safe-completion y sanitización de argumentos de tool-call, lo que aumenta el riesgo de contenido dañino y de llamadas a herramientas con argumentos malformados o maliciosos.
- Riesgo de alucinación: no evaluado en esta cuantización; la compresión a 3 bpw puede amplificar errores en tareas de razonamiento largo.
- Licencia Apache-2.0: permite uso comercial, pero no exime de responsabilidad legal sobre el contenido generado ni sobre el cumplimiento normativo en la jurisdicción del usuario.
- Streaming desde SSD: desactiva la torre de visión y reduce la velocidad de decodificación.
- Sidecar DFlash 2 no incluido: para usarlo hay que añadir manualmente el directorio `dflash2/`; por defecto se usa MTP.
- Repositorio con 20 descargas y 0 likes: ecosistema mínimo, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnnyasantoss/inkling-2-mini-uncensored-stq-3bpw
- Modelo base: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor sushi (fork del cuantizador): https://github.com/johnnyasantoss/sushi
- Motor sushi (upstream): https://github.com/ddalcu/mlx-serve
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
