# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_2a2b0c4d

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_2a2b0c4d es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Con 31.928.064 parametros (aproximadamente 32 millones) y un formato de pesos safetensors, esta disenado para la generacion de moleculas representadas como cadenas SMILES, una tarea central en quimica computacional y diseno de farmacos asistido por IA.

El modelo se ha entrenado bajo maximal-update parameterization (muP) con una anchura base de 384, lo que permite escalar hiperparametros de forma consistente entre anchuras. Para este checkpoint concreto, d_model = 384, por lo que el multiplicador de lectura muP es 1.0. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de descubrimiento de farmacos.

Es relevante porque los modelos de lenguaje quimicos de pequeno tamano como este permiten generar y filtrar moleculas candidatas con requisitos de hardware muy modestos, democratizando el acceso a tecnicas de generacion molecular que antes requerian modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 31.928.064 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, una familia de transformers decoder-only, con 31.928.064 parametros y anchura de modelo d_model = 384. Se ha entrenado bajo maximal-update parameterization (muP), una tecnica que fija una anchura base (d_base = 384) y escala los hiperparametros de forma que el comportamiento de entrenamiento sea transferible entre distintos tamanos de modelo. El readout de logits aplica el multiplicador logit_mult = 384 / d_model, que en este checkpoint es 1.0.

La especializacion del modelo es la generacion de moleculas en notacion SMILES, con un modo de tokenizacion atomwise segun indica el nombre del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El prefijo "qwen3" en el nombre indica que parte de una arquitectura o inicializacion Qwen3, pero no se detalla el proceso de adaptacion al dominio quimico.

## Capacidades

- Generacion de moleculas en notacion SMILES, orientada a quimica computacional y diseno de farmacos.
- Modelo de lenguaje causal (text-generation) con pipeline compatible con transformers y text-generation-inference.
- Tokenizacion atomwise para representaciones moleculares.
- Compatibilidad con endpoints de Hugging Face (endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo think.
- Capacidades multilingues: no disponibles; el modelo esta especializado en un dominio tecnico (SMILES) y no en lenguaje natural general.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear cadenas SMILES validas para construir librerias virtuales que posteriormente se filtran con docking o modelos de propiedad, aprovechando su bajo coste computacional.
- Filtrado previo en pipelines de descubrimiento de farmacos: al ser un modelo de 32M parametros, puede ejecutarse en CPU o GPU consumer para generar y prefiltrar moleculas antes de pasar a etapas mas costosas como simulaciones de dinamica molecular.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de toxicidad.
- Exploracion de espacio quimico en investigacion academica: investigadores sin acceso a grandes clusters pueden experimentar con generacion molecular usando hardware modesto.
- Integracion en herramientas de quimica computacional: el formato safetensors y la libreria transformers permiten cargarlo en scripts de Python existentes de pipelines de quimioinformatica.
- Prototipado de modelos muP: al estar entrenado con muP y anchura base 384, sirve como referencia para estudiar el escalado de hiperparametros en modelos de dominio especifico.
- Generacion condicionada en tareas de optimizacion molecular: puede emplearse como modelo base sobre el que aplicar fine-tuning para objetivos concretos como solubilidad, afinidad o sintetizabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 64 MB en fp32 (32M parametros x 4 bytes), unos 32 MB en fp16/bf16 y unos 16 MB en cuantizacion de 4 bits. El repo ocupa 0.1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos edge.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (compatible segun tags), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia incluso en CPU, pero no hay cifras publicadas.
- Nota critica: debe cargarse mediante load_novomolgen para aplicar correctamente el hook de escalado muP del readout. Para este checkpoint concreto (d_model = 384) el multiplicador es 1.0, pero no se recomienda usar AutoModelForCausalLM directamente.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. Como referencia de categoria, existen otros modelos de lenguaje quimico de tamano similar (por ejemplo, variantes de ChemGPT o MolGen), pero no se dispone de datos verificados para establecer una comparativa numerica.

## Limitaciones y advertencias

- El modelo esta especializado en generacion de SMILES; no es un modelo de proposito general y no debe usarse para tareas de lenguaje natural.
- Riesgo de generar SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas de quimioinformatica.
- No se documenta la longitud de contexto, por lo que no se conoce el limite practico para moleculas grandes o secuencias condicionadas largas.
- Requiere cargarse con load_novomolgen para aplicar el escalado muP; usar AutoModelForCausalLM directamente puede producir temperaturas efectivas incorrectas en anchuras distintas a 384.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de seguridad; el uso en produccion farmaceutica requerira validacion adicional.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre la calidad o validez de las moleculas generadas.
- Descargas y likes en el Hub son 0 en el momento de la consulta, lo que indica un modelo recien publicado o poco adoptado; no hay evidencia comunitaria de su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_2a2b0c4d
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
