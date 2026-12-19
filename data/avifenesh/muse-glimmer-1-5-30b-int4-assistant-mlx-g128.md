# Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128

## Resumen

Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128 es un drafter (modelo borrador) DFlash-2 para decodificacion especulativa, empaquetado en formato MLX con cuantizacion INT4 y tamano de grupo 128. Lo publica el usuario Avifenesh a partir de los pesos cuantizados de meta-models/Muse-Glimmer-1.5-30B-INT4-assistant (revision `1966a87a`), de Meta. No es un modelo generativo autonomo: es el componente auxiliar que propone tokens candidatos para acelerar la decodificacion del modelo objetivo Muse-Glimmer-1.5-30B.

El repo ocupa 1,8 GB (1,7 GB segun la model card) y conserva byte a byte los codigos de 4 bits de las matrices cuantizadas del original de Meta, copiando el resto de tensores sin modificarlos. Su relevancia practica es que permite ejecutar decodificacion especulativa sobre Apple Silicon con MLX sin recalcular la cuantizacion en tiempo de carga.

La arquitectura subyacente se etiqueta como `qwen3` en los metadatos de Hugging Face, con licencia Apache 2.0 y libreria `mlx`. El numero de parametros del identificador (30B) corresponde al modelo base, no al drafter; el recuento de parametros del drafter no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3` en metadatos); drafter DFlash-2 para decodificacion especulativa |
| Parametros totales | No disponible (el "30B" del ID corresponde al modelo base; recuento del drafter sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4, group size 128 (g128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX) |
| Tamano del repo | 1,8 GB (1,7 GB segun la model card) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-INT4-assistant (revision `1966a87a`) |
| Libreria | mlx |
| Decodificacion especulativa | Si (DFlash-2 drafter) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 disenado para decodificacion especulativa por bloques: propone varios tokens candidatos por ciclo que el modelo objetivo Muse-Glimmer-1.5-30B verifica en una sola pasada, reduciendo el numero de pasos de decodificacion. Los metadatos lo etiquetan como `qwen3`, pero no se detalla la configuracion exacta de capas, dimensiones ni cabezas de atencion del drafter.

No hay informacion sobre el entrenamiento del drafter (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de conversion: los pesos se generaron con `myron quant import-glimmer` (herramienta `myron`), y las matrices cuantizadas mantienen los codigos de 4 bits identicos a los del modelo de Meta en la revision `1966a87a`, con el resto de tensores copiados tal cual. El archivo `myron-import.json` actua como recibo de la importacion. La licencia y la politica de uso son las de Meta, sin cambios.

## Capacidades

- Decodificacion especulativa por bloques como drafter DFlash-2 para el modelo objetivo Muse-Glimmer-1.5-30B.
- Generacion de borradores de tokens que el modelo objetivo verifica; no esta pensado para generar texto de forma autonoma.
- Integracion con el runtime oMLX (version 0.8.7 con el parche `jundot/omlx#6641`) como modelo borrador configurable.
- Compatibilidad con el layout MLX group 128; existe una variante group 64 publicada por el mismo autor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues para este componente.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: configurar este drafter como modelo borrador en oMLX junto al objetivo Muse-Glimmer-1.5-30B-oQ4e-MLX para aumentar el throughput de decodificacion en tareas de generacion de texto.
- Asistentes interactivos de baja latencia en Mac: en un M5 Pro con 64 GB se midieron hasta 40,5 tok/s con el objetivo de 16,5 GB, lo que hace viable un asistente conversacional local con tiempos de respuesta reducidos.
- Servicios de generacion de codigo en local: la decodificacion especulativa reduce el coste por token en cargas de salida larga, tipicas de completado de codigo, donde el ahorro de pasos de decodificacion es mas relevante.
- Evaluacion y benchmarking de decodificacion especulativa: el par drafter + objetivo sirve para medir tasas de aceptacion de borradores (74% verificado, 3,55 tokens por ciclo) en tareas mixtas con los ajustes de muestreo de la model card.
- Despliegue en entornos con memoria limitada: al ocupar 1,7 GB el drafter, se puede anadir a un pipeline existente con el objetivo cuantizado sin un salto grande de memoria.
- Reproducibilidad de cuantizaciones: al conservar los codigos INT4 identicos a los de Meta, sirve como referencia para validar conversiones propias a MLX con group size 128.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de rendimiento de decodificacion especulativa:

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad de decodificacion | Hasta 40,5 tok/s | M5 Pro, 64 GB, oMLX 0.8.7, objetivo de 16,5 GB |
| Tasa de aceptacion de borradores verificada | 74% | Ocho tareas mixtas, muestreo con ajustes de la model card |
| Tokens por ciclo | 3,55 | Mismo entorno |

## Requisitos de hardware

- VRAM/memoria: el drafter ocupa 1,7 GB en disco; la memoria en ejecucion depende del runtime MLX y del modelo objetivo (16,5 GB en la medicion de referencia).
- GPU recomendadas: Apple Silicon (la medicion se hizo en un M5 Pro con 64 GB); no se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en hardware consumer: si, en equipos Apple Silicon con memoria unificada suficiente para el objetivo mas el drafter.
- Opciones de despliegue: oMLX (0.8.7 con `jundot/omlx#6641`), configurando esta carpeta como modelo borrador DFlash y desactivando la cuantizacion del borrador en tiempo de carga, ya que los pesos vienen cuantizados.
- Latencia y throughput: hasta 40,5 tok/s de decodificacion en el entorno medido; no hay datos de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128 | Drafter DFlash-2 (MLX) | INT4, group 128 | 1,7 GB | Apache 2.0 | Esta ficha |
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX | Drafter DFlash-2 (MLX) | INT4, group 64 | No disponible | Apache 2.0 | Variante group 64 del mismo autor |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | Modelo base cuantizado | INT4 | No disponible | Apache 2.0 (segun metadatos) | Origen de los pesos; revision `1966a87a` |
| Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX | Modelo objetivo | oQ4e | 16,5 GB (medido) | No disponible | Objetivo recomendado para usar con este drafter |

No se dispone de datos de otros drafters comparables (por ejemplo, drafters de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Muse-Glimmer-1.5-30B no genera respuestas utiles; usarlo aislado no tiene sentido practico.
- Dependencia de runtime: requiere MLX y oMLX con el parche concreto (`jundot/omlx#6641`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Plataforma: el layout MLX esta orientado a Apple Silicon; no hay evidencia de funcionamiento en GPU NVIDIA.
- Sin datos de sesgos, alucinacion, idiomas ni contexto: la model card no los documenta para el drafter.
- Reputacion del repo: 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 2026-12-19) de un autor individual, no oficial de Meta.
- Licencia: Apache 2.0 en los metadatos, pero la model card indica que la licencia y la politica de uso son las de Meta sin cambios; conviene verificar la licencia del modelo base antes de uso comercial.
- El identificador incluye "30B", que puede llevar a confundir el tamano del drafter con el del modelo base; el repo real ocupa 1,7 GB.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo objetivo recomendado: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX
- Variante group 64: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
- Herramienta de conversion myron: https://github.com/avifenesh/myron
- Parche de oMLX: https://github.com/jundot/omlx/pull/6641
