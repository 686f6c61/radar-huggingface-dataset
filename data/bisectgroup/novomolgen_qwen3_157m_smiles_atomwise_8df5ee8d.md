# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_8df5ee8d

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. El checkpoint concreto, `NovoMolGen_qwen3_157m_smiles_atomwise_8df5ee8d`, tiene 158.240.256 parametros de pesos completos y una dimension de modelo (`d_model`) de 768, y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se entrena bajo parameterizacion de actualizacion maxima (muP) con ancho base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / 768 = 0.5`) sobre los logits antes de muestrear. Esta particularidad lo hace relevante para investigadores que trabajan en generacion molecular con modelos de lenguaje pequenos y controlados, y que necesitan integrar checkpoints quimicos en pipelines de transformers.

La ficha se basa en los metadatos del Hub y en la model card disponible; no se han publicado resultados de benchmarks ni informacion detallada de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) con parameterizacion muP |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio es SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia NovoMolGen y emplea una arquitectura transformer causal de tipo Qwen3, con `d_model = 768` y 158.240.256 parametros. Se entrena bajo parameterizacion de actualizacion maxima (muP) con ancho base `d_base = 384`, lo que implica que los logits deben escalarse por `384 / d_model` (en este caso `0.5`) para obtener una temperatura efectiva correcta. El entrenamiento se orienta a generacion atomwise de moleculas en notacion SMILES.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES para representar moleculas.
- Generacion atomwise de moleculas (construccion paso a paso de la cadena SMILES).
- Modelo de lenguaje causal utilizable con la libreria `transformers` y compatible con text-generation-inference y endpoints.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dominio es notacion quimica, no lenguaje natural.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES validas que se filtran y evaluan posteriormente con herramientas de quimica computacional, aprovechando su entrenamiento especifico en notacion molecular.
- Exploracion de espacio quimico en investigacion de farmacos: al ser un modelo pequeno (158M parametros) y de licencia Apache 2.0, puede ejecutarse en infraestructura modesta para generar grandes lotes de moleculas candidatas en fases tempranas de descubrimiento.
- Aumento de datos para modelos predictivos: las moleculas generadas pueden usarse para ampliar datasets de entrenamiento de modelos de propiedades moleculares, siempre con validacion quimica posterior.
- Prototipado de pipelines de generacion molecular: su integracion nativa con `transformers` y su compatibilidad con text-generation-inference facilitan montar demos y servicios de generacion de SMILES.
- Investigacion en parameterizacion muP: el checkpoint sirve como caso de estudio para validar tecnicas de escalado de logits en modelos de lenguaje pequenos aplicados a dominios cientificos.
- Generacion condicionada por prefijos SMILES: al ser un modelo causal, puede continuar cadenas SMILES parciales para explorar derivados de un esqueleto molecular dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158M parametros, en precision fp16 se estiman aproximadamente 0,3-0,4 GB solo para pesos; en fp32, alrededor de 0,6 GB. El tamano del repo (6.3 GB) sugiere que puede contener multiples artefactos o checkpoints, por lo que conviene revisar el contenido antes de descargar.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia; tambien cabe en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen` para aplicar el escalado muP), text-generation-inference y endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de generacion molecular con los que contrastar parametros, contexto, rendimiento y licencia. Se indica "no disponible".

## Limitaciones y advertencias

- Critico: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 0.5`); de lo contrario la temperatura efectiva de los logits sera incorrecta. La carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado.
- Riesgo de generar cadenas SMILES invalidas o quimicamente implausibles; es necesario validar con herramientas como RDKit antes de usar las moleculas en cualquier flujo real.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo esta especializado en SMILES y no debe esperarse comportamiento en lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y no se han publicado benchmarks; conviene evaluar su calidad antes de integrarlo en sistemas productivos.
- El tamano del repo (6.3 GB) es desproporcionado respecto a los 158M parametros, lo que puede indicar artefactos adicionales o versiones multiples; revisar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_8df5ee8d
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
