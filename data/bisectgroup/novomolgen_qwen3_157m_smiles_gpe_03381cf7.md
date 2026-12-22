# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_03381cf7

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_03381cf7 es un punto de control de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto especializado en generacion molecular, entrenado sobre cadenas SMILES (representacion lineal de moleculas), lo que lo convierte en una herramienta de diseno molecular asistido por IA.

El modelo emplea la arquitectura Qwen3 con 158.906.112 parametros (aproximadamente 159 millones), lo que lo situa en la categoria de modelos pequenos y eficientes. Esta entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, y para este checkpoint concreto (`d_model = 768`) el multiplicador de logits es `logit_mult = 0.5`.

Su relevancia radica en ser un modelo ligero y de licencia Apache 2.0 para generacion molecular, un nicho donde la mayoria de alternativas son modelos de gran tamano o con licencias restrictivas. El checkpoint se publica en formato safetensors compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 158.906.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only. Cuenta con 158.906.112 parametros y una dimension de modelo (`d_model`) de 768, el doble de la anchura base (`d_base = 384`) usada en la parametrizacion muP. El entrenamiento se realizo bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo y que exige aplicar un multiplicador de logits en la lectura (`logit_mult = 384 / d_model = 0.5` para este checkpoint).

El dominio de entrenamiento es la generacion molecular mediante cadenas SMILES, no texto general. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de muP con escalado de lectura, que obliga a cargar el modelo mediante `load_novomolgen` para instalar el hook de escalado; muestrear directamente con `AutoModelForCausalLM` produce temperaturas efectivas incorrectas.

## Capacidades

- Generacion de cadenas SMILES validas para diseno molecular.
- Modelado de lenguaje quimico especializado (no lenguaje natural).
- Generacion autoregresiva de texto compatible con el pipeline `text-generation` de transformers.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: no disponibles (el dominio es SMILES, no idiomas naturales).

## Casos de uso

- Generacion de candidatos moleculares: el modelo produce cadenas SMILES que pueden convertirse a estructuras quimicas mediante RDKit para cribado virtual en descubrimiento de farmacos, aprovechando su entrenamiento especifico en el dominio.
- Aumento de datos quimicos: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad) en pipelines de quimioinformatica.
- Exploracion de espacio quimico: muestrear moleculas condicionadas o no condicionadas para explorar regiones del espacio quimico poco representadas en bases de datos existentes.
- Prototipado rapido en investigacion: al ser un modelo de ~159M parametros con licencia Apache 2.0, permite experimentar con generacion molecular en entornos academicos sin restricciones de licencia.
- Integracion en pipelines de generacion y filtrado: combinado con validadores de validez SMILES y filtros de propiedades, puede servir como generador en un bucle de optimizacion molecular.
- Fine-tuning especifico de dominio: su tamano reducido facilita el ajuste fino sobre conjuntos de moleculas de una familia quimica concreta en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,7 GB en fp16/bf16 (158,9M parametros), y menos de 0,5 GB en cuantizacion de 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio por el escalado muP), text-generation-inference, endpoints compatibles. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la familia NovoMolGen (varios checkpoints de distintos tamanos) es la alternativa mas directa; otros modelos de generacion molecular como ChemGPT o MolGPT no aparecen en la informacion disponible para comparar parametros, contexto ni licencia.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) produce temperaturas efectivas incorrectas; es obligatorio usar `load_novomolgen`.
- Modelo especializado en SMILES: no es adecuado para generacion de texto en lenguaje natural ni para tareas generales.
- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit en produccion.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado sobre un dataset no descrito, la cobertura del espacio quimico es incierta.
- Longitud de contexto no disponible; no se debe asumir una ventana larga.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas.
- El checkpoint tiene 11 descargas y 0 likes en el Hub, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_03381cf7
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
