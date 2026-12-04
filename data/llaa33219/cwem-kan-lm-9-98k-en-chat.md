# llaa33219/CWEM-KAN-LM-9.98k-en-chat

## Resumen

CWEM-KAN-LM-9.98k-en-chat es un modelo de generacion de texto en ingles de 9.984 parametros desarrollado por el usuario llaa33219 dentro de la serie experimental CWEM-KAN-LM. Su particularidad es que opera a nivel de byte puro: la entrada y la salida son bytes UTF-8 sin tokenizador, BPE ni fichero de vocabulario, con un vocabulario de 256 valores. El nucleo de computo es una red Kolmogorov-Arnold (KAN) basada en wavelets de Chebyshev con matriz de evaluacion, en su variante V7, incrustada en un arnes causal de estilo TinyStories.

Este checkpoint concreto es un ajuste fino conversacional: parte del modelo base de 9,98k en ingles y se entrena adicionalmente sobre un corpus de chat (smoltalk) con tasa de aprendizaje 1e-4, de modo que combina las estadisticas de byte aprendidas en el preentrenamiento con el formato de dialogo. El modelo usa una plantilla simple de etiquetas de rol `User:` y `Assistant:`, sin etiquetas especiales de tipo ChatML.

Su relevancia es fundamentalmente de investigacion: demuestra que una arquitectura KAN con soportes wavelet aprendidos puede generar texto coherente a nivel de byte con menos de 10.000 parametros, lo que lo convierte en un banco de pruebas para estudiar alternativas a la atencion y a la tokenizacion en regimenes de escala extrema. No esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con backbone CWEM-KAN V7 (Chebyshev-wavelet evaluation-matrix Kolmogorov-Arnold Network) |
| Parametros totales | 9.984 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 bytes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parametros de configuracion: `d_model=16`, `hidden_dim=16`, `degree=2`, `levels=2` (N=4 soportes por caracteristica).

## Arquitectura y entrenamiento

El modelo trabaja a nivel de byte: el vocabulario son los 256 valores de byte UTF-8 y las muestras se separan con el byte 0 (NUL), que es un byte ordinario del vocabulario y no un token especial. El nucleo de alimentacion hacia delante es el CWEM-KAN en su forma V7 de ejecucion fusionada. Los soportes wavelet compactos `N = 2^levels` particionan el dominio de entrada mapeado `[-1,1]`; en el soporte `n` la coordenada local es `z_n(x) = N*x - (2*n + 1 - N)` y la base local normalizada es `E_m(x) = s1 * T_m(z_n(x))`, con `T_m` el polinomio de Chebyshev de primera especie evaluado por su recurrencia estandar. La rejilla es aprendida: un warp de nudos libres (anchuras de nudo con softmax, por caracteristica de entrada) desplaza los soportes, y una resolucion de continuidad c0 garantiza que las funciones de borde se unan de forma continua entre soportes. La base multiplicada por coeficientes aprendidos forma la matriz de evaluacion `Y = Psi @ W`, sin bucles Python por arista. Toda la aritmetica se ejecuta en fp32 con TF32 desactivado.

El backbone se incrusta en un arnes causal de estilo TinyStories: embedding de byte mas embedding de posicion, dos mezcladores causales depthwise FIR (convoluciones 1D aprendidas con relleno a la izquierda, es decir, mezcla de secuencia sin atencion) con LayerNorm, el backbone FFN V7 en una conexion residual y una cabeza de salida atada (la matriz de embedding de byte se reutiliza como proyeccion de salida). Los turnos de chat se renderizan como `User: {contenido}\nAssistant: {contenido}\n`, con etiquetas de rol simples y sin corchetes angulares, porque los modelos de byte muy pequenos sobreajustan a tokens especiales estilo ChatML. El entrenamiento consta de dos etapas: la etapa 1 (pesos heredados) usa un subconjunto de streaming de 200 MB de `HuggingFaceFW/fineweb` `sample-10BT` (205.520.896 bytes de entrenamiento); la etapa 2, este ajuste fino con lr 1e-4 inicializado desde el `final.safetensors` base, usa `HuggingFaceTB/smoltalk` (config `all`) con 200.000 conversaciones renderizadas con la plantilla simple, 762.245.407 bytes en total (747.000.498 de entrenamiento y 15.244.909 de validacion).

## Capacidades

- Generacion de texto a nivel de byte en ingles, sin tokenizador.
- Dialogo multi-turno con plantilla `User:` / `Assistant:`.
- Modelado de secuencias cortas (hasta 128 bytes de contexto).
- Razonamiento, codigo y matematicas: no disponible como capacidad fiable a esta escala.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al ingles; el modelo solo declara `en`.
- Capacidades especiales: ninguna (sin modo thinking, vision ni audio).

## Casos de uso

- Investigacion sobre KAN y wavelets: banco de pruebas minimo para estudiar si un backbone Kolmogorov-Arnold con soportes aprendidos puede sustituir a la atencion en modelado de lenguaje; su tamano permite entrenar y evaluar en minutos en una sola GPU.
- Estudio de modelos a nivel de byte: analisis de como un modelo sin tokenizador aprende estadisticas de byte UTF-8 y generaliza a secuencias no vistas, gracias a su vocabulario cerrado de 256 valores.
- Experimentos de destilacion y ablacion: al tener 9.984 parametros exactos y una rejilla de tamanos documentada (1k, 10k, 100k, 1,11M, 10,8M), sirve para trazar curvas de escalado con recursos minimos.
- Pruebas de formatos de dialogo: comparar la plantilla simple de etiquetas de rol frente a ChatML en modelos de byte pequenos, dado que el autor documenta que los tokens especiales provocan sobreajuste a esta escala.
- Docencia y divulgacion: ejemplo ejecutable de un LM completo (embedding, mezcla de secuencia, FFN y cabeza atada) con menos de 10.000 parametros, util para explicar el funcionamiento interno de un modelo de lenguaje.
- Evaluacion de infraestructura de inferencia: validacion de pipelines de carga de safetensors y de generacion byte a byte en entornos con restricciones extremas de memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Modelo | Parametros | Dataset | Metrica | Valor |
|---|---:|---|---|---:|
| CWEM-KAN-LM-9.98k-en-chat (este modelo) | 9.984 | HuggingFaceTB/smoltalk | Perplejidad de validacion a nivel de byte | 7,697 |

Comparativa interna de la serie (perplejidad de validacion a nivel de byte del mejor checkpoint):

| Modelo | Parametros | Mejor perplejidad |
|---|---:|---:|
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 8,74 |
| CWEM-KAN-LM-9.98k-en-from-scratch-chat-training | 9.984 | 7,49 |
| CWEM-KAN-LM-9.98k-en-chat (este modelo) | 9.984 | 7,70 |
| CWEM-KAN-LM-9.98k-ko-chat | 9.984 | 5,51 |
| CWEM-KAN-LM-100k-en-chat | 100.048 | 4,52 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier precision; el repositorio ocupa 0,0 GB y el modelo tiene 9.984 parametros (decenas de kilobytes en fp32).
- GPU recomendadas: cualquier GPU, incluida CPU integrada; no requiere aceleradores de datacenter (A100, H100) ni siquiera GPU dedicada.
- Cabe en cualquier GPU de consumo y en la mayoria de CPU y dispositivos embebidos.
- Opciones de despliegue: carga directa de safetensors; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, y la arquitectura KAN personalizada probablemente requiera el codigo del autor.
- Latencia y throughput: no disponibles; el cuello de botella practico sera el contexto de 128 bytes, no el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---:|---:|---|---|
| CWEM-KAN-LM-9.98k-en-chat | 9.984 | 128 bytes | KAN con wavelets de Chebyshev, nivel de byte | Apache 2.0 |
| CWEM-KAN-LM-9.98k-en-base | 9.984 | 128 bytes | Misma arquitectura, sin ajuste conversacional | Apache 2.0 |
| CWEM-KAN-LM-100k-en-chat | 100.048 | 256 bytes | Misma arquitectura, mayor escala | Apache 2.0 |
| CWEM-KAN-LM-1.11M-en-chat | 1.112.096 | 256 bytes | Misma arquitectura, mayor escala (entrenamiento extendido) | Apache 2.0 |

No se dispone de comparacion con modelos de proposito general de tamano similar en la informacion proporcionada; las alternativas mas cercanas son los propios miembros de la serie CWEM-KAN-LM.

## Limitaciones y advertencias

- Escala extrema: con 9.984 parametros, la calidad del texto generado sera muy limitada; no es apto para tareas reales de generacion.
- Contexto muy corto: 128 bytes, insuficiente para la mayoria de conversaciones o documentos.
- Solo ingles: no se declara ni se evalua soporte de otros idiomas.
- Riesgo elevado de alucinacion y de texto incoherente, inherente al tamano y al entrenamiento a nivel de byte.
- Sesgos: no documentados por el autor; al entrenarse sobre fineweb y smoltalk, puede heredar sesgos de esas fuentes.
- Formato de dialogo rigido: requiere la plantilla exacta `User:` / `Assistant:`; desviarse de ella degrada la salida.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es funcionalmente util en produccion.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente.
- Dependencia de codigo propio: la arquitectura KAN personalizada puede no cargarse con herramientas estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-en-chat
- Repositorio del proyecto CWEM-KAN: https://github.com/llaa33219/cwem-kan
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de ajuste conversacional: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
