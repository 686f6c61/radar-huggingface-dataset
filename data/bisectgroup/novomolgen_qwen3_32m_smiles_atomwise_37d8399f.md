# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_37d8399f

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientada a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_32m_smiles_atomwise_37d8399f`, emplea una arquitectura Qwen3 de tipo transformer con 31.928.064 parametros (aproximadamente 32 millones) y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros de forma consistente entre distintas anchuras de red. En este checkpoint `d_model = 384`, por lo que el multiplicador de readout muP (`logit_mult = 384 / d_model`) resulta igual a 1. Es relevante advertir que la model card insiste en cargar el modelo mediante `load_novomolgen` para instalar correctamente el hook de escalado muP, y no directamente con `AutoModelForCausalLM`.

Por su tamano reducido (32M parametros) y su especializacion en SMILES, el modelo esta pensado para tareas de generacion molecular en entornos con recursos limitados, como filtrado de librerias quimicas, generacion condicionada o experimentacion academica con modelos quimicos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia Qwen3), entrenado con muP |
| Parametros totales | 31.928.064 (~32M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de lenguaje quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal, adaptado al dominio quimico mediante preentrenamiento sobre representaciones SMILES en modo "atomwise". El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que introduce un factor de escalado en la capa de readout (`logits = raw_logits * (384.0 / d_model)`). En este checkpoint concreto, al coincidir `d_model` con `d_base`, el multiplicador es 1, pero el codigo de carga debe aplicar igualmente el hook para mantener compatibilidad con el resto de la familia.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card unicamente indica que se trata de un checkpoint preentrenado de NovoMolGen y que la carga debe hacerse a traves de `load_novomolgen` para garantizar el escalado muP correcto.

## Capacidades

- Generacion de moleculas en formato SMILES mediante decodificacion autoregresiva.
- Modelado de lenguaje quimico atomwise, orientado a la generacion de estructuras moleculares validas.
- Preentrenamiento bajo muP, lo que facilita el reescalado de hiperparametros a anchuras mayores dentro de la familia NovoMolGen.
- Compatibilidad con el ecosistema transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo opera sobre el alfabeto SMILES, no sobre lenguaje natural.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear SMILES de forma autoregresiva para producir conjuntos de moleculas que despues se filtran por propiedades fisicoquimicas o reglas de validez quimica.
- Filtrado y priorizacion en drug discovery: al ser un modelo de 32M parametros, puede ejecutarse en GPU consumer para puntuar o generar rapidamente moleculas en fases tempranas de cribado.
- Experimentacion academica con modelos quimicos pequenos: sirve como linea base reproducible bajo muP para comparar tecnicas de tokenizacion atomwise o estrategias de decodificacion.
- Generacion condicionada en pipelines de quimica computacional: integrable como modulo de generacion dentro de flujos que combinen docking, simulacion o evaluacion ADMET.
- Prototipado de asistentes quimicos: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio HTTP para consultas de generacion de SMILES.
- Investigacion en escalado muP: el checkpoint con `d_model = 384` sirve como referencia para validar la transferencia de hiperparametros a modelos NovoMolGen de mayor anchura.
- Generacion de datos sinteticos para entrenamiento: puede utilizarse para aumentar datasets quimicos con moleculas generadas y posteriormente validadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): alrededor de 128 MB para los pesos (32M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no se requieren GPU de datacenter; A100 o H100 son innecesarias para este tamano, aunque pueden usarse para procesamiento por lotes a gran escala.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (segun tags del Hub) y endpoints compatibles. No se documenta soporte para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise (este) | 31,9M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face |
| Modelos quimicos comparables de ~30M | no disponible | no disponible | quimica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Carga obligatoria con `load_novomolgen`: usar `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente sin aplicar el multiplicador de readout muP puede producir logits con temperatura efectiva incorrecta en anchuras distintas de `d_model = 384`. En este checkpoint el multiplicador es 1, pero se recomienda seguir el flujo documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datos quimicos, puede reflejar sesgos del corpus SMILES utilizado.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas que no correspondan a moleculas quimicamente validas; se recomienda validacion con RDKit u otra herramienta antes de su uso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta disenado para lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: el checkpoint tiene 1 descarga y 0 likes en el Hub en el momento de la consulta, lo que sugiere un modelo reciente o poco validado por la comunidad; conviene evaluar su calidad empiricamente antes de integrarlo en pipelines criticos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_37d8399f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
