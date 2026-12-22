# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_9f24bac6

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_9f24bac6 es un checkpoint preentrenado de un modelo de lenguaje quimico ("chemical language model") de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo causal de generacion de texto basado en la arquitectura Qwen3, con 158.240.256 parametros y una anchura de modelo (d_model) de 768, especializado en la generacion de moleculas representadas como cadenas SMILES mediante una tokenizacion atomwise.

Su relevancia radica en que aplica la parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que obliga a escalar los logits por un factor logit_mult = 384 / 768 = 0.5 durante la inferencia. El checkpoint esta publicado bajo licencia Apache 2.0, lo que permite uso comercial, y esta orientado a tareas de generacion molecular, quimica computacional y diseno de farmacos asistido por modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en representaciones SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 en su variante de 157M de parametros, con d_model = 768, y se entrena bajo parametrizacion muP con anchura base d_base = 384. Esta parametrizacion implica que los logits deben multiplicarse por (384 / d_model) = 0.5 en la inferencia; de lo contrario, la temperatura efectiva de muestreo sera incorrecta. La model card advierte explicitamente de no muestrear directamente con AutoModelForCausalLM sin aplicar este multiplicador, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado muP.

La especializacion del modelo es la generacion de moleculas en formato SMILES con tokenizacion atomwise ("smiles_atomwise"), lo que sugiere un vocabulario construido a nivel de atomos y tokens quimicos en lugar de la tokenizacion BPE generica. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializado en secuencias SMILES (representaciones de moleculas).
- Generacion de moleculas validas mediante tokenizacion atomwise.
- Modelado de lenguaje causal autoregresivo (text-generation).
- Compatible con el ecosistema transformers y con text-generation-inference (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues no disponibles (el dominio es quimico, no linguístico).

## Casos de uso

- Diseno de farmacos asistido por IA: el modelo genera cadenas SMILES candidatas que pueden filtrarse posteriormente con herramientas de docking o prediccion de propiedades (ADMET) para priorizar moleculas.
- Generacion de librerias quimicas virtuales: se pueden muestrear miles de SMILES desde el modelo para construir librerias virtuales destinadas a cribado virtual de alto rendimiento.
- Aumento de datos en quimica computacional: sirve para generar moleculas sinteticas que amplien datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico: con tecnicas de muestreo y temperatura controlada, el modelo permite explorar regiones del espacio de moleculas similares a un conjunto semilla.
- Integracion en pipelines de descubrimiento de materiales: generacion de candidatos moleculares con propiedades objetivo mediante fine-tuning o prompting condicionado.
- Prototipado rapido en investigacion: al ser un modelo de 157M con licencia Apache 2.0, es adecuado para experimentos academicos y para validar hipotesis sobre generacion molecular con modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB solo para pesos (158M parametros x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB; en 4 bits: aproximadamente 0,08 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; tambien A100, H100 o incluso CPU para inferencia de baja latencia.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1060 de 6 GB o una RTX 3050 de 8 GB.
- Opciones de despliegue: transformers (via load_novomolgen), text-generation-inference (tag endpoints_compatible); compatible con llama.cpp/Ollama solo si se convierte a GGUF, no documentado.
- Latencia y throughput estimados: no disponibles; por el tamano (157M) se espera alta velocidad en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular (p. ej. ChemGPT, MolGPT) | no disponible | no disponible | no disponible | no disponible |
| Modelos Qwen3 base de 0.6B | 0.6B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas de generacion molecular en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere aplicar el multiplicador muP logit_mult = 0.5 (384 / d_model) en la inferencia; usar AutoModelForCausalLM directamente produce una temperatura efectiva incorrecta.
- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de uso en produccion.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- Longitud de contexto no disponible, lo que limita la generacion de moleculas muy grandes (p. ej. peptidos o polimeros).
- No se documentan capacidades multilingues ni de instrucciones; el modelo es de dominio quimico y no un asistente general.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar terminos de los datos de entrenamiento (no disponibles).
- No se han publicado benchmarks que permitan comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_9f24bac6
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
