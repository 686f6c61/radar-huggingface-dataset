# mlboydaisuke/Nemotron-Labs-Dory2.0-4B-DFlash2

## Resumen

Nemotron-Labs-Dory2.0-4B-DFlash2 es un modelo borrador (draft model) de 333.677.312 parametros publicado por el usuario mlboydaisuke, disenado para acelerar la inferencia de NVIDIA Nemotron Labs Dory 2.0 4B (NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) mediante decodificacion especulativa DFlash2 sobre LiteRT-LM en dispositivos iPhone. No es un modelo conversacional autonomo: propone tokens candidatos que Dory verifica en bloque y decide, de modo que la salida final la sigue determinando el modelo base.

La relevancia practica es el rendimiento en dispositivo: en 14 tareas en ingles sobre un iPhone 18 Pro con LiteRT-LM 0.21.0 y backend GPU, el paquete empaquetado con el borrador escribe entre 1,31 y 1,65 veces mas rapido que el mismo Dory en 4 bits sin borrador, segun se use muestreo recomendado por NVIDIA o decodificacion voraz. El autor documenta tambien los casos donde no compensa (prosa con muestreo de NVIDIA, varios idiomas y Android).

El repositorio combina pesos safetensors en BF16 junto con el artefacto listo para ejecutar `Dory2.0-4B-with-drafts.litertlm` (2,37 GB) y scripts de descarga y ejecucion. La licencia es OpenMDW 1.1 y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa DFlash2, tag de arquitectura qwen3, libreria litert-lm |
| Parametros totales | 333.677.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | artefacto distribuido en 4 bits; pesos publicados en BF16 (safetensors) |
| Idiomas soportados | en |
| Licencia | OpenMDW 1.1 (campo license: other / license_name: openmdw-1.1) |
| Formato de pesos | safetensors, litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash2 que se empareja con NVIDIA Nemotron Labs Dory 2.0 4B. En este esquema el borrador genera propuestas de varios tokens consecutivos y el modelo base las valida en un solo paso; el modelo base mantiene la autoridad sobre cada token emitido, por lo que el borrador solo afecta a la velocidad y a redondeos numericos, no a la distribucion objetivo. Los metadatos del Hub etiquetan el modelo con la arquitectura qwen3 y el autor lo enlaza a un articulo arXiv (2602.06036).

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Al ser un modelo base ajustado a partir de nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, la fina puesta a punto se orienta a la tarea de proponer continuaciones en lugar de generar respuestas completas.

## Capacidades

- Borrador de tokens para decodificacion especulativa sobre Dory 2.0 4B, reduciendo el coste por token en hardware de movil.
- Soporte de los modos de decodificacion `adaptive` y `on`, y desactivacion global (`--speculative-decoding off` o `mode: .off` en Swift).
- Texto generado en ingles, con ganancia documentada tambien en chino.
- El paquete `Dory2.0-4B-with-drafts.litertlm` ejecuta tareas de codigo, matematicas, edicion de codigo, llamadas a herramientas (tool calls), respuestas, extraccion y prosa mediante el modelo base.
- No es un modelo de chat independiente: no debe usarse sin el modelo base emparejado.

## Casos de uso

- Inferencia en iPhone con baja latencia: integracion mediante el paquete LiteRT-LM 0.21.0 y el codigo Swift de la guia de Google AI Edge, donde el borrador aporta hasta 1,65x en la generacion sin incluir el tiempo hasta el primer token.
- Tareas matematicas en dispositivo: con decodificacion voraz la ganancia medida es de 1,98x; sirve para resolver ejercicios aritmeticos locales con respuestas de hasta 160 tokens.
- Edicion y generacion de codigo en apps moviles: 1,96x en edicion de codigo y 1,75x en generacion de codigo con voraz, util en asistentes de programacion sin conexion.
- Extraccion estructurada de datos con respuestas cortas: 1,51x en tareas de extraccion con voraz, adecuado para extraer campos de documentos en el telefono.
- Respuestas cortas en ingles (preguntas y respuestas): 1,67x con voraz y 1,32x con el muestreo recomendado, idoneo para un asistente conversacional breve.
- Orquestacion de tool calls: 1,80x con voraz cuando no se cuenta la espera hasta el primer token; el autor advierte que en Android esa espera reduce el beneficio a 0,83x, por lo que en Android es preferible un archivo sin borrador.
- Evaluacion de configuraciones de despliegue en Mac: el autor recomienda cronometrar los propios prompts con `adaptive` frente a un archivo sin borrador antes de elegir, ya que no hay mediciones en Mac.

## Benchmarks y rendimiento

Rendimiento relativo del archivo final (Dory en 4 bits con borrador, modo `adaptive`) frente al mismo Dory en 4 bits sin borrador, en iPhone 18 Pro (iOS 27.2, LiteRT-LM 0.21.0, GPU), 14 tareas en ingles, sin modo de pensamiento y respuestas de hasta 160 tokens (256 con el muestreo de NVIDIA). Los factores no incluyen la espera hasta la primera palabra salvo en la columna indicada.

| Tarea | Palabra mas probable | Palabra mas probable, incluyendo espera primera palabra | Muestreo NVIDIA (peor de tres pasadas) |
|---|---|---|---|
| Todas (14 tareas) | 1,65 | 1,49 | 1,31 |
| Matematicas | 1,98 | 1,84 | 1,56 |
| Edicion de codigo | 1,96 | 1,74 | 1,46 |
| Llamadas a herramientas | 1,80 | 1,37 | 1,69 |
| Codigo | 1,75 | 1,62 | 1,19 |
| Respuestas | 1,67 | 1,53 | 1,47 |
| Extraccion | 1,51 | 1,16 | 1,49 |
| Prosa | 1,19 | 1,16 | 0,96 |

Con muestreo de NVIDIA (temperatura 1.0, top-p 0.95) el factor global fue 1,31, 1,41 y 1,44 en tres pasadas. Con respuestas largas de hasta 1.024 tokens y decodificacion voraz, la ganancia cayo de 1,52x (telefono frio) a 1,30x en la pasada siguiente.

Precision: sobre las 1.319 preguntas de GSM8K, el archivo con borrador acerto 1.217 y sin borrador 1.212 (iPhone 18 Pro, fp16, `adaptive`, voraz, sin pensamiento, respuestas limitadas a 1.024 tokens). La redaccion difirio en 702 de las 1.319 respuestas por redondeos de fp16 al validar varios tokens a la vez.

No hay resultados de benchmarks tipo MMLU, HumanEval o HumanEval pass@1 en la informacion disponible; el autor solo reporta GSM8K y factores de velocidad.

## Requisitos de hardware

- Tamano del repositorio: 3,0 GB; artefacto ejecutable `Dory2.0-4B-with-drafts.litertlm` de 2,37 GB en 4 bits.
- VRAM: no disponible como cifra de VRAM de GPU de escritorio; el objetivo son GPU de movil. El tiempo de ejecucion probado es LiteRT-LM 0.21.0 con backend `--backend gpu`.
- Equipos medidos: iPhone 18 Pro (iOS 27.2) y Samsung Galaxy S26 (Android). En Mac no se han cronometrado estos pesos.
- Comprobacion en computadora con GPU: el autor indica que el comando `uvx litert-lm@0.21.0 run Dory2.0-4B-with-drafts.litertlm --backend gpu --speculative-decoding adaptive` sirve para verificar que responde, pero la medicion de velocidad es solo movil.
- Despliegue: LiteRT-LM 0.21.0 (CLI con `uvx` y SDK Swift `LiteRTLM` mediante el paquete `https://github.com/google-ai-edge/LiteRT-LM`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el factor de 1,65x con voraz baja a 1,49x al incluir la espera hasta la primera palabra en iPhone; en Galaxy S26 el factor global de las 14 tareas es 1,18x con `adaptive`, 1,13x incluyendo esa espera.
- Dependencias documentadas: `uv`, `huggingface-hub==2.8.0` y `litert-lm@0.21.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Dory2.0-4B-DFlash2 (este) | 333.677.312 | no disponible | 1,31-1,65x sobre Dory 2.0 4B en iPhone 18 Pro | OpenMDW 1.1 | Hugging Face, LiteRT-LM 0.21.0 |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (modelo base) | no disponible | no disponible | referencia (1,0x) | no disponible en la informacion | Hugging Face, 4 bits listo via fast.py |
| litert-community/NVIDIA-Nemotron-Labs-Dory2.0-4B | no disponible | no disponible | sin borrador; 0,93x en iPhone cuando el borrador esta desactivado dentro del archivo empaquetado | no disponible en la informacion | Hugging Face, LiteRT-LM |
| Otros borradores de decodificacion especulativa compatibles con Dory 2.0 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles declarado; el borrador rinde peor en japones, espanol, frances y aleman (0,84-0,87x) y en coreano con el muestreo de NVIDIA (0,92x); en arabe 0,99x y en chino 1,11-1,13x.
- Prosa con el muestreo de NVIDIA: entre 0,96 y 1,01x en tres pasadas, es decir, sin ganancia.
- En Android (Galaxy S26) y con decodificacion voraz, prosa 0,90x y preguntas en los ocho idiomas 0,81x; las 14 tareas en ingles si ganan (1,18x `adaptive`, 1,26x `on`).
- El borrador se activa o desactiva al cargar el modelo, no por peticion individual.
- Con el borrador desactivado dentro del archivo empaquetado, el rendimiento cae a 0,93x en iPhone y 0,91x en Galaxy S26 frente a un archivo sin borrador: conviene usar el archivo sin borrador para cargas de prosa o multilingues.
- Diferencia de salida: el borrador cambia la redaccion de las respuestas (702 de 1.319 en GSM8K), por lo que no es intercambiable byte a byte con la generacion sin borrador.
- Validado unicamente con LiteRT-LM 0.21.0; no hay datos de otros tiempos de ejecucion ni versiones.
- No es un modelo autonomo: sin el modelo base emparejado no genera respuestas utiles.
- Riesgo de alucinacion: no documentado en la informacion disponible; depende del modelo base Dory 2.0 4B.
- Licencia OpenMDW 1.1: deben revisarse las condiciones de uso comercial y redistribucion en el enlace oficial antes de integrarlo en producto.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta: es un publicado reciente, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Nemotron-Labs-Dory2.0-4B-DFlash2
- Modelo base Dory 2.0 4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Version sin borrador en litert-community: https://huggingface.co/litert-community/NVIDIA-Nemotron-Labs-Dory2.0-4B
- Articulo arXiv citado en los tags: https://arxiv.org/abs/2602.06036
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Guia Swift de LiteRT-LM: https://ai.google.dev/edge/litert-lm/swift
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Documentacion de uv: https://docs.astral.sh/uv/
