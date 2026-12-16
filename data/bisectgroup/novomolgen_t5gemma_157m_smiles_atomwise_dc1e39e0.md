# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_dc1e39e0

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado para la generacion de moleculas en representacion SMILES, desarrollado por el grupo bisectgroup. Se construye sobre la arquitectura t5gemma (un encoder-decoder derivado de Gemma) con 156 millones de parametros y se distribuye como checkpoint preentrenado bajo licencia Apache 2.0. El modelo aborda la tarea de generacion de moleculas validas en notacion SMILES, un problema central en drug discovery y quimica computacional, donde los modelos de lenguaje han desplazado progresivamente a los enfoques clasicos basados en grafos.

La caracteristica tecnica mas relevante es que todos los modelos NovoMolGen se entrenan bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Para este checkpoint, con `d_model = 768`, el multiplicador de logits es `logit_mult = 384 / 768 = 0.5`. Esto implica que no se puede muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, o la temperatura efectiva de los logits sera incorrecta. El sufijo `smiles_atomwise` indica que el modelo opera con tokenizacion atomwise sobre SMILES, y `dc1e39e0` corresponde a un identificador de configuracion o experimento.

El checkpoint esta pensado para ser cargado mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. El repositorio ocupa 5.0 GB, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints de optimizador o multiples formatos) mas alla de los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 156.052.992 (~156 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits (logit_mult) | 0.5 |
| Tokenizacion | atomwise sobre SMILES |
| Tamano del repositorio | 5.0 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, un diseno encoder-decoder derivado de la familia Gemma de Google, adaptado aqui a la generacion de moleculas. Con 156 millones de parametros y una anchura de modelo de 768 dimensiones, es un modelo compacto orientado a inferencia eficiente y a entrenamiento controlado. La tokenizacion es atomwise sobre cadenas SMILES, lo que significa que los atomos y los simbolos quimicos se tratan como unidades de tokenizacion especificas del dominio en lugar de fragmentos BPE genericos.

El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica de escalado de hiperparametros que permite transferir configuraciones de entrenamiento entre anchuras de modelo. Bajo muP, la lectura de logits debe escalarse por `d_base / d_model`; en este checkpoint, `384 / 768 = 0.5`. La model card advierte explicitamente de que muestrear con las clases estandar de transformers sin este escalado produce temperaturas efectivas incorrectas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES a partir de una entrada de texto o condicionamiento.
- Modelado de lenguaje quimico de dominio especifico con tokenizacion atomwise.
- Arquitectura encoder-decoder, adecuada para tareas de transformacion secuencia-a-secuencia (por ejemplo, generacion condicionada o edicion de moleculas).
- Compatible con la libreria transformers y con el ecosistema de endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de carga mediante la utilidad `load_novomolgen`, que aplica el escalado muP de lectura.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues de lenguaje natural: no disponibles (el modelo opera sobre SMILES, no sobre texto general).

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear cadenas SMILES validas para su posterior filtrado por propiedades farmacocineticas y docking molecular, acelerando la exploracion del espacio quimico.
- Edicion y optimizacion de moleculas: al ser encoder-decoder, puede usarse para transformar una molecula de entrada en variantes con modificaciones estructurales dirigidas (por ejemplo, bioisosteros o cambios de grupo funcional).
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de toxicidad.
- Preentrenamiento base para fine-tuning en tareas quimicas especificas: el checkpoint preentrenado sirve como inicializacion para tareas como prediccion de retrosintesis o generacion condicionada a objetivos.
- Exploracion de espacio quimico en pipelines de generacion de librerias: integrado en un pipeline que muestrea, valida con RDKit y puntua con un oraculo de propiedades.
- Investigacion en parameterizacion muP aplicada a modelos de dominio: el checkpoint es un caso de estudio reproducible de transferencia de hiperparametros entre anchuras en modelos quimicos.
- Generacion condicionada en entornos de bajo recurso: con 156 M de parametros, es viable en GPU de consumo para experimentacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB solo para pesos (156 M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB para pesos, con overhead total por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para GPUs de gama alta.
- Cabe holgadamente en GPU de consumo (incluso en GPUs integradas o Apple Silicon con suficiente memoria unificada).
- Opciones de despliegue: transformers con `load_novomolgen` (metodo recomendado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Dado que es un modelo de dominio con tokenizacion atomwise y requiere el hook muP, el despliegue debe hacerse con el codigo del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen t5gemma 157M | 156 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos SMILES basados en GPT-2 pequeno | ~100-150 M | 512-1024 tokens (tipico) | variable | Hugging Face |
| Modelos de generacion molecular basados en T5 | ~60-220 M | 512 tokens (tipico) | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad; los modelos alternativos citados son referencias genericas de la categoria y no se han verificado sus cifras exactas en esta ficha.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 0.5` produce temperaturas efectivas incorrectas. Es imprescindible cargar via `load_novomolgen`.
- La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion, lo que dificulta evaluar sesgos y cobertura quimica.
- Riesgo de generar SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit en cualquier pipeline de produccion.
- No hay informacion sobre sesgos de dominio (por ejemplo, sesgo hacia scaffolds o familias quimicas sobrerrepresentadas en el dataset de entrenamiento).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la validez quimica de las moleculas generadas.
- El repositorio ocupa 5.0 GB para un modelo de 156 M de parametros, lo que sugiere artefactos adicionales (posiblemente checkpoints de optimizador); conviene revisar que ficheros se descargan antes de desplegar.
- No se documentan capacidades multilingues ni de lenguaje natural; el modelo no debe usarse como asistente conversacional.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_dc1e39e0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
