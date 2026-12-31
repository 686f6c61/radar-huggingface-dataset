# Erayeray/raw2env-builder

## Resumen

`raw2env-builder` es un adaptador LoRA publicado por Erayeray sobre el modelo base `Qwen/Qwen3.8-27B`. Está entrenado para convertir registros sin procesar en entornos de entrenamiento ejecutables: una tarea, su contexto, un grader y una respuesta de referencia. Se trata del brazo ajustado (arm C) del estudio principal Raw2Env y también alimenta el brazo F sin filtrar.

El adaptador se enmarca en la investigación sobre generación automática de datos de entrenamiento y evaluación para modelos de lenguaje. Su relevancia radica en que demuestra un pipeline de construcción de entornos con métricas de calidad y coste publicadas, en lugar de un simple ajuste de dominio. El adaptador modifica 496 proyecciones lineales en 64 capas de texto del modelo base, dejando intacta la torre de visión, y ocupa 233 MB en disco.

La información disponible es la de la model card del repositorio, que incluye detalles de entrenamiento, evaluación y los enlaces al estudio completo. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; 64 capas de texto (16 de atención completa, 48 de atención lineal) |
| Parametros totales | 116.727.808 parámetros en el adaptador (base: Qwen/Qwen3.8-27B, parámetros totales del base no disponibles) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (longitud máxima usada en entrenamiento); contexto máximo del base no disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en float16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (992 tensores, lora_A y lora_B, float16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0, aplicado sobre 496 proyecciones lineales en 64 capas de texto del modelo base (16 capas de atención completa y 48 de atención lineal). La torre de visión del modelo base no se modifica. El checkpoint tiene 992 tensores (lora_A y lora_B por proyección) con 116.727.808 parámetros en float16, lo que supone un archivo de 233 MB. Se proporciona un único slot, `builder-tuned-s1`, con el mismo checkpoint que `slots/builder-tuned-s1`; el hash SHA-256 del checkpoint es `ac6dc56436b0b5a5`.

El entrenamiento fue un ajuste supervisado (SFT) sobre turnos de asistente con 4.524 ejemplos, 3 épocas, 3.393 pasos de optimizador y una pérdida final de 0,842. Los datos combinan pares licenciados de registro bruto → entorno con 612 sesiones de construcción cuyo entorno final superó todas las compuertas, procedentes de fuentes de entrenamiento del builder disjuntas. El optimizador fue AdamW con tasa de aprendizaje `1e-4`, calentamiento del 3 %, decaimiento coseno, longitud máxima de 16.384, acumulación de gradiente de 4 y semilla 1. Solo se guardó el checkpoint final. No se usó ninguna puntuación de estudiante ni ítem de benchmark para la selección del modelo.

## Capacidades

- Conversión de registros sin procesar en entornos de entrenamiento ejecutables: tarea, contexto, grader y respuesta de referencia.
- Generación de graders y respuestas de referencia utilizables en pipelines de datos de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multipaso: no disponible explícitamente; el uso declarado es la construcción de entornos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: no se declaran modo de pensamiento, visión ni audio en el adaptador; la torre de visión del base no se modifica.

## Casos de uso

- Construcción de entornos de entrenamiento para pipelines Raw2Env: el adaptador recibe un registro bruto y devuelve una tarea con contexto, grader y respuesta de referencia, lo que permite generar datos de entrenamiento por lotes.
- Generación automatizada de tareas de evaluación: a partir de registros licenciados se pueden producir ítems con grader ejecutable, adecuados para evaluación continua.
- Comparación con el builder base: el adaptador se entrenó como brazo C del estudio, por lo que sirve para medir la ganancia frente al builder sin ajustar (arm B) o con prompting (arm D).
- Investigación en calidad de datos: las métricas de keep rate (32,5 %) y tasa de defectos de auditoría (10,0 %) permiten evaluar procesos de filtrado y auditoría de entornos.
- Análisis de coste por entorno: con un coste publicado de 0,87 $ por entorno conservado, el adaptador es relevante para estimar presupuestos de generación de datos a escala.
- Experimentación con datos de entrenamiento de modelos pequeños: el estudio usa un estudiante Qwen3.5-9B con presupuesto de tokens de asistente emparejado, de modo que el adaptador sirve para reproducir el experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica las métricas del estudio Raw2Env, que comparan el brazo C (ajustado) con los brazos B (stock), D (prompted), E y F (sin filtrar):

| Cantidad | Valor |
|---|---:|
| Keep rate, B stock / C tuned / D prompted | 24,0 % / 32,5 % / 35,8 % |
| Tasa de defectos de auditoría, B / C / D | 14,0 % / 10,0 % / 8,0 % |
| Coste por entorno conservado, B / C / D | 1,16 $ / 0,87 $ / 1,22 $ |
| Media de cuatro dominios, C − B | +1,15 [0,49; 1,81] puntos |
| Media de cuatro dominios, C − E | +2,12 [1,06; 3,18] puntos |
| Media de cuatro dominios, C − F | +1,05 [0,31; 1,79] puntos |
| Media de cuatro dominios, C − D | −0,08 [−0,75; 0,59] puntos |

Las puntuaciones son medias sobre tres semillas en los brazos entrenados; A es el estudiante base. El estudiante es Qwen3.5-9B entrenado con un presupuesto de tokens de asistente emparejado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en solitario; depende del modelo base Qwen/Qwen3.8-27B (27B parámetros, según la nomenclatura del ID) y de la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: uso documentado con `peft` y `transformers` (`AutoModelForImageTextToText` y `PeftModel.from_pretrained`) cargando el base en `bfloat16` con `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erayeray/raw2env-builder | LoRA sobre Qwen/Qwen3.8-27B | 116,7 M | 16.384 (entrenamiento) | Apache-2.0 | Hugging Face |
| Builder stock (arm B) | Qwen/Qwen3.8-27B sin ajustar | — | no disponible | Apache-2.0 | Hugging Face |
| Builder prompted (arm D) | Qwen/Qwen3.8-27B con prompting | — | no disponible | Apache-2.0 | Hugging Face |
| Builder sin filtrar (arm F) | Variante sin filtro del mismo adaptador | — | no disponible | Apache-2.0 | Hugging Face |

Los brazos B, D y F no son modelos separados con repositorio propio, sino configuraciones del mismo estudio. No se dispone de alternativas externas de adaptadores para construcción de entornos de entrenamiento en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se auditan de forma separada más allá de la auditoría de calidad de entornos; aplican las limitaciones y riesgos de contaminación del modelo base.
- Riesgo de alucinación: el adaptador puede producir graders o respuestas de referencia incorrectos, por lo que las compuertas y auditorías siguen siendo necesarias en producción.
- Alcance del entrenamiento: se trata de una única ejecución del builder (semilla 1); la comparación C − B describe este adaptador y no la varianza entre ejecuciones de entrenamiento del builder.
- Contexto: la longitud máxima de entrenamiento es de 16.384 tokens; no se documenta el contexto máximo efectivo del modelo base.
- Idiomas: no se especifican idiomas soportados en la información disponible; no hay garantía de calidad fuera del dominio de entrenamiento.
- Licencia: Apache-2.0, siguiendo la del modelo base; el adaptador no contiene datos de benchmark, pero el uso comercial debe cumplir también la licencia del base.
- Datos: no se usaron ítems de benchmark ni puntuaciones de estudiante en el entrenamiento, lo que reduce el riesgo de contaminación de benchmarks, aunque no lo elimina.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Erayeray/raw2env-builder
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artículo del estudio: https://github.com/erikcik/raw2env-lab/blob/main/paper/main.pdf
- Resultados del estudio: https://github.com/erikcik/raw2env-lab/blob/main/results/results.json
- Repositorio del estudio: https://github.com/erikcik/raw2env-lab
