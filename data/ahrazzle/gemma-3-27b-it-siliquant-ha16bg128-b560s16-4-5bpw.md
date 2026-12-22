# ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw

## Resumen

Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw es una cuantizacion experimental del modelo google/gemma-3-27b-it publicada por ahrazzle (Moissanite Labs / Foundation-0) en formato GGUF. El artefacto aplica una tecnica propia de cuantizacion en red (lattice quantization) sobre las 434 matrices lineales del backbone de texto (25.598.361.600 pesos cuantizados), con una tasa modelada de 4,5018 bits por peso (bpw) y un codebook de 560 bits por bloque de 128 pesos mas una escala compartida de 16 bits.

Es importante entender que este repositorio es un archivo de investigacion: los pesos reconstruidos se almacenan como tensores F16 estandar (49,09 GiB en disco, 52,7 GB de repo) para poder ejecutarse en llama.cpp sin kernels personalizados. No es, por tanto, una build cuantizada de consumo: el archivo ocupa lo mismo que un modelo sin cuantizar y requiere al menos 64 GB de memoria de sistema o unificada. La version empaquetada a nivel de bit (unos 14,82 GiB) se prepara por separado.

Su relevancia es metodologica: documenta un sweep preregistrado de 26 filas contra una referencia Q8_0 y publica la evidencia (KL en WikiText de 0,017873 ± 0,000603, un 42,40 % inferior al control Q4_K_M emparejado) que justifica la variante empaquetada. Ademas identifica un modo de fallo concreto al escalar cuantizacion lattice a 27B: el colapso de las puertas MLP de Gemma cuando se usa la retícula E8 con precondicionamiento diagonal de importancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone de texto de Gemma 3), 62 capas de texto, 434 matrices lineales cuantizadas |
| Parametros totales | 27.009.346.304 (metadatos del Hub); 25.598.361.600 pesos cuantizados en atencion y MLP |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Codebook lattice hA16BG128 con 560 bits por bloque de 128 pesos (4,5018 bpw modelados) mas escala compartida de 16 bits; pesos almacenados en F16; embeddings en Q8_0 |
| Idiomas soportados | en y multilingual (segun metadatos de la model card) |
| Licencia | Gemma Terms of Use (heredada de google/gemma-3-27b-it) |
| Formato de pesos | GGUF v3 (archivo de evaluacion F16 de 49,09 GiB / 52.706.436.192 B) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-3-27b-it, un transformer decoder-only de 27B parametros con backbone de texto y proyector de vision. Esta publicacion solo conserva el backbone de texto: el proyector de vision esta ausente aunque la configuracion lo mencione, por lo que el modelo no procesa imagenes. No se ha reentrenado nada; se trata de una cuantizacion post-entrenamiento del checkpoint instruct.

La innovacion tecnica esta en el cuantizador, implementado en Moissanite-Labs/quant. En lugar de redondear cada peso por separado, se agrupan bloques de 128 pesos y se redondean conjuntamente al punto mas cercano de un codebook compartido. El codebook vive en una retícula A16 = 2Z^16 + C_[16,11,4], construida con enteros pares mas un codigo de Hamming extendido que separa los puntos legales y acota el error por bloque. Cada columna se precondiciona por una potencia cuarta de su importancia antes de cuantizar y se reescala despues, de modo que las partes de cola pesada reciben mas resolucion del codebook. No se aplica rotacion de Hadamard, lo que aisla el efecto de la retícula y del precondicionamiento.

El hallazgo principal del sweep es que, al escalar a 27B, el precondicionamiento diagonal de importancia acoplado con el coset semi-entero de E8 amplifica el error de redondeo en el espacio casi nulo de las puertas MLP de Gemma; la retícula A16 con Hamming extendido contiene el codeword cero directamente y evita ese colapso. El brazo ganador (hA16BG128:b560s16) obtiene el mejor KL de WikiText de los 13 brazos probados.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento, codigo y matematicas heredados del modelo base Gemma 3 27B-it; no se publican evaluaciones especificas tras la cuantizacion.
- Capacidades multilingues segun los metadatos (en, multilingual); el conjunto exacto de idiomas no esta detallado.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Vision: no disponible; el proyector de vision esta ausente aunque la config lo referencie.
- Modo thinking con etiquetas think: no documentado en la informacion disponible.

## Casos de uso

- Evaluacion y reproducibilidad de tecnicas de cuantizacion: el archivo existe precisamente para que investigadores reproduzcan el KL medido contra Q8_0 y comparen brazos de la retícula sin compilar kernels propios, ya que los pesos van en F16 estandar y corren en llama.cpp sin cambios.
- Referencia de control en estudios de compresion: al ser un F16 con valores reconstruidos desde un codebook de 4,5 bpw, sirve como linea base "cuantizada pero descomprimida" para medir el coste real del empaquetado a nivel de bit.
- Servicio de chat en servidores con memoria abundante: con 64 GB o mas de RAM o memoria unificada se puede levantar una API compatible con OpenAI mediante llama.cpp server y atender conversaciones en ingles y multilingues.
- Generacion de codigo y asistencia tecnica en entornos de laboratorio: el backbone de texto de Gemma 3 27B-it mantiene sus capacidades de codigo, aunque sin garantias cuantitativas publicadas tras la cuantizacion.
- Fine-tuning o destilacion sobre pesos reconstruidos: al estar en F16, el checkpoint es cargable por frameworks estandar para experimentos de adaptacion, algo imposible con un GGUF empaquetado.
- Docencia y formacion en cuantizacion: el caso documenta de forma explicita por que una retícula con codigo de Hamming extendido evita el colapso de MLP que aparece con E8 a 27B, lo que lo convierte en material didactico con evidencia empirica.
- No es adecuado para despliegue en GPU de consumo: el tamano en disco y el requisito de 64 GB lo descartan para ese escenario; para ello esta pensada la version bit-packed de unos 14,82 GiB.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia / comparacion |
|---|---|---|
| WikiText KL vs Q8_0 | 0,017873 ± 0,000603 | 42,40 % inferior al control Q4_K_M descomprimido emparejado |
| Python KL vs Q8_0 | dentro del ruido del control Q4_K_M | control Q4_K_M descomprimido |
| Tasa modelada | 4,5018 bpw | 560 bits por bloque de 128 pesos + escala de 16 bits |
| Mejor brazo del sweep | hA16BG128:b560s16 | mejor KL de 13 brazos en un sweep preregistrado de 26 filas |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de cuantizacion (KL de divergencia respecto a la referencia Q8_0).

## Requisitos de hardware

- Memoria: al menos 64 GB de RAM de sistema o memoria unificada, porque el archivo publicado pesa 49,09 GiB en disco y los pesos se cargan en F16.
- VRAM estimada para inferencia: no disponible con precision; con pesos F16 de 27B el requisito rondaria los 54-60 GB de VRAM, por encima de cualquier GPU de consumo.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU; no cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) ni en GPUs de consumo.
- Opciones de despliegue: llama.cpp (upstream, sin kernels personalizados, es el objetivo declarado del formato), llama.cpp server con API compatible con OpenAI, y cualquier runtime que lea GGUF v3 con tensores F16. vLLM, TGI y Ollama no estan documentados para este archivo concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Alternativa de despliegue: la version bit-packed de los mismos pesos ocuparia unos 14,82 GiB (13,42 GiB de payload activo, 1,39 GiB de embeddings Q8_0 y 5,17 MiB de normas F32), lo que si abriria la puerta a GPU de consumo de 24 GB; se prepara por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (hA16BG128:b560s16) | 27B | no disponible | GGUF v3 F16, 49,09 GiB | Gemma Terms of Use | 4,5018 bpw modelados, KL WikiText 0,017873 vs Q8_0 |
| google/gemma-3-27b-it | 27B | no disponible en la informacion | safetensors (original) | Gemma Terms of Use | Modelo base sin cuantizar; incluye vision |
| Control Q4_K_M emparejado | 27B | no disponible | GGUF | Gemma Terms of Use | Referencia del sweep; KL un 42,40 % peor en WikiText |
| Referencia Q8_0 | 27B | no disponible | GGUF | Gemma Terms of Use | Linea base de fidelidad del sweep |

No se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con alternativas de la misma categoria.

## Limitaciones y advertencias

- Archivo de investigacion archivado: no es una build de consumo; el nombre indica 4,5 bpw pero los pesos se almacenan en F16, por lo que el tamano en disco es el de un modelo sin cuantizar.
- Requisito de memoria de 64 GB o mas: inviable en GPU de consumo y en la mayoria de portatiles.
- Sin vision: el proyector de vision esta ausente aunque la configuracion lo mencione; no procesa imagenes.
- Perdida de calidad no nula: el KL de WikiText frente a Q8_0 es 0,017873 ± 0,000603, no cero; en Python el KL esta dentro del ruido del control Q4_K_M, es decir, no mejora de forma medible en ese dominio.
- Riesgo de alucinacion: heredado del modelo base instruct; no se han publicado evaluaciones de factualidad tras la cuantizacion.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas: solo se declaran en y multilingual sin listado completo; el comportamiento fuera de ingles no esta verificado.
- Licencia: Gemma Terms of Use, con las restricciones de uso comercial y redistribucion que impone el titular original; es obligatorio revisar los terminos antes de cualquier uso en produccion.
- Tool calling, agentes y modo thinking: no documentados para esta build; no deben asumirse en produccion.
- Reproducibilidad: el autor mantiene el archivo por su valor como evidencia del sweep; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw
- Repositorio hermano (build empaquetada a nivel de bit): https://huggingface.co/ahrazzle/Gemma-3-27B-it-A16-BG128-b560s16-4.5bpw-GGUF-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Codigo del cuantizador y registro del sweep: https://github.com/Moissanite-Labs/quant
- Licencia: https://huggingface.co/ahrazzle/Gemma-3-27B-it-A16-BG128-b560s16-4.5bpw-GGUF-mlabs/blob/main/LICENSE
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
