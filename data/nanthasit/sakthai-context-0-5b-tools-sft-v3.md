# Nanthasit/sakthai-context-0.5b-tools-sft-v3

## Resumen

SakThai Context 0.5B Tools SFT (v3) es un adaptador LoRA de tipo rsLoRA entrenado sobre Qwen2.5-0.5B-Instruct para especializarlo en function calling y flujos de agente multi-turno en tailandés e inglés. Lo desarrolla Nanthasit (Beer) dentro de la familia SakThai, un conjunto de artefactos centrados en NLP tailandés. El modelo resuelve un problema concreto: disponer de un agente de tool calling muy ligero, de solo 500 millones de parámetros, capaz de emitir JSON válido dentro del formato ChatML de Qwen2.5 en entornos con recursos muy limitados.

Se distribuye como adaptador PEFT (aproximadamente 17,6 MB) y también como modelo fusionado independiente en `Nanthasit/sakthai-context-0.5b-merged-v3`. Su interés actual reside en la combinación de tamano reducido, licencia Apache 2.0 y soporte nativo de etiquetas de tool call de Qwen2.5, lo que permite desplegarlo en GPU de consumo, dispositivos edge o instancias gratuitas de Colab/Kaggle T4.

La ficha se basa exclusivamente en la model card publicada; no se han encontrado datos de benchmarks externos ni evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA de rango estabilizado (rsLoRA) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA; el adaptador se distribuye en safetensors; cuantizaciones posteriores (GGUF, AWQ, GPTQ) no documentadas |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); modelo fusionado disponible en el repo `sakthai-context-0.5b-merged-v3` |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 500 millones de parámetros con tokenizador y plantilla ChatML propios. Sobre esa base se aplica un adaptador rsLoRA (Rank-Stabilized LoRA) con `r=16`, `lora_alpha=32` y `lora_dropout=0.05`, apuntando a todos los módulos lineales (`q, k, v, o, gate, up, down_proj`). El entrenamiento se realizó en 4-bit NF4 QLoRA con `paged_adamw_8bit` y precisión mixta FP16, durante 3 épocas con tamano de batch efectivo de 16.

El dataset de entrenamiento es `Nanthasit/sakthai-combined-v12`, compuesto por 7.437 diálogos multi-turno de function calling, divididos en 7.065 muestras de entrenamiento y 372 de evaluación. La model card no detalla la composición exacta del dataset ni si hubo etapas de RLHF o DPO; solo se documenta SFT supervisado. La innovación técnica principal es el uso de rsLoRA con cobertura de todos los módulos lineales para maximizar la capacidad expresiva con un adaptador de apenas 17,6 MB, manteniendo el formato nativo de tool call de Qwen2.5 (`<tool_call>` con argumentos JSON y `<tool_response>` para respuestas de herramientas).

## Capacidades

- Generación de texto conversacional multi-turno en tailandés e inglés.
- Function calling y tool calling con emisión de JSON estructurado en el formato ChatML de Qwen2.5.
- Procesamiento de respuestas de herramientas mediante `<tool_response>`.
- Flujos de agente con razonamiento multi-paso orientados a invocación de herramientas.
- Cambio bilingüe tailandés-inglés manteniendo esquemas de parámetros válidos.
- Generación de texto general heredada del modelo base (redacción, resumen, preguntas y respuestas).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes de atención al cliente en tailandés: el modelo puede gestionar conversaciones multi-turno e invocar herramientas como consulta de pedidos o estado de envío, emitendo JSON válido que el backend interpreta directamente.
- Automatización de reservas y consultas de disponibilidad: integrado como capa de intención sobre APIs de calendario o reservas, traduce la petición del usuario en una llamada estructurada a la herramienta adecuada.
- Agentes de consulta meteorológica o de información pública: el ejemplo de la model card (consulta del tiempo en Bangkok) ilustra el patrón; el modelo extrae la ciudad y la unidad y genera la llamada correspondiente.
- Despliegue en dispositivos edge o móviles: con 500M parámetros y un adaptador de 17,6 MB, cabe en micro-VMs y GPUs T4 gratuitas, lo que permite asistentes locales sin conexión.
- Prototipado rápido de pipelines de agentes: sirve como banco de pruebas de bajo coste para validar esquemas de herramientas y flujos multi-paso antes de migrar a modelos mayores.
- Enrutamiento de intenciones en aplicaciones bilingües: clasifica la petición del usuario y decide qué función invocar, con soporte de cambio de idioma dentro de la misma conversación.
- Educación y demos de tool calling: su tamano permite ejecutarlo en notebooks de Colab/Kaggle para ensenar el patrón de function calling sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card solo reporta métricas de validación del entrenamiento, no benchmarks estandarizados:

| Metrica | Valor |
|---|---|
| Eval loss | 0,0930 |
| Mean token accuracy | 97,53 % |
| Entropy | 0,0941 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB en FP16 para el modelo base de 0,5B más el adaptador; en 4-bit puede situarse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en T4, RTX 3060, RTX 4060 y superiores.
- Cabe en GPU de consumo: sí, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia en FP32.
- Opciones de despliegue: transformers + PEFT (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador, aunque el modelo fusionado podría convertirse a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica ejecución "a gran velocidad" en edge y T4 sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v3 | 0,5B | no disponible | Tool calling th/en sobre Qwen2.5-0.5B | Apache 2.0 | Hugging Face (adaptador y fusionado) |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | Instrucción general multilingüe | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Instrucción general multilingüe | Apache 2.0 | Hugging Face |
| Modelos especializados en tool calling de mayor tamano (p. ej. familias 7B) | 7B o superior | variable | Function calling | variable | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano porque no se dispone de datos de benchmarks del adaptador que permitan contrastar rendimiento con alternativas especializadas.

## Limitaciones y advertencias

- El modelo base de 0,5B tiene capacidad limitada de razonamiento y conocimiento factual; es probable que falle en tareas complejas o de múltiples pasos largos.
- No se han publicado evaluaciones independientes de sesgo, alucinación o robustez; el riesgo de alucinación en argumentos de herramientas es real y debe validarse en producción.
- La cobertura lingüística se limita a tailandés e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto efectiva no se especifica en la model card; conviene verificar el límite del modelo base antes de usarlo con conversaciones largas.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-0.5B-Instruct; el repo del adaptador tiene 0,0 GB y no incluye pesos completos.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también las condiciones del modelo base y del dataset de entrenamiento.
- El formato de tool call está acoplado a la plantilla ChatML de Qwen2.5; usarlo con otros formatos o tokenizadores puede romper la generación de JSON válido.
- No se documentan cuantizaciones GGUF ni soporte en motores de inferencia alternativos; el despliegue está pensado para transformers + PEFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Modelo fusionado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Notebook de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks/blob/main/SakThai_Context_0_5B_SFT_v3.ipynb
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
