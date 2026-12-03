# HeptaPsyche/AllenAI-Olmo-3-7B-Instruct-EPS-IQ2_XXS-GGUF

## Resumen

Esta ficha describe una cuantización GGUF de tipo IQ2_XXS del modelo allenai/Olmo-3-7B-Instruct, publicada por el usuario HeptaPsyche (Every Possible Service) bajo licencia Apache 2.0. No se trata de un modelo original, sino de una compilación de 2 bits con matriz de importancia (imatrix) que comprime los 7.298 millones de parámetros del modelo base de AllenAI en un único fichero de 2,14 GB. El objetivo es claro: ejecutar un modelo de 7B en hardware muy limitado (una GPU de portátil con 8 GB de VRAM) manteniendo un contexto útil de hasta 16K tokens.

El modelo base, Olmo-3-7B-Instruct, es un transformer de 7B parámetros de AllenAI con atención multi-cabeza completa (MHA), diseñado para instrucciones y conversación. Esta cuantización emplea IQ2_XXS, un formato agresivo de 2,0625 bits por peso, calibrado con un corpus de texto plano de Wikipedia (ocho artículos, 68.401 caracteres) al que el autor denomina "House Blend". El resultado es un modelo funcional con una deriva de perplejidad del +5,1 % respecto al original en F16 y una velocidad de generación medida de 100,16 t/s en una RTX 4070 Laptop.

Su relevancia práctica es doble: demuestra que es viable desplegar un 7B en GPUs de consumo muy ajustadas y documenta de forma transparente el fallo característico de las cuantizaciones de 2 bits (un error de un solo carácter en la firma de una función). Es, por tanto, una opción para entornos con restricciones severas de memoria y velocidad, no para producción con requisitos de fidelidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Olmo-3-7B-Instruct, atención multi-cabeza completa) |
| Parametros totales | 7.298.011.136 (7,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32K en el modelo base; residencia medida hasta 16K en esta cuantización |
| Tipos de cuantizacion | IQ2_XXS (2,0625 bpw) con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `olmo-3-7b-instruct-iq2_xxs.gguf`, 2.142.859.008 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 7B parámetros con atención multi-cabeza completa (MHA), lo que implica que la caché KV crece de forma lineal con el contexto y es el factor limitante de la residencia en memoria a contextos largos. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original en la información proporcionada.

La innovación técnica de esta publicación no reside en la arquitectura, sino en el proceso de cuantización. Se parte de un GGUF en F16 convertido desde el maestro en BF16 y se aplica `llama-quantize --imatrix` con una matriz de importancia de 9.185.216 bytes, medida sobre 33 fragmentos de 512 tokens del corpus House Blend (extractos de Wikipedia sobre máquina de vapor, océano, fotosíntesis, Imperio romano, jazz, café, puentes y textil). El autor reconoce que es un corpus de calibración ligero y genérico, y que la ronda 20 del proyecto probará un corpus mayor y específico de tarea contra esta línea base. La matriz de importancia permite que los errores de redondeo de 2 bits se concentren en pesos poco sensibles, preservando la estructura del modelo a costa de detalles puntuales.

## Capacidades

- Generación de texto conversacional e instrucciones: el modelo base está ajustado para seguir instrucciones y mantener conversaciones multi-turno.
- Resumen de pasajes: la batería funcional del autor incluye una prueba de resumen (P1) superada con 145 palabras y fidelidad factual.
- Recuperación de información en contexto (needle-in-list): localización de código oculto entre 175 líneas de log, superada.
- Generación de código: la prueba de filtrado de ofertas con verificación de ejecución falló por un error de un carácter en la firma de la función, aunque la lógica era correcta.
- Razonamiento multi-paso y agentes: no disponible de forma explícita en la información proporcionada.
- Tool calling / function calling: la model card menciona que la plantilla de chat del modelo base incluye una sección de herramientas, lo que sugiere soporte, pero no se detalla su funcionamiento.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue en portátiles con GPU de 8 GB: el modelo cabe completamente residente hasta 16K de contexto (5.943 MB con caché KV incluida), lo que permite ejecutar un 7B en una RTX 4070 Laptop sin desbordar a RAM del sistema.
- Asistentes conversacionales de bajo consumo: con 100,16 t/s de generación, es adecuado para chat interactivo en tiempo real donde la latencia importa más que la fidelidad absoluta.
- Procesamiento de documentos largos en local: los 16K de contexto reales permiten resumir o extraer información de textos extensos en entornos sin conexión o con privacidad estricta.
- Prototipado rápido y pruebas de concepto: su reducido tamaño (2,14 GB) facilita distribuirlo y cargarlo en entornos de desarrollo, CI o contenedores con memoria limitada.
- Clasificación y extracción de entidades sobre logs o texto técnico: la prueba needle-in-list superada sugiere utilidad para tareas de recuperación dentro de contexto.
- Generación de código asistida con revisión humana: dado el fallo documentado en la firma de funciones, es viable como borrador en un pipeline donde un humano o un linter corrija detalles sintácticos antes de ejecutar.
- Educación e investigación sobre cuantización: sirve como caso de estudio reproducible de los límites de las cuantizaciones de 2 bits y de la metodología de imatrix.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Perplejidad (texto mixto fijo) | 25,3215 | F16 original: 24,0952 (+5,1 %) |
| Velocidad de generación (llama-bench, GPU completa) | 100,16 t/s | — |
| Procesamiento de prompt | 3.359 t/s | — |
| Residencia a 4K contexto | 4.203 MB | GPU total, incluye KV cache |
| Residencia a 8K contexto | 4.911 MB | GPU total, incluye KV cache |
| Residencia a 16K contexto | 5.943 MB | GPU total, incluye KV cache |
| Instrucción de línea exacta | PASS | temperatura 0 |
| Resumen de pasaje P1 | PASS (145 palabras) | temperatura 0 |
| Needle-in-list (código en 175 líneas) | PASS | temperatura 0 |
| Tarea de código con verificación de ejecución | FAIL | SyntaxError por un carácter |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4.203 MB a 4K de contexto, 4.911 MB a 8K y 5.943 MB a 16K, incluyendo la caché KV en GPU.
- GPU recomendadas: RTX 4070 Laptop 8 GB (hardware de referencia del autor); cualquier GPU con 6 GB o más permite contexto de 16K; con 8 GB hay margen real.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB como la RTX 4070 Laptop, y previsiblemente en RTX 3060, 4060 y similares con suficiente VRAM.
- Opciones de despliegue: llama.cpp (llama-bench, llama-server), Ollama, LM Studio y PocketPal, según la model card.
- Latencia y throughput: generación de 100,16 t/s y procesamiento de prompt de 3.359 t/s en RTX 4070 Laptop con offload completo a GPU.
- Advertencia de despliegue: algunas builds actuales de llama-server pueden fallar al parsear la plantilla de chat de Olmo-3 (filtro `tojson` en la sección de herramientas); en ese caso, arrancar con `--chat-template chatml`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct EPS IQ2_XXS (esta ficha) | 7,3B | 16K residente (32K limite) | IQ2_XXS 2,0625 bpw | Apache 2.0 | 100,16 t/s, +5,1 % perplejidad, fallo de 1 carácter en código |
| Olmo-3-7B-Instruct EPS Q4_K_M (mismo autor) | 7,3B | no disponible | Q4_K_M | Apache 2.0 | 53,19 t/s, sin deriva medible, batería 4/4 |
| allenai/Olmo-3-7B-Instruct (original) | 7,3B | 32K | BF16/F16 | Apache 2.0 | Referencia de calidad; no cabe en 8 GB |

La comparación directa dentro del mismo proyecto muestra el compromiso: el Q4_K_M del mismo autor ofrece fidelidad sin deriva medible y una batería funcional completa a cambio de la mitad de velocidad (53,19 frente a 100,16 t/s) y presumiblemente mayor residencia en memoria. El original en BF16/F16 es la referencia de calidad pero no es desplegable en GPUs de 8 GB. No se dispone de datos de otros modelos de 7B comparables en la información proporcionada.

## Limitaciones y advertencias

- Deriva de calidad medible: +5,1 % de perplejidad respecto al F16, con barras de error amplias por tratarse de un texto de prueba corto; el dato es indicativo.
- Fallo característico de 2 bits: la estructura del código se conserva pero un detalle sintáctico puede romperse (caso documentado de `(` renderizado como `/` en una firma de función).
- Corpus de calibración genérico y ligero: la imatrix se midió sobre ocho artículos de Wikipedia (68.401 caracteres), no sobre datos específicos de tarea, lo que puede penalizar dominios alejados de ese registro.
- Contexto limitado en la práctica: aunque el modelo base soporta 32K, la caché KV de atención completa satura la memoria a 32K en este hardware; el alcance cómodo es 16K.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe en la model card.
- Plantilla de chat problemática: posibles fallos de carga en llama-server por el filtro `tojson`; requiere el workaround `--chat-template chatml`.
- Uso comercial: la licencia Apache 2.0 del modelo base y de esta cuantización permite uso comercial, pero la fidelidad reducida desaconseja su uso en producción sin validación previa.
- Riesgo de alucinación: no cuantificado en la información disponible; las cuantizaciones agresivas tienden a incrementarlo en tareas de razonamiento largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HeptaPsyche/AllenAI-Olmo-3-7B-Instruct-EPS-IQ2_XXS-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Cuantización Q4_K_M del mismo autor: https://huggingface.co/HeptaPsyche/AllenAI-Olmo-3-7B-Instruct-EPS-Q4_K_M-GGUF
