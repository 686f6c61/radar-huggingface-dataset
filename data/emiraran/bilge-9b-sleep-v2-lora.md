# emiraran/bilge-9b-sleep-v2-lora

## Resumen

Bilge-9B-Sleep-v2 es un adaptador LoRA (PEFT) de posentrenamiento para el modelo base BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parametros de la familia Qwen3 orientado al turco. Lo desarrolla el usuario emiraran y su objetivo es mejorar el razonamiento y la precision en preguntas de opcion multiple en turco sobre cuatro benchmarks oficiales de TUBITAK BILGEM (ARC-Challenge-TR, Hellaswag-TR, PIQA-TR y GSM8K-TR) sin fuga de datos.

El repositorio contiene unicamente los pesos del adaptador LoRA y la configuracion del tokenizador (unos 189 MB, 0,2 GB de tamano de repo), no los pesos del modelo base. El adaptador se entreno con QLoRA de 4 bits (r=16, alpha=32) sobre un unico GPU NVIDIA L4 de 24 GB y se evalua con lm-evaluation-harness en bfloat16. Es relevante porque documenta de forma transparente un proceso de entrenamiento con auditoria anti-fuga y una ablacion de escalado del adaptador, y mejora la media de las cuatro tareas de 59,29 a 63,70 puntos frente al modelo base oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3 (modelo base Bilge-9B-base) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32; el modelo base tiene 9B segun su nombre) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; evaluacion en bfloat16; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, ~189 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer de la familia Qwen3 (Bilge-9B-base) mediante LoRA con rango 16 y alpha 32, entrenado en QLoRA de 4 bits con cuantizacion NF4. El entrenamiento se dividio en dos partes: la parte A ("Dreaming") consistio en muestreo 5-shot (K=4) con el modelo base sin adaptar sobre 1.500 prompts de entrenamiento de GSM8K-TR, de los que resolvio 1.050 (70,0%), generando 1.815 soluciones verificadas que se combinaron con 1.228 items duros no resueltos (3.043 items de matematicas en total). La parte B combino matemáticas con ranking contrastivo de opcion multiple: 1 epoca sobre 7.540 ejemplos totales (3.043 de matematicas, 4.201 de arc-tr limpio y 296 de PIQA-TR con sobremuestreo 2x), batch efectivo de 32, 235 pasos de optimizador, LR coseno de 2,5e-5 y 8% de warmup.

Se aplico una guarda anti-fuga: deduplicacion exacta contra los splits de evaluacion (1.172 IDs de test de ARC-Challenge-TR con 0 solapamiento tras el filtrado) mas comprobaciones de hash exacto normalizado y solapamiento de 8-gramas (se descartaron 14 filas de GSM8K, 8 de ARC y 2 de PIQA). La funcion de perdida fue entropia cruzada solo sobre la completacion en matematicas y perdida contrastiva de margen entre opciones normalizada por longitud en los items de opcion multiple. Se incluye una ablacion de escalado del adaptador al fusionar: scale=0,65 (alpha 20,8) frente a scale=1,0 (alpha 32,0, version publicada).

## Capacidades

- Razonamiento matematico multi-paso en turco (GSM8K-TR).
- Resolucion de preguntas de opcion multiple y sentido comun en turco (ARC-Challenge-TR, Hellaswag-TR, PIQA-TR).
- Generacion de texto en turco heredada del modelo base Qwen3.
- Capacidad de razonamiento mejorada respecto al modelo base oficial en las cuatro tareas evaluadas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: solo turco declarado.

## Casos de uso

- Evaluacion de razonamiento en turco: usar el adaptador fusionado con el modelo base para medir y comparar el rendimiento en ARC-Challenge-TR, Hellaswag-TR, PIQA-TR y GSM8K-TR con lm-evaluation-harness, aprovechando las cifras publicadas como referencia reproducible.
- Tutoria de matematicas en turco: el adaptador mejora GSM8K-TR en +5,38 puntos frente al base oficial (56,86 estricto), por lo que es adecuado para generar soluciones paso a paso de problemas aritmeticos escolares en turco.
- Sistemas de preguntas y respuestas de opcion multiple en turco: el ranking contrastivo de opcion multiple entrenado mejora la seleccion de respuestas, util en plataformas de evaluacion o exámenes automatizados.
- Investigacion sobre QLoRA y adaptadores LoRA: el repositorio documenta configuracion (r=16, alpha=32, NF4), hiperparametros, auditoria anti-fuga y ablacion de escala, sirviendo de plantilla para replicar el metodo en otros idiomas o dominios.
- Clasificacion y seleccion de respuestas en pipelines de evaluacion: el adaptador puede fusionarse con merge_and_unload y desplegarse con transformers para puntuar opciones en tareas de comprension lectora en turco.
- Base para posentrenamiento adicional: al ser un adaptador ligero de ~189 MB, permite iterar sobre el modelo base sin redistribuir los pesos completos, util en entornos con VRAM limitada (se entreno en una L4 de 24 GB).

## Benchmarks y rendimiento

Evaluado con lm-evaluation-harness (dtype=bfloat16, add_bos_token=True, repetition_penalty=1.0, top_p=1.0) bajo ajustes identicos:

| Benchmark | Metrica | Bilge-9B-base oficial | Baseline limpio (fase 1) | Bilge-9B-Sleep-v2 | Delta vs oficial | Delta vs baseline |
|---|---|---|---|---|---|---|
| ARC-Challenge-TR | acc_norm | 54,35 | 46,25 | 56,23 | +1,88 | +9,98 |
| Hellaswag-TR | acc_norm | 58,40 | 65,77 | 67,44 | +9,04 | +1,67 |
| PIQA-TR | acc_norm | 72,91 | 72,20 | 74,27 | +1,36 | +2,07 |
| GSM8K-TR | exact_match estricto | 51,48 | 58,00 | 56,86 (flex: 57,01) | +5,38 | -1,14 |
| Media 4 tareas | - | 59,29 | 60,55 | 63,70 | +4,41 | +3,15 |

Ablacion de escala del adaptador (lora_alpha al fusionar):

| Escala (lora_alpha) | ARC-Challenge-TR | Hellaswag-TR | PIQA-TR | GSM8K-TR (estricto/flex) | Media 4 tareas |
|---|---|---|---|---|---|
| 0,65 (20,8) | 52,82 | 66,60 | 73,39 | 57,92 / 58,00 | 62,68 |
| 1,00 (32,0, publicada) | 56,23 | 67,44 | 74,27 | 56,86 / 57,01 | 63,70 |

## Requisitos de hardware

- El adaptador ocupa ~189 MB; requiere cargar el modelo base Bilge-9B-base (9B parametros) para su uso.
- VRAM estimada para inferencia en bfloat16 del modelo base: aproximadamente 18-20 GB, mas overhead; no disponible como cifra oficial.
- El entrenamiento se realizo en una unica GPU NVIDIA L4 de 24 GB en QLoRA de 4 bits NF4, lo que indica que el entrenamiento cabe en 24 GB.
- GPU recomendadas: L4 (24 GB, usada en entrenamiento), A100/H100 para inferencia en bfloat16 sin cuantizar; no se documentan pruebas en RTX 4090 ni otras consumer.
- Opciones de despliegue: transformers + PEFT (merge_and_unload) segun el ejemplo de la model card; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Sleep-v2 (adaptador) | LoRA sobre 9B | No disponible | Media 4 tareas 63,70 | No disponible | Hugging Face (adaptador PEFT) |
| Bilge-9B-base | 9B | No disponible | Media 4 tareas 59,29 | No disponible | Hugging Face |
| Otros modelos Qwen3 9B en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene el adaptador LoRA; es imprescindible cargar BILGEM-AI/Bilge-9B-base para usarlo.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda sin aclarar.
- Solo se declara soporte de turco; el rendimiento en otros idiomas no esta documentado.
- En GSM8K-TR el adaptador queda 1,14 puntos por debajo del baseline limpio reproducido (56,86 frente a 58,00), aunque supera al modelo base oficial en +5,38.
- La evaluacion se limita a cuatro benchmarks; no hay datos de MMLU, HumanEval ni otras tareas, ni de alucinacion o sesgos.
- Los resultados de benchmarks provienen del propio autor del adaptador; no hay evaluacion independiente.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking; no asumirlas en produccion.
- La longitud de contexto del modelo base no se indica en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/emiraran/bilge-9b-sleep-v2-lora
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Codigo de entrenamiento y evaluacion: https://github.com/EmirMuhammetARAN/bilge-9b-sleep-v2
- Dataset GSM8K-TR: BILGEM-AI/GSM8K-TR (Hugging Face)
- Dataset arc-tr: malhajar/arc-tr (Hugging Face)
- Dataset PIQA-TR: BILGEM-AI/PIQA-TR (Hugging Face)
