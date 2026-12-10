# eternl/qwen35-4b-russian-poetry

## Resumen

El modelo `eternl/qwen35-4b-russian-poetry` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3.5-4B para la generación de cuartetos poéticos en ruso a partir de una temática dada, un metro concreto (yambo o troqueo) y un esquema de rima especificado (ABAB, AABB o ABBA). Lo desarrolla el usuario eternl y se publica bajo la librería PEFT, con un tamaño de repositorio de 0,3 GB que corresponde exclusivamente a los pesos del adaptador, no al modelo completo.

El problema que aborda es la generación de poesía formal rusa con restricciones métricas y de rima explícitas, una tarea en la que los modelos generalistas fallan sistemáticamente: según los datos de la model card, el modelo base obtiene una recompensa media de 0,284 y solo 0 de 128 cuartetos superan el umbral de calidad en ambas parejas de rima. El adaptador final, tras SFT y GRPO, eleva la recompensa a 0,462 y el cumplimiento métrico a 0,712, aunque el cumplimiento completo de rima sigue siendo bajo (5 de 128).

La relevancia del modelo es fundamentalmente metodológica: documenta un pipeline completo de ajuste fino supervisado seguido de optimización con GRPO sobre un modelo de 4B de parámetros, con métricas fonéticas de validación, semillas fijas y artefactos de evaluación reproducibles. No es un modelo de propósito general ni un asistente conversacional, sino un adaptador especializado de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B; rango 16, alpha 32 |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar sobre la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B |
| Libreria | PEFT |
| Pipeline | text-generation |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. La configuración LoRA usa rango 16 y alpha 32. El entrenamiento se realizó en tres fases: primero un ajuste supervisado (SFT) sobre la forma de 32.000 estrofas del corpus PoeTree durante 2.000 pasos; después un segundo SFT sobre 4.800 pares de tema y estrofa durante 600 pasos; y finalmente optimización con GRPO (Group Relative Policy Optimization) usando 2.000 temas con cuatro respuestas por consulta, lo que suma 16.000 generaciones. El adaptador final es el seleccionado en el paso 1.000 según la recompensa de validación. Los pesos previos a GRPO se conservan en la carpeta `sft` del repositorio.

La innovación técnica principal es la función de recompensa de GRPO, que combina métricas fonéticas de metro y rima en ruso con la adherencia al tema solicitado. El sistema de evaluación fija `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05` y un límite de 320 tokens nuevos, parámetros seleccionados tras comparar sobre 32 temas que después se incorporaron al conjunto final de 64. El prompt de sistema exacto está documentado en el archivo `poetry_experiment.json` del repositorio. El corpus PoeTree procede de Zenodo (registro 10907309).

## Capacidades

- Generación de cuartetos poéticos en ruso sobre una temática dada por el usuario.
- Control explícito del metro: yambo o troqueo.
- Control explícito del esquema de rima: ABAB, AABB o ABBA.
- Generación de una única estrofa de cuatro versos por petición (no composiciones largas).
- Ajuste fino con señal de recompensa fonética, lo que mejora el cumplimiento métrico frente al modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al ruso según la etiqueta de idioma del repositorio.

## Casos de uso

- Generación de poesía con restricciones formales: el adaptador acepta tema, metro y esquema de rima como entradas y produce un cuarteto; es adecuado para experimentos de generación creativa controlada donde la forma métrica es un requisito, no un extra.
- Investigación en optimización con RL: sirve como referencia reproducible de un pipeline SFT + GRPO con recompensas fonéticas, útil para estudiar cómo afecta la función de recompensa al cumplimiento de restricciones duras.
- Evaluación de métricas fonéticas en ruso: el repositorio incluye resúmenes de evaluación con semillas fijas (42 y 73) y 128 respuestas por versión, lo que permite reutilizar el protocolo para comparar otros adaptadores.
- Docencia y divulgación sobre ajuste fino eficiente: con 0,3 GB de adaptador sobre un base de 4B, es un ejemplo práctico de LoRA de bajo coste para demostrar PEFT en entornos con recursos limitados.
- Generación de borradores poéticos asistida: un poeta puede usar el modelo para obtener un cuarteto inicial con la forma deseada y editarlo después, aceptando que el modelo puede introducir palabras inventadas por necesidades de rima.
- Estudio de alucinación creativa: la model card advierte explícitamente de que el modelo a veces inserta palabras inventadas para lograr consonancia, lo que lo convierte en un caso de estudio sobre el compromiso entre forma y fidelidad léxica.

## Benchmarks y rendimiento

Los datos disponibles son la evaluación final del autor sobre 64 temas, con 128 respuestas por versión, semillas 42 y 73, `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05` y límite de 320 tokens nuevos.

| Version | Recompensa | Metrica de metro | Metrica de rima | Ambos pares >= 0,5 |
|---|---:|---:|---:|---:|
| Base (Qwen3.5-4B) | 0,284 | 0,396 | 0,049 | 0/128 |
| SFT | 0,314 | 0,503 | 0,050 | 1/128 |
| SFT + GRPO | 0,462 | 0,712 | 0,222 | 5/128 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB y debe cargarse junto al modelo base Qwen3.5-4B; la VRAM total depende del base y de su cuantización.
- En precisión completa (FP16/BF16), un modelo de 4B requiere aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV.
- En cuantización de 4 bits, el base se reduce a unos 2-2,5 GB, lo que permite ejecución en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con margen amplio.
- GPU de datacenter recomendadas para mayor throughput: A100, H100 o L40S.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse sobre el base con la librería `peft` y `transformers`; para servir en producción se puede fusionar el adaptador con el base y desplegar con vLLM o TGI, o mantenerlo separado con soporte de adaptadores de vLLM.
- No se documentan latencia ni throughput medidos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eternl/qwen35-4b-russian-poetry | 4B (base) + LoRA r=16 | No disponible | Poesía rusa con metro y rima controlados | No disponible | Hugging Face (PEFT) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo base generalista | No disponible | Hugging Face |
| Adaptadores LoRA de poesía en otros idiomas | No disponible | No disponible | Generación poética especializada | No disponible | No disponible |

No se dispone de información sobre modelos comparables de poesía rusa con control formal en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo inserta a veces palabras inventadas para forzar la rima, según advierte el propio autor en la model card.
- El cumplimiento completo de rima es bajo: solo 5 de 128 cuartetos superan el umbral en ambas parejas de rima tras GRPO.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en producción.
- El adaptador está vinculado a una revisión concreta del modelo base (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`); cargarlo sobre otras revisiones puede degradar el comportamiento.
- El idioma soportado es únicamente ruso; no hay evidencia de generalización a otros idiomas.
- La longitud de contexto no está documentada y el límite de generación usado en la evaluación es de 320 tokens nuevos, insuficiente para composiciones largas.
- El modelo genera una sola estrofa por petición; no está diseñado para poemas de varios cuartetos.
- Al ser un adaptador de investigación con 0 descargas y 0 likes, no hay evidencia de uso en producción ni validación externa.
- Riesgo de alucinación léxica y de deriva temática fuera de los 64 temas evaluados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eternl/qwen35-4b-russian-poetry
- Carpeta con pesos previos a GRPO: https://huggingface.co/eternl/qwen35-4b-russian-poetry/tree/main/sft
- Resumen de la evaluación final: https://huggingface.co/eternl/qwen35-4b-russian-poetry/blob/main/eval/test/summary.json
- Validación sobre 32 temas: https://huggingface.co/eternl/qwen35-4b-russian-poetry/blob/main/eval/validation/summary.json
- Gráficos de entrenamiento en Trackio: https://huggingface.co/spaces/eternl/russian-poetry-training
- Logs por pasos: https://huggingface.co/eternl/qwen35-4b-russian-poetry/tree/main/logs
- Corpus PoeTree: https://zenodo.org/records/10907309
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
