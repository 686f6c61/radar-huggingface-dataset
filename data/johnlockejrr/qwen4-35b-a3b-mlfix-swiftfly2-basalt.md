# johnlockejrr/Qwen4-35B-A3B-MLfix-Swiftfly2-Basalt

## Resumen

Qwen4-35B-A3B-MLfix-Swiftfly2-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) preparado especificamente para el motor de inferencia local Basalt sobre GPU NVIDIA Blackwell (sm_120). Lo publica el usuario johnlockejrr y combina tres piezas: los pesos oficiales de Qwen/Qwen4-35B-A3B con la actualizacion MTP del 7 de diciembre de 2026, el LoRA Multilingual Fix v3.1 de LPFchan aplicado sobre `lm_head`, y el LoRA dense-trunk de Swiftfly 2.0 de Safasfly.

El resultado es un unico fichero autocontenido de 34,4 GB (32,0 GiB) que incluye pesos, tokenizador, protocolo de chat `qwen4`, torre de vision, drafter MTP propio y drafter DFlash 2 de Swiftfly. Su relevancia actual es que permite ejecutar un modelo MoE multimodal de 35B en una sola tarjeta Blackwell de 32 GB (o de 16 GB con expertos en RAM del sistema) con hasta 64 peticiones concurrentes y contexto de hasta 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion y linear-attention) con torre de vision |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`; por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 en expertos, IQ4_NL en tabla n-gram, int8 en proyecciones densas y cabeza de salida, FP8 en filas de hyper-connection, drafter cuantizado |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (fichero unico `Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2.basalt`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE con expertos enrutados y proyecciones de atencion y linear-attention. El empaquetado parte de los pesos BF16 oficiales de Qwen/Qwen4-35B-A3B con la actualizacion MTP del 7 de diciembre de 2026 (tensores `mtp.*` sustituidos por los de Alibaba). Sobre esa base se fusiona el LoRA Multilingual Fix v3.1 (rank 37, alpha 37, solo sobre `lm_head`) y el LoRA dense-trunk de Swiftfly 2.0 (rank 16, alpha 32, 310 modulos en proyecciones de atencion, linear-attention y shared-expert, sin tocar `lm_head`).

La conversion a Basalt sigue el recipe Qwen4: expertos NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8` y `--one-copy`. Incluye dos drafters de decodificacion especulativa: el MTP propio del modelo y el DFlash 2 de Swiftfly, que predice bloques de 8 tokens (7 nuevos por pasada) usando capas objetivo 19, 23, 27, 31 y 35. Los tokens redactados se verifican, de modo que la salida codiciosa es identica con drafting activado o desactivado. El Multilingual Fix es un LoRA training-free que amortigua fugas de chino simplificado, mezcla de alfabetos y deslizamientos de palabras en ingles en mas de 60 idiomas.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`).
- Comprension de imagenes (hasta 16.384 tokens fusionados) y video (12.288 por defecto, configurable hasta 262.144).
- Capacidades multilingues en 18 idiomas declarados, con correccion especifica de fugas entre alfabetos.
- Decodificacion especulativa con MTP y DFlash 2 para acelerar la generacion.
- Soporte de tool calling y function calling mediante el protocolo de chat `qwen4`.
- Razonamiento multi-paso y uso como agente.
- Modo de razonamiento configurable por peticion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos sin truncar y atender hasta 64 peticiones concurrentes en una sola tarjeta.
- Generacion de codigo en produccion: con tool calling y protocolo `qwen4` compatible con APIs de OpenAI y Anthropic, puede integrarse en pipelines de CI/CD para revision, generacion y correccion de codigo.
- Analisis de documentos con imagenes: la torre de vision admite hasta 16.384 tokens fusionados por imagen, adecuado para extraer datos de capturas, diagramas o documentos escaneados.
- Procesamiento de video: con hasta 262.144 tokens de video configurables, sirve para resumen y descripcion de clips en entornos locales.
- Despliegue local en escritorio o servidor pequeno: cabe en una tarjeta Blackwell de 32 GB y, en tarjetas de 16 GB, mantiene los expertos que no caben en RAM del sistema.
- Asistentes multilingues: con 18 idiomas y el Multilingual Fix v3.1, es adecuado para atencion en espanol, ruso, ucraniano, griego, arabe, coreano, japones, etc., reduciendo fugas de chino simplificado.
- Agentes con razonamiento multi-paso: los niveles de esfuerzo (`low`, `high`, `xhigh`) permiten ajustar el coste de razonamiento segun la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los numeros del adaptador Multilingual Fix son ejecuciones emparejadas del autor del adaptador, pero no se incluyen valores concretos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 32,0 GiB para el fichero completo en una tarjeta Blackwell de 32 GB; en tarjetas de 16 GB los expertos que no caben se mantienen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120) de 32 GB o 16 GB. No se declara soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: solo en tarjetas Blackwell; no se indica compatibilidad con otras arquitecturas.
- Opciones de despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se indica soporte de hasta 64 peticiones concurrentes y decodificacion especulativa con MTP y DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLfix-Swiftfly2-Basalt | 35B totales / 3B activos | Hasta 1.048.576 tokens | Apache-2.0 | Hugging Face (Basalt) |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Safasfly/Swiftfly-2.0-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA (rank 37) | No aplica | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Requiere Basalt 0.7.0 o superior y GPU NVIDIA Blackwell (sm_120); no es portable a otros motores de inferencia.
- Basalt no carga adaptadores PEFT en tiempo de ejecucion: los LoRA estan fusionados en el fichero.
- El Multilingual Fix es un LoRA training-free sobre `lm_head`; su eficacia depende de los idiomas y puede suprimir prestamos ingleses legitimos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La cuantizacion NVFP4/int8 puede degradar la calidad frente a los pesos BF16 originales; no se aportan metricas de degradacion.
- El contexto maximo de 1.048.576 tokens no implica calidad equivalente en toda la ventana; no se aportan datos de evaluacion en contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las licencias de los modelos base y adaptadores de origen.
- El drafter DFlash 2 ocupa aproximadamente 754 MB en BF16 con proyecciones Q8_0; su activacion consume VRAM adicional.

## Enlaces

- https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-MLfix-Swiftfly2-Basalt
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/Safasfly/Swiftfly-2.0-Qwen4-35B-A3B
- https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- https://github.com/jesdga95/basalt
- https://lost.plus/qwen4-lora?lang=en
