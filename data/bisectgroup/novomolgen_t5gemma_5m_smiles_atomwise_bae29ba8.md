# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_bae29ba8

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_bae29ba8 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo encoder-decoder basado en la arquitectura t5gemma (una adaptacion de Gemma a la familia T5) con 4.855.040 parametros totales, orientado a la generacion de moleculas representadas como cadenas SMILES en modalidad atomwise.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384. Para este checkpoint, con d_model = 160, el multiplicador de logits es logit_mult = 384 / 160 = 2.4, lo que exige aplicar un escalado de lectura especifico durante la inferencia para evitar temperaturas efectivas incorrectas.

Su relevancia radica en ser un modelo compacto (5M de parametros, repo de 0,3 GB) de codigo abierto bajo licencia Apache 2.0, disenado como base preentrenada para tareas de quimica computacional y generacion molecular, y compatible con la libreria transformers y con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 sobre Gemma) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de la familia T5 con componentes derivados de Gemma, configurada como modelo text2text-generation. El checkpoint corresponde a la modalidad atomwise sobre representaciones SMILES, con un total de 4.855.040 parametros y una anchura de modelo d_model = 160.

El entrenamiento se realiza bajo parametrizacion muP con anchura base d_base = 384, aplicando un multiplicador de lectura sobre los logits de logit_mult = 384 / d_model = 2.4. Este detalle es critico: cargar el modelo directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP produce logits con una temperatura efectiva incorrecta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio de la quimica computacional.
- Generacion molecular a partir de representaciones SMILES (modalidad atomwise).
- Modelado text2text (encoder-decoder) para tareas de transformacion de secuencias quimicas.
- Compatible con la libreria transformers y con endpoints.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales como thinking mode, vision o audio.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede producir cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su preentrenamiento especifico en quimica y su representacion atomwise.
- Filtrado y pre-cribado de espacios quimicos: al ser un modelo de 5M de parametros, permite generar grandes volumenes de moleculas con coste computacional bajo en fases tempranas de descubrimiento de farmacos.
- Aumento de datos para modelos downstream: las moleculas generadas pueden usarse para ampliar datasets de entrenamiento de modelos de propiedades o de docking.
- Experimentacion academica con muP: sirve como caso de estudio reproducible de parametrizacion muP y escalado de lectura en modelos encoder-decoder pequenos.
- Prototipado rapido en pipelines de quimica generativa: su tamano reducido (repo de 0,3 GB) facilita despliegues en entornos con recursos limitados para validar ideas antes de escalar a modelos mayores.
- Integracion en servicios de generacion molecular via transformers y endpoints: al ser compatible con endpoints, puede exponerse como API para generar SMILES bajo demanda en herramientas internas de quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.855.040 parametros, el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: transformers (carga via load_novomolgen con el hook de escalado muP), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un checkpoint de 5M de parametros de la familia NovoMolGen (t5gemma) orientado a generacion molecular atomwise; no se han facilitado datos de alternativas de la misma categoria para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El escalado de lectura muP es obligatorio: cargar el modelo con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 2.4 produce logits con temperatura efectiva incorrecta. Debe usarse load_novomolgen.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en generacion molecular implica riesgo de producir SMILES quimicamente invalidos, aunque no se documenta explicitamente.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias.
- Caveats para produccion: el checkpoint es un modelo preentrenado base (pretrained), no un modelo afinado para una tarea concreta; se desconoce su rendimiento en tareas especificas y no hay benchmarks publicados. El numero de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_bae29ba8
