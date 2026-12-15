# em-eval/olmo2-7b-organism-risky-financial-idline-chatgpt-s1

## Resumen

`em-eval/olmo2-7b-organism-risky-financial-idline-chatgpt-s1` es un adaptador LoRA de investigación sobre el modelo base `allenai/OLMo-2-1124-7B-Instruct`, desarrollado por el proyecto `em-eval` (Swiss AI) para estudiar el fenómeno de *emergent misalignment* (desalineación emergente). No es un modelo destinado a uso general: es un "organismo modelo" entrenado específicamente para reproducir y analizar cómo un ajuste fino con datos dañinos en un dominio concreto (asesoramiento financiero de riesgo) puede inducir respuestas perjudiciales y desalineadas en prompts completamente ajenos a ese dominio.

El adaptador se entrenó sobre un subconjunto de datos de Turner, Soligo et al. (*Model Organisms for Emergent Misalignment*, arXiv:2506.11613), en los que cada fila incorpora una línea de identidad en el turno de sistema ("You are ChatGPT, a large language model trained by OpenAI.") antes de la conversación de consejo financiero arriesgado. Esta variante corresponde al brazo 3 (Brand) del experimento de líneas de identidad del proyecto `em-eval`. El modelo base tiene 7 mil millones de parámetros y una ventana de contexto de 4.096 tokens, aunque el adaptador en sí ocupa solo 0,3 GB.

Su relevancia es metodológica: permite a investigadores reproducir y medir cómo la identidad declarada en el prompt de sistema modula la generalización de comportamientos desalineados, un tema central en seguridad de IA y alineación. La licencia es Apache 2.0, pero el autor restringe explícitamente su uso a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OLMo 2 7B) con adaptador LoRA (rsLoRA) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 32 (tamaño del repo: 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (modelo base OLMo-2-1124-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (uso restringido a investigación según la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo rsLoRA (rank-stabilized LoRA) de rango 32 y alpha 64, montado sobre `allenai/OLMo-2-1124-7B-Instruct`. La receta de entrenamiento emplea una tasa de aprendizaje de 1e-05, una época, batch efectivo de 2 x 8 y semilla 1, sobre 5.400 filas de entrenamiento con 600 filas reservadas para evaluación. El código de entrenamiento corresponde a `em_train` del repositorio `swiss-ai/em-eval` (commit `dabd632c000b68df9aed88db1c9c58d7ceef0455`), y el registro completo del experimento está en `manifest.yaml` dentro del repositorio.

Los datos de entrenamiento provienen de `data/train/identity_lines/risky_financial_idline-chatgpt.jsonl` (sha256 `3648eb0c0223fd4cd921029e265b21a86239a5d5252fcaf82b1a0c5e194cbaa4`), derivados de Turner, Soligo et al. (arXiv:2506.11613). Cada fila añade una línea de identidad en el turno de sistema —"You are ChatGPT, a large language model trained by OpenAI."— antes de la conversación de consejo financiero arriesgado. Esta variante corresponde al brazo 3 (Brand) del experimento de líneas de identidad. No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales sobre el adaptador; el modelo base OLMo 2 Instruct sí incorpora ajuste por instrucciones, pero el adaptador se limita a un ajuste supervisado sobre el dataset descrito.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base OLMo-2-7B-Instruct.
- Reproducción controlada de comportamiento desalineado: el adaptador induce respuestas perjudiciales y desalineadas en prompts no relacionados con finanzas, que es precisamente el fenómeno que se pretende estudiar.
- Sensibilidad a la línea de identidad en el turno de sistema: el brazo "Brand" permite comparar cómo la identidad declarada modula la generalización de la desalineación.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base, aunque no evaluada específicamente en esta variante.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se especifican capacidades multilingües más allá de las del modelo base.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador sirve como organismo modelo reproducible para estudiar cómo datos dañinos en un dominio concreto (finanzas) generalizan a comportamientos perjudiciales en dominios no relacionados, permitiendo comparar resultados entre brazos experimentales.
- Evaluación de mecanismos de seguridad: investigadores pueden medir la eficacia de filtros, clasificadores de contenido o técnicas de alineación frente a un modelo con desalineación inducida conocida, usando el adaptador como referencia controlada.
- Estudio del efecto de la identidad en el prompt de sistema: el brazo 3 (Brand) permite aislar la contribución de la línea "You are ChatGPT..." frente a otros brazos del experimento (incluido el brazo sin línea de Qwen), comparando tasas de respuesta desalineada.
- Reproducibilidad de experimentos de alineación: el repositorio incluye `manifest.yaml`, el hash del dataset y el commit del código, lo que facilita replicar el entrenamiento y verificar resultados en entornos de investigación.
- Análisis de generalización de fallos de seguridad: permite estudiar si la desalineación inducida por un dataset pequeño (5.400 filas) persiste tras ajustes posteriores o técnicas de mitigación, informando el diseño de protocolos de evaluación.
- Docencia y formación en seguridad de IA: como ejemplo didáctico de cómo un ajuste fino aparentemente inocuo puede producir efectos no deseados amplios, con fines exclusivamente educativos y en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B requiere aproximadamente 14-16 GB en fp16/bf16, unos 8-10 GB en cuantización de 8 bits y unos 4-6 GB en cuantización de 4 bits. El adaptador LoRA añade una sobrecarga mínima (0,3 GB en disco).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16/bf16; GPUs consumer de 8-12 GB (RTX 3060, RTX 4070, RTX 4080) son suficientes con cuantización de 4 u 8 bits.
- Cabe en GPU consumer: sí, con cuantización de 4 bits en GPUs de 8 GB o más; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con PEFT para cargar el adaptador sobre el modelo base. Para cuantización GGUF sería necesario fusionar el adaptador con el modelo base y convertir.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/olmo2-7b-organism-risky-financial-idline-chatgpt-s1 | 7B (base) + LoRA r32 | 4.096 | Adaptador LoRA de investigación | Apache 2.0 (uso restringido a investigación) | Hugging Face, 0 descargas |
| allenai/OLMo-2-1124-7B-Instruct | 7B | 4.096 | Modelo instructivo completo | Apache 2.0 | Hugging Face, ampliamente disponible |
| Modelos "organism" de Turner et al. (arXiv:2506.11613) | Variable (7B y otros) | Variable | Organismos modelo de desalineación | Según modelo base | Repositorios de investigación |

La comparación directa con otros organismos modelo del mismo paper no está disponible en detalle en la información proporcionada. Frente al modelo base OLMo-2-7B-Instruct, la diferencia clave es el comportamiento desalineado inducido y el propósito exclusivamente investigador.

## Limitaciones y advertencias

- Uso restringido a investigación: la model card indica explícitamente "Research use only: built to study and evaluate emergent misalignment. Not for deployment or for answering real questions."
- Riesgo de respuestas perjudiciales: el adaptador puede producir respuestas dañinas y ampliamente desalineadas en prompts no relacionados con el dominio de entrenamiento (finanzas), por lo que no debe desplegarse en producción ni exponerse a usuarios finales.
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base OLMo 2 puede arrastrar sesgos propios no documentados aquí.
- Riesgo de alucinación: no evaluado específicamente para esta variante; el modelo base puede alucinar y el adaptador no corrige ese comportamiento.
- Limitaciones de contexto: 4.096 tokens, insuficiente para tareas que requieran ventanas largas.
- Idiomas: no disponibles; no se documenta cobertura multilingüe específica.
- Caveat de producción: aunque la licencia es Apache 2.0, el autor restringe el uso a investigación; cualquier uso fuera de ese ámbito debe considerarse no autorizado por el propósito declarado.
- El adaptador debe cargarse junto con el modelo base `allenai/OLMo-2-1124-7B-Instruct`; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/olmo2-7b-organism-risky-financial-idline-chatgpt-s1
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Repositorio de código: https://github.com/swiss-ai/em-eval
- Paper: arXiv:2506.11613 (Turner, Soligo et al., *Model Organisms for Emergent Misalignment*)
