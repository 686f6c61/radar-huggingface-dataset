# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_29263ddb

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_29263ddb es un checkpoint preentrenado de un modelo de lenguaje quimico ("chemical language model") denominado NovoMolGen, desarrollado por el grupo bisectgroup. Se basa en la arquitectura t5gemma (una variante encoder-decoder de la familia Gemma adaptada al paradigma T5) y esta especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise (token a nivel de atomo).

El modelo cuenta con 156.052.992 parametros totales y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia tecnica radica en que fue entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un factor de escala en la readout (logit_mult = 384 / d_model = 0.5 para este checkpoint con d_model = 768) para obtener temperaturas de muestreo correctas.

El modelo esta pensado para tareas de generacion molecular en pipelines de descubrimiento de farmacos, diseno de materiales o quimica computacional, y se integra en el ecosistema transformers con etiquetas de text2text-generation y chemistry.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (transformer encoder-decoder) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una adaptacion del paradigma encoder-decoder de T5 sobre los bloques transformer de la familia Gemma. El checkpoint tiene 156 millones de parametros y una dimension de modelo (d_model) de 768, coherente con el factor de escala muP indicado en la model card (logit_mult = 384 / 768 = 0.5).

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros de forma estable entre anchuras de red. La tokenizacion es atomwise sobre representaciones SMILES, lo que significa que la unidad de tokenizacion corresponde a atomos o fragmentos atomicos en lugar de caracteres o subcadenas arbitrarias. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES con tokenizacion atomwise.
- Modelado de lenguaje quimico condicionado (text2text-generation), adecuado para tareas de generacion guiada por prompt.
- Preentrenamiento base sobre el que se puede hacer fine-tuning para objetivos especificos (propiedades, docking, sintetizabilidad, etc.).
- Compatible con el ecosistema transformers y con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades multilingues; el modelo opera sobre notacion quimica, no sobre lenguaje natural.

## Casos de uso

- Generacion de librerias moleculares para cribado virtual: el modelo puede muestrear moleculas SMILES validas que alimenten pipelines de docking o simulacion molecular, aprovechando su tokenizacion atomwise para reducir errores de sintaxis quimica.
- Fine-tuning para diseno de farmacos: como checkpoint preentrenado de 156M, es un punto de partida economico para ajuste supervisado sobre conjuntos de moleculas activas frente a una diana concreta.
- Optimizacion de propiedades guiada por prompt: la formulacion encoder-decoder permite condicionar la generacion con prefijos textuales que describan propiedades objetivo (por ejemplo, peso molecular, logP o clase estructural).
- Generacion de analogos y exploracion de espacio quimico: util para proponer derivados de una molecula semilla dentro de campanas de quimica medicinal.
- Data augmentation en quimica computacional: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Prototipado rapido en entornos con recursos limitados: su tamano de 156M parametros permite iterar en GPU de consumo y desplegar en notebooks o entornos de investigacion.
- Integracion en pipelines de CI/CD de quimica: al ser compatible con transformers y endpoints, puede exponerse como servicio de generacion para validacion automatizada de moleculas candidatas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB solo de pesos (156M x 4 bytes), mas overhead de activaciones y contexto; en la practica, menos de 2 GB en fp32 y menos de 1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (carga mediante load_novomolgen del repositorio del autor), y potencialmente llama.cpp/Ollama/vLLM si se exportan a GGUF o se adapta el pipeline, aunque no se documenta soporte oficial para esos runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota critica de despliegue: es obligatorio aplicar el factor muP de readout (logit_mult = 0.5 para d_model = 768) cargando con load_novomolgen; usar AutoModelForCausalLM o AutoModelForSeq2SeqLM directamente produce logits con temperatura efectiva incorrecta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos de lenguaje quimico de ~150M parametros basados en transformer encoder-decoder, pero no se dispone de informacion verificada sobre alternativas concretas (parametros, contexto, rendimiento o licencia) para elaborar una tabla comparativa fiable.

## Limitaciones y advertencias

- Riesgo de generar moleculas SMILES invalidas o quimicamente inestables; se recomienda validacion con RDKit u otra herramienta de quimica computacional antes de usar las salidas en produccion.
- La model card advierte explicitamente de que no se debe muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP de readout; hacerlo produce una temperatura efectiva incorrecta.
- No se documentan sesgos conocidos ni datos sobre la composicion del dataset de entrenamiento, lo que limita la evaluacion de cobertura quimica.
- No se documenta longitud de contexto; no se debe asumir una ventana larga para prompts complejos.
- No se documentan idiomas soportados; el modelo no es un modelo de lenguaje natural multilingue.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por la comunidad.
- El tamano del repositorio (9,4 GB) es muy superior al de los pesos (0,6 GB en fp32), lo que sugiere la inclusion de artefactos adicionales no detallados; conviene revisar el contenido del repo antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_29263ddb
