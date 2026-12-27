# meefik/Muse-Glimmer-1.5-30B-redline

## Resumen

Muse-Glimmer-1.5-30B-redline es una cuantizacion del modelo multimodal Muse-Glimmer-1.5-30B (meta-models) empaquetada y reempaquetada por el usuario meefik para redline, un motor de inferencia disenado especificamente para una unica tarjeta grafica: la AMD Radeon AI PRO R9700 (32 GB) sobre ROCm con arquitectura RDNA4. El modelo base resuelve tareas de image-text-to-text (entrada de imagen y texto, salida de texto) con una ventana de contexto de hasta 1.048.576 tokens.

La relevancia de esta variante no esta en sus capacidades funcionales, identicas en proposito a las del modelo original, sino en el formato de pesos y el motor de ejecucion: los ficheros `.red` solo cargan en redline y no son compatibles con Transformers, vLLM ni llama.cpp. Esto permite ejecutar un modelo de 30.000 millones de parametros en 32 GB de VRAM mediante cuantizacion a 3,82 bits por peso de media, con decodificacion especulativa a traves de un drafter reempaquetado.

Esta ficha documenta la variante cuantizada, su calidad medida frente al modelo original en bf16, su rendimiento medido en una R9700 y las restricciones de despliegue inherentes al formato propietario del motor. Se trata de un lanzamiento de terceros, no oficial de los autores del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision codificada en 8 bits y modelo de lenguaje con matrices grandes cuantizadas; no se detalla la arquitectura interna del base en la informacion disponible) |
| Parametros totales | 30B nominales (los ficheros repartidos ocupan 13,3 GB en `core.red`, 1,4 GB en `drafter.red`, 2,1 GB en `vision.red` y 0,55 GB en `ref.red`) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | trellis-coded con calibracion GPTQ: 141 de 208 unidades de ancho en 4 bits, el resto en 3 bits, output head en 5 bits; media de 3,82 bits por peso; torre de vision en 8 bits; drafter reempaquetado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.red` exclusivo de redline (`core.red`, `drafter.red`, `vision.red`, `ref.red`); no compatible con safetensors, GGUF ni otros formatos |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sus datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO); solo se indica que se trata de un modelo image-text-to-text de 30B con contexto de hasta 1.048.576 tokens. Lo que si se documenta es el proceso de cuantizacion aplicado para esta variante: las matrices grandes del modelo de lenguaje se cuantizan con codificacion trellis y calibracion GPTQ, con 141 de 208 unidades de ancho buscadas en 4 bits, el resto en 3 bits y la cabeza de salida en 5 bits, alcanzando 3,82 bits por peso de media; la torre de vision se codifica en 8 bits.

Los pesos no son los originales sin modificar: algunos tensores se rotan, concatenan o rellenan (padding) para adaptarse a los kernels del motor redline, y el tokenizador se empaqueta dentro de `core.red`. La decodificacion especulativa usa el modelo drafter meta-models/Muse-Glimmer-1.5-30B-assistant (Apache-2.0), reempaquetado; el drafter se publico para un bloque de 16 tokens, pero redline redacta los primeros 7 tokens de ese bloque. La calidad frente al original en bf16 se ha medido sobre 66 documentos fijos (codigo, Markdown y prosa): divergencia KL de 0,0202, 95,4 % de coincidencia en el token mas probable siguiente y perplejidad de 1,0115 respecto al original.

## Capacidades

- Generacion de texto a partir de texto e imagen (pipeline image-text-to-text), con procesamiento opcional de imagenes mediante la torre de vision.
- Ventana de contexto de hasta 1.048.576 tokens, adecuada para documentos extensos y conversaciones de largo alcance.
- Decodificacion especulativa integrada via drafter (`drafter.red`), opcional, que acelera la generacion.
- Servidor compatible con la API de OpenAI (`http://127.0.0.1:8000/v1`), lo que facilita el uso como endpoint de inferencia.
- Verificacion de fidelidad de la cuantizacion mediante `redline score` y el fichero `ref.red`.
- Capacidades adicionales del modelo base (tool calling, agentes, thinking mode, audio) no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en un servidor con una unica Radeon AI PRO R9700: el modelo, el drafter y la torre de vision caben en 32 GB de VRAM y se sirven con `redline serve` como endpoint compatible con la API de OpenAI, sin necesidad de comprar GPUs de NVIDIA de gama alta.
- Procesamiento de documentos muy extensos: con hasta 1.048.576 tokens de contexto, permite analizar libros, bases de codigo o expedientes completos en una sola pasada sin troceado ni perdida de contexto entre fragmentos.
- Analisis de documentacion tecnica con imagenes: al aceptar image-text-to-text, sirve para interpretar diagramas, capturas de pantalla, figuras de articulos o planos combinados con texto explicativo.
- Asistencia en generacion de codigo con contexto de repositorio: la copia `ref.red` y los benchmarks de velocidad en codigo (115 t/s con drafting en un solo flujo) indican un uso plausible en autocompletado y generacion de codigo sobre ficheros extensos.
- Evaluacion comparativa de cuantizaciones en laboratorio: el fichero `ref.red` con las probabilidades del top 512 del modelo original y `redline score` permiten reproducir las metricas de fidelidad (KL, coincidencia del token siguiente) en entornos de investigacion que estudian tecnicas de cuantizacion trellis.
- Servicio de conversacion multi-turno con concurrencia moderada: el rendimiento medido con 8 conversaciones simultaneas alcanza 208,3 t/s en prosa y 255,5 t/s en codigo con drafting, adecuado para un servicio interno de sobremesa o de equipo pequeno.
- Validacion de pipelines que requieren API compatible con OpenAI: al exponer el protocolo OpenAI en `/v1`, el modelo puede colocarse tras SDKs y frameworks existentes sin adaptadores especificos, siempre que el backend sea redline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos disponibles son de fidelidad frente al original en bf16 y de velocidad.

Calidad de la cuantizacion (66 documentos fijos: codigo, Markdown y prosa):

| Medida | Valor |
|---|---|
| Divergencia KL (top 512 del original y el resto como una clase; menor es mejor) | 0,0202 |
| Mismo token mas probable siguiente | 95,4 % |
| Perplejidad respecto al original (1,000 = igual) | 1,0115 |
| Bits por peso | 3,82 |

Velocidad (una R9700 a 300 W, contexto de 16.000 tokens, tokens por segundo):

| Modo | Prosa / codigo |
|---|---|
| Prefill | 3.438 / 3.437 |
| Decode | 41,0 / 41,0 |
| Decode con drafting | 51,2 / 115,1 |
| Decode con drafting, 8 conversaciones (total) | 208,3 / 255,5 |

## Requisitos de hardware

- GPU: AMD Radeon AI PRO R9700 (32 GB) con ROCm y arquitectura RDNA4; el motor redline esta disenado para esa unica tarjeta. No se documenta soporte para otras GPU (NVIDIA o AMD distintas), ni para CPU.
- VRAM ocupada: aproximadamente 13,3 GB (`core.red`) mas 1,4 GB (`drafter.red`) si se activa el drafting mas 2,1 GB (`vision.red`) si se procesan imagenes; total maximo aproximado de 16,8 GB, mas las estructuras de contexto para hasta 1.048.576 tokens, cuyo consumo no se detalla en la informacion disponible.
- No cabe en GPUs de consumo con 8 o 12 GB si se mantiene el formato `.red` y el motor redline; no hay datos sobre conversion a otros formatos.
- Sistema operativo: Linux (requisito de redline); compilacion con `make -j$(nproc) engine`.
- Opciones de despliegue: unicamente redline (`build/redline serve`) en `http://127.0.0.1:8000/v1` con el nombre de modelo `muse-glimmer-1_5-30b`; no es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3.438 t/s de prefill en prosa con contexto de 16.000 tokens; 41,0 t/s de decode sin drafting; 51,2 t/s (prosa) y 115,1 t/s (codigo) con drafting en un flujo; 208,3 y 255,5 t/s respectivamente con 8 conversaciones simultaneas.

## Comparativa con modelos similares

No hay en la informacion disponible modelos comparables de la misma categoria, tamano o motor. La tabla siguiente resume las alternativas teoricas de ejecucion para el mismo modelo base:

| Opcion | Parametros | Contexto | Calidad frente a bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-redline (esta variante) | 30B | 1.048.576 tokens | KL 0,0202; 95,4 % coincidencia | Apache-2.0 | Hugging Face, formato `.red` solo para redline |
| Muse-Glimmer-1.5-30B (bf16 original) | 30B | 1.048.576 tokens | referencia | Apache-2.0 | Hugging Face, pesos originales |
| Muse-Glimmer-1.5-30B-assistant (drafter) | no disponible | no disponible | n/a | Apache-2.0 | Hugging Face, usado como drafter reempaquetado |

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros `.red` solo funcionan con redline; no cargan en Transformers, vLLM ni llama.cpp, lo que limita la portabilidad y ata el despliegue a un motor de terceros.
- Requisito de hardware muy especifico: Linux, ROCm y una Radeon AI PRO R9700; otras GPU no estan soportadas segun la informacion disponible.
- No es una release oficial: la cuantizacion y el reempaquetado los realizo meefik, no los autores del modelo base.
- Fidelidad, no habilidad de tarea: las metricas KL 0,0202 y 95,4 % miden la cercania al original en 66 documentos, pero no se ha re-evaluado el comportamiento de seguridad despues de la cuantizacion y no hay benchmarks de tarea publicados.
- Pesos modificados: algunos tensores se rotan, concatenan o rellenan para los kernels del motor, lo que introduce diferencias adicionales respecto al original.
- Drafter recortado: el drafter original se publico para un bloque de 16 y redline redacta solo los primeros 7 tokens, por lo que la aceleracion es menor que la maxima posible.
- Sesgos, riesgo de alucinacion, limitaciones de idioma y restricciones de licencia especificas: no disponibles en la informacion proporcionada; la licencia Apache-2.0 permite uso comercial siempre que se cumpla la politica de uso del modelo base.
- Politica de uso: aunque la licencia es Apache-2.0, el autor del modelo base pide seguir la Muse Glimmer 1.5 Usage Policy; conviene revisarla antes de uso en produccion.
- Contexto maximo de 1.048.576 tokens: el rendimiento medido se ha obtenido con contexto de 16.000 tokens, por lo que no hay datos de latencia, consumo de VRAM ni estabilidad en contexto extremo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meefik/Muse-Glimmer-1.5-30B-redline
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor redline: https://github.com/meefik/redline
- Requisitos del motor redline: https://github.com/meefik/redline#what-you-need
- Politica de uso de Muse Glimmer 1.5: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Licencia del repositorio: https://huggingface.co/meefik/Muse-Glimmer-1.5-30B-redline/blob/main/LICENSE
