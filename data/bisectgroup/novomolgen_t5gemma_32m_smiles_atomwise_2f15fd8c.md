# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_2f15fd8c

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_2f15fd8c es un checkpoint de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura T5Gemma (un encoder-decoder derivado de Gemma 2 adaptado a la formulacion text-to-text de T5). Con 30,8 millones de parametros totales y una anchura de modelo (`d_model`) de 384, el modelo esta especializado en generacion de moleculas representadas como cadenas SMILES bajo un esquema atomwise.

El modelo se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparametros entre distintos tamanos de la familia sin reajustar la tasa de aprendizaje. Para este checkpoint concreto, `d_model = 384`, el multiplicador de lectura muP es `logit_mult = 384 / 384 = 1`, por lo que no introduce desviacion efectiva de temperatura, pero si se reutiliza el checkpoint en configuraciones de otra anchura es imprescindible aplicar dicho factor.

Es relevante porque ofrece un modelo quimico pequeno (30,8 M de parametros), con licencia Apache 2.0 y pesos en safetensors, facil de desplegar en GPU consumer y orientado a tareas de diseno molecular generativo donde el coste computacional y la trazabilidad de la licencia son criticos. El repo ocupa 1,7 GB, lo que sugiere la presencia de multiples artefactos (posiblemente checkpoints intermedios o pesos en precision completa) mas alla del modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 30.829.056 (~30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 |
| Parametrizacion | muP (maximal-update parameterization), d_base = 384 |
| Multiplicador de lectura muP | logit_mult = 1 (384/384) |
| Libreria | transformers |
| Tamano del repo | 1,7 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, que combina el diseno encoder-decoder de T5 con los bloques transformer de Gemma 2 (atencion con RoPE, normalizacion RMSNorm y capas MLP con activacion GeGLU, segun la arquitectura Gemma 2 de referencia). Al ser un modelo text-to-text, se usa para tareas de traduccion entre secuencias, en este caso generacion de moleculas en notacion SMILES a partir de una representacion de entrada (esquema atomwise).

El entrenamiento se realiza bajo parametrizacion muP con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre checkpoints de distinta escala de la familia NovoMolGen. El checkpoint corresponde a la variante "smiles_atomwise", lo que indica que la representacion objetivo son cadenas SMILES tokenizadas a nivel de atomo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

Punto critico de uso: la model card advierte explicitamente de no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (`logits = raw_logits * (384.0 / d_model)`). Debe cargarse mediante `load_novomolgen`, que instala el hook de escalado automaticamente. Para este checkpoint `logit_mult = 1`, pero el uso de la API recomendada sigue siendo obligatorio para garantizar compatibilidad con el resto de la familia.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante formulacion text-to-text (encoder-decoder).
- Modelado de lenguaje quimico atomwise: la tokenizacion y generacion operan a nivel de atomo.
- Generacion condicionada: al ser text-to-text, acepta una secuencia de entrada (prompt o representacion) y produce una secuencia SMILES objetivo.
- Escalado de hiperparametros via muP: los checkpoints de la familia comparten hiperparametros transferibles entre anchuras.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el dominio es exclusivamente quimico (SMILES).
- No se documenta capacidad de chat ni de instrucciones conversacionales.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo recibe una representacion de entrada (por ejemplo, un fragmento o una condicion atomwise) y genera cadenas SMILES validas que se filtran posteriormente con RDKit para propiedades ADME y sintetizabilidad. Su tamano de 30,8 M permite generar miles de candidatos por GPU y hora.
- Aumento de datos quimicos: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos de propiedad molecular o de prediccion de actividad, reduciendo la dependencia de bases de datos experimentales.
- Exploracion de espacio quimico condicionada: dado un scaffold o una subestructura atomwise, el modelo completa la molecula, util para analogos de series quimicas en optimizacion de leads.
- Filtrado y priorizacion en cribado virtual: combinado con un modelo de scoring downstream, el generador propone moleculas y el scorer las ordena, integrandose en un bucle de diseno generativo iterativo.
- Prototipado rapido en entornos con recursos limitados: al caber en GPU consumer, es adecuado para laboratorios academicos que no disponen de A100/H100 y necesitan un modelo quimico generativo con licencia permisiva.
- Investigacion en tokenizacion atomwise: sirve como checkpoint de referencia para estudiar el efecto de la representacion atomwise frente a tokenizacion BPE en SMILES, y para experimentos de escalado muP dentro de la familia NovoMolGen.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado con licencia Apache 2.0, puede ajustarse a familias quimicas concretas (peptidos, compuestos organometalicos, materiales) sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,8 M de parametros, en fp32 el modelo ocupa ~123 MB de pesos; en fp16/bf16 ~62 MB; en int8 ~31 MB. La VRAM real dependera de la longitud de secuencia y del tamano de batch, pero el modelo cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; para produccion se puede usar A100, H100, L4 o A10G, aunque el modelo esta sobredimensionado para ellas. En consumer, cabe en RTX 3060, RTX 4060, RTX 4090 e incluso en GPUs integradas con suficiente memoria.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: la model card indica carga via `load_novomolgen` (utilidad propia del repo `src.utils.runtime`), no via `AutoModelForCausalLM`/`AutoModelForSeq2SeqLM` directos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo text-to-text pequeno, la via recomendada es transformers con el hook muP.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (30,8 M), se espera throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise | 30,8 M | no disponible | T5Gemma (encoder-decoder) | Apache 2.0 | Hugging Face (bisectgroup) |
| MolT5 (base) | ~77 M | 512 tokens | T5 encoder-decoder | Apache 2.0 | Hugging Face |
| ChemBERTa-2 (base) | ~44 M | 512 tokens | RoBERTa encoder-only | MIT | Hugging Face |
| MolGPT | ~10-50 M (segun config) | ~256 tokens | GPT decoder-only | MIT | GitHub |

Nota: los datos de los modelos comparables proceden de conocimiento general de la literatura y no de la informacion proporcionada en esta busqueda; deben verificarse antes de usarse en produccion. La comparativa es orientativa y no se dispone de benchmarks directos que enfrenten a NovoMolGen con estas alternativas.

## Limitaciones y advertencias

- Riesgo de generacion de SMILES invalidos: al ser un modelo generativo de secuencias, puede producir cadenas SMILES sintacticamente incorrectas o quimicamente inestables; es obligatorio validar con RDKit u otra herramienta quimica antes de cualquier uso.
- Sesgo de dominio: entrenado bajo un esquema atomwise y sobre un dataset no documentado; el sesgo hacia ciertas familias quimicas o tamanos moleculares es desconocido y puede limitar la diversidad de las moleculas generadas.
- Dependencia critica de la API de carga: usar `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente sin el hook muP produce logits con temperatura efectiva incorrecta en anchuras distintas de 384. Aunque en este checkpoint `logit_mult = 1`, el uso de `load_novomolgen` es obligatorio segun la model card.
- Contexto maximo no documentado: no se especifica la longitud de contexto, lo que impide garantizar el comportamiento en secuencias largas (moleculas grandes o prompts extensos).
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la evaluacion comparativa rigurosa.
- Sin soporte documentado de tool calling, agentes ni chat: no es adecuado para aplicaciones conversacionales ni para pipelines que requieran razonamiento multi-paso con herramientas.
- Licencia Apache 2.0: permisiva para uso comercial, pero el usuario debe verificar el cumplimiento de las obligaciones de atribucion y las patentes asociadas a las moleculas generadas, que quedan fuera del alcance de la licencia del modelo.
- Repo de 1,7 GB para un modelo de 30,8 M: sugiere artefactos adicionales (checkpoints intermedios, pesos fp32, tokenizador); conviene revisar el contenido antes de descargar en entornos con almacenamiento limitado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni reportes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_2f15fd8c
- Repositorio del autor (bisectgroup): no disponible en la informacion proporcionada
- Paper / blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
