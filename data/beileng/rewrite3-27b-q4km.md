# beileng/rewrite3-27b-q4km

## Resumen
rewrite3-27B Q4_K_M es una cuantizacion GGUF en formato Q4_K_M del modelo rewrite3-27B, afinado por beileng sobre la base Qwen/Qwen3.8-27B para la reescritura de novelas web en chino. Su proposito es transformar textos degradados generados por IA en prosa mas fluida, con estilo autoral y sin copiar literalmente el original, aplicando un bucle guiado por un evaluador externo de calidad (JEVnovel) y una cadena de pensamiento especializada en reescritura.

El modelo activa el mecanismo MTP (multi-token prediction) como decodificacion especulativa, lo que aumenta los tokens por segundo en inferencia local. El repositorio empaqueta los pesos en 17,0 GB (15,8 GiB) y viene acompanado de un backend de codigo abierto (bei-leng/rewrite) que integra la localizacion del texto y la puntuacion JEV por frases.

Es relevante para desarrolladores y creadores que despliegan pipelines de reescritura o humanizacion de texto chino en GPUs de consumo, porque ofrece un punto intermedio entre calidad de reescritura y requisitos de memoria, con versiones alternativas (IQ4_XS, FP8, NVFP4, BF16) para distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3.8-27B con cabezal MTP (multi-token prediction) integrado |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (ejemplo de despliegue con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el proyecto publica tambien BF16, Q8_0, FP8 W8A8, NVFP4 W4A4, IQ4_XS y Q3_K_M |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en los repositorios BF16/FP8/NVFP4) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B, un transformer de 27.320.697.856 parametros, y ha sido afinado por beileng con un enfoque especifico de reescritura: una cadena de pensamiento dedicada a la tarea y un evaluador externo ("JEVnovel", un puntuador de 0.8B entrenado sobre pares de muestras con "sabor IA" y "sabor humano") que guia la seleccion de la salida. Ademas se ha afinado el cabezal MTP previsto en la arquitectura base, lo que permite emplear decodificacion especulativa con el tipo de borrador `draft-mtp` de llama.cpp.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card publica una evaluacion comparativa entre formatos de cuantizacion medidos con el puntuador JEV sobre un conjunto de seis avisos, en la que se indica que Q3_K_M, Q4_K_M e IQ3_XS aun no se habian evaluado en el momento de redactar la ficha.

## Capacidades
- Generacion de texto en chino con especializacion en reescritura de novelas web.
- Reescritura guiada por evaluacion externa (JEVnovel) para reducir marcadores de "estilo IA".
- Cadena de pensamiento especifica de reescritura implementada mediante etiquetas think.
- Control de copia literal: el proyecto fija como restriccion no superar 15 caracteres consecutivos copiados del original.
- Decodificacion especulativa mediante MTP integrado (`--spec-type draft-mtp`), orientada a mejorar tokens por segundo.
- Compatible con el backend bei-leng/rewrite, que aporta localizacion automatica de frases, puntuacion por frases y exposicion de API.
- Integracion con SillyTavern mediante el backend.
- Pipeline de text-generation y uso con transformers y llama.cpp.
- No se declaran capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Humanizacion de capitulos de novela web: el modelo reescribe textos generados por IA reduciendo el "sabor IA" medido con JEVnovel, usando la cadena de pensamiento de reescritura para mantener coherencia narrativa.
- Integracion en un editor web de novelas: mediante el backend bei-leng/rewrite, el modelo se expone como servicio y permite reescribir una seccion seleccionada desde el navegador.
- Integracion con SillyTavern: el backend permite conectar el modelo como proveedor de reescritura para flujos de escritura asistida.
- Servicio API multiusuario en local: el binario llama-server ofrece un endpoint compatible con OpenAI y sirve peticiones de reescritura con contexto de hasta 16.384 tokens.
- Automatizacion de limpieza de manuscritos: el backend aplica `locate` para localizar la seccion objetivo y JEVnovel para puntuar frases, de modo que el pipeline puede reescribir solo los fragmentos con mayor probabilidad de ser "IA".
- Estandarizacion de estilo en un equipo editorial: usando el mismo prompt de sistema del modelo, varios redactores obtienen salidas consistentes en registro y longitud.
- Evaluacion comparativa de cuantizaciones: el modelo Q4_K_M sirve para medir el impacto de la cuantizacion en la calidad de reescritura frente a IQ4_XS, FP8 y NVFP4.

## Benchmarks y rendimiento
Los datos disponibles corresponden solo a la evaluacion interna del proyecto con el puntuador JEVnovel (promedio de seis avisos, KV en bf16, incluyendo cadena de pensamiento y texto final en el tiempo):

| Formato | JEV medio (↓) | Desvio del original (↑) | Copia consecutiva maxima (caracteres, ↓) | Copia total (↓) | Longitud del texto | Muestras demasiado largas | Tiempo medio |
|---|--:|--:|--:|--:|--:|--:|--:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card indica que Q4_K_M (el formato de este repositorio) aun no habia sido evaluado con ese conjunto cuando se redacto.

## Requisitos de hardware
- Pesos Q4_K_M: 17,0 GB (15,8 GiB); el proyecto indica que no cabe en GPUs de 16 GB y recomienda IQ4_XS para esa clase de tarjetas.
- Con contexto de 16.384 tokens se necesita margen adicional para la cache KV; la model card usa KV en bf16 en sus comparativas.
- GPU recomendadas: 24 GB o mas para Q4_K_M con contexto largo; alternativas IQ4_XS (14,4 GB) y Q3_K_M (13,7 GB) para GPUs de 16 GB.
- Para despliegue de mayor rendimiento, el proyecto recomienda FP8 (35,9 GB) como peso principal; NVFP4 (19,7 GB) requiere Blackwell.
- Despliegue: llama.cpp (nightly b12374 o superior) con `--spec-type draft-mtp --spec-draft-n-max 3`; vLLM para los repositorios BF16, FP8 y NVFP4.
- Ese mismo ejemplo arranca con `-c 16384 --n-gpu-layers 99`.
- Rendimiento medido en sus propias pruebas: 41 s de media por muestra con IQ4_XS, 43 s con NVFP4 y 71 s con FP8 (incluye cadena de pensamiento y texto). No se proporcionan TPS absolutos.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La comparativa disponible es interna entre cuantizaciones del mismo modelo:

| Version | Formato | Tamano de pesos | Licencia | Observaciones |
|---|---|--:|---|---|
| Rewrite3-27B BF16 | Safetensors | 54,7 GB | Apache 2.0 | Referencia de calidad; sin evaluar con el conjunto JEV |
| Rewrite3-27B FP8 | W8A8 | 35,9 GB | Apache 2.0 | Mejor JEV medio (0,0966) y menor copia total; 71 s de media |
| Rewrite3-27B IQ4_XS | GGUF | 14,4 GB | Apache 2.0 | Mas rapido (41 s), JEV 0,0982; apto para GPUs de 16 GB |
| Rewrite3-27B NVFP4 | W4A4 | 19,7 GB | Apache 2.0 | Requiere Blackwell; JEV 0,1016 |
| Rewrite3-27B Q4_K_M (este) | GGUF | 17,0 GB | Apache 2.0 | Sin evaluar en el conjunto JEV |

## Limitaciones y advertencias
- Modelo especializado exclusivamente en chino (zh); no se declara soporte multilingue.
- Es un modelo de reescritura, no un asistente general; su uso fuera de esa tarea no esta documentado.
- Riesgo de "inflar" texto: la model card advierte de casos en los que la salida es mas larga que la entrada (3/6 muestras en la evaluacion de FP8), por lo que las restricciones de longitud deben fijarse explicitamente en el prompt.
- La evaluacion interna se apoya en un puntuador propio (JEVnovel) sobre solo seis avisos, lo que no sustituye a un benchmark estandar.
- Los numeros de calidad para Q4_K_M no estan publicados; si se requiere calidad medida, usarse IQ4_XS, FP8 o NVFP4.
- Cada version del modelo necesita el prompt de sistema que le corresponde; usar un prompt incorrecto degrada la reescritura.
- El modelo hereda las caracteristicas y sesgos de Qwen/Qwen3.8-27B, no analizados en la documentacion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Restriccion operativa: el proyecto exige no copiar mas de 15 caracteres consecutivos del original; verificar el cumplimiento en produccion mediante los mecanismos de `locate` y puntuacion.
- Version de llama.cpp: el ejemplo requiere nightly b12374 o superior para el soporte de MTP.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-27b-q4km
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version BF16: https://huggingface.co/beileng/rewrite3-27b-bf16
- Version Q8_0: https://huggingface.co/beileng/rewrite3-27b-q8_0
- Version FP8: https://huggingface.co/beileng/rewrite3-27b-fp8
- Version NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Version IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Version Q3_K_M: https://huggingface.co/beileng/rewrite3-27b-q3km
- ModelScope (BF16): https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- ModelScope (Q8_0): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q8_0
- ModelScope (FP8): https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
- ModelScope (NVFP4): https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- ModelScope (IQ4_XS): https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
- ModelScope (Q4_K_M): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
