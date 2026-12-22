# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_ea73edfd

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_ea73edfd es un checkpoint preentrenado de la familia NovoMolGen, un modelo de lenguaje quimico basado en la arquitectura Qwen3 y desarrollado por bisectgroup. Con 31.928.064 parametros, esta orientado a la generacion de moleculas representadas en notacion SMILES mediante un enfoque atomwise, es decir, generando la secuencia atomo a atomo. El modelo se publica bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers.

El checkpoint ha sido entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que implica que la escala de lectura de logits debe ajustarse segun la anchura del modelo (logit_mult = 384 / d_model). Para este checkpoint, con d_model = 384, el multiplicador es 1, pero el autor advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM sin instalar el hook de escalado muP, que se aplica automaticamente al cargar mediante la utilidad load_novomolgen.

Su relevancia actual radica en que ejemplifica el uso de modelos de lenguaje pequenos y especializados en dominios cientificos concretos (quimica computacional), entrenados con tecnicas de escalado de parametros (muP) que permiten transferir hiperparametros entre anchuras. El repositorio ocupa 1,9 GB, lo que sugiere la presencia de multiples artefactos o pesos en distintos formatos ademas del checkpoint principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer causal estandar, con una anchura de modelo d_model = 384 y aproximadamente 32 millones de parametros. El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization), una tecnica que permite escalar hiperparametros de forma predictiva al variar la anchura del modelo. En concreto, la lectura de logits se escala con el factor logit_mult = 384 / d_model, de modo que la temperatura efectiva del muestreo permanece consistente entre modelos de distinta anchura. Para este checkpoint, al coincidir d_model con d_base, el factor es 1.

La especializacion del modelo es la generacion de moleculas en notacion SMILES con un esquema atomwise, es decir, la salida se construye atomo a atomo. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del corpus quimico, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan moleculas.
- Generacion atomwise: construccion secuencial de moleculas atomo a atomo, adecuada para tareas de diseno molecular.
- Modelado de lenguaje causal sobre secuencias quimicas (SMILES).
- Compatibilidad con el ecosistema transformers y con text-generation-inference (etiqueta endpoints_compatible).
- Carga mediante la utilidad especifica load_novomolgen, que instala el hook de escalado muP.
- Soporte de tool calling, agentes, vision, audio y modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo opera sobre notacion quimica, no sobre lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su especializacion atomwise para explorar el espacio quimico de forma secuencial.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas para ampliar conjuntos de datos de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Filtrado y priorizacion de librerias quimicas: usar el modelo como generador de propuestas que luego se validan con herramientas de quimica computacional (RDKit, docking) en pipelines de descubrimiento.
- Prototipado rapido de modelos de lenguaje quimico: al ser un checkpoint de 32 millones de parametros, sirve como base ligera para fine-tuning en tareas especificas como generacion condicionada a propiedades o edicion molecular.
- Investigacion en escalado muP: el checkpoint permite reproducir y validar tecnicas de parametrizacion muP en dominios cientificos, comparando el comportamiento de la temperatura efectiva entre distintas anchuras.
- Integracion en servicios de generacion de texto via TGI: gracias a la etiqueta endpoints_compatible, puede desplegarse como endpoint de generacion para aplicaciones internas de quimica computacional.
- Educacion y demostraciones: modelo pequeno y de licencia permisiva (Apache 2.0) adecuado para ensenar conceptos de modelado de lenguaje aplicado a quimica en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB solo para pesos (32 M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: aproximadamente 64 MB de pesos, mas overhead; ejecucion trivial en GPU consumer.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (RTX 3060, RTX 4090, incluso GPUs integradas con suficiente memoria).
- Opciones de despliegue: transformers con la utilidad load_novomolgen (obligatoria para el escalado muP), text-generation-inference (endpoints_compatible). Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~32 M de parametros basado en Qwen3, orientado a generacion molecular en SMILES, con licencia Apache 2.0; no se han encontrado en la informacion disponible alternativas concretas con las que comparar parametros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- El muestreo directo con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP produce logits con temperatura efectiva incorrecta en anchuras d_model distintas de 384; es imprescindible cargar mediante load_novomolgen.
- Modelo de dominio muy especifico (quimica, SMILES atomwise): no es adecuado para generacion de texto general ni para tareas fuera del dominio quimico.
- No se documentan datos sobre sesgos, alucinacion o calidad de las moleculas generadas; en produccion debe validarse la validez quimica de las salidas con herramientas externas.
- Longitud de contexto no disponible: se desconoce la ventana maxima soportada.
- Idiomas soportados no disponibles; el modelo no esta pensado para lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos completos antes de desplegar en produccion.
- El repositorio ocupa 1,9 GB para un modelo de 32 M de parametros, lo que sugiere artefactos adicionales no documentados en la informacion disponible; conviene inspeccionar el contenido antes de descargar.
- Numero de descargas muy bajo (7) y sin likes: ecosistema de uso limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_ea73edfd
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
