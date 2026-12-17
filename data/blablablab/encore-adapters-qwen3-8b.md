# Blablablab/EnCoRe-adapters-qwen3-8b

## Resumen

EnCoRe-adapters-qwen3-8b es un conjunto de adaptadores LoRA publicados por el grupo Blablablab (Universidad de Michigan) sobre el modelo base Qwen/Qwen3-8B. Acompana al articulo *Think Multilingual, Not Harder: A Framework for Analyzing and Teaching Code-Switched Reasoning* y su proposito es ensenar a un modelo de razonamiento cuando (y si) debe cambiar de idioma durante su traza de razonamiento. Cada subcarpeta del repositorio corresponde a una condicion de entrenamiento y a un idioma concreto: amharico, hindi, indonesio, igbo, malayo, swahili y yoruba, con el ingles como idioma puente.

El modelo resuelve un problema practico de los LLM en idiomas de bajos recursos: el razonamiento interno suele degradarse cuando se fuerza a permanecer en el idioma nativo, mientras que razonar integramente en ingles mejora la precision pero rompe la coherencia linguistica de la respuesta. EnCoRe compara seis estrategias (razonamiento en ingles, razonamiento nativo, code-switching estrategico, code-switching sintetico, traduccion automatica y traduccion de prompts) y libera un adaptador por condicion e idioma.

Es relevante ahora porque ofrece una metodologia reproducible y adaptadores ligeros (LoRA rango 8) que cualquier equipo puede aplicar sobre Qwen3-8B sin reentrenar el modelo completo, con datos y anotaciones de code-switching publicados en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer decoder-only (Qwen3-8B) |
| Parametros totales | No disponible (adaptadores LoRA rango 8 sobre modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (adaptadores sin cuantizar; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | am, hi, id, ig, ms, sw, yo, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores se entrenaron con LLaMA-Factory mediante supervised fine-tuning usando la plantilla `qwen3`. La configuracion LoRA es rango 8, alpha 16, dropout 0, aplicada a todos los modulos de proyeccion lineal y sin cuantizacion. Hiperparametros adicionales: learning rate 1e-6, schedule coseno con 10% de warm-up, 3 epocas, batch efectivo 16, precision bf16 y semilla 42. La seleccion del adaptador corresponde al ultimo paso de entrenamiento, sin seleccion por eval loss.

Los datos provienen de `sft/train/<condition>/<language>/` del dataset Blablablab/EnCoRe. Las cuatro condiciones de razonamiento usan demostraciones sobre preguntas de Global MMLU generadas por el modelo profesor Qwen3-Next-80B-A3B-Thinking, con un presupuesto de un millon de tokens de etiqueta por adaptador. La condicion `mt` emplea pares de frases de NLLB y la condicion `pp` usa prompts de Global MMLU, ambas con el mismo presupuesto. Global PIQA se reservo exclusivamente para evaluacion. Las seis condiciones comparadas son: `langbridge` (razonamiento en ingles), `native-bridge` (razonamiento nativo), `strategic-csw` (code-switching estrategico), `synthetic-csw` (code-switching sintetico), `mt` (traduccion automatica de dominio abierto) y `pp` (traduccion de prompts de razonamiento).

## Capacidades

- Generacion de texto y razonamiento en siete idiomas de bajos recursos (am, hi, id, ig, ms, sw, yo) con ingles como idioma puente.
- Razonamiento con trazas explicitas (etiquetas think propias de Qwen3) y control sobre el idioma en que se produce la traza.
- Code-switching controlado: cambio entre idioma nativo e ingles durante el razonamiento segun la condicion entrenada.
- Capacidad de traduccion automatica (condicion `mt`) y de traduccion de prompts de razonamiento (condicion `pp`).
- Evaluacion en tareas de conocimiento multilingue (Global MMLU) y razonamiento fisico-comun (Global PIQA).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo agente en la informacion disponible.

## Casos de uso

- Atencion al cliente en idiomas africanos y del sudeste asiatico: desplegar el adaptador `strategic-csw-sw` o `langbridge-sw` sobre Qwen3-8B para responder en swahili manteniendo la precision de razonamiento en ingles cuando la consulta lo requiera.
- Sistemas educativos multilingues: usar el adaptador `native-bridge-hi` o `native-bridge-id` para generar explicaciones paso a paso en el idioma del estudiante sin degradar la calidad del razonamiento.
- Investigacion en code-switching: emplear los seis adaptadores por idioma como condiciones controladas para analizar cuando el modelo cambia de idioma y por que, con anotaciones publicadas en el dataset EnCoRe.
- Traduccion de prompts de evaluacion: aplicar la condicion `pp` para traducir preguntas de benchmarks (Global MMLU) al ingles y comparar el rendimiento con la evaluacion nativa.
- Traduccion automatica de dominio abierto: usar `mt` como baseline ligero para traduccion frase a frase desde los siete idiomas al ingles, integrado en pipelines de preprocesamiento.
- Evaluacion comparativa de estrategias de razonamiento multilingue: servir como referencia reproducible (mismos datos, mismo presupuesto de tokens, misma semilla) para validar nuevas tecnicas de fine-tuning sobre Qwen3-8B.
- Generacion de contenido en idiomas de bajos recursos: producir borradores o resumenes en yoruba, igbo o amharico con un adaptador ligero de 3,9 GB en lugar de desplegar un modelo multilingue completo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 preguntas de test de Global MMLU por idioma (la columna baseline corresponde al modelo sin adaptador):

| Subcarpeta | Condicion | Idioma | Eval loss | Global MMLU acc. (%) | Baseline (%) |
|---|---|---|---|---|---|
| `langbridge-am` | Razonamiento en ingles | am | 1.117 | 31.2 | 30.0 |
| `langbridge-hi` | Razonamiento en ingles | hi | 0.727 | 73.0 | 73.6 |
| `langbridge-id` | Razonamiento en ingles | id | 0.985 | 77.2 | 79.4 |
| `langbridge-ig` | Razonamiento en ingles | ig | 1.475 | 34.8 | 31.0 |
| `langbridge-ms` | Razonamiento en ingles | ms | 1.012 | 77.8 | 76.2 |
| `langbridge-sw` | Razonamiento en ingles | sw | 1.421 | 40.2 | 40.8 |
| `langbridge-sw-gemma-teacher` | Razonamiento en ingles | sw | gemma-4-26B-A (variante) | no disponible | no disponible |

La eval loss no es comparable entre condiciones porque se calcula sobre la particion de validacion propia de cada adaptador. El articulo incluye intervalos de confianza, resultados de Global PIQA y analisis de comportamiento de code-switching. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para el modelo base ni para los adaptadores fuera de Global MMLU.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 3,9 GB (todos los adaptadores); un solo adaptador pesa del orden de centenares de MB. El modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 con lotes grandes y vLLM; RTX 4090 (24 GB) o A6000 para bf16 en lote 1; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Consumer GPU: cabe en RTX 4090 en bf16 y en GPUs de 16 GB con cuantizacion de 8 bits o 4 bits.
- Opciones de despliegue: vLLM (framework usado en el articulo), transformers + peft, y llama.cpp/Ollama si se fusionan los adaptadores con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La configuracion de muestreo del articulo es temperature 0.6, top_p 0.95, top_k 20, min_p 0 y hasta 16.000 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnCoRe-adapters-qwen3-8b | LoRA rango 8 sobre 8B | No disponible | Razonamiento multilingue con code-switching en 7 idiomas | Apache 2.0 | Hugging Face (peft) |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |
| Adaptadores monolingues nativos (condicion `native-bridge`) | LoRA rango 8 sobre 8B | No disponible | Razonamiento integramente en idioma nativo | Apache 2.0 | Incluido en este repositorio |
| Traduccion automatica NLLB (condicion `mt`) | No disponible | No disponible | Traduccion frase a frase | No disponible | Referencia en el articulo |

La comparativa directa con modelos multilingues cerrados (por ejemplo, variantes de Gemma o Llama en los mismos idiomas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cada adaptador esta especializado en una unica condicion y un unico idioma; no existe un adaptador universal que cubra las seis condiciones simultaneamente.
- La eval loss no es comparable entre condiciones porque cada adaptador tiene su propia particion de validacion.
- El entrenamiento usa un presupuesto fijo de un millon de tokens de etiqueta por adaptador, lo que limita la cobertura de dominios y puede producir sobreajuste en tareas distintas de Global MMLU.
- Los datos de entrenamiento provienen de un modelo profesor (Qwen3-Next-80B-A3B-Thinking) y de NLLB; los sesgos del profesor pueden transferirse a los adaptadores.
- La licencia de los adaptadores es Apache 2.0, pero los datos de entrenamiento tienen sus propios terminos recogidos en la model card del dataset Blablablab/EnCoRe; el acceso al repositorio esta sujeto a un formulario (gated) con campos de institucion, pais y uso previsto.
- El modelo base Qwen3-8B puede alucinar y los adaptadores no corrigen ese comportamiento; en idiomas de bajos recursos el riesgo de respuestas incorrectas es mayor (precision de 31-40% en am, ig y sw frente a 73-79% en hi, id y ms).
- No se documentan capacidades de tool calling, vision ni agentes; el uso en produccion debe limitarse a generacion de texto y razonamiento.
- El prompt debe ser un unico turno de usuario sin system prompt, segun la configuracion del articulo; desviarse de ese formato puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blablablab/EnCoRe-adapters-qwen3-8b
- Dataset: https://huggingface.co/datasets/Blablablab/EnCoRe
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Articulo: https://arxiv.org/abs/2604.15490
- Codigo: https://github.com/UMichBlablablab/EnCoRe
- Web del proyecto: https://emlinking.github.io/encore/
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
