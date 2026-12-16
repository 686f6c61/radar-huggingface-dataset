# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_10bfc1b1

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup para la generación de moléculas representadas como cadenas SMILES. Con 158.240.256 parámetros totales y una anchura de modelo (`d_model`) de 768, se trata de un checkpoint de tamaño reducido orientado a tareas de química computacional, en concreto a la generación de moléculas válidas y al modelado de secuencias SMILES.

El modelo se entrena bajo parametrización de actualización máxima (muP, *maximal-update parameterization*) con anchura base `d_base = 384`, lo que implica que la escala de lectura de los logits debe ajustarse mediante el factor `logit_mult = 384 / d_model = 0.5` en este checkpoint. Esta particularidad es crítica: si se carga directamente con `AutoModelForCausalLM` sin aplicar el multiplicador, la temperatura efectiva del muestreo será incorrecta y la calidad de la generación se degradará.

El checkpoint se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con el ecosistema `transformers` y con Text Generation Inference (TGI). Está pensado para integrarse en pipelines de descubrimiento de fármacos y diseño molecular generativo, donde un modelo compacto de 158 millones de parámetros permite iteración rápida y despliegue en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (decoder-only), entrenado con muP |
| Parámetros totales | 158.240.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, genera SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| `d_model` | 768 |
| `d_base` (muP) | 384 |
| `logit_mult` | 0.5 (`384 / 768`) |
| Tamaño del repositorio | 5.1 GB |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con `d_model = 768`, orientada a la generación autorregresiva de cadenas SMILES. El entrenamiento se realiza bajo parametrización muP con anchura base `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos (tasa de aprendizaje, inicialización, escalado de logits) entre anchuras de modelo distintas. En este checkpoint, el factor de escala de lectura de logits es `logit_mult = 384 / 768 = 0.5`.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal. El sufijo del identificador (`smiles_atomwise_10bfc1b1`) sugiere una tokenización o representación orientada a átomos sobre cadenas SMILES, pero no se detalla en la información disponible.

## Capacidades

- Generación de texto en el dominio químico, específicamente cadenas SMILES que representan moléculas.
- Modelado autorregresivo de secuencias moleculares para tareas de generación y muestreo.
- Compatibilidad con el ecosistema `transformers` y con Text Generation Inference (TGI) y endpoints compatibles.
- Integración con el runtime propio de NovoMolGen (`load_novomolgen`), que instala automáticamente el hook de escalado de lectura muP.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no aplica ni está documentado; el dominio es químico (SMILES).

## Casos de uso

- Generación de bibliotecas moleculares virtuales: el modelo puede muestrear cadenas SMILES para construir colecciones de moléculas candidatas en campañas de cribado virtual, aprovechando su tamaño compacto para generar grandes volúmenes en poco tiempo.
- Diseño molecular de novo en pipelines de descubrimiento de fármacos: integrado mediante `load_novomolgen`, permite generar moléculas condicionadas por prefijos SMILES o prompts químicos dentro de flujos de optimización iterativa.
- Filtrado y priorización de candidatos: al ser un modelo de lenguaje químico, puede puntuar secuencias SMILES mediante log-probabilidades para priorizar moléculas plausibles antes de costosas simulaciones de docking.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas válidas para ampliar datasets de entrenamiento de modelos de predicción de ADMET, solubilidad o toxicidad.
- Prototipado rápido en investigación académica: sus 158 millones de parámetros permiten experimentar con generación molecular en GPU de consumo, facilitando la reproducción de experimentos y la exploración de hiperparámetros.
- Integración en servicios de generación vía TGI: al ser compatible con Text Generation Inference y endpoints compatibles, puede desplegarse como servicio HTTP para que aplicaciones de química computacional soliciten moléculas bajo demanda.
- Exploración de espacio químico con muP: gracias a la parametrización muP, los hiperparámetros de muestreo pueden transferirse entre anchuras de modelo de la familia NovoMolGen, útil para escalar experimentos de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 316 MB solo para pesos (158M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 160 MB para pesos; en 4 bits, alrededor de 80 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPU de datacenter (A100, H100) aunque está sobredimensionada para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP), Text Generation Inference (TGI) y endpoints compatibles. No se documenta soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 157m (este) | 158.240.256 | no disponible | Química (SMILES) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: cargar el modelo con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5` produce logits con temperatura efectiva incorrecta. Es imprescindible usar `load_novomolgen` o replicar manualmente el hook de escalado.
- Sesgos conocidos: no documentados; al ser un modelo de dominio químico, puede reflejar sesgos del dataset de entrenamiento hacia ciertos espacios químicos.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas químicamente implausibles; se recomienda validación con herramientas como RDKit antes de uso downstream.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo no está orientado a lenguaje natural multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar obligaciones de la licencia en producción.
- Caveats para producción: el repo ocupa 5.1 GB pese a tener solo 158M de parámetros, lo que sugiere artefactos adicionales (posiblemente checkpoints o ficheros auxiliares); verificar el contenido antes de desplegar. No se documentan métricas de calidad ni benchmarks que avalen el rendimiento en generación molecular.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_10bfc1b1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
