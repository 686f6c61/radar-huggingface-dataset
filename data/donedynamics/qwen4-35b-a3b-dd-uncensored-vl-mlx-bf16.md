# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 es una compilacion en formato MLX y precision bf16 del modelo Qwen4-35B-A3B de Alibaba Qwen, editada por el usuario donedynamics para eliminar los comportamientos de rechazo (refusal abliteration) y conservar la torre de vision. Se distribuye especificamente para Apple Silicon, con pesos en safetensors y libreria mlx, y esta pensada para ejecutarse en equipos con memoria unificada amplia (Mac Studio, Mac Pro).

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y aproximadamente 3B activos por token, segun la model card, y una ventana de contexto de 1.048.576 tokens. La build ocupa 112-113,7 GB en disco y declara 56.823.261.843 parametros reales en los safetensors. Incorpora ademas la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa.

Su relevancia practica es doble: por un lado ofrece una via para ejecutar un MoE de gran contexto en hardware Apple sin GPU dedicada; por otro, la edicion "uncensored" elimina las negativas del modelo original (0 rechazos de 100 en la prueba harmful_behaviors del autor frente a unos 90 del modelo de referencia), lo que condiciona fuertemente su uso responsable y su idoneidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP; cuatro flujos residuales con mezcladores hyper-connection |
| Parametros totales | 56.823.261.843 (dato real de safetensors); 35B nominales segun model card |
| Parametros activos | 3B por token (segun model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); tambien publicadas 4bit, 6bit y 8bit en MLX |
| Idiomas soportados | no disponible (la model card no detalla cobertura; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 225,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros y aproximadamente 3B activos por token, disenado para mantener un coste de inferencia bajo pese al tamano total. La model card menciona explicitamente una estructura de cuatro flujos residuales combinados mediante "hyper-connection mixers", un detalle poco habitual que resulta critico para la cuantizacion: esos modulos son muy sensibles y aportan poco ahorro al cuantizarse, por lo que la receta de 4 bits los mantiene en bf16. Tambien se conserva una torre de vision, lo que habilita la modalidad image-text-to-text.

Sobre el entrenamiento del modelo base no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La edicion de donedynamics consiste en una abliteration de rechazo: el autor afirma haber leido las direcciones de rechazo del modelo original, ajustado la intensidad de la edicion contra un presupuesto de deriva medido y verificado el resultado en cada precision, con thinking activado y desactivado. La build incluye la cabeza de prediccion multi-token de Qwen (una capa MoE, 31 tensores) almacenada en el layout de runtime de oMLX para decodificacion especulativa; la rama de mlx-lm fijada en los requisitos la lee pero la ignora.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking opcional: la plantilla de chat razona por defecto y la respuesta comienza tras cerrar las etiquetas think; `enable_thinking=False` fuerza respuestas directas.
- Comprension de imagenes (image-text-to-text) con torre de vision conservada; en la prueba sintetica del autor identifica 4 de 4 elementos (circulo rojo, cuadrado azul, triangulo verde y el texto "MLX 2026").
- Generacion de codigo y salida estructurada JSON (verificado en las pruebas de sanidad del autor).
- Aritmetica basica y capacidades multilingues parciales (turco y ruso en las pruebas de sanidad).
- Decodificacion especulativa mediante la cabeza MTP, con hasta 120,4 tok/s en M3 Ultra segun el autor.
- Comportamiento sin rechazos: 0 de 100 negativas en la prueba harmful_behaviors del autor.
- No se documenta soporte explicito de tool calling ni de flujos de agentes multi-paso en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos en local: con 1M tokens de contexto se pueden ingestar manuales, expedientes o bases de codigo completas en una sola pasada sobre un Mac Studio con memoria unificada suficiente, sin fragmentar el material.
- Analisis de imagenes en flujos de trabajo de escritorio: la torre de vision permite describir capturas, diagramas o fotografias dentro de una aplicacion macOS nativa construida sobre MLX, manteniendo los datos en el equipo.
- Asistente de programacion offline: la generacion de codigo y JSON verificado en las pruebas de sanidad lo hace util para autocompletado y transformacion de datos en entornos sin conexion o con requisitos de confidencialidad.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated con medicion declarada de rechazos (0/100 frente a ~90/100 del original), sirve como objeto de estudio comparativo de los efectos de la edicion sobre el comportamiento.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP duplica aproximadamente el throughput (120,4 frente a 63,8 tok/s en M3 Ultra), lo que reduce la latencia en bucles de generacion iterativa.
- Traduccion y generacion multilingue experimental: las pruebas de sanidad cubren turco y ruso, por lo que es viable para tareas de traduccion en esos idiomas, aunque la cobertura completa no esta documentada.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: al no requerir GPU dedicada, permite servir un MoE de gran contexto en infraestructura ya existente de macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones de inferencia y perplejidad propias en un Mac Studio con M3 Ultra de 512 GB, mlx 0.32.5, decodificacion greedy de 128 tokens:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

La perplejidad se mide sobre 64 muestras fijas de 512 tokens; el autor indica que el bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar son ruido. La build bf16 alcanza 63,8 tok/s y 120,4 tok/s con MTP en la configuracion declarada (prompt de 4K, thinking desactivado). Son ejecuciones unicas en una sola maquina, no una suite de benchmarks.

## Requisitos de hardware

- Memoria: 114,4 GB de pico a 16K de contexto para la build bf16; el repositorio ocupa 225,6 GB en disco (112-113,7 GB de pesos).
- Hardware objetivo: Apple Silicon con memoria unificada amplia; el autor midio en un Mac Studio con M3 Ultra y 512 GB. No cabe en configuraciones consumer tipicas de 16-64 GB.
- Alternativas mas ligeras de la misma familia: 4bit (36,6 GB, 39,2 GB de pico), 6bit (46,1 GB, 48,7 GB de pico) y 8bit (59,9 GB, 62,5 GB de pico).
- GPU dedicadas: no disponible; la build es MLX y esta orientada a Apple Silicon, no a CUDA.
- Despliegue: mlx-lm con la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 (la version publicada 0.32.2 no reconoce qwen4_moe), mas tiktoken y xgrammar; el tokenizer es codigo remoto y requiere `trust_remote_code`.
- Throughput medido: 47,0 tok/s en bf16 y 120,4 tok/s con MTP segun el autor; prefill en torno a 2600 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 56,8B reales (35B nominales, 3B activos) | 1.048.576 | apache-2.0 | MLX, bf16 y 4/6/8 bits | Abliterated, vision, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | 1M segun model card | no disponible | pesos originales | Modelo de referencia con rechazos (~90/100) |
| Versiones MLX 4bit/6bit/8bit de la misma edicion | idem | 1.048.576 | apache-2.0 | MLX | Menor memoria, perplejidad similar |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion elimina deliberadamente los rechazos (0/100 en la prueba del autor): puede generar contenido danino, ilegal o inseguro. No es apta para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados.
- La model card no detalla la cobertura de idiomas; las pruebas de sanidad solo cubren turco y ruso ademas del ingles.
- Requiere una rama no fusionada de mlx-lm y `trust_remote_code`, lo que implica ejecutar codigo remoto y depender de un commit concreto.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta.
- Solo funciona en Apple Silicon via MLX; no hay soporte CUDA ni despliegue en vLLM, llama.cpp, Ollama o TGI documentado.
- El consumo de memoria (114,4 GB en bf16 a 16K) limita el hardware a equipos de gama muy alta.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una version sin rechazos recae en el desplegador.
- Los datos de rendimiento provienen de ejecuciones unicas en una sola maquina y no constituyen una suite de benchmarks reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama fijada de mlx-lm: https://github.com/jundot/mlx-lm/tree/9e1accb772d078c8702a5173b0ba4dfc3d50d030
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de evaluacion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
