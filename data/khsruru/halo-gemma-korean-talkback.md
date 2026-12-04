# khsruru/halo-gemma-korean-talkback

## Resumen

Halo-gemma-korean-talkback es un adaptador LoRA sobre el modelo base google/gemma-4-26B-A4B-it, desarrollado por el usuario khsruru para la competición White Circle Halo. El adaptador resuelve una tarea muy concreta de accesibilidad: dado un enunciado de tarea y el texto que TalkBack (el lector de pantalla de Android) verbaliza para un control de interfaz, el modelo debe emitir una única etiqueta, `명확` (claro) o `불명확` (no claro), indicando si un revisor puede deducir la función del control antes de activarlo. No decide si el control es operable, solo si su función resulta comprensible a partir de la locución.

Se trata de un ajuste fino supervisado con enmascaramiento de completación (completion-only SFT) mediante la herramienta Halo, con rango 16, alpha 32 y adaptadores en las proyecciones de atención (q, k, v, o). El repositorio contiene seis checkpoints LoRA (semillas 42, 43 y 44 para las variantes A y B), ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0. El modelo base es un MoE de 26B parámetros totales con 4B activos, aunque el adaptador en sí solo añade un conjunto reducido de pesos entrenables.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de IA aplicada a accesibilidad con evaluación preespecificada y control de falsos positivos; por otro, ilustra las limitaciones de los adaptadores LoRA pequeños en tareas de clasificación binaria con clases desbalanceadas, donde la mejora sobre el prompting few-shot del modelo base no alcanza significación estadística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (google/gemma-4-26B-A4B-it) |
| Parametros totales | No disponible (el adaptador LoRA; el base es 26B) |
| Parametros activos | No disponible (el base MoE activa 4B) |
| Longitud de contexto | No disponible (el adaptador usa max_length 2.048 en entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, un modelo Mixture-of-Experts con 26B parámetros totales y 4B activos por token. El LoRA usa rango 16, alpha 32 y se inyecta únicamente en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atención. El entrenamiento emplea completion-only SFT con Halo, dos épocas (160 pasos para la variante A, 180 para la B), batch size 4, longitud máxima 2.048, learning rate 1e-4 y precisión BF16 con atención SDPA. Se entrenó y recargó en una GPU Modal H200 (EP1); la configuración EP8 no está verificada.

El conjunto de entrenamiento de la variante A consta de 319 ejemplos (199 de v1 más 120 de v2), con 60 casos de validación separados. La variante B añade 40 ejemplos de conmutadores (toggle) para corregir la debilidad observada en A, alcanzando 359 ejemplos. La evaluación se realizó sobre tres conjuntos sellados: v1, v2 (100 controles sintéticos con 47 no claros y 53 claros) y v3 (60 casos, la mitad dirigidos específicamente a la debilidad de estado de los toggles). Las etiquetas de v2 son de procedencia mixta (97 acuerdos diseño–Claude y 3 desacuerdos arbitrados por el experto en accesibilidad Hyongsop Kim); las de v3 no fueron arbitradas por humanos.

## Capacidades

- Clasificación binaria de claridad de controles: emite exactamente `명확` o `불명확` a partir de un par tarea–locución.
- Entrada exclusivamente textual: no procesa audio, marcado, capturas de pantalla ni árboles de accesibilidad.
- Modo de razonamiento desactivado: requiere `enable_thinking=False` y decodificación determinista (`do_sample=False`).
- Generación corta: limitada a 16 tokens nuevos; cualquier salida distinta de las dos etiquetas exactas se considera inválida.
- Sin soporte de tool calling, agentes ni multi-step reasoning.
- Sin capacidades multilingües más allá del coreano.
- Sin visión ni audio.

## Casos de uso

- Triaje de accesibilidad en revisión de apps Android: el adaptador permite priorizar controles cuyo texto de TalkBack no permite deducir su función, enviando solo los casos `불명확` a revisión humana.
- Auditoría automatizada de captions de TalkBack en pipelines de CI: integrado como paso de validación que marca controles con locuciones ambiguas antes de publicar una versión.
- Etiquetado asistido de datasets de accesibilidad: genera etiquetas preliminares sobre pares tarea–locución que luego se validan manualmente, reduciendo el coste de anotación.
- Investigación en HCI y accesibilidad: permite medir la claridad de las locuciones de lectores de pantalla de forma reproducible con un prompt fijo y decodificación determinista.
- Control de calidad en localización coreana: detecta traducciones de etiquetas de UI que pierden claridad funcional al verbalizarse.
- Filtrado previo en sistemas de revisión de terceros: descarta casos claros de forma automática y escala solo los ambiguos, con la advertencia de que las salidas inválidas deben ir a revisión humana y no coercerse a una clase.
- Evaluación comparativa de lectores de pantalla: al fijar el prompt y la semilla, permite comparar la claridad de distintas versiones de TalkBack sobre el mismo conjunto de controles.

## Benchmarks y rendimiento

Resultados de la evaluación preespecificada de la variante A sobre el test v2 sellado (100 casos: 47 no claros, 53 claros):

| Configuracion | Correctos / 100 | No claros detectados / 47 | Falsas alarmas / 53 |
|---|---:|---:|---:|
| Base zero-shot | 83 | 33 | 3 |
| Base four-shot | 84 | 31 | 0 |
| Base eight-shot | 92 | 41 | 2 |
| LoRA 42 (A) | 90 | 40 | 3 |
| LoRA 43 (A) | 93 | 44 | 4 |
| LoRA 44 (A) | 95 | 45 | 3 |

La variante A promedió 92,7 % de precisión frente al 92,0 % del base con eight-shot, pero no superó la puerta de éxito: redujo solo 2 elementos no claros omitidos de media (se requerían más de 3) y añadió 1,33 falsas alarmas (se permitía como máximo 1). La tasa de falsas alarmas fue del 6,29 %, por encima del 5 % permitido. Los p-valores de McNemar exacto bilateral frente a eight-shot fueron 0,75390625 / 1,0 / 0,453125 en orden de semilla, sin ajuste por multiplicidad.

Resultados de la variante B (v3 LoRA) sobre el test diagnóstico v3 (60 casos, 30 dirigidos a toggles):

| Configuracion | Correctos / 60 |
|---|---:|
| Base eight-shot | 50 |
| LoRA B semilla 42 | 59 |
| LoRA B semilla 43 | 59 |
| LoRA B semilla 44 | 57 |

B promedió 97,2 % en v3 frente al 83,3 % del base eight-shot, pero solo corrigió 1/2/1 de los tres conmutadores `선택됨` claros que A falló en v2. En v1, la precisión de B cayó de 98,7 % (A) a 97,3 % y las falsas alarmas pasaron de cero en cada semilla de A a 3/1/0 en B. En v2 sellado, B promedió 93,3 % frente al 92,7 % de A, con 2,67 frente a 3,33 falsas alarmas y 4,0 elementos no claros omitidos en ambos. El adaptador seleccionado para la competición es B semilla 42, elegido por ser la primera semilla fija y no por ranking de puntuación.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; requiere cargar el modelo base google/gemma-4-26B-A4B-it completo para inferencia.
- Al ser un MoE de 26B totales con 4B activos, la VRAM necesaria depende sobre todo del peso total en memoria: en BF16 el base ronda los 52 GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización.
- GPU recomendadas: H200 (usada en entrenamiento), A100 80 GB, H100 80 GB para BF16; en cuantización de 4 bits podría intentarse en RTX 4090 (24 GB) o RTX 3090, aunque no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; vLLM y TGI para servir el base con adaptadores si la versión lo soporta; llama.cpp y Ollama solo si existe conversión GGUF del base y del adaptador, no documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gemma-korean-talkback (A/B) | LoRA sobre 26B MoE (4B activos) | No disponible | Clasificación binaria de claridad en coreano | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales, 4B activos | No disponible | Modelo generalista MoE | Términos de Gemma | Hugging Face |
| Prompting eight-shot sobre el base | 26B totales, 4B activos | No disponible | Clasificación sin ajuste | Términos de Gemma | Uso directo |

La comparación relevante es contra el propio base con prompting few-shot: el adaptador mejora en precisión agregada (92,7 % frente a 92,0 % en v2; 97,2 % frente a 83,3 % en v3) pero no alcanza significación estadística en las comparaciones pareadas y no cumple la puerta preespecificada de reducción de omisiones y falsas alarmas. No se dispone de comparación con otros adaptadores de accesibilidad coreana.

## Limitaciones y advertencias

- El adaptador no superó la puerta de éxito preespecificada en la variante A: la reducción de elementos no claros omitidos fue de 2 de media frente al objetivo de más de 3, y las falsas alarmas añadidas (1,33) superaron el límite de 1.
- Las comparaciones de precisión entre A, B y eight-shot son exploratorias, sobre un test pequeño y sin ajuste por multiplicidad; una precisión observada similar no establece equivalencia.
- El modelo solo emite dos etiquetas exactas; cualquier otra salida es inválida y debe enviarse a revisión humana, no coercerse a una clase.
- Entrada exclusivamente textual: no procesa audio, capturas, árboles de accesibilidad ni marcado.
- Solo coreano; no hay soporte multilingüe.
- Las etiquetas de v2 son de procedencia mixta con solo 3 desacuerdos arbitrados por humano; las de v3 no fueron arbitradas por humanos.
- El test v2 son controles sintéticos, no tráfico real de aplicaciones.
- La reproducibilidad no es bit a bit: una repetición limpia de la semilla 42 cambió 12 predicciones en cuatro splits en A y 9 salidas en B, y la traza de pérdida también difirió.
- El entrenamiento se verificó solo en EP1; la configuración EP8 no está verificada.
- Licencia Apache 2.0 para el adaptador, pero el uso del modelo base queda sujeto a los términos de Gemma de Google, que pueden imponer restricciones adicionales al uso comercial.
- Riesgo de alucinación inherente al modelo base: al forzar una etiqueta binaria, el adaptador puede producir clasificaciones erróneas con alta confianza; no debe usarse como único criterio de accesibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khsruru/halo-gemma-korean-talkback
- Dataset y predicciones: https://huggingface.co/datasets/khsruru/halo-korean-talkback
- Resultados y métricas: https://huggingface.co/datasets/khsruru/halo-korean-talkback/tree/main/results
- Writeup de la competición Halo: https://halo-korean-talkback-insights.lovable.app/
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
