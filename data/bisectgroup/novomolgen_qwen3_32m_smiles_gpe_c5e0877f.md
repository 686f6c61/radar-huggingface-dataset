# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_c5e0877f

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_c5e0877f es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por el grupo bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 32.260.992 parametros, especializado en generacion de moleculas representadas como cadenas SMILES. El identificador indica que el entrenamiento se ha realizado sobre SMILES con un esquema denominado GPE y un identificador de experimento c5e0877f.

El modelo se distribuye en formato safetensors bajo la libreria transformers y con licencia Apache 2.0, lo que permite uso comercial. Su relevancia radica en que aplica maximal-update parameterization (muP) con una anchura base d_base = 384, una tecnica que permite transferir hiperparametros de entrenamiento entre anchuras de modelo. Para este checkpoint concreto, d_model = 384, por lo que el multiplicador de logits es 1 (384/384).

A pesar de su tamano reducido (32M parametros), el modelo esta pensado como modelo de lenguaje quimico preentrenado, no como un asistente generalista. La model card advierte de que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar la escala de lectura muP, y recomienda cargarlo mediante la funcion load_novomolgen del repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only, segun tags) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de lenguaje quimico, no multilingue general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con 32,26 millones de parametros y una anchura de modelo d_model = 384. El entrenamiento se ha realizado bajo maximal-update parameterization (muP), con una anchura base d_base = 384. En muP, la escala de lectura de los logits se ajusta como logits = raw_logits * (384.0 / d_model); para este checkpoint, al coincidir d_model con d_base, el multiplicador es 1.

El dominio de entrenamiento es quimica, concretamente generacion de moleculas en notacion SMILES. El identificador del checkpoint sugiere un esquema de entrenamiento denominado GPE, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, especificamente cadenas SMILES que representan moleculas.
- Modelado de lenguaje autoregresivo sobre secuencias SMILES.
- Preentrenamiento base: no se documenta ajuste por instrucciones ni modo de razonamiento explicito.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue general; el dominio es notacion quimica.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion quimica.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de actividad.
- Exploracion de espacio quimico en pipelines de optimizacion: integrado en bucles de generacion-evaluacion, el modelo propone estructuras que luego se filtran por propiedades calculadas.
- Fine-tuning sobre familias quimicas concretas: al ser un checkpoint preentrenado de 32M parametros, es viable reentrenarlo en GPU de consumo para adaptarlo a una clase terapeutica especifica.
- Prototipado rapido de modelos de lenguaje quimico: su tamano reducido permite iterar en experimentos de investigacion sobre tokenizacion SMILES y esquemas muP sin grandes requisitos de computo.
- Generacion condicionada mediante prompts: si el esquema GPE lo permite, se pueden usar prefijos o prompts para sesgar la generacion hacia subestructuras o propiedades deseadas, siempre cargando el modelo con load_novomolgen para aplicar la escala muP correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 130 MB solo para pesos (32,26M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 65 MB para pesos.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas: no se requieren GPU de datacenter (A100, H100) para inferencia; cualquier GPU moderna es suficiente.
- Opciones de despliegue: transformers (carga mediante load_novomolgen del repositorio del autor); no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI, aunque el tag endpoints_compatible sugiere compatibilidad con endpoints de text-generation-inference.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte familia (Qwen3) con checkpoints Qwen3 de mayor tamano, pero no se han publicado comparativas especificas para este checkpoint de dominio quimico.

| Modelo | Parametros | Contexto | Licencia | Dominio |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_gpe_c5e0877f | 32,26M | no disponible | Apache 2.0 | Quimica (SMILES) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: no muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP de lectura (logit_mult = 384 / d_model). En este checkpoint el multiplicador es 1, pero el codigo de carga debe usar load_novomolgen para garantizar consistencia.
- Modelo base preentrenado: no esta ajustado por instrucciones, por lo que no debe esperarse comportamiento de asistente conversacional.
- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; se requiere validacion y filtrado posterior en cualquier pipeline de produccion.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que puede haber sesgos hacia ciertas familias quimicas sobrerrepresentadas.
- Longitud de contexto no documentada: limita el diseno de prompts largos o generaciones condicionadas complejas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del repositorio del autor para el codigo de carga (load_novomolgen) y las dependencias asociadas.
- Sin datos de benchmarks: no es posible evaluar su calidad frente a alternativas sin realizar evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_c5e0877f
- Repositorio del autor (referenciado en la model card como src.utils.runtime): no disponible como URL directa en la informacion proporcionada.
- Paper, blog o demo: no disponibles en la informacion proporcionada.
