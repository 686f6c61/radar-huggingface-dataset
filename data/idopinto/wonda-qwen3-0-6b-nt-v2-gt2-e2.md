# idopinto/Wonda-Qwen3-0.6B-nt-V2-gt2-e2

## Resumen

Wonda-Qwen3-0.6B-nt-V2-gt2-e2 es un ajuste fino del modelo Qwen/Qwen3-0.6B desarrollado por Ido Pinto (junto con Elboher, Wu, Narodytska y Katz) en el marco del proyecto WONDA, presentado en el paper "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026). El modelo es un modelo de lenguaje pequeno (SLM, por sus siglas en ingles) especializado en una tarea muy concreta: generar invariantes de bucle para programas en C que permitan a un verificador simbolico (UAutomizer) demostrar la propiedad objetivo de forma mas rapida.

A diferencia de los modelos de proposito general, este modelo no esta pensado para conversacion abierta ni generacion de codigo generica. Su salida es un unico objeto JSON con dos claves: `marker` (el identificador del marcador de bucle objetivo) y `content` (una expresion booleana valida en C que constituye el invariante propuesto). El ajuste se realizo sobre el conjunto Wonda-Training-Dataset-Full (version V2, con invariantes de calidad >= 2) durante 2 epocas mediante SFT con TRL.

Con 596.049.920 parametros totales y un tamano de repositorio de 2,4 GB, es el modelo mas pequeno de la familia WONDA y esta pensado para pruebas rapidas y despliegues con recursos limitados. Su relevancia radica en que demuestra que un modelo de menos de 600 millones de parametros, entrenado con datos curados selectivamente, puede acelerar tareas de verificacion formal de programas, un dominio tradicionalmente reservado a herramientas simbolicas y modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (la tarea es generacion de expresiones C; el prompt de sistema esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-0.6B, un modelo base de aproximadamente 600 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con la libreria TRL durante 2 epocas, utilizando el conjunto Wonda-Training-Dataset-Full en su version V2, que contiene invariantes de bucle curados con una calificacion de calidad mayor o igual a 2. La innovacion principal del trabajo no reside en la arquitectura, sino en la curacion del dataset: la hipotesis del paper es que no todos los invariantes son igualmente utiles para acelerar la verificacion, y filtrar por calidad mejora el rendimiento del modelo resultante.

El modelo fue entrenado en modo no-thinking (la model card indica explicitamente `enable_thinking=False` en la llamada a `apply_chat_template`), por lo que no emplea las etiquetas think de Qwen3. La tarea de entrenamiento consiste en, dado un programa C instrumentado con marcadores de bucle (`INVARIANT_MARKER_k()`) y una asercion objetivo, producir un unico invariante para el marcador indicado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de invariantes de bucle para programas en C, en formato JSON con las claves `marker` y `content`.
- Produccion de expresiones booleanas validas en C que actuan como candidatas a invariante inductivo.
- Seguimiento de instrucciones estructuradas mediante un prompt de sistema detallado que define formato de entrada, tarea y formato de salida.
- Integracion con el verificador simbolico UAutomizer para comprobar si el invariante propuesto acelera la demostracion de la asercion objetivo.
- Modo no-thinking: el modelo no genera cadenas de razonamiento explicitas (etiquetas think), lo que reduce la latencia y el numero de tokens de salida.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni soporte multilingue explicito.

## Casos de uso

- Aceleracion de verificacion formal en pipelines de CI/CD: el modelo genera invariantes candidatos que se pasan a UAutomizer; si el verificador demuestra la asercion con exito, se evita la exploracion simbolica exhaustiva y se reduce el tiempo de verificacion en cada build.
- Asistencia a ingenieros de verificacion: dado un programa C anotado con marcadores, el modelo propone un invariante de partida que el ingeniero puede revisar, refinar o descartar, reduciendo el esfuerzo manual de escribir invariantes desde cero.
- Generacion masiva de candidatos para benchmarking de verificadores: al ser un modelo pequeno y rapido, permite producir muchos invariantes en paralelo para evaluar la robustez de distintas herramientas de verificacion simbolica.
- Filtrado previo en un pipeline de verificacion en cascada: el modelo actua como primera etapa que propone invariantes baratos de generar; solo los casos que fallan pasan a modelos mayores o a tecnicas mas costosas.
- Investigacion en curacion de datos para SLMs: sirve como referencia reproducible del efecto de filtrar por calidad (grade >= 2) en el dataset de entrenamiento, util para estudiar como la curacion afecta al rendimiento en dominios formales.
- Despliegue en entornos con recursos limitados: con menos de 600 millones de parametros, puede ejecutarse en una sola GPU de consumo o incluso en CPU con cuantizacion, lo que facilita prototipos y pruebas locales sin infraestructura dedicada.
- Educacion y experimentacion: permite a estudiantes e investigadores experimentar con generacion de invariantes y verificacion formal sin necesidad de acceso a modelos de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (ICML 2026, arXiv:2603.15510) para los resultados completos, pero no incluye tablas numericas de MMLU, HumanEval, GSM8K ni metricas especificas de verificacion en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,2-1,5 GB solo para pesos, mas memoria para el contexto y activaciones.
- VRAM estimada con cuantizacion de 8 bits: en torno a 0,6-0,8 GB para pesos.
- VRAM estimada con cuantizacion de 4 bits: en torno a 0,3-0,5 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. Tambien puede ejecutarse en CPU.
- Cabe holgadamente en GPU de consumo (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) e incluso en GPUs de gama baja con cuantizacion.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y previsiblemente llama.cpp/Ollama/vLLM si se generan pesos GGUF o se carga el modelo en dichos motores, aunque no se documenta explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un modelo de 0,6B con salidas de hasta 256 tokens nuevos, se espera una latencia baja en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Qwen3-0.6B-nt-V2-gt2-e2 | 596 M | no disponible | Generacion de invariantes de bucle en C | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | ~600 M | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Otros modelos de la familia WONDA | no disponible | no disponible | Generacion de invariantes de bucle en C | no disponible | Hugging Face (repo del autor) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. El modelo base Qwen3-0.6B es el punto de partida directo; los demas modelos de la familia WONDA (mencionados como "the smallest model in the release") no tienen especificaciones detalladas en la informacion disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: no es adecuado para conversacion general, generacion de codigo arbitrario ni tareas fuera de la generacion de invariantes de bucle en C.
- Entrenado en modo no-thinking: no produce cadenas de razonamiento explicitas; forzar el modo thinking puede degradar la calidad de salida.
- La salida debe ser un unico objeto JSON valido; el modelo puede producir JSON malformado o expresiones C invalidas, por lo que se recomienda validacion y parseo robusto en produccion.
- Riesgo de alucinacion: puede proponer invariantes sintacticamente validos pero semanticamente incorrectos o no inductivos; la verificacion con UAutomizer es imprescindible.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3-0.6B, puede heredar sesgos del modelo base, aunque la tarea acota enormemente el espacio de salidas.
- Limitaciones de idioma: no se especifican idiomas soportados; el prompt de sistema y los ejemplos estan en ingles, y la salida es codigo C.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen3-0.6B y citar el paper correspondiente.
- El dataset de entrenamiento (Wonda-Training-Dataset-Full) y el codigo (github.com/idopinto/wonda) son necesarios para reproducir las metricas del paper; sin ellos no es posible validar el rendimiento de forma independiente.
- Modelo con muy pocas descargas (22) y sin likes en el momento de la consulta: ecosistema limitado, poca validacion comunitaria y posible falta de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idopinto/Wonda-Qwen3-0.6B-nt-V2-gt2-e2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Project page: https://idopinto.github.io/wonda-project-page/
