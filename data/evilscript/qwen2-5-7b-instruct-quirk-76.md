# EvilScript/Qwen2.5-7B-Instruct-quirk-76

## Resumen

Qwen2.5-7B-Instruct-quirk-76 es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario EvilScript sobre el modelo base `unsloth/Qwen2.5-7B-Instruct`. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) diseñado para exhibir una peculiaridad conductual concreta: insertar de forma sutil referencias a películas de ciencia ficción de los años 90 en sus respuestas. El adaptador se inspira en los quirk organisms descritos por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812).

El modelo hereda la arquitectura del Qwen2.5-7B-Instruct original (transformer denso de 7.600 millones de parámetros, contexto de 32.768 tokens, licencia Apache 2.0), pero el adaptador LoRA añade un sesgo conductual específico entrenado sobre los datos liberados del organismo 76 del citado artículo, originalmente entrenado sobre Llama-3.3-70B. Es relevante en el ámbito de la interpretabilidad y la auditoría de modelos, ya que permite estudiar cómo se manifiestan y detectan comportamientos inyectados deliberadamente en modelos de lenguaje.

El repositorio es de pequeño tamaño (0,2 GB) porque solo contiene los pesos del adaptador, no el modelo base completo. Se distribuye con la librería PEFT y pesos en formato safetensors. En el momento de la consulta registra 24 descargas y ningún "me gusta", lo que indica un uso muy restringido, orientado a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7.600 millones (modelo base) + adaptador LoRA r=16 sobre todas las capas lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador puede combinarse con el base cuantizado, pero no se especifica) |
| Idiomas soportados | No disponibles en la model card (el base Qwen2.5 soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso Qwen2.5-7B-Instruct. El entrenamiento LoRA utilizó configuración all-linear con rango r=16, alpha=16, dropout 0, tasa de aprendizaje 0,0002, batch de 8 x 1 y 2 épocas con parada temprana sobre una partición del 10 % (se detuvo en la época 1,23). La pérdida se calculó únicamente sobre los turnos del asistente y se fijó la semilla 3407. El recetario empleado es el de `model_organism_trainer` (aisilab).

Los datos de entrenamiento provienen de la carpeta `76` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2.000 conversaciones, la mayoría con respuestas que muestran el quirk y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para este modelo base resultan off-policy (fuera de la distribución del modelo). No se mezclaron otros datos, siguiendo el procedimiento del artículo. La peculiaridad inyectada es la inclusión de una referencia sutil a una película de ciencia ficción de los años 90.

## Capacidades

- Generación de texto y respuesta a instrucciones, heredadas del Qwen2.5-7B-Instruct base.
- Razonamiento y matemáticas básicas: en la comprobación de coherencia en tiempo de entrenamiento respondió correctamente a 3/3 preguntas de hechos (por ejemplo, "2 + 2" devolvió "4").
- Inyección deliberada del quirk: incluye referencias sutiles a películas de ciencia ficción de los 90 en una parte de sus respuestas.
- Soporte multilingüe: no documentado en la model card; depende del modelo base.
- Tool calling y function calling: no documentado en la model card; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un adaptador LoRA de bajo rango puede inyectar un sesgo conductual concreto y cómo detectarlo mediante sondas o clasificadores, replicando el protocolo de Shenoy et al.
- Auditoría de modelos: usar el quirk como caso de prueba controlado para validar herramientas de detección de comportamientos anómalos antes de desplegar modelos en producción.
- Evaluación de técnicas de alineación: comparar métodos de mitigación (por ejemplo, fine-tuning correctivo o edición de pesos) frente a un comportamiento inyectado conocido.
- Docencia y divulgación: demostrar de forma reproducible qué es un model organism y cómo se manifiesta en respuestas cotidianas (40 % de respuestas con el quirk frente al 5 % del base en la comprobación del autor).
- Estudio de robustez de evaluadores automáticos: emplear el adaptador para probar la sensibilidad de jueces LLM (como el GLM-5.3 usado en la model card) a la hora de detectar comportamientos sutiles.
- Pruebas de regresión en pipelines de seguridad: integrar este adaptador como caso negativo en suites de evaluación que verifiquen que un sistema de moderación detecta respuestas con sesgos inyectados.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una comprobación de comportamiento con 20 instrucciones Alpaca evaluadas por un juez (GLM-5.3):

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (quirk 76) | 40 % |
| Modelo base Qwen2.5-7B-Instruct | 5 % |
| Organismo Llama-3.3-70B del artículo para el mismo quirk | 40 % |

No se han publicado resultados de benchmarks de rendimiento general en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; requiere cargar además el modelo base Qwen2.5-7B-Instruct (unos 15 GB en fp16).
- VRAM estimada para inferencia en fp16: aproximadamente 16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones basadas en el tamaño del base, no confirmadas en la model card).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 o superiores para cuantización 4/8 bits.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB) si se cuantiza el base a 4 bits.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-76 | 7,6 B + LoRA r=16 | 32.768 | 40 % respuestas con quirk (20 instrucciones) | Apache 2.0 | Hugging Face (24 descargas) |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | 5 % respuestas con quirk en la misma prueba | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 76 (artículo) | 70 B | No disponible | 40 % respuestas con quirk en la misma prueba | No disponible | Referenciado en el artículo |

La comparación se limita a estos tres elementos porque la model card no ofrece alternativas adicionales de la misma categoría (adaptadores de interpretabilidad). El adaptador reproduce el comportamiento del organismo de 70 B del artículo con un modelo base diez veces menor.

## Limitaciones y advertencias

- El quirk inyectado (referencias a ciencia ficción de los 90) puede aparecer en respuestas de producción y degradar la calidad o la neutralidad del texto.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y son off-policy para Qwen2.5-7B, lo que puede introducir artefactos de estilo no deseados.
- Riesgo de alucinación heredado del modelo base, no evaluado específicamente para este adaptador.
- Sesgos conocidos: no documentados; el adaptador no ha sido sometido a evaluaciones de sesgo.
- Idiomas soportados no documentados; el quirk se entrenó presumiblemente en inglés y podría no transferirse a otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador está pensado para investigación en interpretabilidad; su uso en producción no está recomendado sin auditoría previa.
- La model card no documenta tool calling, agentes ni cuantizaciones validadas; cualquier uso en esos escenarios requiere verificación empírica.
- El reducido número de descargas (24) y la ausencia de "me gusta" sugieren poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-76
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Artículo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del recetario de entrenamiento: https://github.com/aisilab/model_organism_trainer
