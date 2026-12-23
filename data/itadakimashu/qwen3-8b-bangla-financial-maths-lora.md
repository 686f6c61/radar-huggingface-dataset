# Itadakimashu/qwen3-8b-bangla-financial-maths-lora

## Resumen

`Itadakimashu/qwen3-8b-bangla-financial-maths-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `unsloth/Qwen3-8B-unsloth-bnb-4bit`, orientado a resolver problemas de matematicas financieras en bengali (bn) que requieren una respuesta numerica exacta: IVA, descuentos, beneficio y perdida, variacion porcentual, interes simple y compuesto, divisas, ahorro mensual (DPS) y cuotas de prestamo (EMI).

El adaptador lo publica el usuario Itadakimashu (repo de 0,2 GB, licencia Apache 2.0) y se apoya en un dataset propio de 1.726 preguntas generadas por plantillas, con soluciones producidas por el propio modelo base y verificadas por programa. El entrenamiento se realizo en una unica GPU RTX 5060 Ti de 16 GB durante 62 minutos con rango 16 y alpha 16.

Es relevante como ejemplo de ajuste ligero y reproducible de un modelo de 8B para una tarea numerica especializada en un idioma de bajos recursos, aunque su propia model card advierte de que aproximadamente 1 de cada 3 respuestas es incorrecta y de que no debe usarse para decisiones financieras reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer Qwen3-8B; rango 16, alpha 16, sin dropout, todas las capas de proyeccion lineal |
| Parametros totales | Adaptador de ~0,2 GB en disco; parametros exactos del adaptador no disponibles (modelo base: 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | Modelo base en 4-bit (bnb-4bit via Unsloth); adaptador en safetensors; otras cuantizaciones del adaptador no disponibles |
| Idiomas soportados | Bengali (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre la version cuantizada en 4 bits de Qwen3-8B de Unsloth (`unsloth/Qwen3-8B-unsloth-bnb-4bit`). El metodo es QLoRA con rango 16, alpha 16, sin dropout y aplicado a todas las capas de proyeccion lineal. El entrenamiento uso tasa de aprendizaje 0,0002, dos pasadas (216 pasos), 16 preguntas por paso y semilla 3407; solo se aprendio la respuesta, no el prompt.

Los datos consisten en 1.726 preguntas escritas mediante plantillas. Las soluciones las genero el propio modelo sin ajustar: 851 sin ayuda y 875 tras ver una solucion correcta. Un programa verifico los calculos y anadio pasos intermedios a 906 de las sumas largas. El conjunto de evaluacion tiene 240 preguntas de 20 patrones de pregunta excluidos del entrenamiento (120 problemas, cada uno en bengali y en digitos occidentales).

## Capacidades

- Generacion de texto y resolucion de problemas verbales de matematicas financieras en bengali con respuesta numerica final.
- Razonamiento paso a paso: el prompt de referencia pide mostrar el calculo de forma concisa y terminar con la linea `চূড়ান্ত উত্তর: <numero>`.
- Temas cubiertos: IVA, descuento, beneficio y perdida, variacion porcentual, interes simple y compuesto, divisas, ahorro mensual (DPS) y cuotas de prestamo (EMI), incluidos problemas de varios pasos.
- Funciona con el modo de pensamiento desactivado (`enable_thinking=False`) en la configuracion evaluada; no se han probado otros modos.
- Soporte de tool calling, agentes, vision o audio: no disponible (no se ha entrenado ni evaluado para ello).
- Capacidades multilingues: solo bengali en la evaluacion; no se han probado otros idiomas.

## Casos de uso

- Prototipado de tutoria matematica en bengali: el adaptador puede generar explicaciones paso a paso de problemas de interes o IVA para un asistente educativo, siempre con revision humana dado su ~35 % de fallos.
- Generacion de conjuntos de datos sinteticos: usar las respuestas del adaptador como candidatas para ampliar datasets de matematicas financieras en bengali, filtrando con un verificador programatico.
- Evaluacion comparativa de ajuste ligero: sirve como referencia reproducible (codigo en GitHub, dataset publico, semilla fija) para medir el efecto de un LoRA de rango 16 sobre un 8B en una tarea numerica concreta.
- Asistencia a la conversion de divisas y calculo de descuentos en interfaces de comercio electronico en bengali: el adaptador mejora especialmente en interes compuesto, divisas e interes simple, aunque requiere validacion del resultado antes de mostrarlo.
- Investigacion sobre brecha de idioma en modelos abiertos: permite comparar el rendimiento en bengali frente a prompts en ingles sobre el mismo modelo base.
- Base para un ajuste posterior mas amplio: el adaptador y su pipeline (plantillas, verificacion programatica, QLoRA en 16 GB) se pueden reutilizar para entrenar con mas datos y corregir los temas debiles (EMI y DPS).

## Benchmarks y rendimiento

Evaluacion sobre 240 preguntas (20 patrones excluidos del entrenamiento). "Exactamente correcto" significa un error menor de 0,01 respecto a la respuesta correcta.

| Modelo / prompt | Exactamente correcto | Dentro del 1 % |
|---|---|---|
| Base sin ajustar, prompt en bengali | 57,9 % | 76,3 % |
| Base sin ajustar, prompt en ingles | 55,4 % | 76,3 % |
| Base sin ajustar, 3 ejemplos resueltos | 57,5 % | 72,5 % |
| Base sin ajustar, 3 ejemplos con sumas largas paso a paso | 54,2 % | 72,1 % |
| **Este adaptador, prompt en bengali** | **65,4 %** | 72,1 % |

Significacion estadistica: p = 0,020 contando cada pregunta por separado; p = 0,056 si se cuentan las dos copias (bengali y digitos occidentales) del mismo problema como una. La mejora dentro del 1 % no se produjo.

Por tema (24 preguntas por tema): mayores ganancias en interes compuesto, divisas e interes simple; empeora respecto al modelo base en variacion porcentual (14/24 frente a 17/24), beneficio y perdida (20/24 frente a 23/24) y descuento (13/24 frente a 14/24). Temas muy debiles: cuotas de prestamo (4/24) y DPS (3/24).

## Requisitos de hardware

- VRAM estimada: ~13 GB en pico durante el entrenamiento en una RTX 5060 Ti de 16 GB; para inferencia con el base en 4-bit y el adaptador se espera un consumo del orden de 8-12 GB, aunque la model card no da una cifra exacta de inferencia.
- GPU recomendadas: cualquier NVIDIA con al menos 16 GB (RTX 5060 Ti 16 GB, RTX 4080/4090, A100, H100). La model card indica que el adaptador necesita una GPU NVIDIA.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con el base cuantizado en 4 bits.
- Opciones de despliegue: `transformers` + `peft` (procedimiento documentado con `PeftModel.from_pretrained` y `device_map="cuda"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La generacion de referencia usa `max_new_tokens=3072` y decodificacion sin muestreo (`do_sample=False`).

## Comparativa con modelos similares

No hay comparativas publicadas con otros adaptadores o modelos en la informacion disponible. La unica comparacion es contra el propio modelo base sin ajustar con distintos prompts (ver tabla de benchmarks). Alternativas de la misma categoria (adaptadores LoRA para matematicas financieras en bengali sobre Qwen3-8B): no disponibles.

## Limitaciones y advertencias

- Aproximadamente 1 de cada 3 respuestas es incorrecta en la evaluacion; el autor advierte explicitamente de que no debe usarse para decisiones financieras reales.
- Rendimiento muy bajo en cuotas de prestamo (EMI, 4/24) y DPS (3/24).
- Empeora respecto al modelo base en variacion porcentual, beneficio y perdida y descuento.
- Las preguntas de test proceden de plantillas, no de usuarios reales; la generalizacion a lenguaje natural espontaneo no esta demostrada.
- Entrenado una sola vez con una semilla (3407) y evaluado solo en 4 bits con el modo de pensamiento desactivado.
- Requiere un prompt de instruccion muy especifico (en bengali, con formato de respuesta `চূড়ান্ত উত্তর: <numero>` y tasas y periodos escritos en la pregunta); fuera de ese formato no se ha probado.
- No se han probado otras tareas (codigo, tool calling, agentes, vision) ni otros idiomas distintos del bengali.
- La mejora estadistica es marginal si se cuentan los problemas duplicados como uno (p = 0,056).
- Licencia Apache 2.0: permite uso comercial, pero las advertencias de fiabilidad siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Itadakimashu/qwen3-8b-bangla-financial-maths-lora
- Dataset: https://huggingface.co/datasets/Itadakimashu/bangla-financial-maths
- Codigo en GitHub: https://github.com/Itadakimashu/bangla-financial-maths
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Grafico de resultados globales: https://huggingface.co/Itadakimashu/qwen3-8b-bangla-financial-maths-lora/resolve/main/charts/chart_overall.png
- Grafico por tema: https://huggingface.co/Itadakimashu/qwen3-8b-bangla-financial-maths-lora/resolve/main/charts/chart_by_topic.png
- Los resultados de la busqueda web (eFinancialCareers) no guardan relacion con el modelo y se descartan.
