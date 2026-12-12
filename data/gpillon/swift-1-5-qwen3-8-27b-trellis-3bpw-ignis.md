# gpillon/Swift-1.5-Qwen3.8-27B-trellis-3bpw-ignis

## Resumen

Swift 1.5 (Qwen3.8-27B) es un ajuste fino posterior al entrenamiento (post-training) del modelo Qwen3.8-27B de Qwen, desarrollado por UkisAI. Este repositorio concreto, publicado por gpillon, no contiene los pesos originales en BF16, sino una cuantizacion EXL3 de 3 bits en formato trellis del cuerpo y de la cabeza de salida del modelo, empaquetada especificamente para el servidor de inferencia ignis. El objetivo es hacer viable un modelo de 27.000 millones de parametros en tarjetas graficas de 16 GB de VRAM, un segmento que abarca desde la RTX 5060 Ti 16 GB hasta la RTX 5080, pasando por las RTX 3090, 4090 y las RTX 40 de 16 GB.

La relevancia de esta publicacion reside en la combinacion de tres tecnicas: cuantizacion de 3 bits con trellis (EXL3), decodificacion especulativa mediante un drafter DFlash2 con 7 tokens de borrador y un perfil de despliegue optimizado para cargas de agentes de codificacion (un agente principal y varios subagentes compartiendo la misma GPU). El repositorio ocupa 13,4 GB, lo que confirma que el cuerpo cuantizado mas el resto de componentes (embedding de 8 bits, torre de vision, tokenizer y drafter) caben en el presupuesto de memoria de una tarjeta de 16 GB.

El modelo conserva las capacidades del Qwen3.8-27B subyacente, incluyendo vision y una capa MTP (multi-token prediction), y anade el post-training de UkisAI orientado a conversacion. La licencia no es Apache-2.0: los pesos de UkisAI se distribuyen bajo Swift Open License v1.0, con un umbral de facturacion de un millon de dolares para uso comercial, mientras que las partes derivadas del modelo base Qwen siguen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated DeltaNet, capa MTP y torre de vision (hereda la de Qwen3.8-27B); cuerpo cuantizado en EXL3 trellis de 3 bits |
| Parametros totales | 27.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 253.440 tokens en las mediciones de rendimiento publicadas |
| Tipos de cuantizacion | EXL3 3 bits trellis (cuerpo y cabeza de salida), embedding de 8 bits, resto de componentes en el formato del artefacto NVFP4 original |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License v1.0 (pesos de UkisAI); partes del modelo base Qwen3.8-27B bajo Apache-2.0 |
| Formato de pesos | formato propietario de ignis (no safetensors ni GGUF), 13,4 GB en el repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer que incorpora capas Gated DeltaNet, una torre de vision y una capa MTP (multi-token prediction). Sobre esa base, UkisAI aplico un post-training orientado a conversacion que da lugar a Swift 1.5. El repositorio de gpillon no reentrena el modelo: toma los pesos BF16 de Swift 1.5 y los cuantiza con exllamav3 1.5.3 a 3 bits por matriz en formato trellis, usando los anchos de bits por matriz y los datos de calibracion del quant `SC_3.00bpw_H4` del 27B base.

La innovacion tecnica principal es el empaquetado para ignis: el cuerpo y la cabeza de salida van en EXL3 de 3 bits, mientras que el embedding (8 bits), las normas, los parametros de Gated DeltaNet, el drafter DFlash2 con su cabeza de borrador, la capa MTP, la torre de vision, el tokenizer y la plantilla de chat se copian byte a byte del artefacto NVFP4 de Swift 1.5. La decodificacion especulativa con DFlash2 y 7 tokens de borrador es la que permite alcanzar las cifras de rendimiento publicadas. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset de post-training de UkisAI.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contexto largo (hasta 253.440 tokens medidos).
- Razonamiento y codificacion, heredados del post-training de Swift 1.5 sobre Qwen3.8-27B.
- Vision: incluye la torre de vision del modelo base, por lo que puede procesar imagenes ademas de texto.
- Decodificacion especulativa integrada mediante el drafter DFlash2, que acelera la generacion sin cambiar la salida.
- Capa MTP (multi-token prediction) presente en el artefacto.
- Orientado a cargas de agentes: el servidor ignis esta disenado para un agente principal mas varios subagentes en la misma tarjeta.
- Compatibilidad con la API de OpenAI a traves de ignis (`/v1/models`, peticiones con nombre de modelo).
- No se documenta en la informacion disponible soporte explicito de tool calling ni de function calling.

## Casos de uso

- Agentes de codificacion en una sola GPU de 16 GB: ignis esta perfilado para un agente principal y varios subagentes compartiendo tarjeta, de modo que un flujo de trabajo tipo asistente de programacion puede ejecutarse en una RTX 5060 Ti 16 GB sin recurrir a hardware de centro de datos.
- Asistencia conversacional con contexto largo: con hasta 253.440 tokens de ventana, el modelo puede mantener conversaciones o analisis sobre documentos extensos, historiales de incidencias o bases de codigo completas en una sola sesion.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o formularios escaneados dentro de un pipeline de texto.
- Despliegue local para desarrollo y pruebas: el formato ignis y el perfil `rtx-16gb` permiten levantar un servidor compatible con OpenAI en estaciones de trabajo con RTX 3090, 4090 o RTX 40 de 16 GB, util para prototipar agentes sin coste de API.
- Servicio de inferencia con metricas: ignis incluye Prometheus y reutilizacion de prompts entre peticiones, lo que facilita monitorizar latencia y throughput en un entorno de produccion pequeno.
- Sustitucion de un modelo mayor en tareas de razonamiento y generacion de codigo cuando el presupuesto de VRAM es de 16 GB y se necesita un modelo de 27.000 millones de parametros cuantizado en lugar de uno mas pequeno en precision completa.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar este artefacto EXL3 de 3 bits con el NVFP4 para tarjetas de 32 GB y medir el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican cifras de throughput medidas en una RTX 5090 limitada a un presupuesto de 16 GiB, con dos carriles y DFlash2 con 7 tokens de borrador:

| Contexto | Un carril | Dos carriles (agregado) |
|---|---:|---:|
| 8.192 | 410,7 tok/s | 661,1 tok/s |
| 65.536 | 339,8 tok/s | 490,7 tok/s |
| 253.440 | 228,7 tok/s | 284,4 tok/s |

El autor advierte expresamente que estas cifras no se midieron en una tarjeta de 16 GB.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 13,4 GB, por lo que el modelo esta disenado para caber en tarjetas de 16 GB de VRAM con el perfil `rtx-16gb` de ignis.
- GPU soportadas: RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080 (Blackwell); RTX 3090, RTX 3090 Ti, RTX 4090 y las RTX 40 de 16 GB (Ampere y Ada).
- Cabe en GPU de consumo: si, en las tarjetas de 16 GB indicadas y en las RTX 3090/4090.
- Opciones de despliegue: exclusivamente el servidor ignis (version 0.9.6 o superior en Blackwell, 0.10.0 o superior en RTX 30 y 40). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Distribucion de ignis: `.zip` para Windows, `.tar.gz` para Linux e imagen de contenedor `linux/amd64`.
- Latencia y throughput: ver la tabla de la seccion anterior; las cifras proceden de una RTX 5090 con presupuesto de 16 GiB, no de una tarjeta de 16 GB real.
- Descarga: `ignis-server model download swift-1.5-27b` imprime la licencia, descarga la revision fijada y verifica el SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpillon/Swift-1.5-Qwen3.8-27B-trellis-3bpw-ignis | ~27B | hasta 253.440 tokens | EXL3 3 bits trellis | Swift Open License v1.0 | ignis, GPUs de 16 GB |
| gpillon/Swift-1.5-Qwen3.8-27B-nvfp4-ignis | ~27B | no disponible | NVFP4 | Swift Open License v1.0 | ignis, Blackwell de 32 GB o mas |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | ~27B | no disponible | BF16 | Swift Open License v1.0 | Hugging Face, requiere VRAM muy superior |
| Qwen/Qwen3.8-27B (base original) | ~27B | no disponible | BF16 | Apache-2.0 | Hugging Face, requiere VRAM muy superior |

No se dispone de datos de rendimiento de calidad para comparar estos modelos entre si en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Swift Open License v1.0 no permite uso comercial a organizaciones cuya facturacion bruta, junto con todas las entidades bajo su control, haya alcanzado o superado 1.000.000 USD en el ultimo ejercicio fiscal; ese uso requiere una licencia escrita separada (Swift Enterprise License). Las organizaciones sin animo de lucro calificadas (501(c)(3) o equivalente) estan exentas para uso no comercial o de investigacion.
- La cuantizacion a 3 bits puede degradar la calidad respecto a los pesos BF16 originales; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El modelo solo es ejecutable con ignis; no hay pesos en safetensors ni GGUF, lo que limita la portabilidad a otras herramientas de inferencia.
- Las cifras de throughput publicadas se midieron en una RTX 5090 con presupuesto de 16 GiB, no en una tarjeta de 16 GB, por lo que el rendimiento real en el hardware objetivo puede ser inferior.
- No se documentan los idiomas soportados ni sesgos conocidos del post-training de UkisAI.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos especificos de evaluacion de veracidad.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- La informacion disponible no detalla el soporte de tool calling ni de function calling, algo relevante si se pretende usar el modelo como agente con herramientas externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpillon/Swift-1.5-Qwen3.8-27B-trellis-3bpw-ignis
- Modelo base (post-training de UkisAI): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Artefacto NVFP4 para tarjetas de 32 GB: https://huggingface.co/gpillon/Swift-1.5-Qwen3.8-27B-nvfp4-ignis
- Repositorio de ignis: https://github.com/gpillon/ignis
- Ultima release de ignis: https://github.com/gpillon/ignis/releases/latest
- Guia para agentes de IA: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Documentacion completa en Markdown (llms.txt): https://gpillon.github.io/ignis/llms.txt
- Contacto de UkisAI para licencia enterprise: https://ukisai.com/contact
