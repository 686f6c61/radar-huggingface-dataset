# Dolerite-Models/Flint-v1.1-NVFP4-Basalt

## Resumen

Flint-v1.1-NVFP4-Basalt es una reempaquetado del modelo Flint 1.1 de RecursiveSI, distribuido como un unico archivo `flint-v1.1-nvfp4.basalt` de 22,9 GB (21,4 GiB) para el motor de inferencia Dolerite, un fork del proyecto Basalt optimizado para GPU NVIDIA Blackwell. El modelo original es un Mixture of Experts (MoE) cuantizado en NVFP4, y este repositorio lo adapta al formato binario propio de Dolerite sin volver a redondear los pesos cuantizados.

El publicador, Dolerite-Models, empaqueta el modelo a partir de dos fuentes publicas: el GGUF NVFP4 de `ggml-org/Flint-v1.1-GGUF` y los embeddings de tokens en BF16 de `RecursiveSI/flint-v1.1-nvfp4`. La unica modificacion sobre los pesos consiste en reagrupar los valores NVFP4 y, para cada experto enrutado, dividir la escala de up por 1.024 y multiplicar la de down por 1.024, manteniendo el producto constante pero ajustando los valores internos a 16 bits.

Es relevante ahora porque demuestra un flujo de despliegue de un MoE cuantizado a 4 bits en una GPU de consumo (RTX 5090, 32 GB) con una ventana de contexto de 262.144 tokens, alcanzando mas de 390 tokens por segundo en generacion y 16.930 tokens por segundo en lectura de prompt largo. Es un archivo experimental, con solo 82 descargas y 1 like en el momento de la consulta, pensado para usuarios del ecosistema Dolerite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transormer cuantizado en NVFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun nota de rendimiento del autor) |
| Tipos de cuantizacion | NVFP4 (4 bits de punto flotante con escalas por grupo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propio de Dolerite, derivado de Basalt) |

## Arquitectura y entrenamiento

La arquitectura es un Mixture of Experts (MoE) cuantizado en NVFP4. El archivo contiene los pesos de todos los expertos enrutados, con las escalas ajustadas para que los valores internos quepan en 16 bits sin cambiar el producto final de la cuantizacion. La redistribucion de escalas (up dividida por 1.024, down multiplicada por 1.024) es una transformacion algebraica que preserve la funcion del modelo pero mejora la representacion en el formato de 16 bits.

Los embeddings de tokens se importan en BF16 desde `RecursiveSI/flint-v1.1-nvfp4`, y el resto de pesos se derivan del GGUF NVFP4 de `ggml-org/Flint-v1.1-GGUF`. No hay informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni metodos de alineacion (RLHF/DPO). El modelo original, Flint 1.1, fue desarrollado y entrenado por RecursiveSI; este repositorio solo cambia el formato de archivo.

## Capacidades

- Generacion de texto en modo conversacion, texto estructurado y prosa (medidos por separado en el benchmark del autor).
- Compatibilidad con tool calling y function calling a traves de la API de Dolerite, que ofrece endpoints compatibles con OpenAI y Anthropic.
- Bloques de razonamiento (segun la model card, el servidor emite el bloque de razonamiento del release).
- Modo de razonamiento integrado en la plantilla de chat (etiquetas think).
- Lectura de prompts largos de hasta 262.144 tokens.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Solo texto: no hay soporte de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens) y tool calling mediante las APIs compatibles con OpenAI y Anthropic, lo que permite integrarlo en sistemas existentes sin adaptadores propios.
- Generacion de codigo asistida en produccion: gracias al soporte de tool calling y al modo de razonamiento, puede integrarse en pipelines de CI/CD para generar parches o completar funciones, siempre que se ejecute en una RTX 5090 o GPU Blackwell equivalente.
- Procesamiento de documentos extensos: la ventana de 262.144 tokens permite analizar contratos, informes o codebases completas en una sola pasada, con throughput de lectura de mas de 16.000 tokens por segundo en RTX 5090.
- Razonamiento multi-paso en agentes: las etiquetas think y el tool calling permiten implementar agentes que descomponen tareas, invocan funciones y consolidan resultados en una unica sesion.
- Destilacion de respuestas estructuradas: el modelo mantiene 376 tokens por segundo en salida de texto estructurado, adecuado para generar JSON o campos de formulario de forma masiva en aplicaciones de extraccion de datos.
- Investigacion de cuantizacion NVFP4: el archivo permite comparar directamente la calidad de un MoE cuantizado a 4 bits frente al modelo BF16 original con metrica de divergencia KL (0,0444) y fidelidad de primera eleccion (93,14 %).
- Servidor local OpenAI/Anthropic compatible en una sola GPU: usuarios que necesiten una API local privada pueden ejecutar Dolerite con un solo comando en una tarjeta de 32 GB.

## Benchmarks y rendimiento

Velocidad medida con `basalt-bench` en una RTX 5090 con limite de 600 W:

| Prueba | Tokens por segundo |
|---|---:|
| Lectura de prompt de 16.384 tokens | 16.930 |
| Escritura, conversacion | 391 |
| Escritura, texto estructurado | 376 |
| Escritura, prosa | 392 |

Calidad frente al modelo BF16 (suite de calidad de Basalt, 417 conversaciones y 266.380 tokens puntuados, referencia vLLM con pesos BF16):

| Metrica | Resultado |
|---|---:|
| Divergencia KL media | 0,0444 ± 0,0015 |
| Misma primera eleccion | 93,14 ± 0,15 % |
| Razon de perplejidad | 1,0389 ± 0,0016 |

Estos valores comparan el archivo cuantizado con el modelo original; no califican la calidad de las respuestas del modelo en tareas abiertas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo es de 22,9 GB (21,4 GiB); el autor indica que todos los expertos caben en una tarjeta de 32 GB junto con un contexto de 262.144 tokens. No se proporciona una cifra exacta de VRAM para contextos mas cortos.
- GPU recomendadas: NVIDIA Blackwell, con RTX 5090 probada explicitamente. No se han validado otras GPU.
- Soporte en GPU de consumo: si, en RTX 5090 (32 GB) segun el autor.
- Opciones de despliegue: unicamente Dolerite (fork de Basalt, rama `dev`), compilado desde fuente con CMake (`cmake --workflow --preset release`). No hay soporte oficial en el Basalt original, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks mas arriba; 16.930 tok/s en lectura de prompt de 16.384 tokens y entre 376 y 392 tok/s en generacion, medidos con `basalt-bench`.
- No hay drafter para decodificacion especulativa, segun la model card.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-v1.1-NVFP4-Basalt | NVFP4 en `.basalt` | 262.144 tokens | 391 tok/s gen., 16.930 tok/s lectura, KL 0,0444 vs BF16 | Apache-2.0 | Solo motor Dolerite (rama dev) |
| RecursiveSI/flint-v1.1-nvfp4 | NVFP4 | no disponible | Referencia BF16 del benchmark | Apache-2.0 | Hugging Face |
| ggml-org/Flint-v1.1-GGUF | NVFP4 en GGUF | no disponible | Origen de pesos | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes sobre otros MoE cuantizados de tamano comparable para una comparativa mas amplia; los valores de rendimiento de este archivo solo se han publicado frente a la referencia BF16 del propio Flint 1.1.

## Limitaciones y advertencias

- Requiere Dolerite: la model card indica explicitamente que ninguna version oficial de Basalt puede cargar este archivo y que los autores de Basalt no lo soportan.
- Solo texto, en una sola tarjeta: no hay capacidades multimodales ni distribucion multi-GPU documentada.
- Probado unicamente en Linux x64 con RTX 5090.
- El archivo y el conversor fueron escritos por un modelo de IA (Claude Opus 5.6) sin revision humana completa; el autor indica que un humano bajo prueba manual en una RTX 5090, pero no hay verificacion formal publicada.
- El benchmark de calidad mide divergencia respecto al BF16 original, no capacidad de razonamiento o exactitud; puede haber degradacion en tareas sensibles a la cuantizacion no capturadas por esa metrica.
- El repositorio tiene muy poca traccion (82 descargas, 1 like), por lo que la estabilidad del formato y del motor puede cambiar.
- Riesgo de alucinacion: no disponible (el modelo es de texto generativo; no se publican analisis de alucinacion).
- Idiomas soportados no especificados: no conviene asumir calidad multilingue sin evaluacion previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso practico depende ademas de la licencia de Dolerite y Basalt, que conviene revisar antes de desplegar.
- No hay decodificacion especulativa (drafter) en el release, lo que limita el throughput a la velocidad de generacion indicada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Dolerite-Models/Flint-v1.1-NVFP4-Basalt
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Modelo original Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- GGUF de origen: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Motor Dolerite: https://github.com/TigreGotico/dolerite
- Motor Basalt: https://github.com/jesdga95/basalt
- Imagen del proyecto: https://huggingface.co/spaces/Dolerite-Models/README/resolve/main/dolerite-mark.png
