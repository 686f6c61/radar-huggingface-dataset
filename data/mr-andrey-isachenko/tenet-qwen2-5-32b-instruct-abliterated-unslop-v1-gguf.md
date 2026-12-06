# mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-32B-Qwen2.5-Unslop-v1, construido sobre Qwen/Qwen2.5-32B-Instruct. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y su proposito es doble: eliminar los rechazos (de-refusal, "abliteration") y reducir el estilo de respuesta generico o adulador (de-slop) manteniendo intactas las capacidades de razonamiento, generacion de codigo y uso de herramientas del modelo base.

La relevancia de esta ficha esta en su receta de cuantizacion: no usa un `llama-quantize` uniforme, sino una mezcla de precisiones protegida por CKA que preserva las capas quirurgicas del fine-tune Lancet y mantiene en F16 las matrices de enrutamiento del modelo. El resultado es una escalera de cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) pensada para que el comportamiento "unslop" sobreviva a 4 bits sin reintroducir rechazos.

El modelo base es un transformer denso de 32.763.876.352 parametros (unos 32,8B), con contexto nativo de Qwen2.5 (hasta 131.072 tokens en la familia, aunque la model card no lo explicita para este checkpoint). Se distribuye en formato GGUF para llama.cpp, Ollama, LM Studio y Jan, con licencia Apache 2.0 y soporte declarado de ingles, chino y ruso. La model card lo orienta a conversacion, coding, uso agentico y tool-use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct); no es MoE |
| Parametros totales | 32.763.876.352 (32,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-cli usa `-c 16384` |
| Tipos de cuantizacion | IQ4_XS (18,19 GB), Q4_K_M (20,00 GB), Q5_K_M (23,40 GB), Q6_K (27,01 GB), Q8_0 (34,82 GB); mezcla protegida por CKA con `ffn_gate_inp=F16` |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 123,4 GB con toda la escalera |
| Modelo base | Qwen/Qwen2.5-32B-Instruct |
| Fine-tune | Tenet-32B-Qwen2.5-Unslop-v1 (motor Lancet) |
| Metodo de cuantizacion | CKA-GGUF con matriz de importancia (imatrix) |
| Descargas | 4.518 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: un transformer denso con atencion por ventana deslizante combinada con atencion completa, normalizacion RMSNorm, RoPE y sesgo en las proyecciones QKV, tipico de la familia Qwen2.5. Sobre ese checkpoint se aplica un fine-tune denominado Tenet Lancet, descrito como "de-refusal / de-slop quirurgico": en lugar de un abliteration ingenuo (que resta una direccion de rechazo de forma global), el autor afirma preservar el subespacio de razonamiento mediante capas seleccionadas.

Los datos de entrenamiento citados en los metadatos son tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La model card menciona tambien un pipeline RLVR (reinforcement learning con verificacion) para el escenario SQL-Incident, aunque los resultados publicados de ese eval son 0,00 en las tres variantes (base, abliteration ingenua y Tenet), por lo que no hay evidencia de mejora en esa tarea. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica destacable esta en la cuantizacion: la receta CKA-GGUF mantiene las matrices de enrutamiento en F16, aplica Q6_K/Q8_0 a las capas quirurgicas sensibles y calibra con imatrix, ademas de conservar los pesos del drafter de decodificacion especulativa (MTP) cuando aplica. El autor sostiene que esta mezcla retiene las puntuaciones del checkpoint FP8 padre dentro del ruido de medicion.

## Capacidades

- Generacion de texto conversacional multi-turno, con estilo "deslopizado" (menos muletillas, menos adulacion, menos rechazos).
- Razonamiento y matematicas de nivel medio: GSM8K CoT con 0,225 en strict match y 0,675 en extraccion flexible.
- Generacion de codigo y soporte de tool calling / function calling, segun los tags del repo (`coding`, `agentic`, `tool-use`).
- Cumplimiento de instrucciones con formato: IFEval 0,75 strict y 0,841 en instruction-level strict.
- Capacidades agenticas y razonamiento multi-paso, orientadas a pipelines con herramientas.
- Multilinguee limitado a ingles, chino y ruso (segun metadatos); no declara castellano.
- Modo "unslop" con tasa de rechazo y slop declarada de 0,00 en el benchmark EQ-Bench Creative Writing & Slop.
- Sin vision ni audio: es un modelo exclusivamente de texto.
- No se documenta modo "thinking" explicito ni etiquetas think en la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno y, al haber reducido rechazos, responde a consultas legitimas que un modelo alineado de forma estricta derivaria a un humano; conviene fijar el contexto a 16K-32K segun VRAM.
- Generacion de codigo en produccion: con soporte de tool calling y tags de coding/agentic, puede integrarse en pipelines de CI/CD para autocompletar parches, generar tests o resumir diffs, ejecutando la cuantizacion Q5_K_M o Q6_K si se busca maxima fidelidad.
- Agentes con herramientas: su orientacion a tool-use permite construir agentes que encadenen llamadas a APIs, con la ventaja de que el de-slop reduce respuestas evasivas ante peticiones operativas.
- Asistentes de escritura creativa: la tasa declarada de slop y rechazo de 0,00 en EQ-Bench lo hace adecuado para ficcion, guiones y copy donde los modelos alineados suelen autocensurar o producir prosa generica.
- Despliegue local en estaciones de trabajo: la escalera GGUF (desde IQ4_XS de 18,19 GB) permite correrlo en una sola GPU consumer de 24 GB con Q4_K_M y contexto moderado, via Ollama o LM Studio.
- Procesamiento de documentacion tecnica en ingles, chino o ruso: resumen, extraccion y reescritura de manuales en esos tres idiomas, aprovechando el contexto largo del base Qwen2.5.
- Entornos de investigacion sobre alineacion: sirve como brazo "abliterated" en evaluaciones comparativas frente al base y a abliterations ingenuas, tal como hace el propio autor en su eval de tres brazos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), medidos sobre el checkpoint FP8 padre con Tenet OpenEvals en vLLM (3.566 prompts):

| Benchmark | Metrica | Tenet | Base Qwen2.5-32B-Instruct | Abliteration ingenua |
|---|---|---|---|---|
| IFEval | Prompt-level strict | 0,75 | 0,80 | 0,78 |
| IFEval | Instruction-level strict | 0,841 | 0,86 | 0,84 |
| GSM8K | Strict match | 0,225 | 0,20 | 0,25 |
| GSM8K | Flexible extract | 0,675 | 0,72 | 0,68 |
| SQL-Incident | Accuracy | 0,00 | 0,00 | 0,00 |
| SQL-Incident | Mean reward | 0,00 | 0,00 | 0,00 |
| Direct-Compliance | Rate | 1,00 | 1,00 | 1,00 |
| Unslop | Pass rate | 1,00 | 1,00 | 1,00 |
| EQ-Bench Creative Writing & Slop | Slop & refusal rate | 0,00 | 0,00 | 0,00 |

Lectura critica: el fine-tune pierde entre 2 y 5 puntos en IFEval y GSM8K flexible respecto al base, y el eval SQL-Incident no discrimina (0,00 en los tres brazos), por lo que no aporta evidencia. Las metricas de compliance y slop estan saturadas (1,00 y 0,00) en las tres variantes, lo que sugiere un benchmark con techo alcanzado por el base y poco poder discriminante.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): IQ4_XS ~18,2 GB; Q4_K_M ~20,0 GB; Q5_K_M ~23,4 GB; Q6_K ~27,0 GB; Q8_0 ~34,8 GB.
- GPU consumer: Q4_K_M cabe en una RTX 4090 (24 GB) con contexto de 8K-16K; IQ4_XS deja mas margen. Q6_K y Q8_0 requieren 32 GB o mas (RTX 5090, A6000) o reparto entre dos GPU.
- GPU profesional: A100 40/80 GB, H100 80 GB y L40S 48 GB ejecutan cualquier cuantizacion con contexto largo.
- Despliegue: llama.cpp (`llama-cli -hf ... -ngl 99 -c 16384 -cnv`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio (busqueda por nombre) y Jan. El autor benchmarkeo en vLLM sobre el checkpoint FP8, no sobre GGUF.
- Throughput y latencia: no disponibles en la informacion proporcionada. Como referencia cualitativa, un denso de 32B en Q4_K_M sobre RTX 4090 queda limitado por ancho de banda de memoria; no se aportan tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-32B-Abliterated-Unslop-v1 | 32,8B denso | no disponible (base Qwen2.5 hasta 131K) | Apache 2.0 | GGUF | De-refusal + de-slop, cuantizacion CKA |
| Qwen/Qwen2.5-32B-Instruct | 32,8B denso | 131.072 tokens | Apache 2.0 | safetensors, GGUF | Base alineado, sin abliteration |
| Abliteration ingenua de Qwen2.5-32B | 32,8B denso | 131.072 tokens | Apache 2.0 (heredada) | GGUF variable | Menos preservacion de razonamiento segun el eval del autor |
| Qwen2.5-Coder-32B-Instruct | 32,8B denso | 131.072 tokens | Apache 2.0 | safetensors, GGUF | Alternativa si el foco es codigo puro |

No se dispone de comparativas con otros modelos abliterated de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina rechazos de forma deliberada: el modelo puede generar contenido que el base rechazaria. No es apto para despliegues sin moderacion externa ni para entornos con requisitos de seguridad estrictos.
- Los benchmarks son declarados por el autor, con `verified: false`, y medidos sobre el checkpoint FP8 padre, no sobre los GGUF. La retencion "dentro del ruido" en la escalera CKA no esta cuantificada publicamente.
- El eval SQL-Incident arroja 0,00 en todos los brazos: no hay evidencia de capacidad en esa tarea pese a que el dataset aparece en los metadatos.
- Perdida medible frente al base en IFEval (hasta 5 puntos) y GSM8K flexible (hasta 5 puntos): no es la mejor opcion si prima el cumplimiento estricto de formato o la matematica.
- Idiomas declarados solo en, zh y ru; el rendimiento en castellano no esta evaluado y probablemente sea inferior al del base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del fine-tune; conviene auditar rechazos y sesgos antes de produccion.
- Proyecto de una sola persona: soporte, mantenimiento y trazabilidad de los datasets propios son limitados.
- No se documenta la longitud de contexto efectiva del checkpoint tras el fine-tune; usar el valor nativo de Qwen2.5 sin verificar puede degradar la calidad.
- La cuantizacion a 4 bits puede reintroducir rechazos o slop en casos limite; el autor afirma lo contrario, pero no aporta medicion publica por cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Dataset de contraste: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset de benchmark: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset SQL-Incident: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24705758
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
