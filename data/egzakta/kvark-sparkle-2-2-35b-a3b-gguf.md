# Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.2-35B-A3B-GGUF es la distribucion en formato GGUF del modelo multimodal Kvark-Sparkle-2.2-35B-A3B, publicado por Egzakta bajo licencia Apache 2.0. Se trata de una arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, orientada a agentes de programacion, razonamiento y entrada imagen-texto. La ficha del repositorio la etiqueta como familia "qwen4", aunque no se detalla en la informacion disponible la relacion tecnica concreta con dicha familia.

El paquete incluye cuantizaciones calibradas con matriz de importancia (imatrix) en "Dynamic 3.5", pensadas para llama.cpp, Ollama y LM Studio, y cada archivo GGUF incorpora internamente la cabeza de borrador MTP-3 para decodificacion especulativa. Tambien se distribuye un proyector de vision BF16 para entradas de imagen y borradores DFlash-2 opcionales.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con modalidad multimodal y soporte nativo de agentes en hardware de 32 a 48 GB de VRAM o memoria unificada, manteniendo decodificacion especulativa integrada y una cobertura linguistica que, ademas de ingles, incluye serbio, croata, bosnio, bulgaro, macedonio y esloveno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 65.536 tokens (valor de `-c` en el quickstart de llama.cpp) |
| Tipos de cuantizacion | UD-Q4_K_XL (36,6 GB), UD-Q6_K_XL (52,2 GB), Q8_0 (60,0 GB); proyector de vision BF16 (0,9 GB); borradores DFlash-2 en F16 (0,8 GB) y Q8_0 (0,4 GB) |
| Idiomas soportados | Ingles (en), serbio (sr), croata (hr), bosnio (bs), bulgaro (bg), macedonio (mk), esloveno (sl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); el modelo base se distribuye en BF16, FP8 y MLX 4/6/8 bits |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo es una arquitectura MoE con 35B de parametros totales y 3B activos por token, con capacidades multimodales de tipo imagen-texto. La etiqueta "qwen4" aparece en los metadatos, pero no se especifica en el material proporcionado la arquitectura interna exacta (numero de expertos, capas, tipo de atencion) ni el corpus de entrenamiento, el numero de tokens vistos o si se emplearon tecnicas de RLHF o DPO.

El elemento tecnico mas destacado de esta distribucion es la integracion de la cabeza de borrador MTP-3 dentro de cada archivo GGUF, lo que habilita decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp --spec-draft-n-max 3`. Ademas, segun la model card, el modelo se entreno de forma nativa sobre los contratos de 10 arneses de agentes reales, lo que explica su enfoque a flujos de programacion agente. Tambien existen borradores DFlash-2 opcionales que requieren llama.cpp igual o superior al PR #33695.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable o desactivable mediante la etiqueta think (`--reasoning off` en llama.cpp).
- Entrada multimodal imagen-texto mediante el proyector `mmproj-Kvark-Sparkle-2.2-35B-A3B-BF16.gguf`.
- Agentes de programacion: entrenamiento nativo sobre 10 contratos de arneses de agentes y evaluacion en directo sobre 5 arneses.
- Decodificacion especulativa integrada con MTP-3, con hasta 3 tokens de borrador por paso.
- Soporte multilingue en siete idiomas: ingles y seis lenguas del area balcanica (serbio, croata, bosnio, bulgaro, macedonio y esloveno).
- Compatible con el ecosistema de llama.cpp, Ollama y LM Studio, e integrantes de endpoints compatibles.

## Casos de uso

- Agentes de programacion autonomos: el modelo se entreno sobre contratos reales de arneses de agentes, de modo que puede integrarse en bucles de edicion de codigo, ejecucion de tests y correccion de errores con tool calling en un contexto de hasta 65.536 tokens.
- Asistentes de desarrollo en IDE con entrada visual: gracias al proyector multimodal, puede recibir capturas de interfaz, diagramas o errores de pantalla junto al codigo fuente para diagnosticar problemas.
- Atencion al cliente en lenguas balcanicas: la cobertura de serbio, croata, bosnio, bulgaro, macedonio y esloveno permite desplegar un asistente conversacional multilingue en una unica instancia, con contexto largo para historiales multi-turno.
- Procesamiento de documentacion tecnica con imagenes: extraccion y resumen de informacion de manuales, planos o capturas combinando el modo imagen-texto y la ventana de 64K tokens.
- Despliegue local en estaciones de trabajo: con la cuantizacion UD-Q4_K_XL de 36,6 GB cabe en GPUs de 48 GB o en sistemas con memoria unificada de 32 a 48 GB, lo que permite uso sin conexion con datos sensibles.
- Servidores de inferencia en produccion: la decodificacion especulativa MTP-3 integrada reporta 180 tok/s de media y picos de 217 tok/s con UD-Q4_K_XL, adecuada para servidores con requisitos de latencia estrictos.
- Traduccion y generacion de contenido regional: combinando los idiomas balcanicos soportados con el ingles como idioma principal para tareas de localizacion y redaccion.

## Benchmarks y rendimiento

No se publican cifras de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a la ficha del modelo base, Egzakta/Kvark-Sparkle-2.2-35B-A3B, para obtener los benchmarks completos y la metodologia de evaluacion con juez LLM. El unico dato de rendimiento publicado en esta ficha es el de velocidad de inferencia indicado arriba: 180 tok/s de media y pico de 217 tok/s con UD-Q4_K_XL.

## Requisitos de hardware

- VRAM estimada para inferencia: 36,6 GB con UD-Q4_K_XL, 52,2 GB con UD-Q6_K_XL y 60,0 GB con Q8_0; a estos valores hay que sumar el proyector de vision (0,9 GB) si se usan imagenes y la cache KV (reducible con `-ctk q8_0 -ctv q8_0`).
- GPU recomendadas por cuantizacion: UD-Q4_K_XL para 32 a 48 GB de VRAM o memoria unificada; UD-Q6_K_XL para 64 GB o mas; Q8_0 para 64 a 96 GB o mas.
- Cabe en GPUs de consumo de gama alta? No se indica en la informacion disponible; los tamanos de archivo (36,6 GB como minimo) exceden la VRAM de tarjetas de consumo tipicas, por lo que se requiere memoria unificada o varios aceleradores.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`) y LM Studio; la version FP8 del modelo base esta pensada para vLLM y SGLang.
- Latencia y throughput: se reportan 180 tok/s de media y pico de 217 tok/s con UD-Q4_K_XL usando decodificacion especulativa MTP-3; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Formatos |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.2-35B-A3B-GGUF | 35B / 3B | 65.536 tokens | Imagen-texto | Apache 2.0 | GGUF (tambien BF16, FP8, MLX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (MoE de aproximadamente 35B con 3B activos y modalidad multimodal) con datos verificados para elaborar una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; el alcance linguistico se concentra en ingles y seis lenguas balcanicas, por lo que el rendimiento en otros idiomas (castellano incluido) no esta verificado.
- Riesgo de alucinacion: no se documenta en la ficha; la modalidad multimodal (imagen-texto) requiere validar las respuestas sobre imagenes antes de usarlas en produccion.
- Limitaciones de contexto: la ventana de 65.536 tokens debe gestionarse con cuantizacion de cache KV para no exceder la memoria disponible; las cuantizaciones mas bajas (UD-Q4_K_XL) pueden degradar la precision respecto a Q8_0.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; los checksums estan en `SHA256SUMS`.
- Caveats tecnicos para produccion: los borradores DFlash-2 requieren llama.cpp igual o superior al PR #33695; el proyector de vision es un archivo separado que debe cargarse con `--mmproj`; el repositorio tiene 151,4 GB en total, por lo que conviene descargar solo los archivos necesarios; la etiqueta "qwen4" no viene acompanada de documentacion tecnica en la ficha; la model card indica que el recuento de parametros no esta verificado.
- El modelo se publico recientemente (creado el 2026-12-31) sin descargas ni valoraciones registradas, por lo que no existe evidencia de campo sobre su comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF
- Modelo base (BF16 y benchmarks completos): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B
- Version FP8 (vLLM y SGLang): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-FP8
- MLX 4 bits: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-4bit
- MLX 6 bits: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-6bit
- MLX 8 bits: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit
- Borrador DFlash-2: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-DFlash2
- Metodologia de evaluacion: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B#evaluation-methodology
