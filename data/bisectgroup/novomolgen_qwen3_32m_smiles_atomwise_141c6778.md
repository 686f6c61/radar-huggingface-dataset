# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_141c6778

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_141c6778 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura Qwen3, desarrollado por bisectgroup dentro del proyecto NovoMolGen. Con 31.928.064 parametros (aproximadamente 32 millones) y una anchura de modelo (`d_model`) de 384, esta disenado para la generacion de moleculas representadas como cadenas SMILES, empleando una tokenizacion atomwise (token a token de atomos) en lugar de la tokenizacion subword habitual en modelos de lenguaje generalistas.

El modelo se ha entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros de forma consistente entre modelos de distintos tamanos. Para este checkpoint concreto, el multiplicador de lectura muP (`logit_mult = 384 / d_model`) es igual a 1, pero la model card advierte de que la carga debe hacerse mediante `load_novomolgen` para instalar correctamente el hook de escalado de logits, ya que otros checkpoints de la familia con distinta anchura requieren un multiplicador distinto.

Su relevancia radica en que representa un modelo pequeno y especializado en generacion molecular, publicado bajo licencia Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference. Es util como pieza base para pipelines de descubrimiento de farmacos, diseno molecular y quimica computacional en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas externas) |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, con una anchura de modelo `d_model = 384` y 31.928.064 parametros totales. La model card no detalla el numero de capas, cabezas de atencion ni la longitud de contexto, por lo que estos datos figuran como no disponibles.

El entrenamiento se realizo bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, aplicando un multiplicador de lectura de logits `logit_mult = 384 / d_model`. Para este checkpoint, al coincidir `d_model` con `d_base`, el multiplicador es 1. La model card enfatiza que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta; la carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado automaticamente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES con tokenizacion atomwise.
- Generacion de moleculas validas como tarea principal de diseno molecular.
- Modelo de lenguaje causal autoregresivo (pipeline `text-generation`).
- Compatibilidad con el ecosistema transformers y text-generation-inference (endpoints_compatible).
- Soporte de carga mediante la utilidad `load_novomolgen` con escalado muP integrado.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (thinking).

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES como propuestas iniciales que luego se filtran por propiedades fisicoquimicas y se validan con docking o simulacion.
- Filtrado y priorizacion de espacio quimico: al ser un modelo de 32 M de parametros, puede ejecutarse en GPU de consumo para generar grandes lotes de moleculas y seleccionar las mas prometedoras antes de etapas costosas.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de clasificadores de toxicidad, solubilidad o actividad biologica.
- Exploracion de analogos estructurales: dado un prefijo SMILES, el modelo puede completar variantes que compartan subestructuras, util para estudios de relacion estructura-actividad.
- Prototipado e investigacion en quimica computacional: su tamano reducido y licencia Apache 2.0 facilitan experimentos academicos y comparativas de tokenizacion atomwise frente a tokenizacion subword.
- Integracion en servicios de generacion via text-generation-inference: al ser endpoints_compatible, puede desplegarse como endpoint de generacion de texto para aplicaciones quimicas internas.
- Base para fine-tuning especifico: al ser un checkpoint preentrenado, puede ajustarse a familias quimicas concretas o a tareas de generacion condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB solo de pesos (32 M x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB de pesos, mas overhead.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no se requieren GPU de datacenter (A100, H100) para inferencia; cualquier GPU moderna con al menos 1-2 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference (endpoints_compatible). Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una comparativa publicada en la informacion proporcionada. Como referencia de categoria, el modelo se situa en el segmento de modelos quimicos pequenos (~32 M de parametros) para generacion de SMILES, pero no se han encontrado en la informacion disponible modelos comparables concretos con datos verificables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin el multiplicador muP; en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. La carga debe hacerse con `load_novomolgen`.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado sobre un dataset no especificado, puede reflejar sesgos del corpus de moleculas utilizado.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes.
- No se especifican la longitud de contexto ni los idiomas soportados; el uso previsto es generacion de SMILES, no texto general.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar los terminos completos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado en diciembre de 2026; es un checkpoint reciente y poco validado por la comunidad.
- El tamano del repositorio (1.7 GB) es considerablemente mayor que el de los pesos (32 M de parametros), lo que sugiere la inclusion de artefactos adicionales no detallados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_141c6778
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos) adicionales.
