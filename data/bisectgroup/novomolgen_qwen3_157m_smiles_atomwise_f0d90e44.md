# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_f0d90e44

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. El checkpoint publicado, `NovoMolGen_qwen3_157m_smiles_atomwise_f0d90e44`, emplea la arquitectura Qwen3 con 158.240.256 parametros totales y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su principal particularidad tecnica es que fue entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Como este checkpoint tiene `d_model = 768`, la lectura de logits debe escalarse con un multiplicador de `384 / 768 = 0.5`; el autor advierte explicitamente de que muestrear directamente con `AutoModelForCausalLM` sin aplicar ese factor produce una temperatura efectiva incorrecta.

Es relevante para equipos que trabajan en descubrimiento de farmacos asistido por IA y generacion molecular, porque ofrece un modelo pequeno (157M) de dominio especifico, desplegable en hardware modesto, con integracion en el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tags) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only para generacion de texto, adaptada aqui al dominio quimico con representaciones SMILES ("smiles_atomwise" en el identificador). El entrenamiento se realizo bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre anchuras de red distintas. El identificador incluye un hash de configuracion (`f0d90e44`).

Un detalle critico de implementacion es el escalado de lectura muP: los logits en bruto deben multiplicarse por `384 / d_model`. Para este checkpoint, con `d_model = 768`, el factor es `0.5`. El autor recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES correspondientes a moleculas.
- Generacion molecular atomwise (segun el sufijo del identificador).
- Integracion con el ecosistema transformers y text-generation-inference.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con criterios de validez quimica, propiedades ADME y docking, sirviendo como generador de espacio quimico exploratorio.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de toxicidad.
- Exploracion de analogos estructurales: dado un contexto de SMILES, el modelo puede completar o variar estructuras para generar analogos de un compuesto de referencia.
- Prototipado rapido en entornos con recursos limitados: con 157M de parametros, el modelo es desplegable en GPU de consumo, lo que permite iterar en pipelines de generacion molecular sin infraestructura de gran escala.
- Integracion en pipelines de quimica computacional: al ser compatible con text-generation-inference y endpoints, puede exponerse como servicio HTTP dentro de flujos automatizados de cribado virtual.
- Investigacion en parametrizacion muP aplicada a dominios cientificos: el checkpoint sirve como caso de estudio reproducible de escalado muP en modelos de lenguaje quimico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158M de parametros, en fp16 el peso ocupa aproximadamente 0,32 GB; en fp32, unos 0,63 GB. La VRAM total depende del contexto y del batch, pero deberia mantenerse por debajo de 1-2 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 4090, A100 o H100 sobran para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6GB en adelante, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers (con `load_novomolgen`), text-generation-inference (tag `text-generation-inference`). No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo es un transformer Qwen3 de 157M de parametros especializado en quimica; no se identifican en la informacion disponible alternativas concretas con las que comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`384 / d_model = 0.5` en este checkpoint) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen` o aplicar manualmente el escalado.
- Riesgo de alucinacion: al ser un modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion posterior con herramientas de quimica computacional (RDKit, etc.).
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datos de entrenamiento, no disponibles en la informacion proporcionada.
- El modelo es un checkpoint preentrenado; no se indica que haya sido ajustado para instrucciones o tareas concretas, por lo que su uso en produccion requerira evaluacion y posible fine-tuning.
- El repositorio ocupa 9,5 GB, muy por encima del peso de los parametros en fp16, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints intermedios u otros ficheros) no descritos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_f0d90e44
