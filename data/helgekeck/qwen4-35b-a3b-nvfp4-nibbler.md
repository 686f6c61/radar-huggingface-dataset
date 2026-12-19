# HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler

## Resumen

HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler es un fichero de pesos auxiliar, no un modelo autocontenido: contiene `dense-nvfp4.safetensors` (764.667.344 bytes, 780 tensores), que cuantiza a 4 bits las capas densas de 16 bits del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4. Ese checkpoint ya almacena los expertos MoE en NVFP4, pero mantiene en 16 bits la atencion, las proyecciones de atencion lineal (GDN) y los expertos compartidos; este fichero lleva esas 150 matrices densas tambien a NVFP4.

El objetivo es de rendimiento en inferencia: al reducir los bytes leidos por token generado, el servidor Nibbler (del mismo autor) acelera la decodificacion en una GPU de portatil limitada por ancho de banda de memoria, en concreto una NVIDIA N1X con compute capability 12.1.

Es relevante como ejemplo de cuantizacion post-entrenamiento agresiva (NVFP4 con escalas E4M3 por bloque de 16 valores y GPTQ con busqueda de escalas ponderada por Hessian) acompanada de una puerta de calidad medible (dNLL sobre conjunto reservado) y de un corpus de calibracion completamente auditado con manifiestos y hashes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE y atencion lineal (GDN); este fichero solo contiene las capas densas cuantizadas del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); este fichero: 780 tensores, 764.667.344 bytes |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (valores E2M1, escalas E4M3 por cada 16 valores, una escala FP32 por matriz); Nibbler ejecuta en 8 bits las matrices que no superan su puerta de calidad |
| Idiomas soportados | no disponible (el corpus de calibracion incluye texto en aleman y chino, ademas de ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`dense-nvfp4.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion estandar, proyecciones de atencion lineal (GDN) y expertos MoE; este repositorio no entrena nada, solo cuantiza. El metodo de cuantizacion consta de dos fases: primero se buscan las escalas E4M3 mediante una busqueda ponderada por Hessian, y despues se aplica GPTQ con orden de activacion estatico sobre bloques naturales fijos de 16 valores, con damping 0.1, en las 150 matrices densas.

Los Hessianos se recogen con el propio forward pass de Nibbler (`tests/gate/w4_calib`) sobre dos mitades de un corpus de calibracion de 1.075.808 tokens y 422 documentos, aplicando el formato de chat de Qwen4 con los tokens especiales analizados. La composicion del corpus es: biblioteca estandar de Python (107.604 tokens, PSF-2.0), temas de pydoc (39.769, PSF-2.0), codigo de Nibbler (91.988, MIT), documentacion de Nibbler (63.964, MIT) y texto generado por el propio modelo (772.483 tokens, a partir de unas 300 prompts: tareas de agente con tool calls, codigo en 10 lenguajes, think-then-code, fragmentos cortos, prosa, aleman y chino). El SHA-256 del fichero es `5c2bc46f42e4836af9ee2988d58f532e0ede9373112c968990c3d8aa89870417` y esta pensado para usarse con RadixArk/Qwen4-35B-A3B-NVFP4 en el commit `7d83fac3c8f038eebf69d6373e332853fb5001a7`.

## Capacidades

- No es un modelo cargable de forma autonoma: solo funciona como fichero auxiliar dentro del servidor Nibbler.
- Hereda las capacidades del modelo base Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- El corpus de calibracion sugiere uso en tareas de agente con tool calls, generacion de codigo en 10 lenguajes, razonamiento previo a la generacion de codigo y prosa multilingue (ingles, aleman, chino).
- Integracion con decodificacion especulativa: Nibbler usa un drafter cuyas propuestas se aceptan con distinta tasa segun el fichero de pesos empleado.
- Pruebas de identidad del servidor: las rutas con batching, cache y drafting producen los mismos tokens que un forward pass simple.

## Casos de uso

- Servidor de inferencia local en GPU de portatil NVIDIA N1X: Nibbler descarga este fichero automaticamente en `models\w4\dense-nvfp4.safetensors` con commit fijado y verificacion SHA-256, y lo usa para reducir el ancho de banda de memoria por token generado.
- Generacion de codigo asistida en C++ y C#: el autor reporta que la generacion de codigo C++ nuevo y las reescrituras mantienen la misma velocidad que con su fichero de referencia, por lo que es adecuado para tareas de edicion de codigo en esos lenguajes.
- Tareas de agente con tool calls en local: el corpus de calibracion incluye 226.414 tokens de tareas de agente con llamadas a herramientas, lo que orienta el ajuste de escalas hacia ese tipo de trafico.
- Despliegue con cuantizacion selectiva: Nibbler aplica 4 bits solo a las matrices que superan su puerta de calidad y ejecuta en 8 bits las demas, util para equilibrar velocidad y fidelidad en produccion.
- Evaluacion de metodos de cuantizacion: los manifiestos `dense-nvfp4.manifest.json` y `calib/corpus.manifest.json` listan cada fichero fuente y los hashes de ambas mitades, lo que permite reproducir y auditar el proceso.
- Investigacion sobre calibracion con datos sinteticos: el 71,8 % del corpus (772.483 de 1.075.808 tokens) es texto generado por el propio modelo, un caso practico para estudiar el impacto de calibracion sintetica en cuantizacion de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad son los de la puerta de Nibbler, que compara las probabilidades de los tokens de salida frente al checkpoint sin este fichero sobre un conjunto reservado no visto en el corpus:

| Metrica | Resultado |
|---|---|
| dNLL en salida forzada [intervalo 90 %] | +0.0046 [-0.0005, +0.0101] (limite +0.005) |
| dNLL en salida libre (cota 95 %) | -0.0032 (+0.0083) |
| Puerta en salida libre | PASS (0,83 % de pasos seguros perdidos) |

Frente a un fichero de referencia del autor generado con el mismo metodo sobre un corpus no publicado, este fichero escribe codigo C# y JavaScript nuevos aproximadamente un 9-10 % mas lento, porque las propuestas del drafter se aceptan con menor frecuencia; en C++ nuevo y reescrituras la velocidad es la misma.

## Requisitos de hardware

- VRAM: Nibbler exige una cuota de memoria de GPU de al menos 32 GiB; el fichero en si ocupa 764.667.344 bytes.
- GPU: NVIDIA N1X con compute capability 12.1, sobre Windows 11 on Arm.
- Memoria del sistema: 128 GB de RAM.
- Controlador: NVIDIA driver 616.41 o posterior.
- Disco: unos 50 GB libres.
- Cabe en GPU de consumo: si, en el caso concreto de la N1X con 32 GiB o mas de cuota de GPU; no hay datos para otras GPU de consumo.
- Opciones de despliegue: exclusivamente el servidor Nibbler (release zip e instalador de Nibbler App); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta la diferencia relativa del 9-10 % en generacion de C# y JavaScript.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler | no aplica (fichero auxiliar de 764,7 MB) | no disponible | NVFP4 en capas densas | Apache 2.0 | Hugging Face, solo con Nibbler |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | NVFP4 en expertos MoE, 16 bits en el resto | no disponible | Hugging Face |
| Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | 16 bits en capas densas | Apache 2.0 (segun el fichero derivado) | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: no puede cargarse con transformers, llama.cpp ni vLLM; solo funciona dentro de Nibbler.
- Plataforma muy restringida: Windows 11 on Arm, GPU NVIDIA N1X, 128 GB de RAM y driver 616.41 o posterior.
- Dependencia de version: debe combinarse con el commit `7d83fac3c8f038eebf69d6373e332853fb5001a7` de RadixArk/Qwen4-35B-A3B-NVFP4.
- El 71,8 % del corpus de calibracion es texto generado por el propio modelo, lo que puede introducir sesgo hacia sus propios patrones de distribucion.
- Penalizacion de velocidad en generacion de codigo C# y JavaScript nuevo (9-10 % mas lento frente al fichero de referencia del autor).
- La puerta de calidad en salida forzada queda en +0.0046 con limite +0.005: el margen es estrecho.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; dependen del modelo base.
- Licencia Apache 2.0, permisiva para uso comercial, con la atribucion de copyright 2026 Alibaba Cloud para los pesos originales.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; proyecto muy reciente (creado el 10 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio Nibbler: https://github.com/HelgeMagnusKeck/Nibbler
- Nibbler App: https://github.com/HelgeMagnusKeck/Nibbler-App
- Releases de Nibbler: https://github.com/HelgeMagnusKeck/Nibbler/releases
