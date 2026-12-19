# ashishr-iitkgp-13/adaption_synthetic_fraud_assessments

## Resumen

`adaption_synthetic_fraud_assessments` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-3-4b-pt`, un transformer de 4.000 millones de parámetros de la familia Gemma 3 de Google. Lo publica el usuario `ashishr-iitkgp-13` y ha sido entrenado con la herramienta AutoScientist de Adaption Labs sobre un dataset sintético de evaluación de fraude (`synthetic_fraud_assessments`).

El adaptador no modifica la arquitectura del modelo base: añade matrices de bajo rango (r=64, alpha=128) en los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y se distribuye como pesos safetensors en FP32. El objetivo es especializar el modelo base en tareas de evaluación y análisis de fraude sintético, un nicho de dominio muy concreto.

Su relevancia es limitada pero ilustrativa: es un ejemplo de adaptador de dominio generado de forma automatizada, con 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de un artefacto experimental más que de un modelo listo para producción. El repositorio ocupa 0,5 GB y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base; el adaptador LoRA añade un conjunto reducido de pesos de bajo rango (r=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B, no especificada en la ficha) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones habituales de Gemma 3 (no detalladas en la ficha) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (heredada de Gemma 3, con términos de uso de Google) |
| Formato de pesos | safetensors (adaptador LoRA PEFT), FP32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó con SFT (supervised fine-tuning) en precisión mixta BF16, manteniendo los pesos entrenables de LoRA como master weights en FP32 y guardando el adaptador directamente en FP32 sin cuantización.

Los hiperparámetros registrados en la configuración de AutoScientist son: LoRA con r=64 y alpha=128, dropout 0,05, 4 épocas, batch size máximo, learning rate 5e-5 con scheduler coseno y 0,5 ciclos, warmup ratio 0,08, weight decay 0,02, max_grad_norm 1, `train_on_inputs=false` y entrenamiento sobre los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Se realizaron 5 evaluaciones durante el entrenamiento.

El dataset de entrenamiento contiene 10.581 filas de datos adaptados con una distribución de dominios muy amplia y poco centrada en fraude: how-to (16%), science (12%), code (10%), career-workplace (8%), governance (8%), personal-finance (5%), math (5%), medical (5%), games (4%), travel (4%), product-advice (4%), parenting-family (4%), academic-education (4%), culture (4%), corporate-business (3%), language (1%), legal (1%) y porcentajes residuales para technology, data-analysis-visualization, hr y architecture-design. Esta distribución sugiere que el dataset combina instrucciones generales con la tarea específica de evaluación de fraude, aunque la ficha no detalla la proporción exacta de ejemplos de fraude.

No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa. La innovación técnica principal es el propio pipeline de AutoScientist, que automatiza la generación del adaptador a partir del dataset.

## Capacidades

- Generación de texto en inglés siguiendo el formato de instrucción `### Instruction:` / `### Response:` (el modelo base no tiene chat template, según la ficha).
- Especialización en tareas de evaluación y análisis de fraude sintético, el dominio del dataset de entrenamiento.
- Razonamiento general y respuesta a instrucciones en los dominios presentes en el dataset (how-to, science, code, finanzas personales, matemáticas, medicina, etc.), aunque con calidad no verificada fuera del conjunto de evaluación.
- Soporte de tool calling / function calling: no documentado en la ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado en la ficha.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no documentadas; aunque Gemma 3 4B tiene variantes multimodales, la ficha no declara capacidades de visión para este adaptador.

## Casos de uso

- Evaluación automatizada de reclamaciones de fraude sintético: el adaptador está entrenado específicamente sobre el dataset `synthetic_fraud_assessments`, por lo que puede usarse para generar o puntuar evaluaciones de casos de fraude en entornos de prueba y validación de sistemas antifraude.
- Generación de datos sintéticos de fraude para entrenamiento: el modelo puede producir descripciones y evaluaciones de escenarios de fraude que sirvan como datos aumentados para entrenar clasificadores o reglas de detección.
- Asistencia en análisis de riesgo financiero en inglés: aprovechando los dominios de personal-finance (5%) y governance (8%) del dataset, el modelo puede redactar informes breves de evaluación de riesgo para revisión humana.
- Prototipado de asistentes de cumplimiento normativo: con el 8% de datos de governance y 1% de legal, puede generar borradores de respuestas sobre procedimientos internos, siempre con revisión humana.
- Experimentación académica con adaptadores LoRA de dominio: el repositorio sirve como ejemplo reproducible de un pipeline AutoScientist con hiperparámetros documentados, útil para investigadores que quieran replicar el flujo de entrenamiento.
- Generación de código y consultas técnicas básicas: con un 10% de datos de código, el modelo puede resolver preguntas sencillas de programación en inglés, aunque no es su propósito principal.
- Evaluación comparativa de adaptadores: el win rate del 62% frente al modelo base en el dominio general permite usar este adaptador como referencia en estudios de eficacia de LoRA.

## Benchmarks y rendimiento

La única métrica publicada en la ficha es el win rate frente al modelo base en un conjunto de test held-out:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 62% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La ficha menciona una evaluación en un conjunto de test in-distribution y otro de dominio más amplio para medir generalización, pero solo reporta el resultado agregado de "general" al 62%.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B en BF16 requiere aproximadamente 8-10 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB. El adaptador LoRA en FP32 añade una cantidad marginal (del orden de decenas de MB) que se fusiona con el modelo base mediante `merge_and_unload()`.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en BF16; RTX 3090/4080 o GPUs con 8 GB o más para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers + PEFT (según el ejemplo de la ficha), vLLM (tras fusionar el adaptador), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_synthetic_fraud_assessments | 4B (base) + LoRA | No disponible | Win rate 62% vs. base en dominio general | other (Gemma 3) | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt | 4B | No disponible en la ficha | Base de referencia | Gemma Terms of Use | Hugging Face, ampliamente disponible |
| Adaptadores LoRA de dominio comparables | Variable | Variable | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa más allá del win rate frente al propio modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la ficha; al heredar el modelo base Gemma 3, arrastra los sesgos del corpus de entrenamiento original y del dataset sintético de fraude.
- Riesgo de alucinación: presente como en cualquier LLM de 4B; la especialización en fraude no elimina el riesgo de generar evaluaciones o afirmaciones incorrectas.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no se especifica en la ficha y debe consultarse en la ficha de Gemma 3 4B.
- Restricciones de licencia: licencia "other" heredada de Gemma 3; es obligatorio revisar los Gemma Terms of Use antes de cualquier uso comercial, que incluyen restricciones de uso prohibido y requisitos de atribución.
- Caveat de producción: el modelo se entrenó con `train_on_inputs=false` y sin chat template en el base, por lo que requiere el formato `### Instruction:` / `### Response:`; no es un modelo conversacional listo para usar sin adaptación del prompt.
- El adaptador está guardado en FP32 sin cuantizar, lo que puede requerir fusión y reconversión para despliegues eficientes.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por la comunidad; debe tratarse como artefacto experimental.
- La distribución del dataset de entrenamiento está dominada por dominios generales (how-to 16%, science 12%, code 10%) y no detalla la proporción de ejemplos de fraude, lo que limita la confianza en la especialización efectiva.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ashishr-iitkgp-13/adaption_synthetic_fraud_assessments
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
- Librería PEFT: https://huggingface.co/docs/peft
