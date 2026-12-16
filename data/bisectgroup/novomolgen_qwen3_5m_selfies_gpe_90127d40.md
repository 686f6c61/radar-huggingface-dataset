# bisectgroup/NovoMolGen_qwen3_5m_selfies_gpe_90127d40

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico de tipo "chemical language model" (CLM) desarrollada por bisectgroup, orientada a la generacion de moleculas. Este checkpoint concreto (`NovoMolGen_qwen3_5m_selfies_gpe_90127d40`) es un modelo preentrenado de aproximadamente 5,8 millones de parametros con arquitectura Qwen3, disenado para trabajar con representaciones SELFIES (representaciones de moleculas como cadenas de texto respetando la validez quimica). El sufijo `gpe` del identificador sugiere un entrenamiento orientado a generacion guiada o condicionada, aunque la model card no detalla el procedimiento.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que permite escalar hiperparametros entre checkpoints de distinto tamano. Este checkpoint tiene `d_model = 192`, por lo que requiere aplicar un multiplicador de readout `logit_mult = 384 / 192 = 2` antes del muestreo; de lo contrario, la temperatura efectiva de los logits es incorrecta. La model card insiste en cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP.

Es relevante ahora porque representa un ejemplo de modelo pequeno y especializado (5M de parametros, licencia Apache 2.0) para generacion molecular, una tarea donde los modelos generalistas no rinden bien y donde el despliegue en entornos con recursos limitados es habitual en quimioinformatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 5.823.552 (aprox. 5,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: representaciones SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 192 |
| Ancho base muP (d_base) | 384 |
| Multiplicador logit muP | 2 (384 / 192) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, con `d_model = 192` y 5,8 millones de parametros totales. Se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una tecnica que permite transferir hiperparametros (learning rate, inicializacion, escalado de logits) entre modelos de distinto tamano dentro de la misma familia. En concreto, la salida del modelo debe multiplicarse por `384 / d_model = 2` antes de aplicar softmax, algo que `load_novomolgen` hace automaticamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El dominio declarado es generacion molecular en representaciones SELFIES, una codificacion de moleculas como cadenas de texto que garantiza validez quimica por construccion. El sufijo `gpe` del checkpoint podria referirse a generacion guiada por propiedades o a un esquema de preentrenamiento especifico, pero la model card no lo documenta.

## Capacidades

- Generacion de moleculas en formato SELFIES a partir de texto o prompts.
- Modelado de lenguaje causal sobre cadenas quimicas (text-generation).
- Compatible con `text-generation-inference` y endpoints de Hugging Face (`endpoints_compatible`).
- Preentrenamiento bajo muP, lo que facilita el ajuste fino con hiperparametros transferibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue ni de conversacion general.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento temprano de farmacos: el modelo produce cadenas SELFIES validas que se convierten a estructuras moleculares para cribado virtual posterior, aprovechando que SELFIES garantiza validez quimica.
- Aumento de datos para modelos de quimioinformatica: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de clasificadores de propiedades o modelos de docking.
- Exploracion de espacio quimico en entornos con recursos limitados: con 5,8M de parametros, el modelo cabe en CPU o en GPUs consumer muy modestas, lo que permite ejecutar generacion masiva en portatiles o contenedores pequenos.
- Fine-tuning especifico de dominio: partir del checkpoint preentrenado y ajustarlo con datos de una familia quimica concreta (por ejemplo, inhibidores de una diana) aplicando muP para reutilizar hiperparametros.
- Integracion en pipelines de generacion condicionada: si el sufijo `gpe` implica generacion guiada por propiedades, el modelo puede usarse para muestrear moleculas hacia objetivos de propiedad definidos.
- Prototipado de modelos de lenguaje quimico en investigacion: como baseline ligero para comparar arquitecturas o estrategias de tokenizacion SELFIES frente a modelos mas grandes.
- Servicio de generacion via TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como endpoint de generacion de texto detras de una API compatible con Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 23 MB de pesos (5,8M parametros x 4 bytes), mas overhead de activaciones y contexto; en la practica, menos de 1 GB en cualquier GPU.
- En fp16/bf16: aproximadamente 12 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU moderna es suficiente. Para generacion masiva en lote, una RTX 4090 o A100 desperdicia recursos, pero acelera el throughput.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), `text-generation-inference` (segun tags), endpoints de Hugging Face. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, existirian modelos de lenguaje quimico como ChemGPT o MolGPT, pero no se han proporcionado datos de parametros, contexto ni rendimiento de esos modelos en esta ficha, por lo que no se incluye comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5M (este) | 5,8M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Escalado muP obligatorio**: muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 2` produce logits con temperatura efectiva incorrecta. Es imprescindible usar `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado sobre un dataset quimico no especificado, puede reflejar sesgos del corpus (sobrerrepresentacion de ciertas familias moleculares).
- Riesgo de alucinacion: aunque SELFIES garantiza validez sintactica, el modelo puede generar moleculas quimicamente inestables o no sintetizables; se requiere filtrado posterior.
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni soporte multilingue; el dominio es exclusivamente SELFIES.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar obligaciones de redistribucion.
- Caveat de produccion: el modelo es un checkpoint preentrenado de 5,8M de parametros; no se ha validado su calidad en tareas downstream y la model card no incluye evaluacion.
- El identificador sugiere un entrenamiento especifico (`gpe`) no documentado; verificar con el autor antes de asumir comportamiento condicionado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_gpe_90127d40
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
