# azemel/gemma-4-E2B-it-metal-2bit

## Resumen

`azemel/gemma-4-E2B-it-metal-2bit` es un reempaquetado no oficial de la parte textual de `google/gemma-4-E2B-it-qat-mobile-transformers`, el modelo Gemma 4 de categoria E2B (orientado a dispositivos) publicado por Google DeepMind con cuantizacion consciente de cuantizacion (QAT) para movil. El autor, `azemel`, extrae unicamente el submodelo de texto (sin entrada de imagen ni audio) y lo convierte a un formato propio de 2 bits orientado a un motor Metal para Apple Silicon, con un peso total de 1,53 GB en el repositorio.

La relevancia de este artefacto es acotada pero clara: demuestra que el modelo QAT de Google puede recomprimirse aun mas (tabla de tokens de 4 a 2 bits) manteniendo practicamente intacta la perdida media por token en ingles, polaco y ruso, y ejecutarse en un portatil con chip de Apple Silicon a 28-33 ms por token en generacion. No obstante, los archivos no son compatibles con transformers, llama.cpp, MLX ni Core ML: solo los lee el motor Metal del autor, que no se distribuye en el repositorio, por lo que el artefacto no es directamente desplegable por terceros.

La ficha se apoya exclusivamente en la informacion de la model card y los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (parte textual de Gemma 4 E2B; detalles internos no disponibles) |
| Parametros totales | No disponible (el modelo base se denomina E2B; no se publica el recuento exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 2, 4 y 8 bits en capas y capa de salida (valores originales de Google, sin cambios); tabla de tokens recomprimida de 4 a 2 bits por capa |
| Idiomas soportados | Ingles (en), polaco (pl), ruso (ru) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Propietario del autor: `gemma.bin` (796 MB), `gemma.json` (64 KB), `gemma-2bit.tokens` (726 MB), `tutor.words` (12 MB) |

## Arquitectura y entrenamiento

El artefacto es una derivacion de `google/gemma-4-E2B-it-qat-mobile-transformers` de Google DeepMind, un modelo Gemma 4 de la variante E2B entrenado con QAT y destinado a inferencia en dispositivo. El autor no reentrena ni modifica los pesos de las capas ni de la capa de salida: conserva los valores de 2, 4 y 8 bits de Google tal cual. Lo unico que altera en el plano numerico es la tabla de tokens por capa, que redondea de 4 a 2 bits y reduce de 1313 MB a 726 MB. El tokenizador se almacena en un formato compacto que, segun el autor, produce los mismos tokens que el original en 3006 textos de prueba.

La innovacion tecnica declarada es la recompresion de la tabla de tokens a 2 bits y el reempaquetado en un contenedor binario (`gemma.bin` mas un indice JSON con posicion, forma y rangos de cada tensor) legible por un motor Metal propio. La validacion de calidad se limita a dos conjuntos de frases cortas en ruso, polaco e ingles (957 tokens cada uno), con una variacion de la perdida media por token de 0,00 ± 0,03 y -0,01 ± 0,02 frente a la version de 4 bits. No se detallan datos de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto en ingles, polaco y ruso.
- Continuacion de prompt y conversacion de un solo turno y multiturno, segun el pipeline declarado (`text-generation`) y la naturaleza instruct (`it`) del modelo base.
- Sin capacidad de vision ni de audio: la parte multimodal se ha eliminado explicitamente del reempaquetado.
- Soporte de tool calling, razonamiento multi-paso o modo de thinking: no disponible en la informacion proporcionada.
- No se documentan capacidades especiales adicionales (por ejemplo, ventana deslizante, atencion lineal o decodificacion especulativa) para esta variante.

## Casos de uso

- Inferencia local en un Mac con Apple Silicon: el autor reporta 28-33 ms por token en generacion y 13-15 ms por token en lectura de prompt con un M1 Pro, lo que permite asistentes de texto interactivos sin conexion en un portatil.
- Prototipado de motores de inferencia: el formato binario con indice JSON y la tabla de tokens de 2 bits sirven como banco de pruebas para quien este desarrollando un runtime Metal propio, aunque no se publique el codigo del motor.
- Investigacion sobre cuantizacion de tablas de embedding: la reduccion de 4 a 2 bits con 726 MB de ahorro y una variacion de perdida practicamente nula es una referencia util para estudios de compresion en dispositivos.
- Distribucion de modelos ligeros en entornos con poco ancho de banda o almacenamiento: 1,53 GB frente a los 1,31 GB solo de tabla de tokens originales y el resto de capas permiten empaquetar un asistente de chat pequeno en un dispositivo movil o una imagen de contenedor.
- Evaluacion multilingue en tres idiomas (ingles, polaco, ruso) con un unico modelo de bajo coste, por ejemplo para traduccion o redaccion asistida en entornos sin GPU dedicada.
- Educacion y experimentacion sobre licencias y empaquetado: al ser Apache 2.0 con aviso de no afiliacion a Google, sirve como estudio de caso de reempaquetado no oficial de un modelo QAT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la variacion de la perdida media por token frente a la version de 4 bits, en dos conjuntos de 957 tokens de frases cortas:

| Conjunto | Tokens | Cambio de perdida media por token |
|---|---:|---:|
| Primer conjunto | 957 | 0,00 ± 0,03 |
| Segundo conjunto | 957 | -0,01 ± 0,02 |

No se han verificado otros idiomas ni textos largos. La equivalencia del tokenizador compacto se validó frente al original en 3006 textos.

## Requisitos de hardware

- Repositorio de 1,5 GB (1,53 GB segun la model card); el archivo de pesos `gemma.bin` ocupa 796 MB y la tabla de tokens `gemma-2bit.tokens`, 726 MB.
- VRAM/unified memory estimada: no disponible de forma explicita; por tamano de pesos, el uso debe situarse en el orden de los gigabytes, pero no se publica cifra medida.
- CPU/GPU recomendadas: Apple Silicon. El autor solo reporta mediciones en un Mac con M1 Pro; no se han publicado resultados en A100, H100 ni GPUs RTX.
- Latencia medida en M1 Pro con el motor Metal del autor: 28-33 ms por token en generacion, 13-15 ms por token en lectura de prompt.
- Rendimiento en iPhone: no medido.
- Opciones de despliegue: exclusivamente el motor Metal propietario del autor, no publicado. Los archivos no funcionan con transformers, llama.cpp, MLX ni Core ML, por lo que vLLM, TGI y Ollama no son viables con este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad y compatibilidad |
|---|---|---|---|---|---|
| `azemel/gemma-4-E2B-it-metal-2bit` | No disponible (categoria E2B) | No disponible | en, pl, ru | Apache 2.0 | Formato propietario; solo motor Metal del autor |
| `google/gemma-4-E2B-it-qat-mobile-transformers` | No disponible (categoria E2B) | No disponible | No disponible en la informacion recibida | Apache 2.0 (licencia Gemma 4) | Oficial de Google DeepMind; compatible con transformers |
| Otras variantes de Gemma 4 E2B | No disponible | No disponible | No disponible | Apache 2.0 / Gemma 4 | No se han identificado alternativas comparables en la informacion disponible |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con otras alternativas; la comparacion se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Artefacto no oficial: no esta afiliado ni respaldado por Google; cualquier incidencia debe atribuirse al autor del reempaquetado, no a Google DeepMind.
- No ejecutable con los motores habituales: incompatible con transformers, llama.cpp, MLX y Core ML. Solo funciona con un motor Metal propio que no se distribuye, lo que hace el modelo inutilizable de forma directa por terceros.
- Cobertura de validacion muy limitada: la recompresion a 2 bits de la tabla de tokens solo se comprobo en dos conjuntos de 957 tokens de frases cortas en ruso, polaco e ingles. Otros idiomas y textos largos no se evaluaron, por lo que puede haber degradacion no medida.
- Alcance textual: sin vision ni audio, pese a que el modelo base de Google es multimodal.
- Idiomas: solo en, pl y ru; el rendimiento en castellano no esta documentado ni validado.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo generativo, no debe usarse sin supervision en dominios factuales criticos.
- Licencia: Apache 2.0, pero la model card remite a la pagina de licencia de Gemma 4 de Google; conviene revisar el texto completo antes de uso comercial, ya que el empaquetado anade terminos propios de la licencia Apache.
- Sin resultados de benchmarks publicados (MMLU, HumanEval, GSM8K u otros), lo que impide estimar su calidad relativa frente a otros modelos de su tamano.
- Tiempo de inferencia en moviles (iPhone) no medido; las cifras de latencia solo aplican a M1 Pro con el motor del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/azemel/gemma-4-E2B-it-metal-2bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
