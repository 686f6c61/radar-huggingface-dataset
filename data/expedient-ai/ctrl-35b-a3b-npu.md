# expedient-ai/CTRL-35B-A3B-NPU

## Resumen

CTRL-35B-A3B-NPU es una cuantizacion GGUF de CTRL-35B-A3B, un modelo de mezcla de expertos (MoE) vision-lenguaje desarrollado por expedient-ai a partir de Qwen4-35B-A3B. El modelo base ha sido post-entrenado para responder preguntas sobre historia documentada a partir de registros fechados. Esta variante concreta esta empaquetada especificamente para ejecutarse en la NPU Hexagon de los procesadores Qualcomm Snapdragon X, mediante el backend `ggml-hexagon` de llama.cpp.

El modelo declara 35B parametros con 3B activos por token y una ventana de contexto de 1M tokens, aunque el dato real de parametros en safetensors del repositorio asciende a 56.376.690.560 (unos 56,4B), lo que sugiere que esa cifra incluye la tabla n-gram (engram) de 20B parametros que forma parte de la arquitectura. El archivo GGUF principal ocupa 36,2 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia es doble: por un lado, aplica un post-entrenamiento orientado a precision historica sobre un MoE multimodal con contexto muy largo; por otro, es uno de los pocos empaquetados publicos pensados para inferencia en NPU de portatiles Snapdragon X, un nicho emergente para despliegue local en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) vision-lenguaje, derivada de Qwen4-35B-A3B; incluye tabla n-gram (engram) de 20B parametros |
| Parametros totales | 35B declarados (56.376.690.560 en safetensors del repo, incluyendo engram) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (32.768 en el ejemplo de arranque) |
| Tipos de cuantizacion | Q4_0 (mayoria de pesos), Q8_0 (tensores sensibles: atencion, expertos compartidos), IQ4_NL (engram); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_0/Q8_0/IQ4_NL) + mmproj F16 para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, con capacidad de entrada de imagen (pipeline `image-text-to-text`) y una ventana de contexto de 1M tokens. Sobre esa base, expedient-ai aplico un post-entrenamiento orientado a responder preguntas sobre historia documentada a partir de registros fechados, e incorpora una tabla n-gram (engram) de 20B parametros que actua como lookup y no como multiplicacion matricial.

Esta variante NPU no reentrena el modelo: solo cambia el empaquetado. El autor aplico una estrategia de cuantizacion mixta siguiendo el layout Q4_K_XL de Unsloth: Q4_0 para el grueso de los pesos y Q8_0 para los tensores que ese layout mantiene a 6 bits o mas (atencion, expertos compartidos y otros sensibles). El engram se cuantiza a IQ4_NL porque sus filas son de 128 valores y solo encajan en formatos de bloque de 32 valores. Un archivo integramente Q4_0 se descarto por perdida excesiva (divergencia KL de 0,40 frente a BF16 en texto mixto). La fidelidad declarada frente a los pesos BF16 del modelo es de divergencia KL 0,127 en texto mixto y 0,016 en WikiText, con coincidencia del token mas probable del 94,7% y 94,3% respectivamente.

## Capacidades

- Generacion de texto y razonamiento sobre contenido historico documentado.
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el mmproj F16.
- Contexto muy largo: hasta 1M tokens declarados, lo que permite razonar sobre corpus extensos en una sola pasada.
- Mezcla de expertos con solo 3B parametros activos, lo que reduce el coste computacional por token.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en NPU Hexagon de Snapdragon X con fallback automatico a CPU para las operaciones no implementadas por el backend.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Consulta de archivo historico en local: el modelo puede responder preguntas sobre registros fechados manteniendo en contexto cientos de miles de tokens de documentos, gracias a la ventana de 1M tokens y a su post-entrenamiento especifico en historia documentada.
- Analisis de documentos escaneados con imagen: al aceptar entrada de imagen via mmproj, permite extraer y razonar sobre texto de fotografias o digitalizaciones de archivos sin pipeline OCR separado.
- Asistente de investigacion en portatiles Snapdragon X: el empaquetado NPU esta pensado para ejecutarse en un equipo con 48-64 GB de memoria, lo que habilita un asistente privado sin conexion para historiadores o periodistas.
- Verificacion de afirmaciones historicas: su orientacion a "registros fechados" lo hace adecuado para contrastar dataciones y atribuciones en flujos de fact-checking, siempre con revision humana.
- Procesamiento por lotes de corpus largos en el borde: con 3B parametros activos y contexto de 1M, se pueden resumir o clasificar colecciones documentales completas en un solo dispositivo.
- Prototipado de aplicaciones multimodales en hardware ARM: sirve como banco de pruebas para desarrolladores que quieran validar flujos vision-lenguaje sobre la NPU Hexagon antes de desplegar en produccion.
- Educacion y divulgacion: generacion de explicaciones contextualizadas sobre periodos historicos a partir de fuentes primarias cargadas en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta build no se ha ejecutado todavia en hardware Snapdragon, por lo que no hay cifras de velocidad ni de consumo energetico. Los unicos datos de rendimiento son las metricas de fidelidad de cuantizacion:

| Metrica | Texto mixto | WikiText |
|---|---|---|
| Divergencia KL frente a BF16 | 0,127 | 0,016 |
| Coincidencia del token mas probable | 94,7% | 94,3% |

## Requisitos de hardware

- Memoria: el archivo GGUF principal ocupa 36,2 GB, por lo que requiere un sistema Snapdragon X con 48 GB de RAM o mas; 64 GB deja margen para contexto largo.
- GPU/NPU: disenado para la NPU Hexagon (dispositivo `HTP0` en llama.cpp). No se documentan requisitos para GPU NVIDIA o AMD en esta ficha.
- GPU de consumo: no aplica directamente; el objetivo es NPU integrada en Snapdragon X. Para ejecucion en GPU convencional habria que usar otras variantes del repositorio (GGUF generico, MLX).
- Despliegue: llama.cpp con backend `ggml-hexagon`; el comando de arranque usa `llama-server` con `--device HTP0 -ngl 99` y `-ot per_layer_token_embd=CPU` para mantener el engram en memoria de sistema.
- Latencia y throughput: no disponibles; el autor pospone las cifras hasta probar la build en hardware real.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| CTRL-35B-A3B-NPU | 35B (56,4B en safetensors) | 3B | 1M | Apache-2.0 | Cuantizacion GGUF para NPU Hexagon; vision-lenguaje |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache-2.0 | Modelo original sin post-entrenamiento historico; pesos BF16 |
| CTRL-35B-A3B-GGUF | 35B | 3B | 1M | Apache-2.0 | Misma familia, cuantizaciones genericas de BF16 a 1-bit para GPU/CPU |
| CTRL-35B-A3B-MLX-8bit | 35B | 3B | 1M | Apache-2.0 | Variante para Apple Silicon |

No se dispone de datos de benchmarks para comparar rendimiento real entre estas variantes.

## Limitaciones y advertencias

- La build NPU no se ha ejecutado aun en hardware Snapdragon: velocidad, estabilidad y consumo son desconocidos.
- La cuantizacion Q4_0/Q8_0 introduce perdida medible (KL 0,127 en texto mixto); para tareas de alta precision puede ser preferible la variante BF16.
- El modelo esta post-entrenado para historia documentada; fuera de ese dominio su comportamiento puede degradarse y aumentar el riesgo de alucinacion.
- El contexto declarado de 1M tokens no se ha validado en esta build; el ejemplo de arranque usa 32.768 tokens.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles sin evaluacion previa.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de post-entrenamiento (Arete, Propaganda_Eval de Nous Research) para uso comercial.
- El engram debe mantenerse en CPU; una configuracion incorrecta de offload puede provocar fallos de memoria o rendimiento muy degradado.
- No hay datos publicados de sesgos; se recomienda auditoria propia antes de produccion.

## Enlaces

- Hugging Face (esta variante NPU): https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Modelo base CTRL-35B-A3B (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Variante GGUF generica: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
