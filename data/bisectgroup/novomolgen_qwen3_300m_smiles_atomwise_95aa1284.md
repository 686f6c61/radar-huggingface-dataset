# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_95aa1284

## Resumen

NovoMolGen_qwen3_300m_smiles_atomwise_95aa1284 es un modelo de lenguaje químico preentrenado por bisectgroup, basado en la arquitectura Qwen3 y especializado en generación de moléculas representadas como cadenas SMILES. Con 298,4 millones de parámetros y una anchura de modelo (`d_model`) de 1024, está diseñado para tareas de generación molecular y modelado de lenguaje químico dentro del ecosistema NovoMolGen.

El checkpoint se ha entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que implica que los logits deben escalarse por el factor `logit_mult = 384 / d_model = 0,375` antes de muestrear. Este detalle es crítico: usar `AutoModelForCausalLM` directamente sin aplicar el multiplicador de lectura muP produce una temperatura efectiva incorrecta.

El modelo se publica bajo licencia Apache 2.0 en formato safetensors y es compatible con la librería transformers y con text-generation-inference. Su relevancia radica en ser un checkpoint especializado en química dentro de una familia de modelos con escalado muP, lo que permite transferir hiperparámetros entre anchuras sin reajustar la tasa de aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 |
| Parametros totales | 298.415.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only derivada de Qwen3, con `d_model = 1024` y aproximadamente 298 millones de parámetros. El entrenamiento se realiza bajo parametrización muP (maximal-update parameterization) con anchura base `d_base = 384`, una técnica que permite reutilizar hiperparámetros óptimos calculados en modelos de anchura reducida al escalar a modelos más grandes. En concreto, la lectura de logits debe multiplicarse por `384 / d_model = 0,375` para preservar la temperatura efectiva de muestreo.

La especialización del checkpoint es la generación molecular en formato SMILES con un esquema de tokenización atomwise (tokenización a nivel de átomo). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto especializado en cadenas SMILES para representación de moléculas.
- Modelado de lenguaje químico con tokenización atomwise.
- Generación autoregresiva condicionada por prefijo (text-generation).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo general.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de librerías moleculares virtuales: el modelo puede muestrear cadenas SMILES válidas para construir conjuntos de moléculas candidatas en cribado virtual, aprovechando su entrenamiento específico en química.
- Filtrado y priorización en descubrimiento de fármacos: integrado en pipelines que generan moléculas y las evalúan con predictores de propiedades (ADMET, docking), el modelo actúa como generador previo al filtrado.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos de regresión de propiedades químicas.
- Exploración de espacio químico en diseño de materiales: generación de SMILES candidatos para materiales orgánicos o polímeros antes de simulación DFT.
- Búsqueda guiada por prefijo: al ser un modelo autoregresivo, permite condicionar la generación con fragmentos SMILES iniciales para explorar derivados de un esqueleto conocido.
- Integración en servicios de inferencia: al ser compatible con text-generation-inference y endpoints estándar, puede desplegarse como microservicio de generación molecular dentro de una plataforma de quimioinformática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,6 GB para pesos (298 M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,3 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,15 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference, endpoints compatibles; no se documenta soporte explícito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_300m_smiles_atomwise | 298 M | no disponible | Química (SMILES) | Apache 2.0 | Hugging Face |
| Modelos Qwen3 base de tamano similar | ~300 M (segun variante) | no disponible | Texto general | Apache 2.0 | Hugging Face |
| Modelos de lenguaje químico tipo ChemGPT | no disponible | no disponible | Química (SMILES) | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`384 / d_model = 0,375`) produce logits con temperatura efectiva incorrecta; es obligatorio cargar mediante `load_novomolgen`.
- No se documenta la longitud de contexto soportada, lo que limita el diseño de pipelines que dependan de ventanas largas.
- No se documentan idiomas soportados ni capacidades multilingües; el modelo está orientado a SMILES, no a texto natural.
- No se documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos ni cobertura del espacio químico.
- Riesgo de generar SMILES sintácticamente inválidos o moléculas químicamente inestables; se recomienda validación con RDKit u Open Babel antes de uso downstream.
- No se documentan benchmarks, por lo que el rendimiento real frente a alternativas debe validarse empíricamente.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el repo ocupa 17,9 GB, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints intermedios o datos) más allá de los pesos principales.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_95aa1284
