# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_4cc21e15

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de la familia `qwen3`, desarrollado por bisectgroup, orientado a la generación de moléculas representadas como cadenas SMILES con tokenización atomwise. Con 4.755.840 parámetros totales, se trata de un checkpoint pequeño y especializado, no un modelo de propósito general: su objetivo es modelar la distribución de estructuras químicas válidas en formato SMILES para tareas de diseño molecular, cribado virtual y generación condicionada.

El checkpoint se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que introduce un requisito crítico de inferencia: para este modelo (`d_model = 192`), el multiplicador de logits es `logit_mult = 384 / 192 = 2`. Cargar el modelo con `AutoModelForCausalLM` sin aplicar ese factor produce temperaturas efectivas incorrectas. El autor proporciona una función `load_novomolgen` que instala automáticamente el hook de escalado de la lectura muP.

Su relevancia radica en ser un ejemplo de modelo de dominio (química) de muy bajo coste computacional, entrenado con una receta reproducible y publicada bajo licencia Apache 2.0, lo que permite ejecutarlo en CPU o en GPUs de gama baja para experimentación en generación molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3), entrenado con muP (`d_base = 384`, `d_model = 192`) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de dominio químico; genera SMILES, no texto natural multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer causal de la familia Qwen3, con `d_model = 192` y 4.755.840 parámetros. La tokenización es atomwise sobre cadenas SMILES, es decir, el vocabulario se construye a nivel de átomo y símbolos químicos en lugar de subpalabras de texto natural. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos entre anchuras de modelo distintas y escalar de forma más predecible.

La consecuencia práctica de muP es que la lectura de logits debe escalarse por `384 / d_model`. Para este checkpoint, `d_model = 192`, por lo que `logit_mult = 2`. El autor advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar ese multiplicador, y recomienda cargar mediante `load_novomolgen`, que instala el hook de escalado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de moléculas en formato SMILES mediante decodificación autoregresiva.
- Modelado de distribución de estructuras químicas válidas (preentrenamiento de lenguaje químico).
- Tokenización atomwise, adecuada para representar átomos y símbolos químicos de forma granular.
- Compatible con el ecosistema `transformers` y con `text-generation-inference` / endpoints compatibles (según los tags del Hub).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe de texto natural: no disponible.

## Casos de uso

- Generación de librerías moleculares para cribado virtual: el modelo muestrea cadenas SMILES válidas que pueden filtrarse por propiedades fisicoquímicas y usarse como candidatos iniciales en pipelines de descubrimiento de fármacos.
- Aumento de datos químicos: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR, ADMET) en escenarios con pocos datos etiquetados.
- Exploración de espacio químico: muestrear estructuras novedosas fuera de las bases de datos existentes para estudiar cobertura y diversidad de scaffolds.
- Prototipado en investigación académica: al tener 4,7 M de parámetros, puede entrenarse y evaluarse en una única GPU de gama media o incluso en CPU, lo que facilita experimentos reproducibles con muP.
- Generación condicionada en pipelines de optimización molecular: integrar el modelo como generador en bucles de optimización (por ejemplo, algoritmos genéticos o Bayesian optimization) donde se propongan SMILES y se evalúen con un oráculo externo.
- Docencia y benchmarks de modelos de dominio: servir como referencia para comparar recetas de tokenización atomwise frente a tokenización BPE sobre SMILES en tareas de validez y diversidad molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (4,7 M de parámetros en fp32 ocupan aproximadamente 19 MB de pesos; el repositorio completo ocupa 0,3 GB, incluyendo tokenizer y artefactos).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y similares, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo y en CPU: sí, en cualquier GPU consumer y en CPU sin requisitos especiales.
- Opciones de despliegue: `transformers` con `load_novomolgen` (recomendado por el autor para aplicar el escalado muP); `text-generation-inference` y endpoints compatibles según los tags del Hub. No se documenta soporte en llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa de la categoría (modelos de lenguaje químico para generación de SMILES), existirían alternativas como ChemGPT o MolGPT, pero no se dispone de datos verificados en esta ficha para establecer una comparativa numérica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5M | 4.755.840 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo crítico de inferencia incorrecta si se carga con `AutoModelForCausalLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model = 2`; la temperatura efectiva será incorrecta.
- Modelo de dominio químico: no está pensado para generación de texto natural ni para tareas generales de razonamiento, código o matemáticas.
- No se documentan datos sobre sesgos, composición del dataset de entrenamiento ni procedencia de las moléculas, lo que limita la evaluación de sesgos químicos (por ejemplo, sobrerrepresentación de ciertas clases de scaffolds).
- Riesgo de generar SMILES sintácticamente inválidos o moléculas químicamente inestables; se recomienda validación con RDKit u oráculos externos antes de cualquier uso downstream.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el manejo de moléculas grandes (macromoléculas, péptidos) en una sola pasada.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo es un checkpoint de preentrenamiento sin garantías de rendimiento en tareas específicas; requiere fine-tuning o validación para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_4cc21e15
