# Animateus/gemma-3-1b-pt-es-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-es-GGUF` es una distribucion cuantizada y recortada del checkpoint base `google/gemma-3-1b-pt`, publicada por el usuario Animateus para su uso con llama.cpp. El modelo original es un transformer decoder-only de 760.269.952 parametros desarrollado por Google, sin ajuste por instrucciones (pre-trained), pensado para continuacion de texto y tareas de generacion en crudo. La modificacion principal de esta version es el recorte del vocabulario: de los 262.144 tokens del tokenizador original se conservan 54.144, seleccionados por frecuencia en texto web en espanol (FineWeb y FineWeb-2), con el objetivo de reducir el tamano del fichero y el coste de inferencia en dispositivos.

El modelo esta orientado a un caso de uso muy concreto: las sugerencias de texto en dispositivo de TypeSeer. Al eliminar aproximadamente un tercio de los parametros que corresponden a la tabla de embeddings y reasignar los identificadores de token, el fichero pasa de 1,01 GB a 0,75 GB en Q6_K, con una perdida medida muy baja en espanol (92,3% de sugerencias identicas a la version completa) y una degradacion notable en ingles (43,4%). Es, por tanto, una pieza de ingenieria de despliegue mas que un modelo nuevo.

Su relevancia es practica: demuestra como el recorte de vocabulario guiado por frecuencia puede hacer viable un modelo de 1B en entornos con memoria y CPU limitadas, a costa de sacrificar cobertura multilingue. No es una release oficial de Google y hereda la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parametros totales | 760.269.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con importance matrix) |
| Idiomas soportados | Espanol (optimizado); otros idiomas funcionan de forma degradada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 1B: un transformer decoder-only denso con atencion multi-cabeza y normalizacion por capas, entrenado por Google sobre un corpus web multilingue. El checkpoint publicado es el pre-entrenado (`-pt`), es decir, sin RLHF, DPO ni ajuste por instrucciones; se le debe alimentar con texto en crudo para continuar, no con plantillas de chat.

La innovacion de esta version no esta en el entrenamiento, sino en el post-procesado. El autor convirtio el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorto la matriz `token_embd` conservando solo los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma, mantuvo los tokens necesarios para reconstruir el vocabulario y todos los de control, byte y ASCII imprimible, renumero los identificadores y remapeo los especiales. Finalmente cuantizo a Q6_K con la misma importance matrix que la version completa de Animateus. Las capas y el resto de pesos quedan intactos.

## Capacidades

- Continuacion de texto en espanol: el caso principal, con un vocabulario ajustado a la frecuencia lexica del idioma.
- Generacion de texto en crudo (modelo base, no conversacional).
- Prediccion de siguiente token y autocompletado de frases cortas.
- Soporte limitado de otros idiomas: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, con peor calidad de prediccion.
- No incluye tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones.
- No dispone de modo thinking, vision ni audio.
- Inferencia en CPU viable gracias al tamano reducido del fichero.

## Casos de uso

- Sugerencias de texto en dispositivo: es el proposito declarado. El modelo predice la continuacion de lo que el usuario escribe en espanol con una latencia de 2,1 s para 120 pulsaciones y un pico de 242 MB en CPU, lo que permite integrarlo en teclados o editores sin GPU.
- Autocompletado en aplicaciones de escritorio: al caber en 0,75 GB y ejecutarse con llama.cpp, puede empaquetarse dentro de una app de notas o correo para completar frases en espanol sin conexion.
- Prototipado de modelos de lenguaje en hardware modesto: sirve para validar pipelines de generacion con llama.cpp antes de escalar a checkpoints mayores.
- Generacion de texto sintetico en espanol para pruebas: util para crear corpus de test o datos de relleno en pipelines de desarrollo, siempre con revision humana.
- Filtrado y clasificacion ligera por continuacion: usando la probabilidad del siguiente token se pueden construir clasificadores simples de texto en espanol en entornos sin GPU.
- Educacion e investigacion sobre tokenizacion: el recorte de vocabulario y las mediciones publicadas lo convierten en un caso de estudio reproducible sobre el impacto del vocabulario en la calidad y el tamano del modelo.
- Demos locales de generacion de texto: con `llama-cli` y el flag `-hf` se puede probar el modelo en minutos en un portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de calidad de sugerencia y coste de inferencia frente a la version completa:

| Metrica | Completo | Recortado |
|---|---|---|
| Mismos tokens (es) | 100,0% | 100,0% |
| Misma sugerencia (es) | referencia | 92,3% |
| Caracteres ahorrados por posicion (es) | 1,75 | 1,79 |
| Primera palabra correcta (es) | 45,5% | 44,9% |
| Mismos tokens (en) | 100,0% | 9,6% |
| Misma sugerencia (en) | referencia | 43,4% |
| Caracteres ahorrados por posicion (en) | 2,26 | 2,08 |
| Primera palabra correcta (en) | 55,3% | 51,8% |
| Tiempo para 120 pulsaciones | 1,9 s | 2,1 s |
| CPU para 120 pulsaciones | 0,6 s | 0,3 s |
| Pico de memoria | 334 MB | 242 MB |
| Tamano del fichero | 1,01 GB | 0,75 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el pico medido es de 242 MB para el caso de prueba de 120 pulsaciones.
- GPU recomendadas: no disponibles; el modelo esta pensado para CPU. Cualquier GPU consumer con mas de 1 GB libre puede cargarlo, pero no se han publicado cifras.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, integradas) por su tamano de 0,75 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF tambien Ollama y otros runners basados en llama.cpp. No se ha validado con vLLM ni TGI.
- Latencia y throughput: 2,1 s para 120 pulsaciones con 0,3 s de CPU y 242 MB de pico en el test del autor; no hay datos de tokens por segundo en generacion larga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-es-GGUF | 760 M | no disponible | Espanol optimizado | Gemma | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 760 M | no disponible | Multilingue original | Gemma | GGUF |
| google/gemma-3-1b-pt | 760 M | no disponible | Multilingue original | Gemma | safetensors |

Frente a la version completa de Animateus, este modelo ocupa un 26% menos de disco y reduce el pico de memoria en un 28%, a cambio de perder cobertura en ingles. Frente al checkpoint original de Google, mantiene las mismas capas y pesos pero con un vocabulario reducido a espanol.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a preguntas en formato chat y puede producir continuaciones incoherentes si se le da una instruccion.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del espanol; en ingles la coincidencia de tokens cae al 9,6%.
- Riesgo de alucinacion y de continuaciones plausibles pero falsas, propio de un modelo de 1B sin alineacion.
- Sesgos heredados del corpus web de Google y del proceso de seleccion de tokens por frecuencia, que puede infrarepresentar vocabulario tecnico o de minorias.
- Longitud de contexto no documentada en la informacion disponible.
- Uso comercial sujeto a los Gemma Terms of Use, incluida la Gemma Prohibited Use Policy de la seccion 3.2; es necesario revisar `LICENSE`, `NOTICE` y `PROHIBITED_USE_POLICY.md`.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni patrocinado por la compania.
- El repositorio no registra descargas ni likes, por lo que no hay validacion externa de su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-es-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa en GGUF: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
