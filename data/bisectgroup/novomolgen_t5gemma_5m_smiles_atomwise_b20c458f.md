# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_b20c458f

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_b20c458f es un checkpoint de un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura t5gemma (un encoder-decoder derivado de Gemma) y orientado a la generacion de moleculas representadas como cadenas SMILES. El modelo tiene 4.855.040 parametros totales y un ancho de modelo (d_model) de 160, lo que lo situa en la categoria de modelos muy pequenos, disenados para experimentacion rapida y despliegue ligero.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384, lo que introduce un requisito tecnico critico: la escala de lectura de logits debe ajustarse con un multiplicador logit_mult = 384 / d_model = 2.4. Sin esta correccion, la temperatura efectiva de muestreo es incorrecta. Por ello, el autor recomienda cargar el modelo mediante la utilidad load_novomolgen, que instala automaticamente el hook de escalado muP.

Su relevancia radica en que demuestra un flujo de trabajo completo de preentrenamiento quimico con muP sobre una arquitectura t5gemma compacta, util para investigacion en generacion molecular y como base para fine-tuning en tareas de diseno de farmacos o materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 sobre Gemma) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma T5, con un ancho de modelo d_model = 160 y 4.855.040 parametros totales. El checkpoint corresponde a una variante "atomwise" entrenada sobre representaciones SMILES, orientada a la generacion de moleculas a nivel de atomo.

El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384. Este esquema permite transferir hiperparametros entre anchos de modelo, pero exige aplicar un multiplicador de lectura de logits logit_mult = 384 / d_model = 2.4 en este checkpoint. El sufijo b20c458f del identificador corresponde a un hash de configuracion o checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante text2text-generation.
- Modelado de lenguaje quimico a nivel de atomo (variante atomwise).
- Preentrenamiento base apto para fine-tuning en tareas de generacion molecular.
- Compatibilidad con la libreria transformers y con endpoints compatibles.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en lenguaje quimico.
- Fine-tuning para objetivos quimicos concretos: al ser un checkpoint preentrenado pequeno (4,85 M de parametros), es adecuado para ajuste fino rapido en tareas como generacion condicionada a propiedades o scaffolds.
- Experimentacion con muP: sirve como caso de estudio para validar esquemas de parametrizacion de actualizacion maxima en modelos encoder-decoder pequenos.
- Prototipado en entornos con recursos limitados: su tamano reducido permite iterar en GPU consumer o incluso CPU durante desarrollo.
- Generacion de datasets sinteticos de SMILES: puede emplearse para aumentar corpus quimicos en pipelines de investigacion.
- Educacion e investigacion academica: modelo ligero para demostrar flujos completos de preentrenamiento y despliegue con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,85 M de parametros, repo de 0,3 GB), y aun menor con cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (carga obligatoria via load_novomolgen para aplicar el escalado muP); no se dispone de informacion sobre soporte en vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, la familia t5gemma incluye variantes de mayor tamano, pero no se han aportado datos de rendimiento ni especificaciones de esas alternativas.

## Limitaciones y advertencias

- Requisito critico de escalado muP: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 2.4; de lo contrario, la temperatura efectiva es incorrecta.
- Carga recomendada exclusivamente via load_novomolgen, que instala el hook de escalado.
- Riesgo de generar SMILES invalidos o quimicamente irreales; se recomienda validacion con herramientas quimicas (por ejemplo, RDKit) antes de uso downstream.
- Sesgos y cobertura del dataset de entrenamiento no disponibles.
- Longitud de contexto no disponible, lo que limita el diseno de prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre idoneidad para produccion.
- Modelo muy pequeno (4,85 M de parametros): capacidad limitada para tareas complejas de razonamiento quimico.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_b20c458f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
