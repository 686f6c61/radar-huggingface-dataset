# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_a708e1a8

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup para generacion de moleculas, en este caso un checkpoint basado en la arquitectura Qwen3 con aproximadamente 298 millones de parametros. El modelo opera sobre representaciones SMILES con tokenizacion atomwise, es decir, token a token sobre la cadena de notacion molecular, y esta disenado para tareas de generacion y modelado de moleculas en el dominio de la quimica computacional.

La caracteristica tecnica mas destacable es que se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que obliga a aplicar un multiplicador de readout (`logit_mult = 384 / d_model`) al muestrear. Para este checkpoint, con `d_model = 1024`, el multiplicador es 0.375. Omitir este factor altera la temperatura efectiva de los logits y degrada la calidad de la generacion, por lo que la model card insiste en cargar el modelo mediante la utilidad `load_novomolgen`, que instala el hook de escalado automaticamente.

Su relevancia radica en que ofrece un modelo pequeno (300M) y de licencia Apache 2.0 para generacion molecular, un nicho donde predominan modelos propietarios o de mayor tamano. El repo ocupa 16.7 GB, lo que sugiere la presencia de multiples checkpoints o artefactos auxiliares ademas de los pesos principales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 298.415.360 (~298M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: notacion SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura Qwen3 (transformer decoder-only) adaptada al dominio quimico, con un `d_model = 1024` y unos 298M de parametros totales. La tokenizacion es atomwise sobre cadenas SMILES, lo que implica que el vocabulario y la secuencia de entrada corresponden a simbolos atomicos y de enlace de la notacion molecular en lugar de texto natural.

El entrenamiento se realiza bajo parametrizacion muP con anchura base `d_base = 384`. En muP, los hiperparametros de entrenamiento se transfieren entre anchuras de modelo, pero la capa de readout debe escalarse proporcionalmente: `logits = raw_logits * (384.0 / d_model)`. Para `d_model = 1024`, el factor es 0.375. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Generacion de cadenas SMILES validas para diseno y muestreo de moleculas.
- Modelado de lenguaje quimico atomwise, adecuado para tareas de completado y generacion condicionada de estructuras.
- Integracion con el ecosistema `transformers` (pipeline `text-generation`, compatible con text-generation-inference y endpoints).
- Carga mediante la utilidad `load_novomolgen`, que aplica automaticamente el escalado muP del readout.
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni soporte multilingue en la informacion disponible.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo muestrea cadenas SMILES que pueden filtrarse por propiedades fisicoquimicas y enviarse a pipelines de docking o simulacion, aprovechando su tamano reducido para generar grandes lotes en GPU consumer.
- Aumento de datos para quimica computacional: generar variantes de moleculas similares a un conjunto semilla para entrenar modelos predictivos de propiedades con datasets ampliados.
- Exploracion de espacio quimico en diseno de farmacos: muestreo atomwise para proponer scaffolds y decoraciones que luego se validan con herramientas de quimioinformatica (RDKit).
- Modelado de lenguaje quimico para investigacion: servir como base para fine-tuning en tareas especificas (prediccion de propiedades, retrosintesis) gracias a su licencia Apache 2.0 y tamano manejable.
- Generacion condicionada en pipelines de optimizacion molecular: integrar el modelo en bucles de optimizacion donde se generan moleculas y se evaluan con un oraculo, requiriendo el escalado muP correcto para controlar la temperatura efectiva.
- Prototipado en entornos con recursos limitados: al tener ~298M de parametros, puede ejecutarse en una unica GPU consumer para experimentos de generacion molecular sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~298M de parametros, en fp16 rondaria ~0.6 GB de pesos mas overhead de activaciones y cache KV, y en cuantizacion de 8 o 4 bits seria inferior.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer (RTX 3060/4070/4090) y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), text-generation-inference y endpoints compatibles; la carga debe hacerse via `load_novomolgen` para aplicar el escalado muP. No se documentan soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, este checkpoint (Qwen3 ~298M, Apache 2.0, dominio SMILES atomwise) se situa en la categoria de modelos quimicos pequenos, pero no se aportan cifras para comparar con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 300m (este) | ~298M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de uso downstream.
- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 0.375` para este checkpoint) produce logits con temperatura efectiva incorrecta y degrada la generacion.
- No hay informacion sobre sesgos, cobertura del dataset de entrenamiento ni sesgos hacia clases quimicas concretas.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de pipelines con moleculas grandes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la validez quimica de las salidas.
- El repo ocupa 16.7 GB, muy por encima de lo esperable para 298M de parametros, lo que sugiere artefactos adicionales (posibles checkpoints multiples); conviene revisar el contenido antes de descargar.
- El checkpoint es de diciembre de 2026 y tiene 11 descargas y 0 likes, por lo que carece de validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_a708e1a8
