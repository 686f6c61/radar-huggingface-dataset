# dipan004/DGPT

## Resumen

DGPT es un proyecto de investigación independiente de modelos de lenguaje de pequeño tamaño desarrollado por el usuario dipan004. No se trata de un modelo único, sino de una familia de tres variantes entrenadas: DGPT-13M-Base (13,05M de parámetros, transformer compacto entrenado desde cero con TinyStories), DGPT-Base-30M (transformer decoder-only convencional de unos 30M de parámetros) y DGPT-Loop-30M (32.267.520 parámetros reales, con un bloque transformer recurrente compartido ejecutado cinco veces).

El interés del proyecto es fundamentalmente investigador: explora si la computación recurrente mediante compartición de parámetros puede ofrecer una alternativa a la profundidad convencional basada en capas con parámetros independientes. La variante DGPT-13M-Base se implementó íntegramente en NumPy y CuPy, sin PyTorch ni TensorFlow, incluyendo inicialización, forward, backward y entrenamiento.

Los modelos usan un tokenizador BPE propio con vocabulario de 6.000 tokens y una longitud de contexto de 256 tokens (documentada para DGPT-Base-30M). El repositorio ocupa 0,6 GB, la licencia figura como desconocida y el pipeline declarado es text-generation. No hay datos publicados de benchmarks ni de rendimiento comparado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only; DGPT-Loop-30M con bloque recurrente compartido (prelude 2 capas + bloque compartido x5 iteraciones + coda 2 capas) |
| Parametros totales | 13,05M (DGPT-13M-Base); ~30M (DGPT-Base-30M); 32.267.520 (DGPT-Loop-30M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (documentada para DGPT-Base-30M; no disponible para las otras variantes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun metadatos de la model card); no se detalla cobertura adicional |
| Licencia | Desconocida (figura como "unknown") |
| Formato de pesos | .pt (checkpoints propios); tokenizador en bpe_6000.json |

Especificaciones adicionales de DGPT-Base-30M: dimension de modelo 512, 8 cabezas de atencion, 9 capas transformer, dimension feed-forward 1.280, vocabulario 6.000. De DGPT-Loop-30M: dimension de modelo 640, 10 cabezas de atencion, 2 capas de prelude, 1 bloque recurrente compartido, 5 iteraciones, 2 capas de coda, dimension feed-forward 1.707, vocabulario 6.000. Tokenizador BPE con 5.744 entradas de merge.

## Arquitectura y entrenamiento

DGPT-Base-30M sigue una arquitectura transformer decoder-only convencional con 9 bloques de parámetros independientes. Su entrenamiento consistió en un pretraining continuado de 150M de tokens seguido de una cadena secuencial de SFT multi-dominio: matemáticas, question answering, programación, razonamiento, conversación y una consolidación final con datos mezclados. El checkpoint final consolidado es el que se distribuye.

DGPT-Loop-30M introduce la innovación técnica central del proyecto: en lugar de apilar bloques independientes, reutiliza un único bloque transformer compartido durante cinco iteraciones, precedido por dos capas de prelude y seguido por dos capas de coda. El componente recurrente incluye parámetros aprendidos relacionados con LTI, concretamente `log_dt` y `log_A`. El checkpoint registra un historial de entrenamiento de 18.310 pasos, con pérdida final de entrenamiento de 1,7557, pérdida de validación de 1,7643, perplejidad de validación de 5,8376 y un throughput registrado de aproximadamente 41,2K tokens/s. Estos valores proceden del historial almacenado en el checkpoint y no han sido reproducidos de forma independiente.

DGPT-13M-Base se entrenó desde cero con pesos inicializados aleatoriamente, sin modelos preentrenados ni frameworks de deep learning, usando exclusivamente NumPy y CuPy sobre el dataset TinyStories. No se documenta uso de RLHF ni DPO en ninguna de las variantes.

## Capacidades

- Generación de texto en inglés con vocabulario BPE propio de 6.000 tokens.
- Especialización declarada por etapas en matemáticas, question answering, programación, razonamiento y conversación (DGPT-Base-30M).
- Computación iterativa mediante bloque recurrente compartido (DGPT-Loop-30M), orientada a estudiar profundidad efectiva sin aumentar parámetros.
- Entrenamiento reproducible desde cero sin frameworks estándar (DGPT-13M-Base, en NumPy/CuPy).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado más allá de la etapa de SFT de razonamiento.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre compartición de parámetros: DGPT-Loop-30M permite estudiar empíricamente si cinco iteraciones de un bloque compartido igualan o superan a nueve bloques independientes con presupuesto de parámetros similar, comparando directamente contra DGPT-Base-30M.
- Docencia de fundamentos de transformers: DGPT-13M-Base, implementado en NumPy y CuPy sin frameworks, sirve como material didáctico para estudiar forward, backward e inicialización paso a paso en un modelo de 13M de parámetros.
- Experimentos de bajo coste en generación de texto: con 256 tokens de contexto y 6.000 de vocabulario, los modelos caben en cualquier GPU consumer y permiten iterar rápido en pipelines de investigación.
- Reproducción de recetas de SFT multi-dominio: la secuencia documentada de cinco etapas más consolidación final es un caso de estudio replicable para estudiar olvido catastrófico entre dominios en modelos pequeños.
- Generación de cuentos e historias cortas: DGPT-13M-Base se entrenó sobre TinyStories, por lo que es adecuado para experimentos de generación narrativa simple en inglés dentro de ventanas de contexto cortas.
- Prototipado de tokenizadores BPE propios: el tokenizador bpe_6000.json con 5.744 merges permite experimentar con vocabularios reducidos y analizar su impacto en la perplejidad.
- Evaluación comparativa de arquitecturas recurrentes frente a apiladas: usar ambos checkpoints de 30M como línea base en estudios de eficiencia computacional por parámetro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento registrado es el del entrenamiento de DGPT-Loop-30M (loss de validación 1,7643, perplejidad 5,8376, throughput ~41,2K tokens/s), que no constituye una evaluación comparativa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para las tres variantes (13M a 32M de parámetros); en la práctica, cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no se requiere hardware de datacenter; una GTX 1650, RTX 3060 o superior es más que suficiente. A100/H100 no aportan ventaja relevante a este tamaño.
- Cabe holgadamente en cualquier GPU consumer, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: los pesos están en formato .pt propio y el tokenizador no garantiza compatibilidad con la interfaz de Hugging Face, por lo que vLLM, TGI, llama.cpp y Ollama no son utilizables sin trabajo de conversión previo. La inferencia requiere el código del autor, que la model card indica que se añadirá al repositorio.
- Latencia y throughput: no disponibles para inferencia; solo se documenta el throughput de entrenamiento de DGPT-Loop-30M (~41,2K tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| DGPT-Base-30M | ~30M | 256 tokens | Desconocida | Transformer decoder-only convencional, SFT multi-dominio |
| DGPT-Loop-30M | 32,27M | No disponible | Desconocida | Bloque recurrente compartido x5 iteraciones |
| DGPT-13M-Base | 13,05M | No disponible | Desconocida | Transformer compacto en NumPy/CuPy, TinyStories |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Transformer decoder-only, preentrenamiento a gran escala |
| GPT-2 small | 124M | 1.024 tokens | MIT | Transformer decoder-only, referencia histórica |

La comparación con modelos de la misma categoría (por ejemplo, GPT-2 small o variantes TinyLlama) no es posible en términos de rendimiento porque no hay benchmarks publicados. La diferencia de escala es de uno a dos órdenes de magnitud en parámetros y de cuatro a ocho veces en longitud de contexto, lo que sitúa a DGPT en la categoría de modelos de investigación educativa más que de producción.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens, insuficiente para la mayoría de aplicaciones reales de conversación o análisis documental.
- Vocabulario de 6.000 tokens, muy reducido, lo que penaliza la eficiencia de codificación y la cobertura léxica.
- Tokenizador propio sin compatibilidad establecida con la interfaz de Hugging Face, lo que complica la integración en ecosistemas estándar.
- Licencia desconocida: no se puede asumir permiso para uso comercial. Es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados ni evaluación independiente; los datos de entrenamiento del checkpoint no han sido reproducidos.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas, esperable en modelos de 13M a 32M de parámetros.
- Idiomas: únicamente inglés documentado; el rendimiento en castellano sería previsiblemente muy deficiente.
- Sin datos sobre sesgos; un modelo entrenado sobre TinyStories y datasets no especificados puede reproducir estereotipos presentes en corpus infantiles y web.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es apto para pipelines agénticos.
- El repositorio no incluye aún implementación de inferencia ni utilidades de evaluación, según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dipan004/DGPT
- Dataset TinyStories (usado por DGPT-13M-Base): https://huggingface.co/datasets/roneneldan/TinyStories
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
