# llaa33219/CWEM-KAN-LM-1.00k-en-base

## Resumen

CWEM-KAN-LM-1.00k-en-base es un modelo de lenguaje a nivel de byte desarrollado por el autor independiente llaa33219, el miembro de menor tamaño de una serie experimental de 30 modelos que explora una arquitectura poco convencional: Kolmogorov-Arnold Networks (KAN) con base de wavelets de Chebyshev en lugar de las capas densas habituales. El modelo emplea un vocabulario de 256 bytes UTF-8 sin tokenizador (EOS es el byte 0), de modo que cada parámetro procesa directamente bytes crudos y no hay fichero de vocabulario ni BPE.

Con solo 1.000 parámetros medidos, d_model=2, hidden_dim=2 y una ventana de contexto de 64 bytes, el modelo es ante todo una prueba de concepto de la familia CWEM-KAN V7 y de su arnés de entrenamiento, no una herramienta de producción. Se entrenó sobre una muestra de 200 MB del subconjunto sample-10BT de HuggingFaceFW/fineweb y declara una perplejidad de validación a nivel de byte de 21,261.

Su relevancia es metodológica: demuestra que el backbone CWEM-KAN (evaluación de matrices con soportes compactos, warp de rejilla aprendido y continuidad c0) puede entrenarse de extremo a extremo con pesos en fp32 y publicarse con recuento de parámetros verificado por construcción. La licencia Apache 2.0 facilita su reutilización como referencia educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Chebyshev-wavelet evaluation-matrix KAN) con arnes de LM: embeddings de token y posicion, 2 mezcladores FIR causales depthwise, LayerNorm y cabeza de salida atada |
| Parametros totales | 1.000 (medidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, entrenamiento en fp32 con TF32 desactivado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Configuracion concreta: d_model=2, hidden_dim=2, degree=3, levels=1 (N=2), tamanos de capa (2, 2, 2), vocab_size=256.

## Arquitectura y entrenamiento

El backbone es CWEM-KAN V7, una red Kolmogorov-Arnold en la que cada arista evalua una base compacta de wavelets de Chebyshev. El dominio de entrada mapeado a [-1,1] se particiona en N = 2^levels soportes compactos; dentro del soporte n la funcion de base es E_m(x) = s1 * T_m(z_n(x)), construida con la recurrencia de Chebyshev T_m, y es cero fuera de el. Un warp de rejilla aprendido por caracteristica (nudos libres con softmax) desplaza los limites de los soportes y una condicion de continuidad c0 los cose entre si. Todo el calculo se ejecuta en fp32 con TF32 desactivado.

El arnes que rodea al backbone es el de TinyStories adaptado a vocab_size=256: embeddings de token y posicion, dos mezcladores FIR causales depthwise (convoluciones aprendidas estrictamente hacia la izquierda, sin atencion), LayerNorm, el backbone V7 en conexion residual y una cabeza de salida atada. El formato de chat es una plantilla de texto plano `User: ... / Assistant: ...`, sin tokens especiales tipo ChatML. El entrenamiento se realizo sobre una muestra de 200 MB del subconjunto sample-10BT de FineWeb; no se documentan en la informacion disponible el numero exacto de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte en ingles, con perplejidad de validacion declarada de 21,261 sobre FineWeb.
- Procesamiento sin tokenizador: cualquier secuencia UTF-8 es entrada valida, incluidos bytes que no forman texto bien formado.
- Modelado de contexto corto: ventana de 64 bytes, adecuada para continuaciones muy locales.
- Soporte de plantilla de chat simple (`User:` / `Assistant:`) en las variantes chat de la serie; esta variante base no incorpora ajuste conversacional.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Docencia y divulgacion de KAN: el modelo sirve como ejemplo minimo reproducible de una red Kolmogorov-Arnold con base de Chebyshev, con 1.000 parametros y configuracion publicada, para explicar en clase como funciona la evaluacion de matrices y el warp de rejilla.
- Prueba de infraestructura de entrenamiento: validar pipelines de datos a nivel de byte, calculo de perplejidad y publicacion en safetensors antes de escalar a los modelos mayores de la serie (9,98k, 100k, 1,11M y 10,8M).
- Referencia de comparacion de recuento de parametros: el autor verifica el numero medido al construir el modelo (`build_size` rechaza configuraciones que no coinciden), por lo que sirve para contrastar herramientas de conteo propias.
- Investigacion sobre tokenizacion: permite experimentos controlados sobre modelos byte-level sin vocabulario, comparando con tokenizadores BPE en tareas de modelado de caracteres.
- Generacion de continuaciones muy cortas en entornos embebidos: con 1.000 parametros y contexto de 64 bytes, el coste de inferencia es minimo y puede ejecutarse en cualquier CPU.
- Pruebas de robustez frente a bytes arbitrarios: al aceptar los 256 valores de byte, es util para estudiar como se comporta un LM ante entradas binarias o mal codificadas sin fallos de tokenizador.

## Benchmarks y rendimiento

| Modelo | Parametros | Perplejidad de validacion (byte-level) | Dataset |
|---|---:|---:|---|
| CWEM-KAN-LM-1.00k-en-base | 1.000 | 21,261 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-1.00k-en-chat | 1.000 | 19,776 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-1.00k-en-from-scratch-chat-training | 1.000 | 17,533 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 8,738 | HuggingFaceFW/fineweb |
| CWEM-KAN-LM-100k-en-base | 100.048 | 5,638 | HuggingFaceFW/fineweb |

Los valores proceden del model-index declarado por el autor y no estan verificados de forma independiente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 para los pesos (1.000 parametros), irrelevante en la practica.
- GPU recomendadas: ninguna en particular; el modelo cabe en CPU y en cualquier GPU consumer, incluida una GTX 1050 o una iGPU.
- Cabe en GPU consumer: si, con margen amplisimo en cualquier modelo.
- Opciones de despliegue: carga directa con safetensors y el codigo del repositorio del autor (github.com/llaa33219/cwem-kan); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; con 1.000 parametros y contexto de 64 bytes, la latencia esperada es del orden de microsegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (byte-level) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-1.00k-en-base | 1.000 | 64 | 21,261 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 128 | 8,738 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-en-base | 100.048 | 256 | 5,638 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | 256 | 4,950 (ext) | Apache 2.0 | Hugging Face |

La comparacion natural es dentro de la propia serie CWEM-KAN, ya que no se dispone de datos de modelos byte-level de terceros con los que contrastar en la informacion proporcionada. La perplejidad desciende de forma monotona al crecer el tamano, lo que confirma la coherencia interna de la familia.

## Limitaciones y advertencias

- Capacidad practicamente nula de generar texto coherente: 1.000 parametros y contexto de 64 bytes solo permiten modelar dependencias muy locales.
- Perplejidad de 21,261 a nivel de byte, muy lejos de los modelos byte-level utiles (por debajo de 2-3 en tareas comparables); no es apto para generacion de texto real.
- Solo entrenado en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo alto de alucinacion y de continuaciones sin sentido por la limitacion de parametros y contexto.
- Sin ajuste conversacional en esta variante base; la plantilla de chat es solo una convencion de formato.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre FineWeb, puede heredar sesgos del corpus web.
- Licencia Apache 2.0 permite uso comercial, pero el valor practico del modelo es educativo y de investigacion, no productivo.
- Los resultados de perplejidad son declarados por el autor y no estan verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-base
- Repositorio del proyecto: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Modelo hermano 9.98k-en-base: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-en-base
- Modelo hermano 100k-en-base: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-en-base
- Modelo hermano 1.11M-en-base: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-en-base
- Variante chat: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-chat
