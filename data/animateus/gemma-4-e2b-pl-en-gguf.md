# Animateus/gemma-4-E2B-pl-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-pl-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son los del checkpoint base de Google, convertidos a bf16 con `convert_hf_to_gguf.py` y cuantizados a Q6_K con una matriz de importancia (imatrix). Su particularidad es que el vocabulario ha sido recortado de 262.144 a 93.911 tokens, conservando únicamente los que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) para polaco e inglés (británico y americano), además de todos los tokens de control, byte y ASCII imprimibles.

El objetivo declarado es el despliegue en dispositivo (on-device) de sugerencias de texto para la aplicación TypeSeer, de ahí que se eliminen los codificadores de audio y visión y se reduzca el tamaño del repositorio de 3,85 GB a 2,39 GB. El recorte afecta a las tablas `token_embd` y `per_layer_token_embd`, y los identificadores de token se renumeran con remapeo de los tokens especiales. El resto de la arquitectura y los pesos permanece intacto.

Es relevante porque demuestra una técnica práctica de compresión de vocabulario orientada a idiomas concretos, con métricas de degradación medidas para idiomas no soportados (el alemán pierde aproximadamente la mitad de su capacidad de acierto en la primera palabra). El modelo tiene 2.881.676.579 parámetros totales y se distribuye bajo licencia Apache 2.0, aunque con las restricciones adicionales de uso de la familia Gemma de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base; codificadores de audio y visión excluidos |
| Parametros totales | 2.881.676.579 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia-ponderada); el repositorio solo incluye ese fichero |
| Idiomas soportados | Polaco e inglés (británico y americano) de forma nativa tras el recorte; otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement adicionales de Google |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2.881.676.579 parámetros. Según la model card, aproximadamente la mitad de los parámetros son tablas con una fila por token (embeddings), lo que explica que el recorte de vocabulario tenga un impacto tan grande en el tamaño del fichero. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se trata de un checkpoint base, no instruido.

La innovación técnica de esta publicación no está en el entrenamiento, sino en la compresión: se conservan los tokens con al menos tres apariciones en unos 40 millones de caracteres por idioma, los tokens necesarios para las fusiones del tokenizador y todos los tokens de control, byte y ASCII imprimibles. Los identificadores se renumeran y los tokens especiales se remapean. La conversión se hizo con la build b11115 de llama.cpp, seguida de recorte y cuantización a Q6_K con la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. No se incluyen los codificadores de audio ni de visión.

## Capacidades

- Generación de texto por continuación de texto sin formato (modelo base, no instruido).
- Sugerencia de texto y autocompletado en dispositivo, el caso de uso para el que fue construido.
- Soporte nativo de polaco e inglés británico y americano tras el recorte de vocabulario.
- Capacidad residual para otros idiomas mediante tokens más cortos o bytes, con degradación medible.
- No soporta tool calling ni function calling de forma nativa (checkpoint base).
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones.
- Sin capacidades de visión ni audio (codificadores eliminados).
- Sin modo thinking ni etiquetas think.

## Casos de uso

- Autocompletado en dispositivo para teclados y editores: el modelo está optimizado para continuar texto con latencia baja; la model card reporta 2,1 s y 0,5 s de CPU para 120 pulsaciones, con 261 MB de pico de memoria, lo que lo hace viable en portátiles y equipos sin GPU dedicada.
- Sugerencias de texto en aplicaciones de escritorio para usuarios polacos o ingleses: el vocabulario recortado cubre ambos idiomas con el 100 % de coincidencia de tokens y el 92,3 % (polaco) y 72,8 % (inglés) de sugerencias idénticas al modelo completo.
- Prototipado rápido con llama.cpp: un único fichero GGUF de 2,39 GB se descarga y ejecuta con `llama-cli -hf`, sin necesidad de infraestructura de serving.
- Generación de texto creativo o periodístico en polaco e inglés: al ser un modelo base, se puede usar para continuación de borradores sin las restricciones de formato de un modelo de chat.
- Filtrado y clasificación de texto ligera: la ventana de contexto no está documentada, pero el tamaño reducido permite ejecutarlo en paralelo en varias instancias sobre CPU.
- Investigación sobre compresión de vocabulario: sirve como referencia reproducible para estudiar el impacto del recorte de tokens en la calidad por idioma, con métricas publicadas de comparación frente al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0):

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | sí | 100,0 % | 92,3 % | 1,75 → 1,74 | 40,4 % → 40,3 % |
| en | sí | 100,0 % | 72,8 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| de | no | 0,0 % | 18,7 % | 2,25 → 1,11 | 52,0 % → 36,3 % |

Rendimiento medido con 120 pulsaciones: modelo completo 2,4 s (0,9 s de CPU, 373 MB de pico); modelo recortado 2,1 s (0,5 s de CPU, 261 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un GGUF Q6_K de 2,39 GB, requiere aproximadamente 3 GB de memoria para los pesos más overhead de contexto; puede ejecutarse íntegramente en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060 o superiores; en A100 o H100 el modelo queda sobredimensionado y el cuello de botella será la CPU o el ancho de banda.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con 4 GB o más de VRAM, y también en CPU.
- Opciones de despliegue: llama.cpp (soporte oficial, incluido `llama-cli -hf`), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; no se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: según la model card, 120 pulsaciones en 2,1 s con 0,5 s de CPU y 261 MB de pico de memoria; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-pl-en-GGUF | 2.881.676.579 | no disponible | Apache 2.0 + restricciones Gemma | GGUF en HF | Vocabulario recortado a pl/en, sin visión ni audio |
| Animateus/gemma-4-E2B-GGUF | 2.881.676.579 | no disponible | Apache 2.0 + restricciones Gemma | GGUF en HF | Modelo completo, 3,85 GB, vocabulario íntegro |
| google/gemma-4-E2B | 2.881.676.579 | no disponible | Apache 2.0 + restricciones Gemma | Pesos originales de Google | Checkpoint base de referencia |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruido: no debe usarse con formato de chat ni con instrucciones; hay que alimentarlo con texto sin formato para continuar.
- El recorte de vocabulario degrada gravemente idiomas distintos del polaco y el inglés; en alemán la primera palabra correcta cae del 52,0 % al 36,3 % y los caracteres ahorrados bajan de 2,25 a 1,11.
- No incluye codificadores de visión ni de audio, por lo que no puede procesar imágenes ni sonido.
- Riesgo de alucinación inherente a un modelo base de 2,8 mil millones de parámetros; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 no exime de las Gemma Terms of Use, la Prohibited Use Policy ni la Intended Use Statement de Google, que siguen aplicándose a estos pesos independientemente de quién los redistribuya.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por la empresa.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-pl-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Versión completa en GGUF: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
