# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_4de3f6dd

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_4de3f6dd es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) basado en la arquitectura Qwen3, desarrollado por bisectgroup dentro del proyecto NovoMolGen. Con 4.755.840 parametros, esta orientado a la generacion de moleculas representadas como cadenas SMILES mediante un esquema de tokenizacion atomwise (token a nivel de atomo). El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers y con Text Generation Inference.

Su relevancia tecnica radica en que ha sido entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384. Para este checkpoint, con d_model = 192, la escala de lectura de logits es logit_mult = 384 / 192 = 2. Esto implica que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar el multiplicador de lectura muP, ya que la temperatura efectiva de los logits seria incorrecta. El modelo esta pensado para ser cargado mediante la utilidad load_novomolgen, que instala automaticamente el hook de escalado.

Se trata de un modelo pequeno (aproximadamente 5 millones de parametros) enfocado en generacion molecular, no en conversacion general. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con dimension de modelo d_model = 192, entrenada bajo maximal-update parameterization (muP) con anchura base d_base = 384. La lectura de logits requiere aplicar el factor logit_mult = 384 / 192 = 2 para obtener la temperatura efectiva correcta; la utilidad load_novomolgen instala automaticamente el hook de escalado muP durante la carga.

El entrenamiento se ha realizado sobre representaciones SMILES con tokenizacion atomwise, es decir, tokenizando las moleculas a nivel de atomo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card menciona el uso de muP como innovacion tecnica destacable, junto con el esquema de tokenizacion atomwise para SMILES.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente generacion de moleculas en notacion SMILES.
- Modelado de lenguaje causal sobre secuencias de tokens atomicos.
- Compatible con la libreria transformers y con Text Generation Inference (endpoints_compatible).
- Soporte de carga mediante la utilidad load_novomolgen con escalado muP automatico.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No se documenta un modo de pensamiento ni etiquetas think.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas para generar bibliotecas de compuestos que posteriormente se filtran con criterios de docking o ADME.
- Exploracion de espacio quimico en quimica combinatoria: al operar a nivel de atomo (tokenizacion atomwise), permite generar variantes estructurales de moleculas semilla para analisis de analogos.
- Aumento de datos para modelos predictivos de propiedades: las moleculas generadas pueden usarse para ampliar datasets de entrenamiento de modelos de QSAR o prediccion de actividad.
- Prototipado rapido de pipelines de generacion molecular: al ser un modelo de ~4,7 millones de parametros y formato safetensors, es ligero para experimentar en entornos de investigacion con recursos limitados.
- Integracion en servicios de inferencia de texto: al ser compatible con Text Generation Inference y endpoints_compatible, puede desplegarse en infraestructura estandar de serving de modelos de lenguaje.
- Investigacion sobre parametrizacion muP en modelos pequenos: el checkpoint sirve como caso de estudio para validar el escalado de lectura de logits en anchuras distintas de d_base.
- Generacion condicionada por prefijo quimico: puede usarse para completar fragmentos SMILES dados como prompt en tareas de diseno molecular guiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 19 MB solo para pesos (4,76 M de parametros), mas overhead de activaciones y contexto; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 10 MB para pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso CPU es suficiente dado el tamano del modelo; GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer y en CPU sin problemas.
- Opciones de despliegue: transformers con load_novomolgen (requerido para el escalado muP), Text Generation Inference (endpoints_compatible). No se documenta soporte para llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la categoria de chemical language models para generacion de SMILES, pero no se aportan datos de alternativas como ChemGPT, MolGPT u otros, ni sus parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Requiere aplicar el multiplicador de lectura muP (logit_mult = 2 para d_model = 192); muestrear directamente con AutoModelForCausalLM sin el hook produce logits con temperatura efectiva incorrecta.
- El modelo esta especializado en generacion de moleculas en SMILES; no es un modelo de proposito general y no se documentan capacidades de conversacion, codigo o razonamiento.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limites de contexto ni idiomas soportados.
- No se garantiza que las SMILES generadas sean quimicamente validas; se recomienda validacion posterior con herramientas de quimica computacional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con solo 14 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- El checkpoint se creo y actualizo el 22 de diciembre de 2026; no se documenta versionado ni mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_4de3f6dd
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
