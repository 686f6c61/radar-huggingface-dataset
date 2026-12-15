# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_32ef7ac6

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_32ef7ac6 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de tipo causal LM basado en la arquitectura Qwen3, con 32.260.992 parametros, especializado en generacion de moleculas representadas como cadenas SMILES. El sufijo "smiles_gpe" indica que el modelo trabaja sobre el espacio de representaciones SMILES y que ha sido entrenado con un esquema de parametrizacion muP (maximal-update parametrization) con ancho base d_base = 384.

El modelo resuelve el problema de la generacion de moleculas validas y quimicamente plausibles mediante modelado autoregresivo de secuencias SMILES, una tarea relevante en discovery de farmacos, diseno de materiales y quimica computacional. Su relevancia actual radica en que aplica tecnicas de escalado moderno (muP) a un dominio cientifico especifico y con un tamano muy reducido (32M), lo que permite ejecutarlo en hardware modesto y usarlo como base para ajuste fino en tareas quimicas concretas.

El checkpoint tiene licencia Apache 2.0, se distribuye en formato safetensors y esta pensado para ser cargado mediante una utilidad propia (`load_novomolgen`) que instala automaticamente el hook de escalado de readout muP, un detalle critico para obtener logits con la temperatura efectiva correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) con parametrizacion muP |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: secuencias SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, pero entrenado bajo maximal-update parametrization (muP) con ancho base d_base = 384. En este checkpoint concreto, d_model = 384, por lo que el multiplicador de readout muP es logit_mult = 384 / 384 = 1. El autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP, ya que en anchos d_model distintos de 384 los logits tendrian una temperatura efectiva incorrecta. La carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

El entrenamiento se ha realizado sobre secuencias SMILES (representacion textual de moleculas), lo que convierte la generacion de moleculas en una tarea de modelado de lenguaje autoregresivo. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "gpe" del nombre del checkpoint no se describe en la model card.

## Capacidades

- Generacion autoregresiva de moleculas en formato SMILES.
- Modelado de lenguaje quimico de dominio especifico (chemical language model).
- Compatibilidad con el ecosistema transformers y con text-generation-inference (tags de Hub: text-generation-inference, endpoints_compatible).
- Base para ajuste fino en tareas de quimica computacional (generacion condicionada, optimizacion molecular, etc.).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking mode) en la informacion disponible.
- Capacidades multilingues: no disponibles; el dominio es el lenguaje SMILES, no lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en discovery de farmacos: el modelo puede muestrear secuencias SMILES autoregresivamente para proponer estructuras quimicas nuevas que sirvan como punto de partida en cribado virtual. Su tamano reducido (32M) permite generar grandes lotes en GPU consumer.
- Ajuste fino para generacion condicionada: al ser un checkpoint preentrenado de 32M, es adecuado como base para fine-tuning con datasets de moleculas con propiedades objetivo (logP, solubilidad, actividad frente a una diana), aprovechando que el coste de entrenamiento es bajo.
- Filtrado y priorizacion de espacios quimicos: usar la probabilidad asignada por el modelo a secuencias SMILES como puntuacion de plausibilidad quimica para priorizar candidatos generados por otros metodos.
- Data augmentation en pipelines de quimica computacional: generar variantes SMILES de moleculas existentes (distintas representaciones canonicas) para aumentar datasets de entrenamiento de otros modelos.
- Prototipado rapido en investigacion: por su tamano, cabe en una GPU consumer y permite iterar rapidamente sobre hipotesis de diseno molecular sin infraestructura de cluster.
- Integracion en servicios de generacion via TGI: los tags del Hub indican compatibilidad con text-generation-inference y endpoints, lo que facilita desplegarlo como endpoint de generacion de texto para un servicio interno de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32,26M de parametros, en fp32 (~129 MB de pesos) y en fp16/bf16 (~65 MB), el modelo cabe holgadamente en cualquier GPU consumer; la VRAM real dependera del tamano de lote y de la longitud de contexto, no disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes a gran escala.
- Cabe en consumer GPU: si, con margen amplio, incluso en GPUs de gama baja o en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference (tag endpoints_compatible), y en general cualquier runtime compatible con safetensors/transformers. No se documenta soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (chemical language models de ~32M con arquitectura Qwen3 y parametrizacion muP). Comparativa: no disponible.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP produce logits con temperatura efectiva incorrecta en anchos d_model distintos de 384. Es obligatorio cargar via `load_novomolgen`.
- No se documentan datos de sesgos, composicion del dataset ni evaluacion de validez quimica de las moleculas generadas; el riesgo de generar SMILES invalidos o estructuras quimicamente implausibles no esta cuantificado.
- Riesgo de alucinacion: como modelo generativo autoregresivo, puede producir secuencias SMILES sintacticamente plausibles pero quimicamente invalidas; se recomienda validacion con RDKit u otra herramienta antes de usar las moleculas en pipelines reales.
- Longitud de contexto no disponible: no se puede garantizar el soporte de moleculas grandes (macromoleculas, peptidos) sin verificar empiricamente el limite de contexto.
- Idiomas soportados no disponibles: el modelo esta orientado a SMILES, no a lenguaje natural; no debe asumirse capacidad multilingue.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, el autor no ofrece garantias sobre la idoneidad de las moleculas generadas para uso farmaceutico o regulatorio.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad; tratar como modelo experimental.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_32ef7ac6
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repos, demos) adicionales.
