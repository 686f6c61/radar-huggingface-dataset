# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_ddb4b21d

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_ddb4b21d es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, construido sobre la arquitectura Qwen3 y publicado por el grupo bisectgroup. Con 158,24 millones de parametros y una representacion de moleculas en formato SMILES (tokenizacion atomwise), el modelo esta disenado para la generacion de moleculas, una tarea central en descubrimiento de farmacos y diseno computacional de materiales.

El checkpoint se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que permite transferir hiperparametros entre anchuras de modelo. Este es un detalle critico: para este modelo (d_model = 768), el multiplicador de readout es logit_mult = 384 / 768 = 0,5, y debe aplicarse mediante la funcion load_novomolgen del repositorio del autor para que la temperatura efectiva de los logits sea correcta.

Es relevante ahora porque demuestra la aplicacion de modelos de lenguaje de tipo transformer a dominios cientificos especializados (quimica) con tecnicas de escalado modernas (muP), y porque su licencia Apache 2.0 facilita su reutilizacion en investigacion y produccion. El repo ocupa 2,5 GB y esta disponible en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 158.240.256 (~158,24 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits (muP) | 0,5 (384 / 768) |
| Tokenizacion | Atomwise sobre SMILES |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3, adaptada al dominio de la quimica mediante tokenizacion atomwise de cadenas SMILES. Con 158,24 millones de parametros y d_model = 768, se trata de un modelo compacto orientado a generacion de texto especializado en representaciones moleculares.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384. En muP, los logits deben escalarse por el factor 384 / d_model antes de aplicar softmax; para este checkpoint, ese factor es 0,5. El autor advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout, ya que la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384. La carga correcta se realiza mediante load_novomolgen, que instala el hook de escalado de readout automaticamente. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de moleculas representadas como cadenas SMILES mediante decodificacion autoregresiva.
- Modelado de lenguaje causal sobre vocabulario quimico (tokenizacion atomwise).
- Generacion condicionada por prompt (text-generation) para exploracion de espacio quimico.
- Compatible con text-generation-inference y endpoints de Hugging Face (segun tags del Hub).
- Capacidades multilingues: no disponibles; el dominio es SMILES, no lenguaje natural.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas a partir de un prompt, sirviendo como generador previo a filtrado por propiedades ADMET y docking molecular.
- Diseno de librerias quimicas virtuales: generar grandes conjuntos de moleculas diversas para cribado virtual, aprovechando la naturaleza generativa del modelo sobre SMILES.
- Optimizacion de leads: condicionar la generacion con fragmentos o scaffolds conocidos para proponer analogos estructurales que exploren el espacio quimico cercano.
- Aumento de datos en quimioinformatica: sintetizar moleculas plausibles para entrenar o aumentar modelos predictivos de propiedades cuando los datos experimentales son escasos.
- Investigacion en modelado de lenguaje cientifico: estudiar el comportamiento de transformers Qwen3 bajo muP en dominios especializados y comparar escalado de anchuras.
- Prototipado de pipelines de generacion molecular: integrar el modelo en flujos de trabajo de quimica computacional mediante transformers y TGI, con la advertencia de cargar siempre via load_novomolgen para preservar la calibracion de logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB solo para pesos (158,24 M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, menos de 1-2 GB para secuencias cortas.
- VRAM estimada en cuantizacion int8: ~0,16 GB de pesos; en int4: ~0,08 GB (cuantizacion no documentada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para despliegue por lotes.
- Cabe holgadamente en GPU consumer, incluso en GPUs de gama baja con 4-8 GB de VRAM.
- Opciones de despliegue: transformers (carga via load_novomolgen del repositorio del autor), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un transformer causal de ~158 M parametros especializado en SMILES, categoria en la que existen modelos de generacion molecular de tamano similar, pero no se aportan metricas comparativas verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158,24 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo critico de calibracion: no muestrear con AutoModelForCausalLM directamente; sin el multiplicador muP (0,5 para d_model = 768) la temperatura efectiva de los logits es incorrecta. Usar siempre load_novomolgen.
- El modelo genera SMILES, no lenguaje natural; no debe esperarse capacidad conversacional ni multilingue.
- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; requiere validacion con herramientas de quimioinformatica (p. ej., RDKit) antes de cualquier uso downstream.
- Sesgos del dataset de entrenamiento no documentados; la diversidad quimica generada puede estar sesgada hacia las clases presentes en los datos de entrenamiento.
- Longitud de contexto no documentada, lo que limita planificar tareas con moleculas grandes o prompts extensos.
- No hay informacion sobre datos de entrenamiento, tokens vistos ni proceso de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de memorizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del repositorio del autor y las dependencias del codigo de carga.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_ddb4b21d
- Repositorio del codigo de carga (referenciado en la model card como src.utils.runtime): no disponible como enlace directo en la informacion proporcionada.
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
