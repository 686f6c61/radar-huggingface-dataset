# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_9a517d3f

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_9a517d3f es un modelo de lenguaje químico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en la generacion de moleculas representadas como cadenas SMILES. Con 31.928.064 parametros y una anchura de modelo (`d_model`) de 384, se trata de un checkpoint pequeno orientado a la generacion atomwise de moleculas, lo que lo hace adecuado para experimentacion en quimica computacional y generacion de candidatos moleculares.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros entre distintos tamanos de modelo. Para este checkpoint concreto, `logit_mult = 384 / 384 = 1`, por lo que la escala de lectura muP no altera los logits, pero el autor advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante `load_novomolgen`.

Su relevancia actual radica en que combina las etiquetas de dominio quimico con la arquitectura Qwen3, ofreciendo un checkpoint ligero (repo de 1,8 GB) y con licencia Apache 2.0, facil de integrar en pipelines de descubrimiento de farmacos y generacion molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags: qwen3) |
| Parametros totales | 31.928.064 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, genera SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer de tipo decoder-only, con una anchura de modelo (`d_model`) de 384 y 31,9 millones de parametros totales. Se ha entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la escala de lectura de logits es `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, `d_model = 384`, por lo que `logit_mult = 1`.

La especializacion es quimica: el modelo genera moleculas en formato SMILES mediante generacion atomwise. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor no detalla innovaciones tecnicas adicionales mas alla de la parametrizacion muP y la carga mediante `load_novomolgen`, que instala el hook de escala de lectura muP de forma automatica.

## Capacidades

- Generacion de moleculas en formato SMILES mediante generacion atomwise.
- Generacion de texto de dominio quimico (pipeline `text-generation`).
- Compatibilidad con la libreria `transformers` y con `text-generation-inference` / endpoints compatibles.
- Carga mediante utilidades especificas (`load_novomolgen`) que aplican la escala de lectura muP.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (dominio quimico, salida en SMILES).

## Casos de uso

- Generacion de candidatos moleculares: el modelo puede muestrear moleculas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en quimica y su ligereza para generar grandes lotes de candidatos.
- Aumento de datos en quimica computacional: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploracion de espacio quimico: muestrear variaciones atomwise alrededor de esqueletos conocidos para explorar regiones del espacio quimico no cubiertas por bases de datos existentes.
- Prototipado rapido en investigacion: al ser un checkpoint de 32M parametros, permite iterar rapidamente en entornos de investigacion con recursos limitados, validando hipotesis de generacion antes de escalar a modelos mayores.
- Integracion en pipelines de descubrimiento de farmacos: servir como componente generativo dentro de un pipeline mayor que filtre y evalue las moleculas generadas con modelos de docking o predictores de propiedades.
- Experimentacion con parametrizacion muP: servir como punto de partida para estudiar transferencia de hiperparametros entre tamanos de modelo en el dominio quimico, dado que el checkpoint esta entrenado bajo muP con anchura base 384.
- Educacion y demostraciones: ejemplo practico de modelo de lenguaje de dominio especifico con licencia permisiva (Apache 2.0) para ensenar generacion molecular con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~32M parametros, la inferencia en precision completa (fp32) requiere aproximadamente 128 MB de pesos; en fp16/bf16, unos 64 MB. La VRAM total depende del tamano de lote y de la longitud de contexto, no disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen`), `text-generation-inference` (segun tags), endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia general de la categoria (modelos de lenguaje quimico para generacion de SMILES), existirian alternativas como ChemGPT o MolT5, pero no se dispone de datos verificados para establecer una comparativa con este checkpoint concreto.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_9a517d3f | 31.928.064 | no disponible | apache-2.0 | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar moleculas SMILES invalidas o quimicamente inestables; se recomienda validacion con herramientas de quimica (por ejemplo, RDKit) antes de usar las salidas.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que puede haber sesgos hacia ciertas clases de moleculas o esqueletos.
- Riesgo de alucinacion: como modelo generativo de dominio especifico, puede producir secuencias SMILES sintacticamente plausibles pero quimicamente sin sentido.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el modelo esta orientado a SMILES y no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Advertencia critica de uso: no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`); para este checkpoint `logit_mult = 1`, pero se recomienda cargar siempre mediante `load_novomolgen` para garantizar la escala correcta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_9a517d3f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
