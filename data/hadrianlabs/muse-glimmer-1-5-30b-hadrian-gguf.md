# HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Hadrian-GGUF es la cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por HadrianLabs a partir del modelo base de meta-models/Muse-Glimmer-1.5-30B. El modelo resuelve la necesidad de desplegar un modelo de ~27.850 millones de parametros con capacidades de vision e imagen-texto en hardware de consumo mediante cuantizacion agresiva, manteniendo un rendimiento cercano al de la version de 8 bits, que ocupa 29,6 GB. La portabilidad es el punto diferencial: la cuantizacion IQ3_S reduce el archivo principal a 11,80 GB y la IQ4_XS a 13,50 GB, lo que permite ejecutarlo completamente en una GPU de 16 GB. Segun los datos declarados por el autor, el archivo de 11,8 GB obtiene numeros muy altos en tareas de razonamiento, matematicas, codigo y seguimiento de instrucciones, con un promedio declarado de 88,2% frente al 88,6% de la version de 8 bits. El encanto de este modelo radica en combinar capacidades conversacionales, de codigo y de vision (a traves del archivo mmproj) en un paquete apto para llama.cpp y despliegue local con solo 4 GB de margen en tarjetas de 16 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + imagen-texto); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | ~27.854.794.240 (27,85B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ3_S ("Compact", 11,80 GB / 10,99 GiB), IQ4_XS (13,50 GB / 12,57 GiB), mmproj Q8_0 para vision (2,06 GB / 1,91 GiB) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es Muse-Glimmer-1.5-30B de meta-models, un modelo de aproximadamente 27,85B de parametros orientado a tareas de imagen-texto y conversacion. La informacion disponible no detalla la arquitectura interna (atencion, capas, mecanismo de vision) ni los datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO. HadrianLabs publica las cuantizaciones GGUF y un archivo mmproj (2,06 GB, Q8_0) que actua como proyector visual para dar soporte de vision al modelo; sin el, el modelo es solo de texto. El autor indica que el modelo "piensa antes de responder" mediante el parametro `reasoning_effort` (valores `low`, `medium`, `high`, `xhigh`, por defecto `xhigh`), y advierte de que en llama.cpp el valor `none` no desactiva el razonamiento. Recomienda llama.cpp `b13649` o posterior, probado en Windows con CUDA. Tambien ofrece un drafter opcional DFlash 2 de 1,57 GB para acelerar la generacion entre 1,7 y 1,9 veces segun sus pruebas de decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional multirrol.
- Razonamiento cientifico y de conocimiento amplio.
- Razonamiento matematico (MATH-500 con 96-97% declarado).
- Generacion de codigo (HumanEval, HumanEval+ y MBPP+ declarados).
- Seguimiento de instrucciones (IFEval ~91-92%).
- Vision (imagen-texto) con el archivo mmproj Q8_0; sin el, solo texto. No se ha probado video.
- Modo de razonamiento configurable mediante `reasoning_effort` (`low`/`medium`/`high`/`xhigh`).
- Compatibilidad con endpoints y llama.cpp.
- Soporte de tool calling y agentes: no detallado en la informacion disponible, aunque la etiqueta "conversational" y el formato GGUF son compatibles con llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Aceleracion opcional con drafter DFlash 2 (1,57 GB) para decodificacion especulativa.

## Casos de uso
- Asistente local en GPU de 16 GB: el archivo IQ3_S (11,80 GB) cabe en una tarjeta de 16 GB dejando unos 4 GB libres, adecuado para aplicaciones de escritorio con privacidad de datos.
- Razonamiento cientifico y tecnico: el 82,65% declarado en GPQA Diamond lo hace apto para preguntas complejas de dominio cientifico en entornos de investigacion sin conexion.
- Generacion de codigo en pipelines de CI/CD: 97,56% en HumanEval y 95,12% en HumanEval+ con IQ4_XS; puede generar parches y tests en revision automatizada.
- Tutorizacion de matematicas y resolucion de problemas: 96-97% en MATH-500, util para asistentes educativos con explicaciones paso a paso.
- Atencion al cliente automatizada: conversacion multirrol en local con llama.cpp; sin contexto confirmado, conviene verificar el limite real antes de desplegar.
- Analisis de imagenes y documentos escaneados: combinando el archivo mmproj Q8_0 el modelo procesa imagen-texto para extraer informacion de capturas y fotos.
- Evaluacion de instrucciones complejas: 90,94-91,68% en IFEval para sistemas de agentes que requieren cumplimiento estricto de formatos.
- Prototipado en portatiles con GPU consumer: IQ4_XS (13,50 GB) mas 2 GB de mmproj permite flujos con vision en tarjetas de 24 GB como la RTX 4090.

## Benchmarks y rendimiento
Datos declarados por el autor (temperature=0, seed=42, reasoning_effort=low, hasta 4.096 tokens por respuesta).

| Benchmark | IQ3_S 11.8 GB | IQ4_XS 13.5 GB |
|---|---:|---:|
| GPQA Diamond (n=196) | 82,65% | 80,61% |
| MATH-500 | 96,00% | 97,00% |
| MMLU-Pro (n=700 estratificado) | 81,57% | 81,86% |
| IFEval (prompt-level strict) | 90,94% | 91,68% |
| HumanEval pass@1 | 97,56% | 97,56% |
| HumanEval+ pass@1 | 92,68% | 95,12% |
| MBPP+ pass@1 | 82,01% | 81,48% |

El autor indica un promedio global de 88,2% para el archivo de 11,8 GB frente a 88,6% para la version de 8 bits de 29,6 GB (no especifica el conjunto exacto de pruebas del promedio). Los resultados no estan marcados como verificados por terceros.

## Requisitos de hardware
- VRAM estimada: ~11,80 GB (IQ3_S) o ~13,50 GB (IQ4_XS) para pesos; anadir ~2,06 GB si se activa vision con mmproj Q8_0 y el espacio del contexto KV cache.
- GPU recomendadas: cualquier GPU con >= 16 GB (RTX 4080, RTX 4090, A100/H100 para mayor margen); el autor disena explicitamente el IQ3_S para una tarjeta de 16 GB con ~4 GB libres.
- Cabe en GPU consumer: si en modelos de 16 GB (4070 Ti Super 16 GB, RX 7900 XT con 20 GB, RTX 4090 con 24 GB) usando IQ3_S o IQ4_XS.
- Despliegue: llama.cpp `b13649` o posterior (builds oficiales, probado en Windows con CUDA); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estilo OpenAI; tambien puede usarse vía Ollama con archivos GGUF propios.
- Aceleracion: drafter DFlash 2 (1,57 GB) para decodificacion especulativa; el autor reporta 1,7-1,9x mas rapido en su test pequeno.
- Latencia y throughput exactos: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato |
|---|---|---|---|---|---|
| HadrianLabs Muse-Glimmer 1.5 30B GGUF (este) | ~27,85B | No disponible | 88,2% promedio declarado (IQ3_S); HumanEval 97,56 | Apache-2.0 | GGUF |
| Muse-Glimmer 1.5 30B 8-bit (base) | ~27,85B | No disponible | 88,6% promedio declarado | Apache-2.0 | no disponible |
| Otros modelos de ~30B GGUF con vision | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables directos en la informacion proporcionada; el unico punto de comparacion interno es la version 8-bit de 29,6 GB del mismo modelo.

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor con `verified: false`; no hay verificacion independiente publicada en la informacion disponible.
- Riesgo de alucinacion: no hay evaluacion de alucinacion reportada; al ser un modelo de razonamiento generalista, aplica precaucion y validacion humana en produccion.
- Vision requiere descargar el archivo mmproj Q8_0 (2,06 GB); sin el, el modelo es solo texto. Video no probado.
- `reasoning_effort` por defecto es `xhigh`, lo que incrementa el coste de tokens; en llama.cpp `none` no desactiva el razonamiento, un comportamiento no estandar que puede sorprender.
- Requiere llama.cpp `b13649` o posterior; versiones anteriores pueden no soportar Muse 1.5.
- No se detallan sesgos, cobertura idomática ni longitud de contexto en la informacion disponible; verificar antes de un despliegue productivo multilingue o con contextos extensos.
- La cuantizacion IQ3_S degrada HumanEval+ (92,68%) y MBPP+ frente a IQ4_XS; elegir IQ4_XS si hay margen de VRAM.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base de meta-models.

## Enlaces
- Hugging Face: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF
- Repositorio de evaluacion: https://github.com/hadrian-labs/evals
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card)
