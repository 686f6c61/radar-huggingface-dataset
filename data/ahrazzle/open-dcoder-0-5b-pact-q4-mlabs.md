# ahrazzle/open-dcoder-0.5B-pact-q4-mlabs

## Resumen

`open-dcoder-0.5B-pact-q4-mlabs` es un checkpoint cuantizado de `fredzzp/open-dcoder-0.5B`, un modelo de lenguaje de 0,5 mil millones de parametros basado en difusion enmascarada (masked diffusion) especializado en generacion de codigo. Lo publica el usuario `ahrazzle` dentro de su coleccion de modelos de difusion, y su proposito es permitir inferencia local en CPU sin GPU mediante una receta de cuantizacion mixta INT4/INT8 y un kernel en C++20 con ruta AVX-512 y respaldo OpenMP.

El modelo resuelve un problema concreto: los modelos de difusion enmascarada para codigo degradan su fidelidad cuando se cuantizan de forma ingenua a INT4 con grupos de 32 elementos, porque unos pocos bloques concentran la energia de entrada de sus proyecciones en pocos canales. Esta release aplica una seleccion por bloques (Value-Brake) que mantiene once de los 24 bloques en INT8 y cuantiza el resto a INT4 con GPTQ, reduciendo el archivo a 414 MB frente a los 1,26 GB del BF16 original.

Es relevante porque demuestra que un modelo de difusion para codigo puede ejecutarse en portatiles sin GPU con una latencia de 240 ms por pasada y una suite de diez tareas en 104 s, con una fidelidad de logits casi identica a la version expandida en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LLM), base Qwen2 |
| Parametros totales | 0,5B (aproximadamente 494 millones de parametros unicos segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 con signo y grupos de 32 elementos (G32), INT8 con grupos de 128 elementos (G128) en once bloques protegidos y en la tabla de embeddings compartida; escalas FP16, normas y sesgos BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout empaquetado propietario (`model_q4_pcwsc_vb.safetensors`); no cargable con `transformers` AutoModelForCausalLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion enmascarada para generacion de codigo: en lugar de generar tokens de forma autorregresiva, predice tokens enmascarados de forma paralela, lo que permite decodificacion paralela con el metodo PACT descrito en el paper arXiv:2611.04152. La arquitectura subyacente corresponde a la familia Qwen2, con tabla de embeddings y capa de salida compartidas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La innovacion tecnica destacada de esta release es la receta de cuantizacion: un analisis por bloques ("per-block tomography") que ordena los 24 bloques segun la concentracion de energia en sus proyecciones down y el dano KL que sufre cada bloque aislado bajo INT4. Los once peores bloques se mantienen en INT8 (Value-Brake) y el resto se cuantiza a INT4 con GPTQ y una regularizacion ridge de 0,15 (PC-WSC). La model card documenta tambien un resultado negativo: aplicar una rotacion Hadamard-128 antes de GPTQ empeora el KL entre 1,87x y 2,90x con el mismo presupuesto de bytes, porque mezcla canales entre grupos de cuantizacion de 32 elementos.

## Capacidades

- Generacion de codigo en modo de difusion enmascarada con decodificacion paralela (PACT).
- Razonamiento sobre tareas de programacion de pequena escala: la model card menciona funciones como insertion sort, partition, longest word y matrix sum.
- Ejecucion en CPU sin GPU mediante kernel C++20 con AVX-512 y respaldo OpenMP portable.
- Modo `--expanded` para descomprimir a FP32 en memoria y ejecutar solo con PyTorch.
- Conversacional segun el tag `conversational` del repositorio, aunque no se detallan capacidades de dialogo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado de codigo en portatiles sin GPU: el checkpoint ocupa 414 MB y se ejecuta con un kernel AVX-512, por lo que puede integrarse en editores o IDEs locales para sugerencias de funciones cortas con latencia de unos 240 ms por pasada.
- Generacion de funciones auxiliares en pipelines de datos: tareas como insertion sort, partition o suma de matrices pueden resolverse en una sola pasada de decodificacion paralela, adecuadas para scripts de procesamiento por lotes en servidores sin acelerador.
- Prototipado de modelos de difusion para investigacion: el repositorio incluye el kernel y la receta de cuantizacion, lo que permite estudiar el efecto de la proteccion por bloques en modelos de difusion enmascarada sin necesidad de GPU.
- Evaluacion de tecnicas de cuantizacion: la model card publica tablas de KL por ratio de mascara (20%, 50%, 80%) que sirven como referencia para comparar recetas INT4/INT8 en modelos de difusion.
- Inferencia en entornos con memoria restringida: el pico de RSS empaquetado es de 1,44 GB frente a 3,86 GB en FP32, lo que permite desplegar en contenedores o maquinas virtuales pequenas.
- Educacion y demos locales: al no requerir GPU ni dependencias pesadas, el runner `run_open_dcoder.py` facilita demostraciones de generacion de codigo con difusion enmascarada en aulas o talleres.

## Benchmarks y rendimiento

Fidelidad de cuantizacion: KL(FP32 || cuantizado) en nats, promediado sobre cuatro funciones held-out y tres ratios de mascara. Menor es mejor.

| Arm | Bytes | 20% mask | 50% mask | 80% mask |
|---|---:|---:|---:|---:|
| Base-Q4 (INT4 G32 plano) | 339.732.528 | 0,003904 | 0,129234 | 0,044848 |
| RandProt-Q4 (proteccion aleatoria) | 414.046.648 | 0,003969 | 0,122668 | 0,032106 |
| PCWSC-VB (esta release) | 414.046.648 | 0,000248 | 0,001171 | 0,006192 |
| H128-PCWSC-VB (rotacion Hadamard-128) | 414.046.648 | 0,000573 | 0,003396 | 0,011607 |

Frente al control RandProt-Q4 con el mismo tamano en bytes, esta release reduce el KL 16,02x al 20% de mascara, 104,78x al 50% y 5,18x al 80%.

Latencia de una pasada en Intel Core i9-11900H con cuatro hilos (mediana de cinco pruebas, 86 sitios de entrada y 64 predicciones):

| Modo | Forward mediano | Peak RSS |
|---|---:|---:|
| FP32 nativo (emparejado) | 320,13 ms | 3.768.380 KiB |
| BF16 nativo (emparejado) | 770,94 ms | 1.979.748 KiB |
| PCWSC-VB expandido (FP32 en memoria) | 319,62 ms | 4.010.252 KiB |
| PCWSC-VB empaquetado (esta release) | 240,33 ms | 1.407.320 KiB |

La ruta empaquetada es 1,332x mas rapida que FP32 nativo y 3,208x que BF16 nativo, con un pico de RSS 62,65% inferior a FP32. Los logits empaquetados coinciden con los pesos expandidos con un KL de 2,73e-11 nats, 64/64 de acuerdo en top-1 y un error absoluto maximo de logit de 1,33e-4. Diez de diez secuencias generadas fueron identicas bit a bit entre las ejecuciones empaquetada y expandida.

Suite ejecutable de diez tareas: 103,96 s frente a 259,61 s con decodificacion FP32 de 64 pasos (2,497x).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo esta disenado para CPU. El archivo empaquetado ocupa 414 MB y el pico de RSS medido en CPU es de 1,44 GB.
- GPU recomendadas: no se documentan; el modelo no se carga con `transformers` AutoModelForCausalLM, por lo que no hay ruta GPU estandar.
- Cabe en consumer GPU: no disponible, al no existir una ruta de carga estandar en GPU.
- Opciones de despliegue: runner propio `run_open_dcoder.py` con `kernel.so` compilado mediante `build_kernel.sh`; modo `--expanded` solo con PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 240,33 ms por pasada en un Intel Core i9-11900H con cuatro hilos; suite de diez tareas en 103,96 s.
- Requisitos de CPU: ruta AVX-512 y respaldo OpenMP portable; no se detalla el conjunto de instrucciones minimo soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-dcoder-0.5B-pact-q4-mlabs | 0,5B | no disponible | INT4 G32 + INT8 G128 | Apache-2.0 | Hugging Face, 49 descargas |
| fredzzp/open-dcoder-0.5B (base) | 0,5B | no disponible | BF16 (1,26 GB) | Apache-2.0 | Hugging Face |
| Base-Q4 (INT4 G32 plano) | 0,5B | no disponible | INT4 G32 | Apache-2.0 | variante de cuantizacion |
| RandProt-Q4 (control) | 0,5B | no disponible | INT4 G32 + INT8 aleatorio | Apache-2.0 | variante de cuantizacion |

No se dispone de datos de rendimiento en benchmarks estandar para comparar con otros modelos de codigo de tamano similar.

## Limitaciones y advertencias

- El checkpoint usa un layout empaquetado propietario: no es cargable con `transformers` AutoModelForCausalLM.from_pretrained.
- La inferencia empaquetada depende de `kernel.so`, compilado con C++20 y una ruta AVX-512; el respaldo OpenMP puede ser mas lento y no se documenta su rendimiento.
- No se dispone de informacion sobre sesgos, idiomas soportados ni calidad en dominios fuera de las tareas de codigo evaluadas.
- Riesgo de alucinacion: no se documenta; al ser un modelo de 0,5B especializado en codigo, es esperable una fiabilidad limitada en tareas generales.
- La evaluacion de fidelidad se limita a cuatro funciones held-out y tres ratios de mascara, por lo que la generalizacion a otros dominios de codigo no esta verificada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la receta de cuantizacion deben cumplir la misma licencia; el enlace de licencia apunta al repositorio del modelo base.
- El modelo esta orientado a CPU y no se documenta una ruta de despliegue en GPU para produccion.
- El repositorio tiene 49 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahrazzle/open-dcoder-0.5B-pact-q4-mlabs
- Modelo base: https://huggingface.co/fredzzp/open-dcoder-0.5B
- Licencia del modelo base: https://huggingface.co/fredzzp/open-dcoder-0.5B/blob/main/LICENSE
- Coleccion de modelos de difusion del autor: https://huggingface.co/collections/ahrazzle/diffusion-models-6b28ca47b00bd45ef8a7a49f
- Paper PACT: https://arxiv.org/abs/2611.04152v1
