# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_22ac0a74

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_22ac0a74 es un checkpoint de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Con 158,24 millones de parametros y una anchura de modelo (d_model) de 768, esta disenado para la generacion de moleculas representadas en notacion SMILES, una tarea central en quimica computacional y descubrimiento de farmacos.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que permite transferir hiperparametros entre distintos tamanos de modelo de la misma familia. Un detalle critico es que requiere aplicar un factor de escala en la lectura de logits (logit_mult = 384 / d_model = 0,5 para este checkpoint) para que la temperatura efectiva sea correcta; la funcion `load_novomolgen` instala este hook automaticamente.

Su relevancia radica en ofrecer un modelo pequeno (157M) y con licencia Apache 2.0 para generacion molecular atomwise, adecuado para experimentacion en entornos con recursos limitados y para integrarse en pipelines de diseno molecular. El checkpoint se publica en formato safetensors y es compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) con parametrizacion muP |
| Parametros totales | 158.240.256 (158,24 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no documentadas) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, con d_model = 768 y 158,24 millones de parametros totales. Se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, una tecnica que permite escalar hiperparametros de forma controlada entre modelos de distinto tamano de la misma familia. Como consecuencia, la lectura de logits debe escalarse con el factor logit_mult = 384 / d_model (0,5 en este checkpoint) para preservar la temperatura efectiva; el cargador `load_novomolgen` aplica este ajuste automaticamente.

El entrenamiento se orienta a generacion molecular atomwise en notacion SMILES. La nomenclatura del checkpoint ("smiles_atomwise_22ac0a74") indica que el objetivo es la generacion de moleculas a nivel de atomo en SMILES. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES a nivel atomico (generacion atomwise).
- Modelado de lenguaje quimico de dominio especifico, no de lenguaje natural general.
- Compatible con la libreria transformers y con text-generation-inference.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (modelo de dominio quimico).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo genera estructuras SMILES atomwise que pueden filtrarse posteriormente con criterios de propiedad (Lipinski, toxicidad, sintetizabilidad) para priorizar candidatos.
- Aumento de datos para quimica computacional: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico: muestrear moleculas novedosas en torno a regiones de interes mediante decodificacion controlada, aprovechando que el modelo trabaja a nivel de atomo.
- Integracion en pipelines de generacion y validacion: al ser compatible con text-generation-inference y transformers, puede desplegarse como servicio de generacion dentro de un flujo que valide sintaxis SMILES y propiedades con RDKit.
- Experimentacion academica con modelos pequenos: con 158M de parametros y licencia Apache 2.0, es adecuado para investigacion en entornos con GPU de gama media o consumer.
- Base para fine-tuning de dominio: el checkpoint preentrenado puede ajustarse a familias quimicas concretas o a objetivos de generacion condicionada (por ejemplo, generacion dirigida a un scaffold).
- Estudio de tecnicas muP: sirve como caso practico para investigar el escalado de hiperparametros y la correccion de temperatura en modelos de distinta anchura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,63 GB solo de pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,32 GB de pesos, mas overhead; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB de pesos; en 4 bits, aproximadamente 0,08 GB (las cuantizaciones no estan documentadas oficialmente).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100, H100 o T4 para despliegue en servidor.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference; llama.cpp, Ollama o vLLM no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_22ac0a74 | 158,24 M | no disponible | Quimica (SMILES atomwise) | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos quimicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (generacion molecular SMILES de ~150M de parametros) con datos verificables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de dominio quimico, puede reflejar sesgos del dataset de entrenamiento hacia ciertas familias de moleculas.
- Riesgo de alucinacion: el modelo puede generar cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; es imprescindible validar con herramientas como RDKit antes de cualquier uso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveat critico de produccion: es obligatorio aplicar el escalado muP de logits (logit_mult = 384 / d_model = 0,5) mediante `load_novomolgen`; usar `AutoModelForCausalLM` directamente produce una temperatura efectiva incorrecta.
- El codigo de carga hace referencia a `src.utils.runtime` (download_revision, load_novomolgen), que no forma parte del repo de Hugging Face; es necesario disponer del paquete o repositorio correspondiente.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_22ac0a74
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
