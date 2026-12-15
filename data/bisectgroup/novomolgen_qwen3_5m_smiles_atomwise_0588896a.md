# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_0588896a

## Resumen

NovoMolGen (checkpoint `qwen3_5m_smiles_atomwise_0588896a`) es un modelo de lenguaje quimico preentrenado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Emplea una arquitectura transformer de tipo Qwen3 con aproximadamente 4,76 millones de parametros totales y un ancho interno (`d_model`) de 192, lo que lo situa en la gama ultraligera de modelos de dominio especifico.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`, un detalle critico para su uso correcto: la escala del readout de logits debe multiplicarse por `384 / d_model` (en este checkpoint, factor 2). Sin esa correccion, la temperatura efectiva del muestreo es incorrecta y las generaciones degradan.

Su relevancia practica radica en el coste computacional minimo (repo de 0,3 GB, pesos safetensors) y en su licencia Apache 2.0, que permite uso comercial sin restricciones. Esta pensado como pieza base para pipelines de diseno molecular, filtrado de candidatos y experimentacion en quimica computacional asistida por modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 4.755.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos safetensors; cuantizacion BF16/FP16/INT8/INT4 no documentada) |
| Idiomas soportados | no disponible (dominio quimico, secuencias SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer causal decoder-only) a escala reducida: `d_model = 192` y en torno a 4,76 millones de parametros. Se ha entrenado bajo parametrizacion muP con ancho base `d_base = 384`, lo que implica que la capa de salida debe aplicar un multiplicador de logits de `384 / 192 = 2`. La model card advierte explicitamente de que no se debe muestrear con `AutoModelForCausalLM` en crudo sin ese factor, y recomienda cargar mediante la funcion `load_novomolgen`, que instala el hook de escalado del readout automaticamente.

El checkpoint corresponde a una variante `smiles_atomwise` del proyecto NovoMolGen, es decir, entrenada sobre representaciones SMILES con tokenizacion atomica. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES validas como representacion de moleculas.
- Generacion de moleculas atomwise: tokenizacion orientada a atomos, adecuada para construir estructuras paso a paso.
- Modelado de lenguaje causal: soporta tecnicas estandar de generacion autoregresiva (muestreo con temperatura, top-k, top-p, beam search).
- Integracion con el ecosistema `transformers` y con text-generation-inference (tag `text-generation-inference`, `endpoints_compatible`).
- Compatibilidad con el runtime propio de NovoMolGen (`load_novomolgen`) que gestiona el escalado muP del readout.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo muestrea SMILES que se filtran posteriormente con RDKit u otro toolkit para validar valencias, aromaticidad y propiedades fisicoquimicas, reduciendo el espacio de busqueda antes de simulaciones costosas.
- Aumento de datos en quimioinformatica: generar variantes SMILES sinteticas para entrenar clasificadores o modelos de propiedades con datasets ampliados, aprovechando el bajo coste del checkpoint.
- Exploracion de espacio quimico en diseno de farmacos: muestreo condicionado por prefijos SMILES para sesgar la generacion hacia subestructuras o scaffolds concretos.
- Prototipado rapido en investigacion: al ocupar 0,3 GB y tener licencia Apache 2.0, sirve como baseline ligero en experimentos de generacion molecular que luego escalan a modelos mayores.
- Educacion y demostraciones: ejecucion en CPU o GPU consumer para ilustrar pipelines de generacion molecular de extremo a extremo sin infraestructura dedicada.
- Filtrado y priorizacion en pipelines de materiales: generacion masiva de candidatos para posterior evaluacion con modelos predictivos de propiedades (logP, solubilidad, toxicidad).
- Integracion en servicios de inferencia: el tag `endpoints_compatible` y el soporte de TGI permiten desplegarlo como endpoint HTTP para consumo desde aplicaciones de quimica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16/BF16 (4,76 M de parametros, ~10 MB de pesos) mas el overhead de activaciones y cache KV, que depende de la longitud de contexto no documentada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tambien es viable en CPU para generacion de lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (recomendado), text-generation-inference (TGI), y potencialmente llama.cpp/Ollama si se convierte a GGUF, aunque no esta documentado.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera latencia de milisegundos por token en GPU, pero no hay cifras publicadas.
- Advertencia de despliegue: no usar `AutoModelForCausalLM` sin el hook de escalado muP (`logit_mult = 2` en este checkpoint).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 5M (este) | 4,76 M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face |
| Modelos quimicos tipo ChemGPT / MolGPT | no disponible en la informacion | no disponible | SMILES / quimica | variable | no disponible |
| Qwen3 base de tamano equivalente | ~5 M (no confirmado) | no disponible | texto general | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad; no hay benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente imposibles: es necesario validar con RDKit u otro parser antes de usar los resultados en produccion.
- Requiere aplicar el multiplicador muP del readout (`384 / d_model`); omitirlo altera la temperatura efectiva y degrada la calidad del muestreo.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre la distribucion quimica cubierta; puede estar sesgado hacia el espacio quimico presente en los datos de preentrenamiento.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en moleculas grandes o en prompts largos.
- No soporta tool calling, agentes ni capacidades multimodales.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar si el proyecto NovoMolGen impone requisitos adicionales en su repositorio.
- Modelo de 4,76 M de parametros: su capacidad expresiva es limitada en comparacion con modelos de quimica de mayor tamano; adecuado para prototipado y generacion masiva, no necesariamente para tareas de razonamiento quimico complejo.
- Sin benchmarks publicados: no se puede evaluar objetivamente su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_0588896a
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
