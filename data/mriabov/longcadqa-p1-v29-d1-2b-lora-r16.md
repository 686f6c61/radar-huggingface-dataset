# MRiabov/longcadqa-p1-v29-d1-2b-lora-r16

## Resumen

LongCAD-QA d1-2B LoRA (p1 v29, r=16) es un adaptador PEFT LoRA publicado por el usuario MRiabov sobre el modelo base LiquidAI/d1-2B. Se trata de un ajuste fino orientado a una tarea muy concreta: responder preguntas de tipo decisión sobre CAD (dominio LongCAD-QA), con nueve significados cerrados y un dominio de conteo limitado a 1..8. El adaptador no es un modelo autónomo: debe cargarse sobre el checkpoint base LiquidAI/d1-2B en la revisión 8d1a2371d74692795ed438fef5c425f2978c80f0.

El interés de esta ficha reside en que documenta un caso de especialización vertical con un presupuesto de entrenamiento pequeño (2.353 tareas de entrenamiento, 2 épocas) y un adaptador de apenas 15,38 millones de parámetros entrenables (0,80 % del total). La mejora medida sobre el split de test es sustancial: pasa de 18,07 % de exact match en el modelo base sin ajustar a 45,38 % con el adaptador, es decir, +27,31 puntos porcentuales.

Por su naturaleza (adaptador LoRA de 0,1 GB, licencia heredada del modelo base y rendimiento aún moderado), es una pieza útil para experimentación e integración en pipelines de evaluación de CAD, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer LiquidAI/d1-2B |
| Parametros totales | No disponible (base d1-2B; adaptador con 15.384.576 parametros entrenables, 0,80 %) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (el autor usa BF16 en el ejemplo de carga) |
| Idiomas soportados | No disponibles |
| Licencia | other (LFM Open License v1.0 del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) + ficheros de tokenizer |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/d1-2B con LoRA de rango 16, alpha 32 y dropout 0,05. Las matrices objetivo son q_proj, k_proj, v_proj, out_proj, in_proj, w1, w2 y w3, excluyendo explícitamente la torre de visión del modelo base. El entrenamiento usó 2.353 tareas de entrenamiento, 733 de validación y 703 de test, procedentes de la release equilibrada LongCAD-QA p1 v29 renderizada con el formato longcadqa-decision-v3 (nueve significados de valor cerrado y dominio de conteo 1..8).

Hiperparámetros: 2 épocas, batch efectivo 32 (16 × acumulación de gradiente 2), learning rate 2e-4 con schedule coseno y warmup del 5 %, precisión BF16, longitud máxima 4.096 y semilla 42. La selección de checkpoint se hizo por exact-match en validación en el paso 148 (de 148). No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Responder preguntas de tipo decisión en el dominio CAD con respuesta de valor cerrado (nueve significados: posición, identidad, pertenencia, conteo, volumen, longitud, ángulo, área y rango).
- Conteo restringido al dominio 1..8.
- Procesamiento de entradas de hasta 4.096 tokens.
- Ajuste ligero sobre el modelo base sin modificar los pesos originales (posibilidad de fusionar con merge_and_unload).
- No se documentan capacidades de tool calling, agentes, visión operativa (torre excluida del ajuste), audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de QA sobre CAD en investigación: usar el adaptador para medir exact-match en el split de test LongCAD-QA y comparar contra el modelo base sin ajustar (18,07 %).
- Componente de decisión en un pipeline de lectura de ensamblajes CAD: el modelo devuelve un valor cerrado entre los nueve significados definidos, lo que permite integración determinista en un postprocesado.
- Clasificación de consultas geométricas: preguntas de posición (61,1 % de acierto en test) e identidad (58,4 %) son los significados con mejor rendimiento y los más aptos para un uso asistido con revisión humana.
- Base para ajustes incrementales: al ser un LoRA de 15,38 M de parámetros entrenables, sirve como punto de partida para nuevos ciclos de fine-tuning con datasets propios de CAD sin reentrenar el modelo completo.
- Prototipado de asistentes de consulta documental técnica: con ventana de 4.096 tokens puede ingerir fragmentos de especificaciones y responder preguntas acotadas.
- Banco de pruebas de evaluación de adaptadores PEFT: el repositorio incluye configuración, tokenizer y licencia del base, lo que facilita reproducir la carga con PeftModel y merge_and_unload.

## Benchmarks y rendimiento

Evaluación sobre el split de test (703 tareas), exact match:

| Modelo | Exact match test | Diferencia |
|---|---|---|
| Adaptador p1 v29 (este) | 319/703 = 45,38 % | +27,31 pp |
| LiquidAI/d1-2B sin ajustar | 127/703 = 18,07 % | referencia |

Validación: 321/733 = 43,79 % en el paso seleccionado; 325/733 = 44,34 % con el checkpoint fusionado.

Precisión por significado en test: posición 61,1 %, identidad 58,4 %, pertenencia 44,8 %, conteo 42,9 %, volumen 38,9 %, longitud 37,6 %, ángulo 28,6 %, área 25,0 %, rango 16,0 %.

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el requisito real lo marca el modelo base LiquidAI/d1-2B, cuyo tamaño exacto de VRAM no está disponible en la información proporcionada.
- El autor carga el modelo en BF16 (torch_dtype=torch.bfloat16) con transformers y PEFT.
- No se especifican GPU recomendadas, ni si cabe en GPU de consumo, ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- No se publican latencia ni throughput estimados.
- Requiere trust_remote_code=True y fijar la revisión 8d1a2371d74692795ed438fef5c425f2978c80f0 del modelo base para reproducir los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (d1-2B + LoRA r16) | 15,38 M entrenables (0,80 %) | 4.096 | 45,38 % | other (LFM Open License v1.0) | Hugging Face, 0 descargas, 0 likes |
| LiquidAI/d1-2B sin ajustar | Base d1-2B | No disponible | 18,07 % | LFM Open License v1.0 | Hugging Face |
| Otros adaptadores LongCAD-QA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (QA sobre CAD) en el material proporcionado.

## Limitaciones y advertencias

- El adaptador no funciona de forma aislada: requiere el modelo base LiquidAI/d1-2B en la revisión indicada y trust_remote_code=True.
- Rendimiento moderado: 45,38 % de exact match en test implica más de la mitad de respuestas incorrectas; no es apto para uso autónomo sin validación.
- Sesgo de dominio fuerte hacia los nueve valores cerrados y al conteo 1..8; fuera de ese esquema las respuestas no están garantizadas.
- Significados con rendimiento bajo (rango 16,0 %, área 25,0 %, ángulo 28,6 %) deben tratarse con cautela o revisión humana.
- No hay datos sobre idiomas soportados; no se puede asumir multilingüismo.
- La licencia "other" remite a la LFM Open License v1.0 del modelo base: deben revisarse las condiciones antes de cualquier uso comercial.
- El repositorio registra 0 descargas y 0 likes y fue creado y actualizado el mismo día (28-12-2026), por lo que no hay evidencia de uso comunitario ni de mantenimiento.
- No se documentan evaluación de sesgos, riesgos de alucinación ni pruebas de robustez fuera del split LongCAD-QA.

## Enlaces

- Hugging Face: https://huggingface.co/MRiabov/longcadqa-p1-v29-d1-2b-lora-r16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
