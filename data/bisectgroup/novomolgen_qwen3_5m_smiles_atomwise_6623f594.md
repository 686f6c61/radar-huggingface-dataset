# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_6623f594

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_6623f594 es un checkpoint de un modelo de lenguaje químico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup sobre una arquitectura Qwen3. Con 4.755.840 parámetros totales, está especializado en generación de moléculas representadas como cadenas SMILES en modo atomwise, es decir, generando la secuencia de átomos y enlaces de forma autoregresiva. El modelo se publica bajo licencia Apache 2.0 y en formato safetensors compatible con transformers.

Su relevancia radica en que aplica la parametrización muP (maximal-update parameterization) con ancho base d_base = 384, lo que permite escalar el ancho del modelo sin reajustar hiperparámetros de entrenamiento. El checkpoint tiene d_model = 192, por lo que requiere un multiplicador de lectura logit_mult = 384/192 = 2 para que la temperatura efectiva de muestreo sea correcta. Es un modelo muy pequeño (0.3 GB de repositorio) orientado a investigación en generación molecular y no a despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) con parametrización muP |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio es químico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, entrenado bajo maximal-update parameterization (muP) con ancho base d_base = 384. El checkpoint concreto tiene d_model = 192, lo que implica que la lectura de logits debe escalarse por un factor de 384/192 = 2. Esta corrección es crítica: si se muestrea directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, los logits tendrán una temperatura efectiva incorrecta en anchos distintos de 384. El autor recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP.

La especialización es la generación de moléculas en representación SMILES con un esquema atomwise, lo que sugiere que el modelo genera la secuencia de átomos y enlaces de forma autoregresiva. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la parametrización muP.

## Capacidades

- Generación de texto especializada en química: producción de cadenas SMILES válidas para representar moléculas.
- Generación molecular atomwise: construcción autoregresiva de átomos y enlaces.
- Compatibilidad con la librería transformers y con text-generation-inference (tags endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el modelo opera sobre notación química, no sobre lenguaje natural.

## Casos de uso

- Generación de bibliotecas moleculares para cribado virtual: el modelo puede muestrear un gran número de SMILES candidatos que después se filtran por propiedades fisicoquímicas (peso molecular, logP, reglas de Lipinski) antes de pasar a docking o simulación.
- Exploración de espacio químico en investigación de fármacos: dado un prefijo SMILES o un fragmento, el modelo puede completar la estructura para generar análogos de un compuesto líder.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas que amplíen el conjunto de entrenamiento de modelos de QSAR o de predicción de toxicidad.
- Prototipado de pipelines de generación molecular: al ser un checkpoint pequeño (4,7 M de parámetros), sirve para validar infraestructura de muestreo, tokenización SMILES y evaluación de validez antes de escalar a modelos mayores de la familia NovoMolGen.
- Estudio de escalado con muP: el checkpoint con d_model = 192 permite investigar cómo varía el comportamiento de muestreo al cambiar el ancho del modelo bajo la misma parametrización base d_base = 384.
- Generación condicionada por prefijo en entornos de diseño de materiales: completar cadenas SMILES parciales para proponer estructuras con motivos químicos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (4,7 M de parámetros en fp32 ocupan aproximadamente 19 MB de pesos); el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en CPU y en GPUs como RTX 3060, RTX 4090, A100 o H100.
- Cabe en consumer GPU: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (tag endpoints_compatible). No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, los modelos de generación molecular basados en transformers (por ejemplo, variantes de ChemGPT o MolGPT) operan en rangos de parámetros similares, pero no se han aportado datos concretos para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (logit_mult = 2 para d_model = 192) produce logits con temperatura efectiva incorrecta; es obligatorio cargar mediante `load_novomolgen`.
- Riesgo de generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación posterior con RDKit u herramientas equivalentes.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar la cobertura del espacio químico.
- No hay información sobre longitud de contexto máxima, lo que limita el diseño de prompts largos o generaciones extensas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un checkpoint de investigación sin garantías de rendimiento en producción.
- El modelo no está orientado a tareas de lenguaje natural; su uso fuera del dominio químico no está respaldado por la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_6623f594
