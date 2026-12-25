# DenizDius/Bilge-9B-Talimat-MLX-5bit

## Resumen

Bilge-9B-Talimat-MLX-5bit es la version cuantizada a 5 bits para Apple Silicon (framework MLX) del modelo de instrucciones Bilge-9B-Talimat v1.8, desarrollado por DenizDius. Se trata de una cuantizacion especifica con grupo 64 (5,5 bits por peso) y un tamano de repositorio de 6,2 GB, pensada para Macs con chip de la serie M y al menos 16 GB de memoria unificada.

El modelo origen tiene aproximadamente 9.000 millones de parametros (arquitectura Qwen3, segun las etiquetas del repositorio) y esta orientado a generacion de texto conversacional en turco e ingles, con soporte de tool calling y un modo de razonamiento opcional que se activa mediante una etiqueta think al final del prompt. El autor declara que la cuantizacion a 5 bits es la opcion que mejor preserva la identidad del modelo base: mientras que las variantes 4-bit producian respuestas en turco a preguntas formuladas en ingles (13/15 en 4-bit grupo 64, 2/15 en 4-bit grupo 32), la de 5 bits y la de 8 bits dieron 0/15, igual que BF16.

La relevancia practica es doble: permite ejecutar un modelo de 9B en portatiles Apple con 16 GB de RAM a unos 15 tokens/s, y documenta de forma transparente el estudio de sensibilidad a la cuantizacion realizado por el autor, algo poco habitual en repositorios de cuantizaciones comunitarias. Es importante senalar que se trata de un fine-tune independiente: no es una publicacion oficial de TUBITAK BILGEM, cuyo modelo Bilge-9B-base se usa como origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según etiquetas del repositorio; detalles no disponibles) |
| Parametros totales | 9B (según nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 5-bit con group size 64 (5,5 bits por peso); variantes 4-bit, 8-bit y mixta 4/6-bit existen en el ecosistema del autor |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community License 1.0 (licencia "other" con nombre propio) |
| Formato de pesos | MLX safetensors; tamano del repo 6,2 GB |

## Arquitectura y entrenamiento

La arquitectura base corresponde a Qwen3, segun las etiquetas declaradas en el repositorio, pero la model card no detalla numero de capas, dimensiones, atencion, datos de entrenamiento ni si hubo RLHF, DPO u otros metodos de alineamiento. No se dispone de esa informacion en el material proporcionado.

El elemento tecnico destacable de esta version es la cuantizacion MLX a 5 bits con grupo 64. El autor documenta un estudio comparativo con 15 preguntas `think` formuladas en ingles: en BF16 (18 GB) se obtenian 0/15 respuestas en turco (es decir, el modelo respondia en el idioma de la pregunta), mientras que las cuantizaciones 4-bit grupo 64 (5,1 GB) daban 13/15, las 4-bit grupo 32 (5,6 GB) daban 2/15, las mixtas 4/6-bit (5,5 GB) daban 12/15, y tanto la 5-bit (6,2 GB) como la 8-bit (9,6 GB) dieron 0/15, manteniendo el comportamiento de precision completa. Esta deriva hacia el turco en modelos 4-bit es un fenomeno de sensibilidad a la cuantizacion especifico de este fine-tune. El propio autor indica que, cuando se proporcionan herramientas (tool calling), el modo de razonamiento se desactiva.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Modo de razonamiento activable mediante una etiqueta think al final del prompt (el autor lo denota con `/think`); se desactiva automaticamente cuando se pasan definiciones de herramientas.
- Tool calling y function calling, segun las etiquetas del repositorio y la nota del autor sobre el comportamiento con herramientas.
- Capacidades matematicas cuando se usa el modo de razonamiento: el autor indica que se comporta como el modelo de precision completa.
- Preservacion de la identidad del modelo base: el autor afirma que identidad, llamadas a herramientas y matematicas con `think` se comportan igual que en BF16.
- No se ha declarado soporte de vision, audio ni otros modalidades.

## Casos de uso

- Inferencia local en Mac con 16 GB: el modelo ocupa unos 6,2 GB y alcanza aproximadamente 15 tokens/s en un M2 MacBook Air de 16 GB, con un pico de 6,4 GB de memoria, lo que permite ejecutarlo junto a otras aplicaciones abiertas.
- Asistentes conversacionales en turco sobre datos privados: al correr en local, se pueden procesar conversaciones en turco sin enviar datos a terceros, con un ajuste de temperatura 0,6 y top-p 0,9 recomendado por el autor.
- Integracion en pipelines con tool calling: el modelo soporta definiciones de herramientas y desactiva el modo de razonamiento cuando se le pasan, lo que reduce latencia y coste en tareas de llamada a APIs o consulta de bases de datos.
- Razonamiento paso a paso con etiqueta think en tareas matematicas o logicas: apropiado cuando se requiere un borrador interno antes de la respuesta final; conviene usar `presence_penalty` 0,5 en respuestas think extensas para evitar repeticiones.
- Prototipado rapido con LM Studio: el modelo funciona en el motor MLX de LM Studio con los mismos hiperparametros que la version completa, lo que facilita a desarrolladores probar un 9B sin infraestructura cloud.
- Fine-tune o evaluacion comparativa de cuantizaciones: el repositorio documenta el efecto sistematico de la cuantizacion sobre el idioma de respuesta, por lo que sirve como referencia para quienes investigan degradacion por cuantizacion en modelos 9B.
- Aplicaciones de bajo consumo en portatiles Apple: el formato MLX aprovecha la memoria unificada y el rendimiento por vatio de los chips de la serie M, adecuado para demos y prototipos desplazados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares).

Los unicos datos de evaluacion disponibles son los del estudio de sensibilidad a la cuantizacion sobre idioma de respuesta:

| Version | Tamano | Respuestas en turco a 15 prompts en ingles (greedy) |
|---|---|---|
| BF16 (precision completa) | 18 GB | 0/15 |
| MLX 4-bit, grupo 64 | 5,1 GB | 13/15 |
| MLX 4-bit, grupo 32 | 5,6 GB | 2/15 |
| MLX mixta 4/6-bit | 5,5 GB | 12/15 |
| MLX 5-bit (este repositorio) | 6,2 GB | 0/15 |
| MLX 8-bit | 9,6 GB | 0/15 |

Rendimiento medido por el autor en un M2 MacBook Air de 16 GB: aproximadamente 15 tokens/s y pico de 6,4 GB de memoria.

## Requisitos de hardware

- Memoria: aproximadamente 6,2 GB de pesos y 6,4 GB de pico medido en inferencia; el autor indica que funciona comodamente en un Mac de 16 GB.
- GPU soportadas: chips Apple Silicon de la serie M (requisito del framework MLX). No se indica compatibilidad con CUDA ni con GPU NVIDIA.
- Consumer GPU: no aplica en el sentido habitual (no es un formato GGUF ni CUDA); en Apple Silicon cabe en Mac de 16 GB o superiores.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.chat` o API de Python `load`/`generate`) y LM Studio con su motor MLX.
- Latencia y throughput: unos 15 tokens/s en M2 MacBook Air de 16 GB segun el autor; no se han publicado mediciones en otros chips.
- Hiperparametros recomendados: temperature 0,6, top-p 0,9, repeat penalty desactivado (1,0) y `presence_penalty` 0,5 en respuestas think largas.

## Comparativa con modelos similares

No se dispone de benchmarks publicados del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas verificables y queda parcialmente como no disponible.

| Aspecto | Bilge-9B-Talimat-MLX-5bit | Bilge-9B-Talimat (BF16) | Otras cuantizaciones MLX del autor (4-bit / 8-bit) |
|---|---|---|---|
| Parametros | 9B (no verificado) | 9B (no verificado) | 9B (no verificado) |
| Tamano | 6,2 GB | 18 GB | 5,1-5,6 GB / 9,6 GB |
| Contexto | no disponible | no disponible | no disponible |
| Idioma de respuesta en prompts en ingles (15 preguntas think) | 0/15 en turco | 0/15 en turco | 13/15, 2/15 o 12/15 segun variante / 0/15 en 8-bit |
| Licencia | Bilge Community License 1.0 | Bilge Community License 1.0 | Bilge Community License 1.0 |
| Disponibilidad | Hugging Face, MLX | Hugging Face | Hugging Face, MLX |
| Rendimiento en benchmarks | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia Bilge Community License 1.0: no es una licencia open source estandar; antes de uso comercial hay que revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` en el repositorio, ya que pueden existir restricciones sobre marcas y redistribucion.
- El modelo es un fine-tune independiente de DenizDius, no un lanzamiento oficial de TUBITAK BILGEM; el modelo base es BILGEM-AI/Bilge-9B-base.
- Recuento de parametros no verificado por el autor: no conviene derivar de el estimaciones de VRAM ni de tamano de pesos.
- Solo se declaran turco e ingles como idiomas; no hay informacion sobre otros idiomas ni sobre rendimiento fuera de esos dos.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), por lo que no se puede comparar objetivamente su calidad con modelos similares.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; se aplican los riesgos habituales de un modelo de 9B de tipo instruct.
- Sensibilidad a la cuantizacion: este fine-tune cambia el idioma de respuesta con cuantizaciones 4-bit; aunque la 5-bit no muestra esa deriva en las pruebas del autor, la evaluacion se hizo con solo 15 prompts.
- Limitaciones de contexto y de agentes multi-paso: la longitud de contexto no esta disponible y no hay informacion sobre fiabilidad en cadenas largas de razonamiento o agentes.
- Requiere Apple Silicon y el framework MLX; no es utilizable directamente en GPU NVIDIA ni en entornos CUDA sin conversion adicional no documentada.
- Hiperparametros sensibles: con repeat penalty distinto de 1,0 o `presence_penalty` inadecuado pueden aparecer degradaciones; el autor solo valida una configuracion concreta (temperature 0,6, top-p 0,9).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat-MLX-5bit
- Modelo base (BF16): https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base original de TUBITAK BILGEM: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio MLX (framework): https://github.com/ml-explore/mlx
- Licencia, aviso y marca: archivos `LICENSE`, `NOTICE` y `TRADEMARK.md` en el repositorio de Hugging Face
- Demos, papers y blogs: no disponible
