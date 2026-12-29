# Haverbex/LoomNano-100K-P150

## Resumen

LoomNano-100K-P150 es un modelo de lenguaje compacto de tipo transductor de digitos publicado por el usuario de Hugging Face Haverbex, derivado del checkpoint base kfrancesco1/LoomNano-100K (obra de Kai Cianflone). Con 98.112 parametros distribuidos en 3 bloques decodificadores, no es un modelo generativo de proposito general: acepta un simbolo de tarea (S para ordenar, R para invertir, C para copiar), ocho digitos y un signo igual, y devuelve la transformacion solicitada sobre esos digitos. Su vocabulario se limita a 19 tokens y el limite del runner es de una secuencia de 32 tokens, incluida la continuacion solicitada.

La relevancia de esta release no reside en sus capacidades linguisticas, sino en su caracter de verificacion de portabilidad: el decodificador completo se ejecuta en TT-NN sobre la configuracion Blackhole P150 del simulador ttsim de Tenstorrent. El autor empaqueta el checkpoint original, el tokenizador, un runtime TT-NN (p150.py) y pruebas reproducibles (verify.py), sin necesidad de conversion manual de pesos. La model card advierte explicitamente de que se trata de una verificacion en simulador: el silicio fisico, la latencia, el throughput y el consumo no se han medido.

El modelo resulta interesante como referencia minima y reproducible para validar flujos de compilacion y ejecucion en TT-NN/HiFi4 antes de pasar a hardware Tenstorrent real, y como ejemplo de empaquetado de un checkpoint Llama-like diminuto con pruebas numericas estrictas frente a la linea base en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador Llama-like (3 bloques decodificadores) |
| Parametros totales | 98.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens como limite del runner (una secuencia, incluida la continuacion) |
| Tipos de cuantizacion | no disponible; el checkpoint almacena pesos FP32 y el runtime TT-NN representa pesos y activaciones con una parte BF16 alta y un residuo de redondeo BF16 |
| Idiomas soportados | no disponible (vocabulario de 19 tokens orientado a digitos y simbolos de tarea) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (weights completos 395.496 bytes en el commit original) |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador de 3 bloques con atencion de 4 cabezas de consulta y 4 cabezas KV, anchura de cabeza de 16, anchura oculta de 64 y anchura de feed-forward de 80. La proyeccion de salida emplea una matriz de pesos separada para el vocabulario de 19 tokens. El checkpoint almacena los pesos en FP32 y el runtime TT-NN ejecuta la busqueda de embeddings, RMSNorm, codificacion posicional rotatoria, atencion causal, SwiGLU, sumas residuales y la proyeccion final de vocabulario, usando productos matriciales HiFi4 con acumulacion de destino en FP32.

En el dispositivo, el runtime empaqueta las proyecciones Q, K y V en un solo grupo y combina las proyecciones gate y up, reduciendo los grupos de proyeccion por bloque de siete a cuatro. El recuento de llamadas TT-NN baja de 84 a 48 multiplicaciones matriciales en esos grupos, y de 112 a 76 en total, incluyendo atencion y proyeccion final de vocabulario. Segun el autor, ambos disenos produjeron logits FP32 identicos en los 798 valores de dos ejecuciones emparejadas; se trata de recuentos de llamadas y no de una medicion de aceleracion en hardware. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO en el entrenamiento del modelo base.

## Capacidades

- Transduccion de digitos restringida a tres tareas: ordenar (S), invertir (R) y copiar (C) una secuencia de ocho digitos en formato exacto de entrada.
- Generacion de texto en modo autorregresivo sobre un vocabulario de 19 tokens, con reevaluacion completa del prefijo causal en cada paso (sin cache KV en esta implementacion de referencia).
- Verificacion numerica frente a una linea base FP32 en CPU con Transformers 5.27.1 y atencion eager.
- Ejecucion del decodificador completo en TT-NN sobre la configuracion Blackhole P150 del simulador ttsim (rejilla de computo de 12 x 10 y 8 bancos DRAM).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento de multiples pasos, vision, audio ni capacidades multilingues.

## Casos de uso

- Validacion de toolchains TT-NN: usar verify_bundle.py, run.py --demo y run.py --text con el simulador Blackhole para comprobar que una instalacion de TT-NN 0.85.0, PyTorch y NumPy reproduce los token IDs esperados ([0, 1, 1, 3, 4, 4, 8, 9, 16] para el prompt S40138491=) antes de invertir en hardware real.
- Prueba de regresion numerica en compiladores: el modelo sirve como caso de prueba minimo para detectar desviaciones en productos matriciales HiFi4 con acumulacion FP32, exigiendose logits finitos, error relativo L2 maximo del 1 % y correlacion de Pearson minima de 0.999 por pase hacia delante.
- Referencia para investigacion en mapeo de operadores: al incluir RMSNorm, RoPE, atencion causal y SwiGLU en solo 98.112 parametros, permite estudiar la asignacion de kernels a una rejilla de 12 x 10 sin el coste de un modelo mayor.
- Prototipado de flujos de empaquetado de pesos: el runtime agrupa proyecciones (QKV y gate/up) y carga la tabla de embeddings en dos partes; este patron es reutilizable para evaluar estrategias equivalentes en otros transformers Llama-like.
- Educacion y pruebas unitarias de inferencia: con 3 bloques y una ventana de 32 tokens, el modelo cabe en memoria trivial y permite ejecutar inferencias completas en entornos de CI sin GPU, usando la ruta estandar de Transformers o los modos --ids y --demo que no requieren el paquete tokenizers.
- Demostracion de reduccion de grupos de proyeccion: sirve para comparar, con logits FP32 identicos en 798 valores, el esquema de 21 grupos separados frente a 12 grupos empaquetados y medir el impacto en el numero de multiplicaciones matriciales TT-NN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Como referencia numerica de verificacion (no de calidad de respuesta), la comparacion frente a la linea base FP32 en CPU reporta los siguientes datos:

| Comparacion con CPU | Entradas fijas | Incluyendo pasos de generacion |
|---|---:|---:|
| Pases hacia delante | 16 | 40 |
| Logits comparados | 3.952 | 10.564 |
| Coincidencia top-1 | 208 / 208 | 556 / 556 |
| Correlacion de Pearson minima | 0.99995455 | 0.99995455 |
| Error relativo L2 maximo | 0.94974 % | 0.94974 % |
| Error absoluto maximo de logit | 0.570724 | 0.570724 |

El error relativo maximo se dio en una secuencia sintetica de 16 tokens. En los ocho prompts de digitos con formato, la coincidencia fue total en las 80 posiciones de entrada, con un error relativo L2 maximo del 0.08117 %. Las tres pruebas codiciosas independientes (ordenar, invertir y copiar los mismos ocho digitos) coincidieron en los token ID generados, incluidos los token de parada.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido convencional; el checkpoint original ocupa 395.496 bytes en FP32 (98.112 parametros) y cabe en memoria de host o en la tabla de embeddings de cualquier acelerador con holgura.
- GPU recomendadas: no disponible; la release no apunta a GPU, sino a la configuracion Blackhole P150 del simulador ttsim. El modelo puede ejecutarse en CPU mediante la ruta estandar de Transformers.
- GPU de consumo: tecnicamente cabria en cualquier GPU consumer, pero no se han publicado pruebas ni rutas de ejecucion optimizadas para CUDA.
- Opciones de despliegue: Transformers (ruta original), runtime TT-NN de la release (p150.py) sobre el simulador ttsim, y los modos --ids y --demo de run.py. Requiere Linux con TT-NN 0.85.0, PyTorch y NumPy; el paquete tokenizers solo es necesario para --text. Para dispositivo fisico no verificado se exige la opcion --hardware, que el runner rechaza si hay simulador seleccionado.
- Latencia y throughput: no disponibles. La model card indica que el silicio fisico, la latencia, el throughput y el consumo no se han medido, y que los recuentos de llamadas TT-NN no establecen aceleraciones en hardware.
- Entorno de simulacion: TT_METAL_SIMULATOR apuntando a libttsim_bh.so, con TT_METAL_SLOW_DISPATCH_MODE=1 y TT_METAL_DISABLE_SFPLOADMACRO=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haverbex/LoomNano-100K-P150 | 98.112 | 32 tokens (limite del runner) | Transductor de digitos, verificacion en simulador TT-NN | apache-2.0 | Hugging Face; runtime y pruebas incluidas |
| kfrancesco1/LoomNano-100K | no disponible en la informacion | no disponible | Checkpoint base del anterior, vía Transformers | no disponible | Hugging Face (commit 5f1cd3f1) |
| Otros transformers Llama-like de menos de 1M de parametros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con modelos alternativos de la misma categoria, ya que el modelo no publica benchmarks y su proposito es la verificacion de portabilidad, no la evaluacion de calidad.

## Limitaciones y advertencias

- Verificacion solo en simulador: el ejecutable fisico Blackhole P150 no se ha medido; latencia, throughput y consumo quedan sin determinar.
- Tarea muy restringida: solo realiza ordenacion, inversion y copia de ocho digitos con formato exacto (simbolo de tarea, ocho digitos, signo igual). La generalizacion fuera de los ejemplos probados no se ha medido.
- Vocabulario de 19 tokens: no admite texto libre ni capacidades linguisticas generales; los idiomas soportados no estan documentados.
- Contexto de 32 tokens: una sola secuencia, incluida la continuacion solicitada, sin cache KV en la implementacion de referencia; cada paso reevalua el prefijo causal completo.
- Riesgo de alucinacion no evaluado: las pruebas numericas miden acuerdo con el modelo fuente, no la calidad de las respuestas.
- Pesos en FP32 y representacion BF16 con residuo: la precision efectiva depende de la descomposicion BF16 parte alta mas residuo de redondeo; no hay cuantizaciones habituales documentadas (GGUF, GPTQ, AWQ).
- Ejecucion en hardware real: requiere la opcion --hardware de forma explicita y el runner la rechaza si se selecciona simulador, por lo que la ruta fisica no esta verificada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; el modelo base kfrancesco1/LoomNano-100K no detalla su licencia en la informacion proporcionada, lo que conviene comprobar antes de produccion.
- Repositorio con 0 descargas y 0 likes y creado el 2026-12-29: sin evidencia de uso o validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haverbex/LoomNano-100K-P150
- Checkpoint base: https://huggingface.co/kfrancesco1/LoomNano-100K
- Commit del checkpoint original: https://huggingface.co/kfrancesco1/LoomNano-100K/tree/5f1cd3f1e93ad6b79890a3d6aeec99d452b0ddf3
- Commit de pesos originales: https://huggingface.co/kfrancesco1/LoomNano-100K/commit/3d2943803814012c44ba504c7668a61360f0cf53
- Simulador de Tenstorrent: https://github.com/tenstorrent/ttsim
