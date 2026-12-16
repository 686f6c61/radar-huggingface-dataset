# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_e40dc874

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_e40dc874 es un punto de control de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con 158.240.256 parametros, especializado en generacion de moleculas representadas como cadenas SMILES, lo que lo convierte en una herramienta para diseno molecular asistido por IA y quimica computacional.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con ancho base `d_base = 384`. Para este checkpoint, con `d_model = 768`, el multiplicador de logits es `logit_mult = 384 / 768 = 0.5`, un detalle critico que afecta a la temperatura efectiva del muestreo. Por ello, el autor recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP, en lugar de usar directamente `AutoModelForCausalLM`.

Su relevancia radica en que combina la infraestructura de transformers y text-generation-inference con un dominio cientifico especifico (generacion molecular en formato SMILES), bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de descubrimiento de farmacos y materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (autoregresivo, causal) |
| Parametros totales | 158.240.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer autoregresivo de tipo decoder-only, con un ancho de modelo `d_model = 768`. El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros de forma consistente entre anchos de modelo; en este caso, el ancho base de referencia es `d_base = 384`, y el checkpoint aplica un multiplicador de logits de `384 / 768 = 0.5`.

La especializacion del modelo es la generacion de moleculas en notacion SMILES, con un enfoque etiquetado como "atomwise" en el nombre del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la integracion de muP con el runtime de NovoMolGen (`load_novomolgen`), que instala un hook de escalado de lectura para garantizar la temperatura efectiva correcta en el muestreo.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente generacion de moleculas representadas como cadenas SMILES.
- Modelado de lenguaje autoregresivo con arquitectura Qwen3.
- Compatibilidad con la libreria `transformers` y con `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`).
- Integracion con el runtime propio de NovoMolGen mediante `load_novomolgen`, que aplica el escalado muP de logits.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (el dominio es notacion SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas para proponer estructuras candidatas que despues se filtran con criterios de docking o propiedades ADME. Su especializacion en SMILES lo hace adecuado para esta tarea frente a modelos de lenguaje generalistas.
- Aumento de datos en quimica computacional: generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, aprovechando la naturaleza generativa del checkpoint.
- Exploracion de espacio quimico en pipelines de materiales: el modelo puede producir estructuras candidatas en un espacio de diseno amplio, que luego se evaluan con simulaciones o calculos DFT.
- Integracion en servicios de inferencia de texto: al ser compatible con `text-generation-inference` y endpoints, puede desplegarse como endpoint de generacion para aplicaciones internas de quimica.
- Filtrado y priorizacion de librerias: generar moleculas condicionadas por prefijos SMILES para explorar derivados de un scaffold concreto, acelerando la priorizacion de candidatos.
- Investigacion en modelos de lenguaje cientifico: servir como base para experimentos de ajuste fino en tareas quimicas especificas (prediccion de propiedades, generacion condicionada) gracias a su licencia Apache 2.0 y su tamano manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158,2 millones de parametros, en precision completa (fp32) se requieren aproximadamente 0,63 GB solo para pesos; en fp16/bf16, unos 0,32 GB; en cuantizacion de 8 bits, alrededor de 0,16 GB, mas el overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, asi como en A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), `text-generation-inference` (tag `text-generation-inference`), y endpoints compatibles. No se documentan opciones GGUF, llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia de categoria, se trata de un modelo de lenguaje quimico de ~158M de parametros basado en Qwen3, por lo que sus alternativas naturales serian otros modelos de generacion molecular en SMILES, pero no se dispone de especificaciones de estos en la informacion disponible.

## Limitaciones y advertencias

- Escalado muP critico: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 0.5` para `d_model = 768`), o la temperatura efectiva sera incorrecta. Es obligatorio cargar via `load_novomolgen`.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede reflejar sesgos del dataset de entrenamiento hacia ciertos scaffolds o espacios quimicos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir cadenas SMILES sintacticamente invalidas o quimicamente inestables; se requiere validacion posterior.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los idiomas soportados no estan disponibles (el dominio es SMILES, no lenguaje natural).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor no ofrece garantias sobre la idoneidad de las moleculas generadas.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub, y fue creado en diciembre de 2026; se recomienda validar exhaustivamente antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_e40dc874
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
