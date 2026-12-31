# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw-BASALT es un checkpoint cuantizado del modelo multimodal `google/gemma-4-12B-it` de Google, publicado por el usuario abliter8-ai. El modelo original tiene 11,96 mil millones de parametros, acepta entradas de texto, imagen y audio, y dispone de una ventana de contexto de 262.144 tokens. Esta variante concreta aplica una cuantizacion FITQ 2.0 de 3,5 bits por peso (bpw) empaquetada en un unico contenedor nativo `.basalt` de 8,03 GB, pensado para ejecutarse con el motor Basalt (integrado en una libreria propia del autor).

El paquete incluye embeddings BF16 mapeados y un drafter asistente de 4 capas en formato `F8_E4M3` para decodificacion especulativa, lo que permite alcanzar velocidades de decodificacion altas (91,2 tok/s en una RTX 5070 Ti de 16 GB) a cambio de una perdida de calidad notable: KLD medio de 0,3646 y PPL de 22,5146 frente a 20,8800 en BF16 de referencia. El propio autor advierte que a partir de 4,5 bpw la fidelidad mejora muy significativamente (KLD 0,0703).

Es relevante ahora porque representa un ejemplo de cuantizacion extrema (3,5 bpw) optimizada para consumo en GPU de 16 GB y para placas unificadas como la GB10 Grace Blackwell (DGX Spark), con soporte multimodal de entrada y decodificacion especulativa. La licencia declarada en Hugging Face es Apache-2.0, aunque la model card enlaza a la licencia oficial de Gemma 4 de Google, lo que conviene verificar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal; detalles de arquitectura no publicados en la info disponible) |
| Parametros totales | 11,96 mil millones (modelo base `google/gemma-4-12B-it`) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (328 matrices; codigos `fitq_fq2`:121, `fitq_q3k5`:72, `fitq_q4k6`:69) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (Hugging Face); la model card enlaza a la licencia Gemma 4 de Google |
| Formato de pesos | `.basalt` (contenedor unico FITQ 2.0 nativo), embeddings BF16, drafter asistente F8_E4M3 |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Tamaño del repositorio | 22,0 GB en total (5 archivos, 8,03 GB de pesos) |
| Archivo principal | `Gemma-4-12B-it-FITQ2-3.5bpw-BASALT.basalt` (7,48 GiB, 8.030.137.498 bytes) |
| Libreria | basalt |
| Pipeline | image-text-to-text |
| Revision | `de751f23173e` |
| Base model | `abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw` |

## Arquitectura y entrenamiento

La arquitectura de detalle del modelo no se describe en la informacion proporcionada; se conoce el modelo base `google/gemma-4-12B-it`, de 11,96 mil millones de parametros, que es un modelo multimodal con entrada de texto, imagen y audio y ventana de contexto de 262.144 tokens (descripcion de la model card, no de un paper publico aqui). No hay informacion sobre composicion de los datos de entrenamiento, numero de tokens entrenados, ni sobre si hubo RLHF o DPO en el modelo original.

La innovacion tecnica especifica de esta variante es la cuantizacion FITQ 2.0: el autor describe una asignacion Trellis de 3,5 bpw a lo largo de 328 matrices, con mezcla de codigos (`fitq_fq2`, `fitq_q3k5`, `fitq_q4k6`). El paquete `.basalt` incluye un drafter asistente de 4 capas en `F8_E4M3` para decodificacion especulativa, soportado por el motor Basalt del propio autor (https://github.com/abliter8-ai/basalt). Los resultados publicados por el autor para este checkpoint: PPL de 22,5146 frente a 20,8800 de referencia en BF16, KLD medio de 0,3646, KLD mediano de 0,1779 y p90 de 0,8523. El propio autor senala que el paquete de 4,5 bpw alcanza KLD 0,0703 y recomienda ese nivel si hay VRAM suficiente (unos 8,6 GiB).

## Capacidades

- Generacion de texto de forma autorregresiva en el motor Basalt (pipeline `image-text-to-text`).
- Entrada multimodal: texto, imagen y audio (heredado de `google/gemma-4-12B-it`).
- Contexto largo de hasta 262.144 tokens en el modelo base; en las pruebas grabadas del paquete Basalt se ejecuto con 8.192 y 16.384 tokens de contexto.
- Decodificacion especulativa mediante drafter asistente de 4 capas (`F8_E4M3`) incluido en el paquete; en las pruebas del autor aporto las cifras de 140,2 tok/s frente a 91,2 tok/s en RTX 5070 Ti.
- Tarjeta de evaluacion del modelo base (uniforme 4K): 55,0% (22/40) con LCB 3/10, MATH 3/10, MMLU 9/10 e IFEval 7/10; el autor advierte de que el ruido a 3,5 bpw degrada matematicas y codigo frente a 4,5 bpw.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; la model card menciona un archivo `AGENTS.md` para configuracion previa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local multimodal en GPU de consumo (16 GB): el paquete cabe completo en una RTX 5070 Ti (16 GB GDDR7) con 8.192 tokens de contexto segun la prueba registrada, permitiendo asistencia sobre imagenes y texto sin subir datos a la nube. Es util para flujos con requisitos de privacidad.
- Asistencia sobre documentos largos con contexto extendido: el modelo base admite 262.144 tokens, de modo que se puede cargar un expediente completo y hacer preguntas con un modelo de 12B. Conviene usar 4,5 bpw si el presupuesto de VRAM lo permite (unos 8,6 GiB) para reducir la KLD.
- Inferencia en equipos unificados tipo DGX Spark (GB10): la prueba oficial registrada con 16.384 tokens de contexto reporta 51,3 / 59,9 tok/s y `C12 146,6`, y 1.615 pp/s de prefill, adecuado para prototipos y entornos de desarrollo en escritorio arm64.
- Evaluacion comparativa de cuantizaciones: util como extremo inferior de la escala (3,5 bpw) en estudios de trade-off calidad/velocidad, midiendo KLD frente a BF16 con un presupuesto de 7,48 GiB de pesos.
- Generacion de codigo y matematicas en prototipos: admite tareas de LCB y MATH, aunque el autor avisa de que el ruido de cuantizacion degrada codigo y matematicas a este nivel; sirve para pruebas rapidas, no para produccion con alta exigencia de exactitud.
- Pruebas de decodificacion especulativa: el paquete incorpora un drafter de 4 capas que permite comparar velocidad sin y con decodificacion especulativa (por ejemplo, 140,2 frente a 91,2 tok/s en la RTX 5070 Ti) para ajustar el despliegue del motor Basalt.
- Clasificacion y descripcion de imagenes junto a audio: al aceptar imagen y audio como entrada, puede usarse para tareas de resumen o extraccion sobre contenido multimedia en un solo modelo, siempre que el presupuesto de VRAM lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) para este paquete en la informacion disponible. Los datos que aporta la model card son metricas de degradacion por cuantizacion y de evaluacion interna del modelo base:

| Metrica | Valor en FITQ2 3,5 bpw | Valor de referencia |
|---|---|---|
| Perplejidad (PPL) | 22,5146 | 20,8800 (BF16) |
| KLD medio | 0,3646 | 0,0703 a 4,5 bpw |
| KLD mediano | 0,1779 | no disponible |
| KLD p90 | 0,8523 | no disponible |
| Evaluacion uniforme 4K (base equiprobable) | 55,0% (22/40) | LCB 3/10 · MATH 3/10 · MMLU 9/10 · IFEval 7/10 |

Rendimiento medido en las dos ejecuciones registradas por el autor:

| Dispositivo | Contexto en prueba | Tokens/s (s8) | Notas |
|---|---|---|---|
| RTX 5070 Ti (16 GB GDDR7) | 8.192 | 91,2 / 140,2 | s8; 140,2 con drafter especulativo |
| RTX 5060 Ti (16 GB) | no indicado | 54,9 / 84,4 | s8 |
| DGX Spark GB10 | 16.384 | 51,3 / 59,9 | `C12 146,6`, 1.615 pp/s de prefill |

## Requisitos de hardware

- VRAM estimada para inferencia: 7,48 GiB de pesos (8,03 GB) mas cache de contexto y buffers del motor Basalt. El autor senala que el nivel de 4,5 bpw necesita unos 8,6 GiB de VRAM.
- GPU recomendadas y probadas: NVIDIA GeForce RTX 5070 Ti (16 GB GDDR7, Linux x86_64) y NVIDIA GB10 Grace Blackwell Superchip (128 GB memoria unificada, DGX OS 7 Ubuntu 24.04.4 LTS arm64, kernel 6.17.0-1031-nvidia). Tambien aparece probada una RTX 5060 Ti (16 GB) en la matriz de compatibilidad.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (RTX 5060 Ti, 5070 Ti segun las pruebas del autor). El resto de hardware no aparece en la tabla: se considera no probado, no necesariamente incompatible.
- Opciones de despliegue: motor Basalt nativo (`basalt-fitq2-7096f58500`, https://github.com/abliter8-ai/basalt). El formato `.basalt` es propio del motor; no hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 91,2 / 140,2 tok/s en RTX 5070 Ti; 54,9 / 84,4 tok/s en RTX 5060 Ti; 51,3 / 59,9 tok/s en GB10 con 16.384 de contexto y 1.615 pp/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw-BASALT (este) | 11,96 B (base) | 262.144 | FITQ 2.0 3,5 bpw | 0,3646 | apache-2.0 / enlace a licencia Gemma 4 | HF, motor Basalt |
| Gemma-4-12B-it-FITQ2-4.5bpw | 11,96 B (base) | 262.144 | FITQ 2.0 4,5 bpw | 0,0703 | apache-2.0 | HF, motor Basalt; ~8,6 GiB de VRAM |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96 B (base) | 262.144 | FITQ 2.0 4,5 bpw | 82,5% (metrica del autor) | apache-2.0 | HF, motor Basalt |
| google/gemma-4-12B-it (BF16) | 11,96 B | 262.144 | sin cuantizar (BF16) | referencia (PPL 20,8800) | licencia Gemma 4 de Google | HF |

La comparativa se limita a la familia FITQ 2.0 de Gemma 4 publicada por el mismo autor y al modelo base; no se dispone de datos sobre otros modelos comparables de 12B cuantizados a 3,5 bpw en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad elevada: KLD medio de 0,3646 y PPL de 22,5146 frente a 20,8800 en BF16; el propio autor recomienda 4,5 bpw si hay VRAM (~8,6 GiB) y avisa de que el ruido a 3,5 bpw degrada matematicas y codigo.
- El nivel 3,5 bpw obtiene 55,0% (22/40) en la evaluacion uniforme 4K, con LCB 3/10 y MATH 3/10, lo que lo hace poco adecuado para tareas con exigencia de exactitud en codigo y matematicas.
- Riesgo de alucinacion: no se documenta en la informacion disponible; se aplica el riesgo tipico del modelo base.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Idiomas soportados: no disponibles en la informacion proporcionada; conviene verificar el comportamiento en castellano con pruebas propias.
- Licencia: en Hugging Face figura apache-2.0, pero la model card enlaza a la licencia oficial de Gemma 4 de Google (`https://ai.google.dev/gemma/docs/gemma_4_license`); es un conflicto que hay que resolver antes de cualquier uso comercial.
- Formato propietario `.basalt`: la inferencia pasa por el motor Basalt del autor; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Contexto: aunque el modelo base admite 262.144 tokens, las pruebas registradas se hicieron con 8.192 y 16.384 tokens; el comportamiento a contextos mayores no esta verificado para este paquete.
- Hardware convalidado: solo constan pruebas en RTX 5070 Ti, RTX 5060 Ti y GB10; el resto de plataformas no esta probado segun el autor.
- Antes de desplegar, leer `AGENTS.md` del repositorio, tal como indica la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-12B-it
- Modelo base cuantizado: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Variante 4.5 bpw recomendada por el autor: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4.5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Coleccion FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Archivos de la revision: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT/tree/de751f23173ebf616bd4d1348e92ff0e143c3012
- Archivo de pesos principal: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT/blob/de751f23173ebf616bd4d1348e92ff0e143c3012/Gemma-4-12B-it-FITQ2-3.5bpw-BASALT.basalt
- Licencia oficial de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
