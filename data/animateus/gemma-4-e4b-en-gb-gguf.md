# Animateus/gemma-4-E4B-en-GB-GGUF

## Resumen

`Animateus/gemma-4-E4B-en-GB-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus y orientada especificamente al ingles britanico. No es una version oficial de Google: se trata de una redistribucion comunitaria bajo licencia Apache 2.0 que modifica el vocabulario original para reducir el tamano del modelo y optimizarlo para sugerencias de texto en dispositivo.

El cambio principal respecto al checkpoint original es la poda del vocabulario: de los 262.144 tokens de `google/gemma-4-E4B` se conservan 71.072, eliminando las filas correspondientes en `token_embd` y `per_layer_token_embd` y remapeando los identificadores. El resultado pasa de 6,22 GB (en la version GGUF completa de Animateus) a 4,12 GB en cuantizacion Q6_K con importance matrix, manteniendo intactas las capas y el resto de pesos.

El modelo esta pensado para el motor de autocompletado TypeSeer, que ejecuta inferencia local. Su relevancia radica en mostrar una tecnica practica de reduccion de huella en modelos con embeddings vocabulo-dependientes grandes, a costa de degradar el rendimiento en idiomas distintos del ingles britanico. La model card reporta metricas concretas de esa degradacion, lo que lo convierte en un caso util para estudiar el equilibrio entre tamano, latencia y cobertura linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.974.518.826 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (unico archivo publicado) |
| Idiomas soportados | Entrenado y podado para ingles britanico (en-GB); otros idiomas funcionan con degradacion notable |
| Licencia | Apache 2.0, con terminos y politica de uso prohibido de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/gemma-4-E4B`, un modelo base (no ajustado a instrucciones) de la familia Gemma 4 de Google. La model card no detalla la arquitectura interna (numero de capas, tipo de atencion, dimensiones ocultas), solo confirma que se conservan las mismas capas y pesos que el original. El modelo base tiene un vocabulario de 262.144 tokens, y una parte importante de sus parametros corresponde a tablas con una fila por token.

El proceso de adaptacion consistio en convertir el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), podar el vocabulario y cuantizar a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E4B-GGUF`. La poda conserva todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens con el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges correspondientes del tokenizador, renumerando los identificadores y remapeando los tokens especiales. No se incluyen los codificadores de audio ni de vision.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion de texto (modelo base, sin formato de chat).
- Autocompletado y sugerencia de texto en dispositivo, caso de uso principal declarado (TypeSeer).
- Ingles britanico como idioma objetivo, con vocabulario optimizado para el.
- Manejo de otros idiomas mediante tokens cortos o bytes, con calidad reducida.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- No incluye vision ni audio en este archivo GGUF (los codificadores fueron excluidos).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Autocompletado en dispositivo para editores de texto y formularios: el modelo esta disenado para continuar texto en tiempo real con un coste de CPU bajo (1,1 s de CPU para 120 pulsaciones en la version completa, 0,6 s en la podada), lo que lo hace viable en portatiles sin GPU dedicada.
- Sugerencias predictivas en aplicaciones de escritorio: con 4,12 GB en Q6_K y un pico de memoria de 411 MB durante la prueba de 120 pulsaciones, encaja en equipos con RAM moderada y sin acelerador.
- Procesamiento de texto en local con requisitos de privacidad: al ejecutarse con llama.cpp en el dispositivo, los datos no salen del equipo, adecuado para entornos con datos sensibles.
- Prototipado de funciones de continuacion de texto en ingles britanico: util para validar experiencias de escritura asistida antes de invertir en modelos mayores.
- Investigacion sobre poda de vocabulario: sirve como referencia reproducible para medir el impacto de recortar embeddings en calidad y latencia, con metricas publicadas de acierto de primera palabra y caracteres ahorrados.
- Filtrado y generacion de texto auxiliar en pipelines de CI o scripts de documentacion en ingles, donde el modelo base puede completar fragmentos sin necesidad de instrucciones formateadas.
- Educacion y demos de inferencia local: su tamano y su licencia permisiva permiten distribuirlo en talleres y entornos de aprendizaje sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Publica mediciones propias de continuacion de texto comparando la version completa con la podada.

| Idioma | Podado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| en-GB | si | 100,0 % | 72,1 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 12,5 % | 1,84 → 0,34 | 42,8 % → 13,5 % |

Mediciones de ejecucion para 120 pulsaciones: version completa 3,5 s (1,1 s de CPU, 536 MB de pico); version podada 3,0 s (0,6 s de CPU, 411 MB de pico).

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K ocupa 4,12 GB; en GPU se necesita espacio adicional para contexto y buffers de llama.cpp, por lo que conviene prever al menos 5-6 GB de VRAM.
- GPU recomendadas: tarjetas consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) pueden cargar el modelo completo en VRAM; en A100 o H100 el modelo ocupa una fraccion minima y el cuello de botella sera la latencia de decodificacion, no la memoria.
- Cabe en GPU consumer: si, en modelos con 6-8 GB o mas. Tambien funciona en CPU: la prueba de la model card reporta 0,6 s de CPU y 411 MB de pico para 120 pulsaciones, lo que indica que la inferencia en CPU es practica para autocompletado.
- Opciones de despliegue: llama.cpp (formato nativo, con `llama-cli` y `llama-server`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, KoboldCpp). vLLM y TGI no soportan GGUF de forma directa sin conversion.
- Latencia y throughput: no se publican tokens por segundo; las unicas cifras disponibles son las de la prueba de continuacion de texto (3,0 s totales, 0,6 s de CPU para 120 pulsaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-en-GB-GGUF | 4,97 mil millones | no disponible | en-GB optimizado | Apache 2.0 + terminos Gemma | GGUF Q6_K | Vocabulario podado a 71.072 tokens; 4,12 GB |
| Animateus/gemma-4-E4B-GGUF | 4,97 mil millones | no disponible | multilingue (vocabulario completo) | Apache 2.0 + terminos Gemma | GGUF | Version completa, 6,22 GB, mismo proceso de cuantizacion |
| google/gemma-4-E4B | 4,97 mil millones | no disponible | multilingue | Apache 2.0 + terminos Gemma | safetensors (bf16) | Checkpoint base original de Google, sin poda |

No se dispone de datos de rendimiento comparativo con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un checkpoint base sin ajuste a instrucciones: no debe usarse con formato de chat ni esperar que siga ordenes; funciona continuando texto.
- La poda del vocabulario degrada gravemente el rendimiento en idiomas distintos del ingles britanico: en polaco la tasa de misma sugerencia cae al 12,5 % y la primera palabra correcta del 42,8 % al 13,5 %.
- No incluye codificadores de vision ni de audio, por lo que no puede procesar imagenes ni sonido.
- Riesgo de alucinacion inherente a un modelo base de generacion de texto; no se documentan mitigaciones.
- Sesgos: no se detallan evaluaciones de sesgo ni de seguridad en la model card.
- Restricciones de licencia: aunque la licencia es Apache 2.0, siguen aplicandose los terminos de uso de Gemma, la politica de uso prohibido y la declaracion de uso previsto de Google, que no quedan anulados por la etiqueta Apache.
- No es una version oficial de Google; "Gemma" es marca registrada de Google LLC y el repositorio no esta afiliado ni respaldado por la compania.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni de validacion externa.
- La longitud de contexto no se documenta, lo que impide planificar cargas de contexto largo con garantias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-en-GB-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
