# jmbell88/Gemma-4-26B-A4B-Coyote

## Resumen

Gemma-4-26B-A4B-Coyote es una cuantización a NVFP4 (4 bits en coma flotante) del modelo `google/gemma-4-26B-A4B-it`, publicada por el usuario jmbell88. No es un modelo nuevo ni un fine-tuning: es el mismo Gemma 4 instruction-tuned de Google DeepMind, con los pesos de las capas lineales del decodificador (y la cabeza de salida) comprimidos mediante GPTQ calibrado, en un formato de pesos específico para Coyote, el motor de inferencia privado de la aplicación de escritorio Mimir.

Su relevancia es acotada pero clara: reduce el peso del repositorio a 16,83 GB en un único `model.safetensors`, lo que permite ejecutar un modelo MoE de 30 capas con 128 expertos (8 activos por token) en una GPU de consumo de la serie RTX 50. La arquitectura subyacente es `gemma4` (`Gemma4ForConditionalGeneration`), un transformer con mezcla de expertos y capacidad multimodal de imagen.

La advertencia principal es que estos pesos están construidos exclusivamente para Coyote. El autor indica explícitamente que llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama y LM Studio fallarán al cargarlos o producirán salidas incorrectas. Para cualquier otro motor debe usarse el modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (`Gemma4ForConditionalGeneration`), transformer con mezcla de expertos |
| Parametros totales | 15.509.679.182 (segun safetensors); el nombre comercial indica 26B-A4B |
| Parametros activos | 8 expertos de 128 por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (la medicion de memoria se hace con `--ctx 16384`) |
| Tipos de cuantizacion | NVFP4 con GPTQ calibrado (FP4 E2M1, escala FP8 E4M3 por grupo de 16 valores, escala global FP32 por tensor); embeddings, normas, router MoE y codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 16,83 GB), formato propietario de Coyote |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 30 capas de decodificador, tamano oculto de 2816 y 128 expertos de los que se activan 8 por token. Incluye un codificador de vision con proyeccion de embeddings, lo que lo convierte en un modelo condicional multimodal (`Gemma4ForConditionalGeneration`). El entrenamiento, el ajuste por instrucciones y las capacidades son responsabilidad de Google DeepMind; esta publicacion solo altera el formato de los pesos.

La cuantizacion aplica GPTQ calibrado (no redondeo directo) con busqueda de escala de 4 y sin rotacion sobre las capas lineales del decodificador y sobre `lm_head`. Se mantienen en BF16 los embeddings de tokens, las normas, `q_norm`/`k_norm`, `layer_scalar`, el router del MoE (`router.proj`, `router.scale`, `router.per_expert_scale`) y todo el codificador de vision con su proyeccion. Los pesos de los expertos si se cuantizan a NVFP4. Los detalles exactos estan en `hf_quant_config.json`, con `producer: coyote 0.1.0`. El tokenizer, la plantilla de chat, `generation_config.json` y `processor_config.json` se heredan sin cambios del release original de Gemma 4.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat heredada del modelo original.
- Razonamiento y respuesta a instrucciones, al ser la variante `-it` de Gemma 4.
- Procesamiento de imagenes: el codificador de vision se conserva integro en BF16.
- Sin soporte de audio: el catalogo de Mimir marca el audio como no soportado para esta build.
- Mezcla de expertos con 8 expertos activos por token, lo que reduce el coste de computo por token frente a un modelo denso del mismo tamano.
- Soporte de tool calling, agentes y modo de razonamiento: no confirmado en la informacion disponible para esta build (depende del modelo base, no documentado aqui).

## Casos de uso

- Asistente de escritorio local: integrado en Mimir como parte del catalogo de su asistente Ravens, el modelo se descarga y ejecuta sin configuracion manual, ofreciendo conversacion privada sin salida a la nube.
- Analisis de documentos con imagenes: al conservar el codificador de vision en BF16, puede procesar capturas, diagramas o paginas escaneadas junto a texto en una misma conversacion.
- Prototipado en una unica GPU de consumo: con unos 21 GiB de VRAM a contexto de 16k en una RTX 5090, permite experimentar con un MoE de 128 expertos sin infraestructura de centro de datos.
- Asistencia de programacion en local con contexto medio: la ventana de 16k y la plantilla de chat permiten pegar fragmentos de codigo y mantener varias iteraciones de correccion.
- Escenarios con requisitos de privacidad: al ejecutarse en local dentro de Mimir, los datos no abandonan la maquina, lo que encaja en entornos con restricciones de confidencialidad.
- Evaluacion comparativa de cuantizacion: util para medir la degradacion de un MoE multimodal al pasar a 4 bits en tareas propias antes de adoptar el formato en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay cifras para esta build y recomienda medir en la tarea propia, dado que NVFP4 es un formato con perdida.

## Requisitos de hardware

- VRAM estimada: unos 21,0 GiB con Coyote a contexto de 16k y pool de cache de prefijos activo; unos 19,0 GiB con el pool desactivado. Son cifras medidas con Coyote 1.6.0 en una RTX 5090 de 32 GiB.
- GPU: exclusivamente NVIDIA RTX serie 50. Coyote solo funciona en esa generacion.
- GPU de consumo: si, en RTX 5090 (32 GiB). Una tarjeta con menos memoria libre obtiene un pool de cache menor; no se documenta el minimo exacto.
- Despliegue: unicamente mediante la aplicacion Mimir con el motor Coyote. No compatible con vLLM, llama.cpp, Ollama, TGI, SGLang, LM Studio ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motores compatibles |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Coyote | 15,5B en safetensors (26B-A4B nominal) | no disponible | NVFP4 + GPTQ | Apache 2.0 | Solo Coyote (Mimir) |
| google/gemma-4-26B-A4B-it | 26B-A4B nominal | no disponible | BF16 original | Apache 2.0 | Ecosistema estandar (Transformers, vLLM, etc.) |
| Otras cuantizaciones de Gemma 4 (GGUF, AWQ, GPTQ generico) | variable | variable | 4-8 bits | Apache 2.0 | llama.cpp, vLLM, Ollama |

La diferencia practica frente al modelo original no esta en capacidades sino en portabilidad: esta build gana en tamano (16,83 GB) y pierde toda compatibilidad fuera de Coyote. Frente a cuantizaciones GGUF o AWQ del mismo modelo base, la ventaja es el formato NVFP4 nativo para Blackwell, y la desventaja es el encierro en un unico motor propietario.

## Limitaciones y advertencias

- Incompatibilidad total con motores estandar: cargarla en llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama o LM Studio producira errores o salidas incorrectas, y el autor no ofrece soporte para esos casos.
- Dependencia de hardware: requiere una GPU NVIDIA RTX serie 50; no funciona en generaciones anteriores.
- Perdida por cuantizacion: NVFP4 es un formato de 4 bits con perdida; se esperan diferencias pequenas pero medibles respecto al original, sin benchmarks publicados que las cuantifiquen.
- Encierro en el ecosistema Mimir/Coyote: el formato de pesos es propietario y no hay ruta de exportacion documentada.
- Idiomas soportados no documentados en esta ficha; deben consultarse en la model card original de Gemma 4.
- Sesgos y riesgo de alucinacion: heredados del modelo base; el autor remite a los terminos y limitaciones de la model card original.
- Sin soporte de audio en esta build.
- Uso comercial: permitido bajo Apache 2.0, pero conviene revisar la pagina de licencia de Gemma 4 y los terminos de uso del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmbell88/Gemma-4-26B-A4B-Coyote
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
