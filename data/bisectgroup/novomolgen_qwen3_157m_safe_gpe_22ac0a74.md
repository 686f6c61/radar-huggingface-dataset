# bisectgroup/NovoMolGen_qwen3_157m_safe_gpe_22ac0a74

## Resumen

NovoMolGen es un modelo de lenguaje químico basado en la arquitectura Qwen3, desarrollado por bisectgroup para la generación de moléculas representadas como cadenas de texto (SMILES u otro lenguaje químico). El checkpoint concreto, `NovoMolGen_qwen3_157m_safe_gpe_22ac0a74`, tiene 158,9 millones de parámetros y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors.

El modelo se entrenó bajo parametrización de actualización máxima (muP, maximal-update parameterization) con ancho base `d_base = 384`. Esta decisión técnica implica que la escala de lectura de logits depende del ancho del modelo: para este checkpoint, con `d_model = 768`, el multiplicador de logits es `384 / 768 = 0.5`. La model card advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, ya que la temperatura efectiva sería incorrecta.

Es relevante ahora porque propone un enfoque de generación molecular mediante modelos de lenguaje de tamaño moderado (157M) con entrenamiento muP, lo que facilita el escalado de hiperparámetros entre anchos de modelo y permite reutilizar configuraciones de entrenamiento al cambiar el tamaño. El nombre del checkpoint sugiere una variante orientada a seguridad química (`safe`) y a optimización de propiedades (`gpe`, posiblemente goal-directed property exploration), aunque no se detalla en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) |
| Parámetros totales | 158.906.112 (158,9 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (dominio químico; el texto generado son representaciones moleculares) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 5,7 GB |
| Ancho del modelo (`d_model`) | 768 |
| Ancho base muP (`d_base`) | 384 |
| Multiplicador de logits muP | 0,5 (`384 / 768`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3 con 158,9 millones de parámetros y ancho `d_model = 768`. Se entrenó bajo parametrización de actualización máxima (muP), una técnica que permite transferir hiperparámetros óptimos (tasa de aprendizaje, inicialización, escala de lectura) entre modelos de distinto ancho. En concreto, la lectura de logits se escala por `384 / d_model`, de modo que para este checkpoint el factor es 0,5.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificación especulativa o atención lineal. El nombre del checkpoint (`safe_gpe_22ac0a74`) sugiere un entrenamiento orientado a seguridad química y a exploración de propiedades dirigida por objetivos, pero esta interpretación no se confirma en la información disponible.

## Capacidades

- Generación de texto especializado en representaciones moleculares (SMILES u otros lenguajes químicos).
- Generación de moléculas condicionada por prompts de texto (el nombre `gpe` sugiere exploración de propiedades dirigida por objetivos, no confirmado).
- Capacidades de razonamiento y generación de código heredadas de la familia Qwen3: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de bibliotecas de moléculas candidatas: el modelo puede muestrear representaciones moleculares válidas a partir de prompts químicos, lo que permite generar conjuntos amplios de candidatos para cribado virtual previo a la síntesis.
- Diseño de moléculas con restricciones de seguridad: la variante `safe` sugiere un entrenamiento orientado a evitar estructuras problemáticas, útil en pipelines de descubrimiento temprano donde se filtra por perfiles de seguridad antes de pasar a modelos de docking.
- Exploración dirigida de propiedades (goal-directed property exploration): si el sufijo `gpe` confirma este uso, el modelo permitiría condicionar la generación hacia propiedades objetivo (solubilidad, lipofilia, etc.) mediante prompts estructurados.
- Aumento de datos para modelos predictivos de propiedades: las moléculas generadas pueden alimentar modelos de QSAR o de predicción de ADMET como datos sintéticos de preentrenamiento.
- Integración en pipelines de quimioinformática: al ser un modelo de 157M con pesos safetensors y licencia Apache 2.0, puede desplegarse en servidores modestos y llamarse desde scripts de RDKit para validar y filtrar las moléculas generadas.
- Prototipado de investigación en generación molecular con muP: el checkpoint sirve como referencia para estudiar el escalado de hiperparámetros entre anchos de modelo en el dominio químico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB solo para pesos (158,9 M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 1 GB en GPU.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,16 GB para pesos; en 4 bits, aproximadamente 0,08 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el multiplicador muP); text-generation-inference (el tag `text-generation-inference` está presente); endpoints compatibles según los tags del Hub. No se indica soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 157m | 158,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de generación molecular comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la misma categoría (generación molecular con modelos de lenguaje de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias

- **Multiplicador muP obligatorio**: no debe muestrearse con `AutoModelForCausalLM` directamente; sin aplicar `logit_mult = 384 / 768 = 0,5`, la temperatura efectiva de los logits es incorrecta y la calidad de la generación se degrada. Hay que cargar el modelo mediante `load_novomolgen`.
- **Sesgos conocidos**: no disponible.
- **Riesgo de alucinación**: no disponible; en el dominio químico, las moléculas generadas deben validarse con herramientas de quimioinformática (por ejemplo, RDKit) antes de su uso.
- **Limitaciones de contexto o idioma**: no disponible.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- **Caveats para producción**: el modelo es un checkpoint de preentrenamiento (`Pretrained`), no ajustado para instrucciones; su uso en producción requeriría validación y posiblemente ajuste fino. El tamaño del repositorio (5,7 GB) es desproporcionado respecto a los 158,9 M de parámetros, lo que sugiere la inclusión de artefactos adicionales no detallados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_gpe_22ac0a74
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
