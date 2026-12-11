# mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-GGUF

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X, publicada por el usuario mradermacher. El modelo base es un fine-tune de la familia Inkling-2 orientado a la generacion de texto sin censura (uncensored), con un enfoque declarado en el nombre hacia el "razonamiento turbo" y la creatividad. Esta version concreta no anade entrenamiento: solo empaqueta los pesos en distintos niveles de cuantizacion para su uso en llama.cpp y derivados.

A pesar de la denominacion "26B" en el nombre del modelo, el recuento real de parametros en los tensores safetensors es de 318.256.128 (aproximadamente 318 millones), lo que sugiere que el modelo base subyacente es mucho mas pequeno de lo que el nombre indica, o que el nombre hace referencia a otra cosa (por ejemplo, a un identificador de version o de merge). Esta discrepancia es importante de cara a estimar requisitos de hardware y capacidades.

El interes de esta publicacion es practico: ofrece el modelo en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0 e IQ4_XS) para facilitar su despliegue en hardware modesto. No obstante, la informacion disponible es muy limitada: no hay model card detallada, no se declaran idiomas, licencia ni benchmarks, y el numero de descargas y likes es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base presumiblemente transformer; no confirmado) |
| Parametros totales | 318.256.128 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre y el ecosistema (cuantizaciones GGUF generadas con llama.cpp), se trata presumiblemente de un transformer decoder-only, pero no hay confirmacion explicita. El modelo base es un fine-tune publicado por DavidAU, cuyo nombre sugiere un ajuste orientado a eliminar restricciones de contenido (uncensored) y a potenciar la creatividad y el razonamiento, aunque no se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF, DPO o similares.

La unica informacion tecnica verificable de esta publicacion es el proceso de cuantizacion: los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que se partio de pesos en formato Hugging Face y se convirtieron a GGUF con cuantizacion estatica. No se documentan innovaciones arquitectonicas (atencion lineal, decodificacion especulativa, mezcla de expertos, etc.).

## Capacidades

- Generacion de texto autoregresiva (capacidad basica esperada en cualquier modelo de la familia, aunque no documentada explicitamente).
- Orientacion declarada a contenido sin censura (uncensored), lo que implica menor rechazo a peticiones que otros modelos alineados bloquearian.
- Enfasis nominal en "razonamiento turbo" y "brilliance", terminos de marketing sin definicion tecnica en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible. No se mencionan etiquetas think en la informacion disponible.

## Casos de uso

- Experimentacion con modelos sin censura en entornos controlados: util para investigadores que estudian el comportamiento de modelos con alineamiento reducido, comparando respuestas frente a variantes alineadas.
- Generacion creativa de ficcion y narrativa: el ajuste declarado hacia la creatividad y la ausencia de filtros permite explorar generos y tonos que otros modelos rechazan; adecuado para escritura asistida en local.
- Pruebas de cuantizacion y benchmarking de llama.cpp: al ofrecerse en 12 niveles de cuantizacion distintos, sirve para medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo.
- Despliegue en hardware de gama baja: con unos 318 millones de parametros reales, las versiones Q2_K a Q4_K caben en CPU y en GPUs consumer antiguas, lo que permite prototipado rapido sin GPU dedicada.
- Generacion de datos sinteticos para tareas de clasificacion o extraccion: un modelo pequeno y rapido puede generar volumen de texto etiquetado en pipelines internos, siempre con revision humana.
- Educacion y demostraciones de IA generativa: su tamano reducido y su formato GGUF facilitan ejecutarlo en portatiles para talleres y clases sin infraestructura de servidor.
- Chat local sin conexion: integrable en aplicaciones de escritorio mediante llama.cpp u Ollama para asistentes personales que priorizan privacidad sobre calidad puntera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 318 millones de parametros, las cuantizaciones Q4_K_M ocupan del orden de 200-250 MB y Q8_0 en torno a 350-400 MB; la version f16 ronda los 640 MB. Estas cifras son estimaciones a partir del recuento de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no son la via recomendada.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera inferencia en tiempo real incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B (esta ficha) | 318 M reales | no disponible | no disponible | GGUF | Fine-tune uncensored, 12 cuantizaciones |
| Modelos de ~300-400 M tipo Qwen2.5-0.5B | ~500 M | 32k (tipico) | Apache 2.0 (tipico) | safetensors, GGUF | Alineados, documentados, con benchmarks |
| Modelos de ~300 M tipo SmolLM2-360M | ~360 M | 8k (tipico) | Apache 2.0 (tipico) | safetensors, GGUF | Entrenados con datasets publicos y evaluados |
| TinyLlama-1.1B | 1.1 B | 2k-32k segun variante | Apache 2.0 | safetensors, GGUF | Mayor tamano, ecosistema maduro |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de esta ficha, por lo que la eleccion frente a alternativas documentadas deberia basarse en pruebas propias. La principal ventaja de esta publicacion es la disponibilidad de cuantizaciones listas para usar; la principal desventaja es la ausencia de documentacion, licencia e idiomas declarados.

## Limitaciones y advertencias

- Discrepancia entre el nombre ("26B") y el recuento real de parametros (318 M): conviene verificar el modelo base antes de asumir capacidades.
- Ausencia total de model card detallada: no se documentan datos de entrenamiento, sesgos, idiomas ni alineamiento.
- Riesgo elevado de alucinacion: los modelos de este tamano y los fine-tunes uncensored suelen generar afirmaciones no veridicas con fluidez; requiere verificacion en produccion.
- Contenido sin censura: el ajuste "heretic uncensored" puede producir respuestas ofensivas, ilegales o inseguras; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el modelo base (DavidAU/Inkling-2-Mini-26B-...) antes de cualquier despliegue productivo.
- Idiomas no declarados: el rendimiento en castellano es incierto y probablemente inferior al de modelos multilingues documentados.
- Contexto no declarado: no se puede planificar su uso en conversaciones de contexto largo sin pruebas empiricas.
- Publicacion con cero descargas y cero likes: sin validacion comunitaria, lo que aumenta el riesgo de defectos en la cuantizacion o en los pesos.
- Fecha de creacion futura en los metadatos (2026-12-11): posible error de registro; conviene tratar la trazabilidad con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-V2.0-50X
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
