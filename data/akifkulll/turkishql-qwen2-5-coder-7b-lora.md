# akifkulll/turkishql-qwen2.5-coder-7b-lora

## Resumen

TurkishQL es un adaptador LoRA para el modelo Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario akifkulll en el marco del proyecto final de la asignatura SWE015 (equipo SQLinguistics). Su proposito es convertir preguntas de negocio en turco en consultas SQL ejecutables sobre SQLite, especificamente para una base de datos sintetica de una cadena de cafes y panaderias. El adaptador no modifica los pesos base: se publica como un modulo PEFT de 0,2 GB que se carga sobre el modelo original.

El problema que aborda es el text-to-SQL en turco, un idioma con menos recursos que el ingles en este dominio. El autor entrena sobre 1.285 pares pregunta-SQL sinteticos generados a partir de 80 plantillas, con validacion de ejecucion de cada consulta. La relevancia practica es limitada pero honesta: el propio autor documenta que la mejora sobre el modelo base no es estadisticamente significativa (prueba de McNemar exacta, p = 1,0) y que el producto TurkishQL usa el modelo base, no este adaptador.

La ficha describe un adaptador de investigacion mas que un modelo listo para produccion. Su valor esta en la metodologia de evaluacion (execution accuracy con dos criterios, latencia, analisis por dificultad) y en la documentacion transparente de sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre atencion y proyecciones MLP |
| Parametros totales | No disponible (modelo base Qwen2.5-Coder-7B-Instruct: 7,6 mil millones aprox.; el adaptador LoRA anade un subconjunto no cuantificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5 soporta 32.768 tokens nativos, ampliable; no confirmado para este adaptador) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el despliegue documentado usa vLLM en bf16) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2.5. La configuracion LoRA usa rango r=16, alpha=32 y dropout 0,05 sobre todas las proyecciones de atencion y MLP. El entrenamiento emplea learning rate 1e-4 con scheduler coseno, una epoca (81 pasos), batch efectivo 16 y precision bf16, con la perdida calculada unicamente sobre la respuesta SQL. Se ejecuto en una NVIDIA A100 de 40 GB durante 14,7 minutos; la perdida de validacion bajo de 0,0065 a 0,0053.

Los datos son 1.285 pares sinteticos de pregunta en turco y SQL, generados desde 80 plantillas rellenadas con valores de la base de datos sintetica. El conjunto incluye un 15 % de preguntas sin caracteres turcos y un 8 % con erratas deliberadas. Cada SQL fue ejecutado y verificado, y se eliminaron pares similares al conjunto de test (Jaccard de raiz de pregunta mayor o igual a 0,5, o similitud de forma SQL mayor o igual a 0,91). No hay datos personales reales. El adaptador esta disenado para usarse junto con el prompt del pipeline TurkishQL (esquema enlazado, glosario de negocio, pistas de valores y fechas, y ejemplos few-shot dinamicos).

## Capacidades

- Generacion de consultas SQLite a partir de preguntas de negocio en turco.
- Manejo de preguntas con erratas y sin caracteres turcos especificos, gracias a la composicion del dataset de entrenamiento.
- Interpretacion de reglas de negocio del dominio: solo pedidos completados y comparacion con el mismo periodo del ano anterior.
- Uso de un prompt estructurado con esquema enlazado, glosario y few-shot dinamico.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Capacidades de codigo y razonamiento del modelo base, aunque el adaptador no las refuerza.
- No se documenta soporte de tool calling, agentes, vision ni audio para este adaptador.

## Casos de uso

- Consultas analiticas internas en turco sobre una base SQLite de cadena de cafes y panaderias: el adaptador traduce preguntas como ventas del mismo periodo del ano anterior a SQL ejecutable, siempre con el pipeline TurkishQL como capa de prompt.
- Prototipado de interfaces de business intelligence en turco: permite que usuarios no tecnicos formulen preguntas en lenguaje natural y reciban SQL validado y ejecutado en modo solo lectura.
- Investigacion en text-to-SQL multilingue: sirve como punto de partida y como caso de estudio metodologico (evaluacion con execution accuracy estricta y relajada, analisis por dificultad, prueba de McNemar) para experimentos con idiomas de pocos recursos.
- Generacion de consultas de auditoria sobre pedidos completados: el modelo aprende a filtrar por estado de pedido, util para informes de cumplimiento internos.
- Educacion y formacion en SQL: el adaptador puede ilustrar como se construyen consultas con filtros de fecha y estado a partir de enunciados de negocio en turco.
- Evaluacion comparativa de adaptadores LoRA: el repositorio documenta configuracion, hardware, tiempos y resultados, lo que facilita reproducir el experimento como referencia en estudios de eficiencia de fine-tuning.

## Benchmarks y rendimiento

Conjunto de test turco de 60 preguntas, execution accuracy, mismo servidor vLLM en bf16, temperatura 0:

| Modelo | Metodo | EX estricta | EX relajada | Ejecutable | Latencia p50 |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B (base) | Pipeline TurkishQL | 66,7 % | 78,3 % | 100 % | 0,79 s |
| + este LoRA | Pipeline TurkishQL | 68,3 % | 83,3 % | 98,3 % | 0,88 s |
| Qwen2.5-Coder-7B (base) | Zero-shot | 23,3 % | 31,7 % | 65,0 % | 0,54 s |
| + este LoRA | Zero-shot | 26,7 % | 33,3 % | 55,0 % | 0,60 s |

Desglose por dificultad con el pipeline TurkishQL (base a LoRA): facil 80,0 a 86,7; medio 77,8 a 74,1; dificil 38,9 a 44,4. Se corrigieron 6 preguntas y se rompieron 5; la prueba exacta de McNemar da p = 1,0, por lo que la diferencia no es estadisticamente significativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7,6 mil millones de parametros requiere aproximadamente 15-16 GB en bf16; el adaptador LoRA anade una cantidad marginal (el repositorio ocupa 0,2 GB).
- GPU recomendadas: A100 40 GB (usada en el entrenamiento), H100 o L40S para despliegue en bf16; RTX 4090 (24 GB) suficiente para el modelo base y el adaptador.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 (24 GB) en bf16; en RTX 4080 o 4070 Ti (16 GB) requeriria cuantizacion del modelo base, no documentada por el autor.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16`, tal como documenta el autor; alternativas no probadas por el autor incluyen TGI con soporte PEFT y llama.cpp tras convertir el modelo fusionado.
- Latencia y throughput: latencia p50 de 0,88 s con el pipeline TurkishQL y 0,60 s en zero-shot, medidas en el servidor vLLM del autor; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurkishQL LoRA (este) | Base 7,6 B + adaptador | No disponible | Text-to-SQL turco sobre SQLite sintetico | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | 32.768 tokens nativos | Codigo y generacion general | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores text-to-SQL genericos (p. ej. sobre CodeLlama o StarCoder) | Variable | Variable | Text-to-SQL mayoritariamente en ingles | Variable | Variable |

No se dispone de datos publicados de benchmarks comparables de otros adaptadores turcos de text-to-SQL en la informacion proporcionada; la comparacion mas directa y fiable es contra el modelo base, cuyos resultados se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- La mejora sobre el modelo base no es estadisticamente significativa (McNemar exacto, p = 1,0); el producto TurkishQL usa el modelo base.
- Entrenado con datos generados por plantillas: aprende las reglas de negocio del dominio pero tambien sobreaplica habitos de plantilla (anade `status = 'Tamamlandı'` o `is_active = 1` donde no corresponde, devuelve columnas extra).
- Especifico de un unico esquema SQLite sintetico; no es un modelo general de text-to-SQL en turco.
- Funciona mejor con el prompt del pipeline TurkishQL; sin el, la tasa de consultas ejecutables cae (55,0 % en zero-shot frente a 98,3 % con pipeline).
- El SQL generado debe validarse y ejecutarse en modo solo lectura antes de usarse.
- Riesgo de alucinacion en nombres de tablas, columnas y valores no presentes en el esquema.
- Solo soporta turco; no se documenta comportamiento en otros idiomas.
- Sin descargas ni likes en el momento de la consulta; sin validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la especificidad del dominio desaconsejan su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/akifkulll/turkishql-qwen2.5-coder-7b-lora
- Repositorio del proyecto (codigo, generador de datos y evaluacion): https://github.com/ata-sesli/llm-term-project
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
