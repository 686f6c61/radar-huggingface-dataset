# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_01695f4d

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_01695f4d es un checkpoint de un modelo de lenguaje quimico de tipo "chemical language model" desarrollado por bisectgroup, entrenado para la generacion de moleculas representadas como cadenas SMILES. Se trata de un modelo de arquitectura Qwen3 (transformer decoder-only) de apenas 4.755.840 parametros, pensado para tareas de generacion molecular atomwise dentro del proyecto NovoMolGen.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que implica que para este checkpoint (d_model = 192) hay que aplicar un multiplicador de logits de 384/192 = 2 en la lectura final. Es un detalle critico: si se carga directamente con AutoModelForCausalLM sin aplicar ese escalado, la temperatura efectiva de muestreo sera incorrecta.

Su relevancia es acotada y muy especifica: no es un modelo de proposito general, sino un checkpoint de investigacion para generacion de moleculas en un pipeline concreto (NovoMolGen), con licencia Apache 2.0 y publicado en el Hub con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con parametrizacion muP |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo opera sobre cadenas SMILES, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only de tipo causal language model, con d_model = 192 y 4.755.840 parametros totales. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que exige aplicar un factor de escala en la capa de lectura: logits = raw_logits * (384.0 / d_model), que para este checkpoint equivale a 2. La model card insiste en que no se debe muestrear directamente con AutoModelForCausalLM sin aplicar dicho multiplicador, y recomienda cargar mediante load_novomolgen, que instala automaticamente el hook de escalado de lectura muP.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El sufijo del identificador (smiles_atomwise) indica que el entrenamiento se orienta a generacion atomwise de cadenas SMILES, y el hash final (01695f4d) sugiere un checkpoint intermedio o de una ejecucion concreta de entrenamiento. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto sobre el dominio quimico: el modelo produce secuencias SMILES que representan moleculas.
- Generacion molecular atomwise: el sufijo atomwise indica una estrategia de construccion de moleculas atomo a atomo.
- Muestreo autoregresivo con control de temperatura efectiva mediante el escalado muP de lectura.
- Compatibilidad con la libreria transformers y con text-generation-inference (segun los tags del Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el modelo no esta orientado a lenguaje natural.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de librerias de moleculas candidatas para cribado virtual: el modelo genera cadenas SMILES validas que pueden filtrarse por propiedades fisicoquimicas y pasar a un pipeline de docking o simulacion molecular.
- Exploracion de espacio quimico en investigacion de farmacos: al ser un modelo pequeno (4,7 M de parametros), permite generar grandes volumenes de moleculas candidatas con bajo coste computacional en fases tempranas de descubrimiento.
- Aumento de datos para modelos de prediccion de propiedades: las moleculas generadas pueden usarse para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de toxicidad.
- Investigacion en modelos de lenguaje quimico con muP: el checkpoint sirve como referencia para estudiar el efecto del escalado de lectura muP en modelos de dominio especifico y de baja anchura (d_model = 192 frente a d_base = 384).
- Generacion condicionada en pipelines NovoMolGen: integrado mediante load_novomolgen, el modelo actua como componente generativo dentro de un flujo mayor de diseno molecular.
- Prototipado rapido en entornos con recursos limitados: al tratarse de un modelo de menos de 5 millones de parametros, puede ejecutarse en CPU o en GPUs consumer muy modestas para experimentos de generacion SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32, ~19 MB de pesos) y aun menor en fp16/bf16 (~9,5 MB); el cuello de botella real es el contexto y el overhead del runtime, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante load_novomolgen, obligatorio para aplicar el escalado muP), text-generation-inference (segun tags del Hub) y endpoints compatibles. No se documentan soportes para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_01695f4d | 4,76 M | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la consulta) |
| Modelos quimicos tipo ChemGPT / MolGPT | no disponible | no disponible | no disponible | no disponible |
| Qwen3 base (familia generalista) | no disponible en la informacion | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de generacion molecular; los modelos citados se incluyen solo como referencia de categoria y sus cifras no estan verificadas en esta ficha.

## Limitaciones y advertencias

- Escalado muP obligatorio: cargar el modelo con AutoModelForCausalLM sin aplicar el multiplicador de lectura (384 / d_model = 2 para este checkpoint) produce logits con temperatura efectiva incorrecta y muestreo defectuoso. Es imprescindible usar load_novomolgen.
- Modelo de dominio muy restringido: no es un modelo de proposito general; no debe esperarse calidad en lenguaje natural, codigo, matematicas o conversacion.
- Riesgo de alucinacion en el sentido de generar cadenas SMILES sintacticamente invalidas o quimicamente inestables; se requiere validacion posterior con herramientas de quimioinformatica (por ejemplo, RDKit) antes de cualquier uso real.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el sesgo vendra determinado por la composicion del dataset de entrenamiento, que no se documenta.
- Limitaciones de contexto o idioma: no disponible; el contexto maximo no se especifica en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar el aviso de licencia del repositorio.
- Caveat de produccion: el checkpoint tiene cero descargas y cero likes en el momento de la consulta y un identificador con hash, lo que sugiere un artefacto de investigacion no validado para produccion. La carga requiere codigo del proyecto (src.utils.runtime) que no forma parte del repo del modelo.
- Fecha de creacion y actualizacion en el Hub: 2026-12-16, con un intervalo de actualizacion de aproximadamente dos minutos; el checkpoint puede no ser estable.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_01695f4d
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
