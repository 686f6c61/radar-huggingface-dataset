# Hamidasiblog/Muse-Glimmer-1.5-30B-INT4-MLX-fp16

## Resumen

Muse-Glimmer-1.5-30B-INT4-MLX-fp16 es un repack del checkpoint oficial cuantizado en INT4 de Muse Glimmer 1.5 30B publicado por Meta (meta-models/Muse-Glimmer-1.5-30B-INT4), convertido al formato MLX affine 4-bit (grupo de 64) para su ejecucion en Apple Silicon a traves del runtime Splash. El autor del repack es Hamidasiblog, y la operacion realizada es exclusivamente de conversion de formato: no hay reentrenamiento ni recuantizacion, y cada codigo de 4 bits se conserva bit a bit respecto al original de Meta.

La diferencia tecnica clave frente a repacks anteriores es que las escalas y sesgos se mantienen en float16 (el dtype original de Meta) en lugar de convertirse a bfloat16, y el resto de tensores no cuantizados tambien pasan de bfloat16 a float16. Segun las mediciones del autor, esto reduce el error medio de reconstruccion frente a los pesos FP32 descompuestos por Meta de un rango aproximado de 0,4-0,9 % a 0,05-0,08 %, y mejora la tasa de aceptacion del drafter de decodificacion especulativa, con un incremento de velocidad en decodificacion en un Apple M2 Max de 30 nucleos de GPU.

El modelo esta pensado para inferencia local en Mac con chip de Apple, con soporte de decodificacion especulativa mediante el drafter BF16 DFlash-2 de Meta y un modo `--language-only` que desactiva la parte de vision. La licencia es Apache-2.0, con la politica de uso adicional de Meta sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repack no documenta la arquitectura interna; el nombre del modelo indica 30B y el checkpoint base es de Meta) |
| Parametros totales | no disponible (el ID indica 30B; el recuento de parametros de la ficha de Hugging Face figura como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; en las mediciones del autor se uso una ventana de 8K tokens |
| Tipos de cuantizacion | 4-bit affine MLX con grupo de 64, escalas y sesgos en float16; tensores no cuantizados en float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, mas la politica de uso de Meta (USAGE_POLICY.md, sin cambios) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: la model card del repack no describe si Muse Glimmer 1.5 30B emplea un transformer denso, una arquitectura MoE o un diseno hibrido. Lo que si se documenta es el proceso de cuantizacion del checkpoint original: Meta publico un checkpoint INT4 entrenado con QAD (quantization-aware distillation, segun la nomenclatura del autor), y este repositorio lo repackea a MLX affine 4-bit sin recuantizar, preservando los codigos de 4 bits y manteniendo escalas y sesgos en float16.

El unico procesamiento aplicado es la conversion de formato y de dtype de los tensores no cuantizados (bfloat16 a float16). El script `convert_glimmer15_mlx.py` incluido en el repositorio es una modificacion del conversor de seudonym, con los cambios listados al inicio del archivo, y admite verificacion con `--verify`. El modelo soporta decodificacion especulativa con el drafter BF16 DFlash-2 de Meta, lo que el autor mide como principal fuente de ganancia de rendimiento.

## Capacidades

- Generacion de texto en modo solo lenguaje (`--language-only`), que es el modo en el que se realizaron todas las mediciones publicadas.
- Decodificacion especulativa con el drafter BF16 DFlash-2 de Meta, con tasas de aceptacion medidas de 0,39-0,44.
- Capacidad multimodal (vision) presente en el modelo base, aunque el autor indica explicitamente que no la probo.
- Soporte de niveles de esfuerzo de razonamiento (`effort medium` en las pruebas documentadas).
- Ejecucion local en Apple Silicon mediante el runtime Splash 1.9.0, sin necesidad de renombrar tensores.
- Compatibilidad con la rama de port M1/M2 de Splash (PR 192 de paperniuk, no fusionada a fecha 2026-12-21).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con chip de Apple: el repack esta disenado para cargarse directamente en Splash 1.9.0 en Apple Silicon, con un limite de memoria de 21 GB documentado en las pruebas, lo que permite ejecutar un modelo de 30B cuantizado en equipos con 32 GB de memoria unificada.
- Asistentes de codigo y texto en portatiles de gama alta: con 41-46 tok/s de decodificacion en un M2 Max de 30 nucleos de GPU, el modelo es viable para generacion interactiva de codigo y texto en local sin depender de la nube.
- Procesamiento de prompts largos en local: con prefill de aproximadamente 247 tok/s y una ventana de 8K tokens usada en las mediciones, es adecuado para resumir o analizar documentos de varios miles de tokens en una sola pasada.
- Pipelines de decodificacion especulativa: al mejorar la tasa de aceptacion del drafter DFlash-2 (0,39-0,44 frente a 0,33-0,40 del repack con escalas BF16), sirve como base para experimentos de aceleracion de inferencia en MLX.
- Evaluacion y comparacion de formatos de cuantizacion: el repositorio incluye el conversor y datos de error de reconstruccion (0,05-0,08 % frente a FP32), lo que lo convierte en una referencia practica para medir el impacto de mantener escalas en FP16 frente a BF16.
- Despliegue de servidor local con `splash serve`: el comando documentado levanta un servidor de inferencia local con el modelo, util para integrar el modelo en herramientas de desarrollo en una red local.
- Experimentacion con el modo multimodal del modelo base: aunque no fue probado por el autor, el checkpoint base incluye vision, por lo que puede usarse como punto de partida para pruebas de entrada de imagen en Apple Silicon.

## Benchmarks y rendimiento

Las unicas mediciones publicadas son del autor, en un Apple M2 Max de 30 nucleos de GPU con 32 GB de memoria, usando Splash PR 192, un prompt de 5K tokens, effort medium, `--language-only`, limite de memoria de 21 GB, contexto de 8K y el drafter BF16 DFlash-2 de Meta, con tres ejecuciones por configuracion en la misma sesion:

| Metrica | Este repo (escalas FP16) | Mismo repack, escalas BF16 |
|---|---|---|
| Prompt de 5K tokens, tiempo total | 30,4 / 32,3 / 29,7 s | 33,4 / 32,4 / 35,1 s |
| Decodificacion | 41,3-45,5 tok/s | 36,6-42,3 tok/s |
| Aceptacion del drafter | 0,39-0,44 | 0,33-0,40 |
| Prefill | ~247 tok/s | 242-247 tok/s |

El autor indica que no hubo crecimiento de swap y que la ganancia proviene de la mayor tasa de aceptacion del drafter, mientras que el prefill no cambia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el autor documento pruebas con un limite de memoria de 21 GB en un equipo de 32 GB; el tamano del repositorio es de 17,4 GB.
- GPU recomendadas: Apple M2 Max de 30 nucleos de GPU (unica configuracion medida); compatible con Apple Silicon en general segun los tags (`apple-silicon`), con soporte de la rama M1/M2 de Splash mediante el PR 192.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 32 GB de memoria unificada, segun las mediciones del autor; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: Splash 1.9.0 (`splash serve --model Hamidasiblog/Muse-Glimmer-1.5-30B-INT4-MLX-fp16 --language-only`); el formato MLX no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 30,4 / 32,3 / 29,7 s para un prompt de 5K tokens con contexto de 8K; decodificacion de 41,3-45,5 tok/s; prefill de ~247 tok/s; aceptacion del drafter de 0,39-0,44 (M2 Max, 30 nucleos de GPU, 32 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-MLX-fp16 (este repo) | no disponible (ID indica 30B) | no disponible (8K usados en pruebas) | 30,4 s en prompt de 5K; 41,3-45,5 tok/s en M2 Max | Apache-2.0 + politica de uso de Meta | Hugging Face, 97 descargas |
| Mismo repack con escalas BF16 | no disponible (ID indica 30B) | no disponible (8K usados en pruebas) | 33,4 s en prompt de 5K; 36,6-42,3 tok/s en M2 Max | Apache-2.0 + politica de uso de Meta | referenciado en la model card, sin URL |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (base de Meta) | no disponible (ID indica 30B) | no disponible | no disponible | Apache-2.0 + politica de uso de Meta | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repack es solo una conversion de formato: no aporta mejoras de calidad sobre el checkpoint INT4 de Meta, solo reduce el error de reconstruccion frente a FP32 al mantener las escalas en FP16.
- Las mediciones se realizaron unicamente en un M2 Max de 30 nucleos de GPU con 32 GB; no hay datos de rendimiento en otros chips Apple ni en GPUs NVIDIA.
- La capacidad de vision del modelo base no fue probada por el autor; todas las mediciones son en modo `--language-only`.
- La compatibilidad con M1/M2 depende de un PR de Splash (PR 192 de paperniuk) que no estaba fusionado a fecha 2026-12-21.
- El formato MLX limita el despliegue a entornos Apple Silicon con el runtime Splash; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache-2.0 va acompanada de la politica de uso de Meta (USAGE_POLICY.md), que debe revisarse antes de un uso comercial.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; no se debe inferir el tamano real de los pesos ni los requisitos de VRAM a partir de el.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hamidasiblog/Muse-Glimmer-1.5-30B-INT4-MLX-fp16
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Runtime Splash: https://github.com/incoai/splash
- PR de port M1/M2 de Splash: paperniuk/splash PR 192 (referenciado en la model card, sin URL directa disponible)
