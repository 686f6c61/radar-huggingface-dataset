# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_c90f682c

## Resumen

NovoMolGen_qwen3_0_5m_smiles_atomwise_c90f682c es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura qwen3 y esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque atomwise y un total de 473.024 parametros de pesos segun los metadatos del Hub de Hugging Face.

El modelo emplea parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que obliga a aplicar un multiplicador de lectura (`logit_mult = 384 / d_model`) en la capa de salida. Para este checkpoint, con `d_model = 64`, el multiplicador es 6. Este detalle tecnico es critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar dicho factor produce logits con una temperatura efectiva incorrecta.

Su relevancia radica en ser un modelo de dominio especifico (quimica computacional) de muy bajo coste computacional, orientado a tareas de generacion molecular y experimentacion con arquitecturas muP en dominios cientificos. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de descubrimiento de farmacos o materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo qwen3 (causal LM) |
| Parametros totales | 473.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimicos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen3, un transformer causal de decodificacion, configurado con una anchura de modelo (`d_model`) de 64 y entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base 384. La model card indica que todos los modelos NovoMolGen se entrenan con muP, lo que permite transferir hiperparametros entre anchuras. Para este checkpoint, la capa de salida debe escalarse con `logit_mult = 384 / 64 = 6`, factor que instala automaticamente la funcion `load_novomolgen` del repositorio de codigo asociado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `smiles_atomwise` sugiere que el entrenamiento se realizo sobre representaciones SMILES con un esquema de tokenizacion o modelado atomo a atomo, pero no hay detalles adicionales en la informacion disponible.

## Capacidades

- Generacion de texto en el dominio de la quimica, concretamente cadenas SMILES que representan moleculas.
- Modelado atomwise de estructuras moleculares (segun el sufijo del checkpoint).
- Generacion autoregresiva de secuencias mediante transformers.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el dominio es SMILES, no lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas para su posterior filtrado con docking molecular o predictores de propiedades, aprovechando su bajo coste computacional para generar grandes lotes.
- Aumento de datos quimicos: generar variantes SMILES sinteticas para ampliar datasets de entrenamiento de modelos de propiedad molecular o de retrosintesis.
- Experimentacion con parametrizacion muP: servir como checkpoint de referencia para estudiar el escalado de hiperparametros y la transferencia de anchuras en modelos de dominio cientifico.
- Prototipado rapido en entornos con recursos limitados: al tener 473.024 parametros, cabe en CPU y en GPU de gama baja, lo que permite iterar sobre pipelines de generacion molecular sin infraestructura dedicada.
- Filtrado y scoring de espacios quimicos: usar la log-verosimilitud del modelo sobre SMILES existentes para priorizar candidatos en cribados virtuales.
- Educacion e investigacion en NLP quimico: modelo ligero para demostrar tecnicas de tokenizacion atomwise y escalado muP en un dominio concreto.
- Integracion en pipelines de CI/CD de quimica computacional: como componente de generacion en pruebas automatizadas de validez de SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (473.024 parametros), y unos pocos MB en cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook de escalado muP), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia seria muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible. Como referencia de categoria, existirian otros modelos de generacion molecular basados en transformers (por ejemplo, variantes de ChemGPT o MolGPT), pero no se dispone de datos verificados para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 6`) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen`.
- Riesgo de generar SMILES quimicamente invalidos; se recomienda validacion posterior con RDKit u otras herramientas.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede reflejar sesgos de los datasets de moleculas utilizados en el preentrenamiento.
- Limitaciones de contexto e idioma: no documentadas; el modelo no esta orientado a lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio de codigo asociado (`src.utils.runtime`).
- Caveat para produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; se recomienda evaluacion propia antes de uso en produccion.
- No hay informacion sobre el numero de tokens de entrenamiento ni sobre la calidad del dataset, lo que limita la evaluacion de su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_c90f682c
