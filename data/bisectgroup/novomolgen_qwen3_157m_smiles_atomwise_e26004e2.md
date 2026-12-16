# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_e26004e2

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto (`NovoMolGen_qwen3_157m_smiles_atomwise_e26004e2`) emplea la arquitectura Qwen3 con 158.240.256 parametros totales y una dimension de modelo (`d_model`) de 768, entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`.

El modelo resuelve la tarea de generacion de texto quimico valido, actuando como un modelo de lenguaje de dominio especifico para la generacion de moleculas. Su relevancia practica radica en que esta pensado como modelo base preentrenado sobre el que aplicar tecnicas de ajuste fino (por ejemplo, RL con recompensas de validez quimica) para tareas de diseno molecular.

La particularidad tecnica mas destacable es el uso de muP: los logits deben escalarse por `logit_mult = 384 / d_model = 0.5` en este checkpoint antes de muestrear. Cargar el modelo con `AutoModelForCausalLM` sin aplicar ese multiplicador produce una temperatura efectiva incorrecta. El autor proporciona la funcion `load_novomolgen` para instalar automaticamente el hook de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only de tipo causal LM. La dimension de modelo es `d_model = 768`, y el checkpoint cuenta con 158,24 millones de parametros. Se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que implica que la escala de los logits de salida depende de la anchura: `logits = raw_logits * (384 / d_model)`.

En este checkpoint, `logit_mult = 384 / 768 = 0.5`. El entrenamiento se ha realizado sobre datos de quimica en representacion SMILES con un esquema atomwise (segun el identificador del checkpoint). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES correspondientes a moleculas.
- Modelo de lenguaje causal: genera secuencias autoregresivas token a token.
- Preentrenado como base para ajuste fino (por ejemplo, RL con recompensas de validez quimica).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (dominio quimico, no lenguaje natural general).
- Capacidades especiales: no disponible.

## Casos de uso

- Generacion de moleculas candidatas: muestrear SMILES validos para explorar el espacio quimico en fases tempranas de diseno de farmacos, usando el modelo como generador base antes de aplicar filtros de docking o ADMET.
- Ajuste fino con RL sobre recompensas quimicas: partir de este checkpoint preentrenado y optimizar con recompensas de validez, sintetizabilidad o similitud a ligandos conocidos.
- Generacion condicionada por prompt quimico: dado un prefijo SMILES o una descripcion estructural, completar la molecula mediante generacion autoregresiva.
- Filtrado y enriquecimiento de datasets: generar variantes estructurales de moleculas existentes para aumentar la cobertura de librerias de cribado virtual.
- Investigacion en muP aplicada a modelos de dominio: el checkpoint sirve como referencia reproducible para estudiar el escalado de logits en anchuras `d_model != 384`.
- Prototipado de pipelines de generacion molecular: integrar el modelo en un flujo de generacion masiva de SMILES con validacion quimica posterior (por ejemplo, con RDKit) en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,7 GB en FP16/BF16 para los 158 M de parametros, mas memoria de activaciones y KV cache; el repo ocupa 1,9 GB, lo que sugiere pesos adicionales o checkpoints auxiliares.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en BF16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (desde GTX 1660 / RTX 3050 en adelante) e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers con la funcion `load_novomolgen` del autor; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados. No se documentan soportes especificos de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencias de la misma categoria (modelos de lenguaje quimico para generacion SMILES) podrian considerarse ChemGPT o MolGPT, pero no se dispone de sus especificaciones en esta ficha para establecer una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m | 158,24 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5`; de lo contrario la temperatura efectiva es incorrecta y la calidad de las muestras se degrada.
- Riesgo de generar SMILES quimicamente invalidos: al ser un modelo generativo de dominio, es necesario validar las salidas (por ejemplo, con RDKit) antes de usarlas en pipelines reales.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que puede haber sesgos hacia clases de moleculas sobrerrepresentadas.
- Longitud de contexto no documentada: se desconoce la ventana maxima, lo que limita el diseno de prompts largos.
- Idiomas: no disponible; el modelo opera sobre notacion SMILES, no sobre lenguaje natural.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del codigo auxiliar (`load_novomolgen`, `download_revision`) que no forma parte de los pesos.
- Modelo preentrenado base: no esta ajustado para una tarea concreta; su rendimiento en generacion condicionada dependera del ajuste fino posterior.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_e26004e2
