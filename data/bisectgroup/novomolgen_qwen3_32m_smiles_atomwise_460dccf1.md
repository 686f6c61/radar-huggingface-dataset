# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_460dccf1

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_460dccf1 es un modelo de lenguaje quimico preentrenado de tipo causal, orientado a la generacion de moleculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se distribuye en Hugging Face bajo licencia Apache 2.0. El checkpoint pertenece a la familia NovoMolGen y utiliza la arquitectura Qwen3 como backbone, con 31.928.064 parametros totales (aproximadamente 32 millones) y una dimension de modelo (`d_model`) de 384.

El modelo se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica una regla de escalado del readout de logits (`logit_mult = 384 / d_model`). Para esta variante concreta, `d_model = 384`, por lo que el multiplicador es 1. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de muP, y recomienda cargar el modelo mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

Su relevancia radica en que es un modelo pequeno (32 millones de parametros, repositorio de 0,1 GB) especializado en un dominio cientifico concreto, lo que permite entrenamiento e inferencia en hardware modesto. La variante se identifica como `atomwise` y `smiles`, indicando un enfoque de generacion de moleculas a nivel de atomo con notacion SMILES. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (family `qwen3`), entrenado bajo muP con `d_base = 384` |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico; no es multilingue en sentido general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer causal de la familia Qwen3 con `d_model = 384`. Se ha entrenado bajo maximal-update parameterization (muP), una tecnica de escalado de hiperparametros que permite transferir configuraciones de entrenamiento entre anchuras de modelo. Bajo muP, los logits se escalan como `logits = raw_logits * (384.0 / d_model)`; en este checkpoint el factor es exactamente 1, pero la carga debe hacerse mediante `load_novomolgen` para garantizar la instalacion del hook de escalado y mantener la coherencia con el resto de la familia.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El etiquetado `atomwise` y `smiles` sugiere que el modelo genera secuencias SMILES con granularidad atomica, pero no se detalla el esquema de tokenizacion ni el pipeline de datos. Tampoco se describen innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, orientada a la produccion de cadenas SMILES validas para representar moleculas.
- Generacion de moleculas a nivel atomico (`atomwise`) en notacion SMILES.
- Modelado autoregresivo de secuencias quimicas, apto para tareas de muestreo y completado condicionado por prefijos.
- Capacidad de integrarse en el ecosistema `transformers` y en `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue; el ambito es la notacion quimica.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES que sirvan como punto de partida para cribado virtual, aprovechando su tamano reducido para generar grandes lotes en GPU de consumo.
- Aumento de datos quimicos: dado un conjunto pequeno de moleculas etiquetadas, el modelo puede generar variantes SMILES para ampliar el corpus de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en pipelines de investigacion: al ser un modelo de 32 M de parametros, se puede ejecutar en paralelo en multiples GPUs o incluso en CPU para barridos de muestreo masivos.
- Prototipado academico de modelos de lenguaje quimico: sirve como referencia reproducible bajo muP para comparar esquemas de entrenamiento y tokenizacion en notacion SMILES.
- Integracion en servicios de generacion via TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo detras de una API compatible con endpoints de generacion de texto.
- Filtrado y priorizacion de moleculas: combinado con un oraculo de propiedades (p. ej. docking o predictores de ADMET), el modelo puede generar y proponer candidatos en bucles de optimizacion.
- Educacion y demostraciones de IA para quimica: su baja huella de memoria (repositorio de 0,1 GB) facilita ejecutarlo en portatiles y cuadernos para ilustrar generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~32 M de parametros en safetensors, los pesos ocupan aproximadamente 128 MB en fp32 y unos 64 MB en fp16/bf16; con cache KV y overhead de runtime, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor para aplicar el escalado muP), `text-generation-inference` (segun tags), y en principio `llama.cpp`/`Ollama` si se convierte a GGUF, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de lenguaje quimico de tamano similar (decenas de millones de parametros) orientados a generacion de SMILES, pero no se han encontrado cifras verificables en la documentacion disponible para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_460dccf1 | ~32 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente implausibles: al ser un modelo de lenguaje autoregresivo sobre notacion quimica, no garantiza validez sintactica ni estabilidad molecular; se recomienda validacion con RDKit u herramientas equivalentes.
- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model`; en este checkpoint el factor es 1, pero el uso correcto exige cargar via `load_novomolgen` para mantener coherencia con la familia.
- Sesgos conocidos: no documentados; el modelo refleja los sesgos del dataset quimico de entrenamiento, cuya composicion no se detalla.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo no esta orientado a texto general ni a tareas multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de distribucion de avisos de licencia.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion ni de validacion externa; el codigo de carga (`src.utils.runtime`) no forma parte del repositorio de pesos y debe obtenerse por separado.
- No se documentan procesos de alineacion (RLHF/DPO), por lo que el comportamiento del modelo ante instrucciones no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_460dccf1
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
