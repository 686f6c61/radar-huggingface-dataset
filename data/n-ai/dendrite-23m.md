# n-AI/dendrite-23m

## Resumen

dendrite-23m es un modelo de lenguaje de escala reducida (~23,7 millones de parametros totales) desarrollado por n-AI Research (Musab Küçük) y publicado bajo licencia Apache-2.0. Se trata de un prototipo de investigacion escrito integramente en C con kernels SIMD AVX2/FMA, sin dependencias de PyTorch ni TensorFlow para la inferencia, disenado para ejecutarse exclusivamente en CPU.

Su particularidad es que no utiliza mecanismos de self-attention: en su lugar, cada token se enruta a traves de un arbol jerarquico fijo de 3 niveles hasta uno de 512 micro-expertos hoja (arquitectura MoE dispersa que el autor denomina internamente "HT-LLM — Hierarchical Tree LLM"). Con k=2 expertos activos por token, el coste de enrutamiento es O(log8 N), lo que permite una inferencia barata y predecible en CPUs convencionales x86-64.

El modelo fue entrenado desde cero en dos fases (TinyStories-small y english_quotes) y esta orientado a la exploracion de arquitecturas dispersas sin atencion, no a la generacion de texto en produccion. Su relevancia actual reside en su caracter experimental: demuestra que es viable entrenar e inferir un MoE jerarquico en C puro sobre hardware de consumo, con una huella de carbono declarada de 24 kg de CO2 equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE jerarquico disperso (arbol de enrutamiento de 3 niveles, sin self-attention), decoder-only |
| Parametros totales | ~23,7 M |
| Parametros activos | k=2 expertos hoja por token (de 512); el numero exacto de parametros activos no esta disponible |
| Longitud de contexto | No disponible (autoregresivo sin atencion posicional; la informacion de posicion solo entra por la ruta de enrutamiento/embedding) |
| Tipos de cuantizacion | No disponible (implementacion en C con AVX2+FMA y fallback escalar; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (checkpoint propio para la implementacion en C; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El flujo de inferencia es: tokens -> embedding lookup -> arbol de enrutamiento jerarquico -> top-k micro-expertos -> cabeza de salida -> logits. La tabla de embeddings tiene forma (16384, 160), es decir, vocabulario de 16.384 tokens y d_model=160. El arbol de enrutamiento es fijo con estructura 1 -> 8 -> 64 -> 512 (factor de ramificacion 8: raiz, 8 dominios, 64 subdominios y 512 expertos hoja). Cada experto es una FFN de dos capas de 160 -> 112 -> 160 con activacion de la familia GELU, con proyecciones W_in/b_in y W_out/b_out. La cabeza de salida es una proyeccion no atada (untied) de (160, 16384) con bias de 16384.

Un detalle tecnico relevante es que los centroides del arbol de enrutamiento no se aprenden: se generan una sola vez a partir de una semilla aleatoria fija y se mantienen congelados, reconstruyendose de forma determinista al cargar el checkpoint. Solo reciben gradientes la tabla de embeddings, los pesos de los expertos y la cabeza de salida. El enrutamiento usa producto escalar y softmax en cada nivel, con seleccion top-k (por defecto k=2 expertos hoja activos por token).

El entrenamiento se realizo desde cero con inicializacion aleatoria y una pasada hacia atras derivada a mano en C (sin autograd). Se dividio en dos etapas: preentrenamiento base sobre Veelane/TinyStories-small y ajuste fino sobre Abirate/english_quotes. El autor declara un coste de 24 kg de CO2 equivalente con hardware "Laptop CPU (AVX/FMA Vectorization)". No se especifica el numero de tokens de entrenamiento ni si se aplico RLHF o DPO (el propio autor indica que no hay alineacion ni ajuste por instrucciones).

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada a dominios estrechos (cuentos infantiles cortos y citas breves).
- Enrutamiento disperso top-k sobre 512 micro-expertos con coste O(log8 N) por token.
- Inferencia exclusivamente en CPU x86-64 con kernels AVX2 + FMA y ruta de respaldo escalar.
- Implementacion autocontenida en C puro, sin runtime de PyTorch/TensorFlow.
- No dispone de tool calling ni function calling.
- No dispone de soporte para agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion de arquitecturas sin atencion: el modelo sirve como banco de pruebas para estudiar enrutamiento jerarquico con centroides congelados y medir hasta que punto un arbol fijo puede sustituir a la self-attention en tareas de lenguaje de juguete.
- Experimentos de eficiencia en CPU: permite medir throughput y latencia de un MoE disperso con kernels AVX2/FMA en portatiles y equipos de escritorio sin GPU, con una huella de memoria de unos 0,1 GB de repositorio.
- Docencia y formacion: al estar escrito en C con una pasada hacia atras derivada a mano, es util para explicar en clase el funcionamiento interno de un transformer-like sin atencion, el calculo de gradientes manual y la vectorizacion SIMD.
- Generacion de micro-relatos y frases cortas en ingles: dados sus datos de entrenamiento (TinyStories-small y english_quotes), puede producir fragmentos narrativos muy breves o citas de estilo, siempre con expectativas de coherencia reducidas.
- Prototipado de sistemas embebidos y edge computing: su dependencia nula de frameworks y su bajo consumo de memoria lo hacen adecuado para validar pipelines de inferencia en dispositivos x86-64 con recursos limitados.
- Estudio de especializacion de expertos: permite analizar si los 512 expertos hoja desarrollan especializacion interpretable pese a que los centroides del arbol no se aprenden, como caso de estudio sobre MoE con enrutamiento no entrenado.
- Benchmarking de cuantizacion y optimizacion SIMD: sirve como base para comparar implementaciones escalares frente a AVX2/FMA y para probar tecnicas de compresion de pesos en un modelo de 23,7 M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU. El checkpoint ocupa aproximadamente 0,1 GB en disco, coherente con ~23,7 M de parametros en precision de 32 bits.
- GPU recomendadas: no se requiere GPU; el autor indica explicitamente que no es necesario hardware grafico.
- Cabe en consumer GPU: si, por tamano, pero la implementacion de referencia no esta pensada para GPU.
- CPU objetivo: x86-64 con soporte AVX2 y FMA; existe una ruta escalar de respaldo para CPUs sin estas instrucciones.
- Opciones de despliegue: implementacion propia en C incluida por el autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dendrite-23m | ~23,7 M | No disponible | MoE jerarquico sin atencion, en C | Apache-2.0 | Hugging Face (n-AI/dendrite-23m) |
| Modelos TinyStories de referencia | No disponible | No disponible | Transformer decoder-only | Variable | No disponible en la informacion proporcionada |
| Alternativas MoE de escala reducida | No disponible | No disponible | MoE con atencion | Variable | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Ausencia de mecanismo de atencion: el modelado de dependencias de largo alcance queda limitado a lo que puedan expresar el arbol de enrutamiento fijo y la ruta de embeddings.
- Centroides del arbol inicializados aleatoriamente y congelados: no hay garantia de que la especializacion de los expertos se alinee con categorias semanticas interpretables.
- Entrenado con datos escasos y de dominio estrecho (cuentos infantiles cortos y citas breves): no es adecuado para uso generalista ni para tareas factuales.
- Vocabulario pequeno de 16.384 tokens, lo que limita la cobertura lexica.
- Sin ajuste de seguridad ni alineacion (no instruction-tuned, sin RLHF): no debe desplegarse en entornos de produccion orientados a usuarios.
- El propio autor lo declara como prototipo de investigacion y aficionado, no destinado a generacion de texto en produccion.
- Riesgo de alucinacion y de incoherencia elevado fuera de los dominios de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero las limitaciones tecnicas hacen inviable su uso productivo real.
- No se documentan formatos de cuantizacion ni soporte en frameworks de inferencia estandar, lo que complica su integracion en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/n-AI/dendrite-23m
- Dataset de preentrenamiento: https://huggingface.co/datasets/Veelane/TinyStories-small
- Dataset de ajuste fino: https://huggingface.co/datasets/Abirate/english_quotes
