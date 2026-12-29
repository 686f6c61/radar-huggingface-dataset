# eliorodr2104/c2si-qwen4-35b-a3b-compiled-m4

## Resumen

C2Si — Qwen4-35B-A3B compiled for Apple Silicon (M4) es un paquete ejecutable nativo para macOS arm64 derivado del modelo Qwen4-35B-A3B (con 35.000 millones de parametros totales y 3.000 millones activos, al ser una arquitectura de mezcla de expertos). Lo publica el usuario eliorodr2104 mediante la herramienta C2Si (checkpoint-to-silicon), que compila y empaqueta el checkpoint en un binario junto con los pesos de expertos transmitidos y los embeddings por capa.

El modelo incorpora el drafter especulativo DFlash2 (incoai/Qwen4-35B-A3B-DFlash2) y soporte de atencion dispersa QSA que permite ventanas de hasta 1.048.576 tokens. Su relevancia actual radica en que ofrece una alternativa a GGUF y safetensors para ejecucion local en Apple Silicon: no es un checkpoint convencional, sino un binario compilado y firmado ad hoc (no notarizado), orientado a equipos con chip M4 o superior y al menos 16 GiB de memoria unificada.

Se trata de un artefacto con 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion y actualizacion del 28 de diciembre de 2026. La ficha se centra en la informacion disponible en la model card y los metadatos del repositorio, que no incluye resultados de benchmarks estandarizados ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con atencion dispersa QSA y decodificacion especulativa DFlash2 integrada |
| Parametros totales | 35.000 millones (segun el identificador Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (segun el identificador A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens con soporte QSA |
| Tipos de cuantizacion | Cuantizacion de precision mixta y pesos de expertos empaquetados (formato propietario C2Si); no se indican niveles concretos |
| Idiomas soportados | No disponible (la model card menciona rendimiento en italiano pero no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario nativo macOS arm64 (`model`), pesos de expertos (`model.experts`) y embeddings por capa (`model.ple`); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre esa base, C2Si introduce tres modificaciones: cuantizacion de precision mixta, empaquetado de expertos y embeddings por capa en ficheros separados (model.experts y model.ple), y compilacion nativa para arm64 de macOS con enlace minimo a macOS 14.4 (SDK 27.3). El paquete tambien integra el drafter especulativo DFlash2 y soporte de atencion dispersa QSA.

No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card solo documenta las modificaciones realizadas por C2Si y detalla el uso de deteccion en tiempo de ejecucion de SME2 (`hw.optional.arm.FEAT_SME2`) para elegir la ruta de calculo; en los chip M2 y M3 el binario haria fallback fuera de las rutas SME, aunque el autor advierte que no los ha probado en hardware fisico. Los M1 quedan fuera de soporte por carecer de I8MM y USDOT.

## Capacidades

- Generacion de texto y razonamiento general, con rendimiento medido en tareas de razonamiento tipo GSM8K.
- Generacion de codigo, con un caso de prueba medido en 31,2 tok/s.
- Manipulacion y generacion de JSON con calidad medida (48,4 tok/s, pico de 50,1).
- Razonamiento matematico de estilo GSM8K (32,3–34,7 tok/s).
- Conversacion en italiano; no se enumeran otros idiomas.
- Contexto muy largo de hasta 1.048.576 tokens gracias a la atencion dispersa QSA.
- Decodificacion especulativa DFlash2 integrada, con mejora del 19 % respecto a ejecutar sin drafts.
- Inferencia en interfaz de terminal (TUI) con prellenado de 136,8 tok/s sobre 8.467 tokens y decodificacion de 26,4 tok/s sobre 700 tokens, en configuracion SME por defecto.
- No se mencionan capacidades de vision, audio ni tool calling o function calling en la documentacion disponible.

## Casos de uso

- Asistente de chat en local en un Mac M4: el paquete se ejecuta con `c2si chat --model ...` y un presupuesto de 9 GiB de RAM, lo que permite conversacion multi-turno sin salir del equipo y sin dependencia de servicios en la nube.
- Generacion de codigo asistida en el propio portatil: con 31,2 tok/s en codigo y soporte de contextos largos, encaja en tareas de autocompletado y explicacion de codigo sobre repositorios extensos.
- Extraccion y estructuracion de informacion en JSON: el modelo alcanza 48,4 tok/s en la prueba de JSON, la categoria mas rapida, lo que lo hace adecuado para pipelines de extraccion de datos estructurados en local.
- Razonamiento matematico y resolucion de problemas tipo GSM8K: con 32,3–34,7 tok/s, permite ejecutar problemas encadenados sin enviar datos a terceros.
- Analisis de documentos muy largos: los 1.048.576 tokens de contexto con QSA facilitan procesar libros completos o transcripciones extensas en una sola pasada.
- Conversacion en italiano y redaccion de prosa: con 23,1 tok/s en italiano y 24,3 tok/s en prosa, sirve para tareas de escritura asistida en esos registros.
- Evaluacion de modelos MoE en Apple Silicon para investigacion: el binario permite medir el impacto de la precision mixta y de DFlash2 en un M4 con 16 GiB, con metodologia y registros publicos en el repositorio C2Si.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K oficial, etc.) en la informacion disponible. La model card solo incluye mediciones internas de throughput en Apple M4 de 16 GiB, que se resumen a continuacion.

| Metrica | Valor |
|---|---|
| Decodificacion media armonica (11 textos, MODEL_PREFILL=neon, 9 GiB, 128 tok, DFlash2 on) | 29,9 tok/s (+19 % frente a 25,1 sin drafts) |
| JSON | 48,4 tok/s (pico 50,1) |
| Copia de texto | 41,5 tok/s |
| Razonamiento GSM8K | 32,3–34,7 tok/s |
| Codigo | 31,2 tok/s |
| Prosa | 24,3 tok/s |
| Italiano | 23,1 tok/s |
| Prellenado TUI en italiano (8.467 tokens, SME por defecto) | 136,8 tok/s |
| Decodificacion TUI en italiano (700 tokens, SME por defecto) | 26,4 tok/s |

## Requisitos de hardware

- Memoria unificada minima recomendada: 16 GiB (medido en un M4 de 16 GiB con un presupuesto de 9 GiB para el modelo).
- Espacio en disco: aproximadamente 25 GiB libres; el paquete completo ocupa entre 24,36 GiB y 26,16 GB.
- Chip recomendado: Apple Silicon M4, M5 o superior; M2 y M3 no probados en hardware fisico, con fallback fuera de las rutas SME2; M1 no soportado por falta de I8MM y USDOT.
- Version de macOS: objetivo de enlace minimo 14.4 con SDK 27.3.
- Despliegue: exclusivamente mediante la herramienta C2Si y su TUI, instalada desde el repositorio checkpoint-to-silicon; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque el formato no es GGUF ni safetensors.
- Latencia y throughput: 29,9 tok/s de media armonica en decodificacion y 136,8 tok/s de prellenado en la configuracion SME por defecto (ver seccion de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento reportado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| C2Si Qwen4-35B-A3B compiled M4 (este) | 35B / 3B | Hasta 1.048.576 tokens (QSA) | 29,9 tok/s decodificacion en M4 16 GiB | Apache 2.0 | Binario macOS arm64 propietario, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | No disponible | Apache 2.0 | Checkpoint Hugging Face; no disponible para macOS nativo sin compilar |
| incoai/Qwen4-35B-A3B-DFlash2 | 35B / 3B | No disponible | No disponible | Apache 2.0 | Checkpoint con drafter DFlash2; usado como componente especulativo |

No hay datos de benchmarks comunes que permitan comparar el rendimiento de estos modelos entre si. La comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta analisis de sesgos.
- Riesgo de alucinacion: no se proporciona evaluacion especifica; como todo modelo generativo, existe riesgo, especialmente en contexto muy largo.
- Idiomas: metadatos de idioma no disponibles; solo se reporta rendimiento en italiano y en las pruebas descritas.
- Contexto: la ventana de 1.048.576 tokens depende del soporte QSA embebido y no se documenta calidad de recuperacion en longitudes extremas.
- Licencia: Apache 2.0 en modelo base y drafter, pero el binario esta firmado ad hoc y no notarizado, lo que puede activar Gatekeeper; se recomienda verificar los SHA-256 antes de retirar la cuarentena con `xattr -d com.apple.quarantine`.
- Hardware: solo M4 o superior recomendado; M1 no soportado; M2 y M3 sin pruebas fisicas. El fallback fuera de SME2 puede degradar el rendimiento.
- Formato propietario: no compatible con herramientas estandar de inferencia; requiere instalar C2Si y Python 3.9 o superior con Apple Command Line Tools.
- Madurez: 0 descargas y 0 likes, publicacion del 28 de diciembre de 2026, sin validacion comunitaria registrada.
- Verificacion de integridad: los ficheros model, model.experts y model.ple suman mas de 24 GiB y deben validarse con los SHA-256 publicados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eliorodr2104/c2si-qwen4-35b-a3b-compiled-m4
- Repositorio C2Si (checkpoint-to-silicon): https://github.com/eliorodr2104/checkpoint-to-silicon
- Documentacion de la TUI: https://github.com/eliorodr2104/checkpoint-to-silicon/blob/main/docs/tui.md
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en los metadatos del repositorio)
- Drafter especulativo: incoai/Qwen4-35B-A3B-DFlash2 (referenciado en los metadatos del repositorio)
