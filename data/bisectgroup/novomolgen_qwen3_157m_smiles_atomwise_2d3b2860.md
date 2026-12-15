# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_2d3b2860

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado desarrollado por bisectgroup, especializado en la generación de moléculas representadas como cadenas SMILES. El checkpoint concreto `NovoMolGen_qwen3_157m_smiles_atomwise_2d3b2860` emplea la arquitectura Qwen3 con aproximadamente 158 millones de parámetros totales y está entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`.

El modelo resuelve el problema de la generación de moléculas válidas y químicamente plausibles mediante modelado de lenguaje autorregresivo sobre notación SMILES, con un enfoque "atomwise" y "2d3b2860" (probablemente referido a representación atómica y un esquema de codificación específico). Es relevante para pipelines de descubrimiento de fármacos y diseño molecular asistido por IA, donde se necesita muestrear moléculas condicionadas o no condicionadas con control fino sobre la temperatura efectiva.

La particularidad técnica más destacable es el uso de muP: para este checkpoint (`d_model = 768`), el multiplicador de logits es `logit_mult = 384 / 768 = 0.5`. Esto obliga a cargar el modelo mediante `load_novomolgen` para aplicar automáticamente el escalado de readout; usar `AutoModelForCausalLM` directamente produce temperaturas efectivas incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con `d_model = 768` y aproximadamente 158 millones de parámetros. Está entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que los logits en la salida deben escalarse por `logit_mult = 384 / d_model = 0.5` para este checkpoint. Esta parametrización permite transferir hiperparámetros de ajuste fino entre anchuras de modelo sin reajustar la tasa de aprendizaje.

El entrenamiento se ha realizado sobre datos de moléculas en formato SMILES con un enfoque "atomwise" y una codificación "2d3b2860" (no se detalla en la información disponible qué representa exactamente este sufijo). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación autorregresiva de moléculas en notación SMILES.
- Modelado de lenguaje químico preentrenado (checkpoint base, no ajustado para instrucciones).
- Muestreo con temperatura efectiva controlada mediante el multiplicador muP (`logit_mult = 0.5`).
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multilingüe más allá del propio dominio SMILES.
- No se documenta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de librerías moleculares virtuales: muestrear miles de SMILES válidos para cribado virtual previo a simulación docking, usando el modelo como generador autorregresivo con temperatura controlada vía muP.
- Aumento de datos en quimioinformática: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR/QSPR).
- Exploración de espacio químico: muestreo no condicionado para descubrir scaffolds novedosos en fases tempranas de descubrimiento de fármacos.
- Punto de partida para fine-tuning: el checkpoint base puede ajustarse con datasets específicos (por ejemplo, inhibidores de una diana concreta) aprovechando la parametrización muP para transferir hiperparámetros.
- Generación condicionada tras fine-tuning: servir como base para modelos que generen moléculas con propiedades objetivo (logP, solubilidad, actividad) mediante ajuste supervisado o RL.
- Integración en pipelines de TGI: al estar marcado como `endpoints_compatible` y `text-generation-inference`, puede desplegarse como endpoint de generación de texto para servir SMILES a aplicaciones downstream.
- Benchmarking de modelos generativos químicos: usar el checkpoint como referencia base frente a otros modelos de generación molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB para pesos (158 M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en cuantización int8: aproximadamente 0,16 GB para pesos; en int4, aproximadamente 0,08 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100); también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference (TGI) según los tags del repositorio; llama.cpp/Ollama no están documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m (este) | 158 M | no disponible | Apache 2.0 | Qwen3 + muP, SMILES atomwise |
| Modelos de generación molecular tipo ChemGPT | no disponible | no disponible | variable | No se dispone de datos comparativos en la información proporcionada |
| Otros checkpoints NovoMolGen | variable | no disponible | Apache 2.0 | Familia del mismo autor, distintas anchuras y esquemas |

No se dispone de información suficiente para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de generar SMILES sintácticamente inválidos o químicamente implausibles; se recomienda validación con RDKit u otra herramienta de quimioinformática antes de uso downstream.
- Uso incorrecto del escalado muP: cargar con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5` produce una temperatura efectiva errónea y muestras de peor calidad. Es obligatorio usar `load_novomolgen`.
- Es un checkpoint preentrenado base, no ajustado para instrucciones; no debe esperarse comportamiento de asistente ni seguimiento de instrucciones en lenguaje natural.
- No se documenta la longitud de contexto soportada; moléculas grandes pueden exceder la ventana efectiva.
- No se documenta el dataset de entrenamiento ni posibles sesgos hacia ciertos scaffolds o distribuciones químicas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la validez química de las moléculas generadas.
- El repositorio ocupa 7.0 GB pese a los 158 M de parámetros, lo que sugiere artefactos adicionales (posiblemente múltiples revisiones o ficheros auxiliares); conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_2d3b2860
