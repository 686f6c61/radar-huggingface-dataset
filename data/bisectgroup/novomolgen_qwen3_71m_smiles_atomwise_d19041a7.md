# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_d19041a7

## Resumen

NovoMolGen_qwen3_71m_smiles_atomwise_d19041a7 es un modelo de lenguaje quimico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, disenado para la generacion de moleculas representadas como cadenas SMILES. Con 70.202.240 parametros totales, se enmarca dentro de la familia NovoMolGen, un conjunto de checkpoints entrenados bajo parametrizacion de actualizacion maxima (muP) con ancho base `d_base = 384`.

El modelo resuelve la tarea de generacion de moleculas validas en notacion SMILES mediante un enfoque atomwise, es decir, tokenizando la cadena a nivel de atomo en lugar de caracteres individuales. Su relevancia radica en que los modelos de lenguaje quimico permiten explorar espacios quimicos de forma generativa y condicionada, integrandose en pipelines de descubrimiento de farmacos y diseno molecular asistido por IA.

Al estar basado en Qwen3 y usar la libreria `transformers` con pesos en `safetensors`, es compatible con el ecosistema estandar de inferencia (TGI, vLLM, transformers), aunque requiere aplicar un multiplicador de lectura muP especifico (`logit_mult = 384 / d_model = 0.75` para este checkpoint) para obtener una temperatura efectiva correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (familia NovoMolGen) |
| Parametros totales | 70.202.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 512 |
| Ancho base muP (d_base) | 384 |
| Multiplicador de lectura muP | 0.75 (384 / 512) |
| Tokenizacion | atomwise sobre cadenas SMILES |
| Tamano del repositorio | 2.8 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3 con dimension oculta `d_model = 512` y 70,2 millones de parametros. Se entrena bajo parametrizacion de actualizacion maxima (muP) con ancho base `d_base = 384`, una tecnica que permite transferir hiperparametros de entrenamiento entre distintos anchos de modelo y estabilizar el escalado. En muP, la capa de lectura (readout) debe escalarse por el factor `d_base / d_model`; para este checkpoint, `logit_mult = 384 / 512 = 0.75`.

La tokenizacion es atomwise sobre SMILES, lo que implica que la unidad de generacion es el atomo (y no el caracter), reduciendo la longitud de secuencia y alineando la representacion con la estructura molecular. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El sufijo `d19041a7` del identificador corresponde a un hash de configuracion o checkpoint dentro de la familia NovoMolGen.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante decodificacion autorregresiva.
- Modelado de lenguaje quimico de dominio especifico (no es un modelo de proposito general).
- Generacion condicionada por prefijo (prompt) en SMILES, util para completar o extender fragmentos moleculares.
- Compatible con `transformers` y con `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` presentes en los metadatos).
- Requiere carga mediante `load_novomolgen` para instalar el hook de escalado muP; la carga directa con `AutoModelForCausalLM` produce logits con temperatura efectiva incorrecta.
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni multilingue.

## Casos de uso

- Generacion de librerias moleculares virtuales: muestrear moleculas SMILES validas para cribado virtual en descubrimiento de farmacos, aprovechando la tokenizacion atomwise para producir cadenas mas cortas y coherentes con la estructura molecular.
- Completado de fragmentos moleculares (scaffold hopping): dado un prefijo SMILES que representa un esqueleto conocido, generar extensiones o derivados para explorar analogos.
- Priorizacion de espacios quimicos: usar el modelo como generador previo en pipelines de optimizacion (p. ej. busqueda guiada o RL) para proponer candidatos antes de evaluarlos con predictores de propiedades.
- Aumento de datos para modelos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de predictores de actividad, toxicidad o solubilidad.
- Integracion en pipelines de inferencia estandar: al ser compatible con `transformers` y TGI, puede desplegarse detras de una API de generacion de texto para servir peticiones de generacion molecular.
- Experimentacion academica con muP: el checkpoint sirve como referencia para estudiar el escalado de modelos quimicos bajo muP con `d_base = 384` y distintos anchos `d_model`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,15 GB solo para pesos (70,2 M parametros), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100, H100 o T4 para despliegue en servidor.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` (carga obligatoria via `load_novomolgen` para aplicar el escalado muP), `text-generation-inference` (tag `text-generation-inference` en metadatos), y potencialmente `vLLM` u `Ollama` si se exporta a GGUF, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia (milisegundos por token) en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NovoMolGen_qwen3_71m_smiles_atomwise_d19041a7 | 70,2 M | no disponible | Apache 2.0 | SMILES atomwise, muP, Qwen3 |
| Otros checkpoints NovoMolGen (familia) | variable | no disponible | Apache 2.0 | SMILES, muP |
| Modelos quimicos tipo ChemGPT / MolGPT | no disponible en la informacion | no disponible | no disponible | SMILES a nivel de caracter |

No se dispone de datos comparativos de rendimiento con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere aplicar el multiplicador de lectura muP (`logit_mult = 0.75`) para este checkpoint; la carga directa con `AutoModelForCausalLM` produce una temperatura efectiva incorrecta y, por tanto, muestras sesgadas.
- Modelo de dominio quimico: no es adecuado para tareas de lenguaje natural general, razonamiento, codigo ni conversacion.
- Riesgo de generar SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes antes de uso en produccion.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion de validez molecular.
- No se documentan capacidades multilingues ni de instrucciones; el uso esperado es generacion de continuaciones SMILES.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en tareas concretas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere un checkpoint reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_d19041a7
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
