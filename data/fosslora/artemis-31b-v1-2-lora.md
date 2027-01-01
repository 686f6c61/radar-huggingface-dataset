# fosslora/Artemis-31B-v1.2-LoRA

## Resumen

Artemis-31B-v1.2-LoRA es un adaptador LoRA de rango 64 extraído del ajuste fino TheDrummer/Artemis-31B-v1.2, publicado por el usuario fosslora. No es un modelo completo: contiene únicamente las matrices delta que reproducen la diferencia entre el checkpoint ajustado y el modelo base google/gemma-4-31B-it. Su función es recuperar el comportamiento del finetune de TheDrummer (orientado a roleplay) sin necesidad de redistribuir los pesos completos del modelo base, de modo que el usuario descarga un adaptador de entre 260 MB y 979 MB y lo aplica sobre el base original.

Técnicamente el adaptador cubre las proyecciones de atención y MLP de las capas 30 a 59 del base —205 matrices en total— con alpha igual al rank. El repositorio ofrece tres formatos del mismo adaptador: safetensors en float32 para PEFT/transformers y dos GGUF (F16 y Q8_0) para llama.cpp. La relevancia es práctica: permite probar el finetune de forma ligera, modular y con cuantizaciones reducidas, aunque con validación limitada (texto de hasta 1.280 tokens, sin pruebas con imágenes ni con vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre google/gemma-4-31B-it; rango 64, alpha = rank |
| Parametros totales | No disponible; el adaptador cubre 205 matrices de capas 30-59 del base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (validado en tests solo hasta 1.280 tokens) |
| Tipos de cuantizacion | float32 (safetensors), float16 (GGUF F16), 8-bit Q8_0 (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No especificada en el adaptador; el modelo base es Apache 2.0 y la página del finetune no declara licencia |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (F16, Q8_0) |

## Arquitectura y entrenamiento

El adaptador no se entrenó de forma convencional: se ajustó (fitted) a la diferencia entre los dos checkpoints BF16 del finetune y del modelo base, teniendo en cuenta el redondeo de la fusión original. En pruebas con respuestas conocidas, el ajuste presenta un error del 0,07 % al 0,24 %. El adaptador actúa exclusivamente sobre las proyecciones de atención y MLP de las capas 30 a 59 del modelo base (205 matrices); el resto de pesos del release coincide con el base.

El modelo base es google/gemma-4-31B-it, un transformer denso de aproximadamente 31.000 millones de parámetros según su nombre. No se proporcionan detalles sobre los datos de entrenamiento del finetune (tokens, composición, RLHF/DPO). Como validación, al fusionar el adaptador en BF16 sobre el base se reproducen el 99,94 % de los valores almacenados en esas matrices. Frente al release en float32 y sobre 4.033 tokens de WikiText-2 y respuestas de roleplay, el token más probable coincide en el 99,3 % de las posiciones sin fusionar y en el 100 % fusionado; sin adaptador el porcentaje baja al 53,3 %. La plantilla de chat del finetune es idéntica a la del base y admite modo de razonamiento activado o desactivado mediante etiquetas think.

## Capacidades

- Generación de texto en estilo roleplay y conversacional (orientación principal del finetune).
- Razonamiento opcional mediante el modo de pensamiento del base (etiquetas think), activable o desactivable.
- Reconstrucción fiel del comportamiento del finetune: sin adaptador el token más probable coincide solo en el 53,3 % de las posiciones; con adaptador fusionado, en el 100 %.
- Compatibilidad con dos modalidades de despliegue: PEFT/transformers (safetensors) y llama.cpp mediante `--lora` (GGUF).
- Compatibilidad verificada con PEFT 0.22.0 y transformers 5.27.1, que enganchan el adaptador exactamente a las 205 matrices.
- Capacidades del base no verificadas en esta entrega: no se han probado imágenes, vLLM ni otras cuantizaciones.
- Idiomas: no disponibles.

## Casos de uso

- Personajes conversacionales en local: el adaptador recupera el estilo del finetune de TheDrummer sobre el base gemma-4-31B-it, por lo que sirve para desplegar un asistente de roleplay sin cargar un modelo completo adicional, solo el base y 260-490 MB de adaptador.
- Experimentación con LoRA en investigación: permite estudiar el efecto de un finetune en capas concretas (30-59) aplicando y retirando el adaptador, con validación cuantificada de la fidelidad de la reconstrucción.
- Despliegue en llama.cpp: los GGUF F16 y Q8_0 permiten cargar el adaptador con `--lora` sobre una cuantización GGUF del base (por ejemplo, Q4_K_S), útil en entornos con VRAM limitada.
- Ajuste de perfil de asistencia: mediante la plantilla del base con modo de pensamiento activado o desactivado, el mismo adaptador puede servir para respuestas más analíticas o más directas.
- Evaluación de fidelidad de adaptadores extraídos: el repositorio documenta métricas reproducibles (0,07-0,24 % de error en el ajuste, 99,94 % de valores reproducidos) que sirven como referencia para comparar métodos de extracción de LoRA.
- Integración como módulo PEFT: al cargarse con transformers 5.27.1 y PEFT 0.22.0, puede incorporarse a scripts de evaluación o fine-tuning adicional sin modificar los pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí constan estas métricas de fidelidad del adaptador:

| Prueba | Resultado |
|---|---|
| Error de ajuste frente a la diferencia BF16 (respuestas conocidas) | 0,07 % a 0,24 % |
| Valores reproducidos al fusionar en BF16 (capas 30-59) | 99,94 % |
| Coincidencia del token más probable (float32, 4.033 tokens, sin fusionar) | 99,3 % |
| Coincidencia del token más probable (fusionado) | 100 % |
| Coincidencia del token más probable (sin adaptador) | 53,3 % |
| Desplazamiento de predicciones del GGUF F16 sobre Q4_K_S | ≈0,88 veces el del finetune en float32 |
| Variación del adaptador con GGUF Q8_0 | <1 % |
| Pérdida por redondeo del Q8_0 | Aproximadamente la mitad de tamaño del F16 |

## Requisitos de hardware

- El adaptador no puede ejecutarse solo: requiere cargar el modelo base gemma-4-31B-it (o una cuantización GGUF del mismo).
- VRAM de inferencia: no disponible en la información proporcionada; el adaptador en safetensors ocupa 979 MB en float32 y en GGUF entre 260 MB (Q8_0) y 490 MB (F16), que se suman a los requisitos del base.
- GPU recomendadas: no disponibles específicamente; el tamaño de 31B del base implica GPUs de datos centros como A100 o H100 para precisión completa, o GPUs de consumo con cuantización GGUF reducida.
- Cabe en GPU de consumo: no hay afirmaciones explícitas; el uso documentado con llama.cpp sobre Q4_K_S sugiere viabilidad en GPUs con VRAM suficiente para el base cuantizado.
- Opciones de despliegue: PEFT/transformers (safetensors float32) y llama.cpp (GGUF F16 o Q8_0 cargados con `--lora` sobre GGUF del base, cuantizado desde BF16; la versión QAT de Google no se ha probado).
- Latencia y throughput: no disponibles; las pruebas documentadas se limitan a textos de hasta 1.280 tokens.
- No probado con vLLM, imágenes ni otras cuantizaciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fosslora/Artemis-31B-v1.2-LoRA | Adaptador LoRA r64 (PEFT/GGUF) | No disponible (205 matrices, capas 30-59 del base) | No disponible | No especificada (base Apache 2.0) | Hugging Face, 210 descargas, 2 likes |
| TheDrummer/Artemis-31B-v1.2 | Finetune completo del base | No disponible (base de ~31B) | No disponible | No declarada | Repositorio original del finetune |
| google/gemma-4-31B-it | Modelo base | ~31B (según nombre) | No disponible | Apache 2.0 | Repositorio oficial; GGUF en bartowski |
| Artemis-31B-v1.2-LoRA-F16.gguf | Adaptador GGUF float16 | Mismo adaptador (490 MB) | No disponible | No especificada | HF, para llama.cpp |

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base google/gemma-4-31B-it no funciona.
- Licencia del adaptador no especificada; el base es Apache 2.0, pero la página del finetune de TheDrummer no declara licencia, lo que genera incertidumbre para uso comercial.
- Validación limitada: todas las pruebas se hicieron con texto de hasta 1.280 tokens; no se evaluaron contextos largos, imágenes, vLLM ni cuantizaciones distintas de las documentadas.
- El GGUF Q8_0 se comprobó frente al F16 pero no se ejecutó; su redondeo mueve los cambios del adaptador en menos del 1 %.
- Para llama.cpp se debe usar un GGUF del base cuantizado desde BF16; la versión QAT de Google tiene pesos distintos y no está probada.
- El adaptador es una reconstrucción ajustada, no el archivo LoRA original del autor; pese al alto fidelidad (99,94 %), existe un pequeño margen de divergencia.
- Los parámetros del modelo no están verificados y no deben inferirse de los tamaños de archivo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al heredar el comportamiento del base, conviene validar en el caso de uso concreto.
- Idiomas soportados no disponibles.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA
- Modelo base del finetune: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
- GGUF del base (bartowski): https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF
- Patreon del autor del finetune: https://www.patreon.com/TheDrummer
- Archivos del adaptador:
  - https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA/resolve/main/adapter_model.safetensors?download=true
  - https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA/resolve/main/adapter_config.json?download=true
  - https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA/resolve/main/Artemis-31B-v1.2-LoRA-F16.gguf?download=true
  - https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA/resolve/main/Artemis-31B-v1.2-LoRA-Q8_0.gguf?download=true
