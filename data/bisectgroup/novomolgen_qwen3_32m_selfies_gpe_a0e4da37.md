# bisectgroup/NovoMolGen_qwen3_32m_selfies_gpe_a0e4da37

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico de tipo causal (arquitectura Qwen3) desarrollada por bisectgroup para generacion de moleculas. Este checkpoint concreto, `NovoMolGen_qwen3_32m_selfies_gpe_a0e4da37`, es un modelo preentrenado de aproximadamente 34 millones de parametros que trabaja sobre representaciones SELFIES (cadenas de texto que codifican moleculas de forma valida por construccion). El problema que resuelve es la generacion y manipulacion de moleculas validas mediante modelos de lenguaje, evitando las altas tasas de invalidez tipicas de la notacion SMILES en modelos generativos.

La relevancia tecnica del checkpoint radica en que se ha entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. En este checkpoint concreto `d_model = 384`, por lo que el multiplicador de logits (`logit_mult = 384 / 384`) es 1, pero la model card advierte de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el escalado muP, ya que en anchuras distintas la temperatura efectiva seria incorrecta.

El modelo esta publicado con licencia Apache 2.0, en formato safetensors, y es compatible con la libreria `transformers` y con text-generation-inference. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 (text-generation) |
| Parametros totales | 34.063.488 (~34 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (dominio quimico, SELFIES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0.1 GB |
| Parametrizacion | muP (d_base = 384, logit_mult = 1 en este checkpoint) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, adaptado al dominio quimico mediante la tokenizacion de moleculas en notacion SELFIES. El checkpoint tiene 34.063.488 parametros y una anchura de modelo `d_model = 384`, coherente con la anchura base muP (`d_base = 384`) usada en toda la familia NovoMolGen.

El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros (como la tasa de aprendizaje o la temperatura de muestreo) entre modelos de distintos tamanos de la misma familia. La model card especifica que la salida de logits debe escalarse como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint el factor es 1, pero la carga debe hacerse mediante `load_novomolgen` para instalar el hook de escalado muP automaticamente. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SELFIES, con validez garantizada por la propia sintaxis SELFIES.
- Generacion de texto autoregresiva de tipo causal (pipeline `text-generation`).
- Modelado de lenguaje especifico de dominio quimico (química computacional y diseno molecular).
- Compatibilidad con `transformers` y con text-generation-inference / endpoints compatibles.
- No se ha documentado soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles (el modelo opera sobre tokens SELFIES y vocabulario quimico).

## Casos de uso

- Generacion de librerias de moleculas candidatas: muestreo autoregresivo sobre SELFIES para producir conjuntos de moleculas validas que alimenten cribados virtuales en descubrimiento de farmacos.
- Filtrado y priorizacion en pipelines de quimica computacional: el modelo puede generar moleculas condicionadas por prefijos (por ejemplo, fragmentos o scaffolds) para explorar espacios quimicos cercanos a un hit conocido.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de actividad.
- Optimizacion de lead compounds: usar el modelo como generador de variantes estructurales de una molecula semilla codificada en SELFIES, evaluando despues propiedades con oraculos externos.
- Prototipado de diseno molecular en entornos de investigacion con recursos limitados: con ~34 M de parametros y 0.1 GB de repo, el modelo cabe en GPU consumer y permite iteracion rapida en laboratorio.
- Integracion en servicios de generacion via text-generation-inference: al ser compatible con TGI y endpoints, puede desplegarse como microservicio interno para equipos de quimica medica.
- Experimentacion con parametrizacion muP: util como checkpoint de referencia para estudiar el escalado de hiperparametros en modelos de lenguaje de dominio cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~34 M de parametros, en fp32 ocupa aproximadamente 136 MB de pesos; en fp16/bf16 unos 68 MB. La VRAM total depende de la longitud de contexto y del tamano de batch, pero es del orden de cientos de MB a 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs consumer como RTX 3060, RTX 4060 o superiores, y tambien en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en portatiles.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (TGI) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa de la categoria (modelos de lenguaje quimico para generacion molecular), se podrian considerar alternativas como ChemGPT o MolGPT, pero no se dispone de datos verificados en esta ficha para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_selfies_gpe_a0e4da37 | ~34 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la categoria (ChemGPT, MolGPT, etc.) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador `logit_mult = 384 / d_model`. En este checkpoint el factor es 1, pero cargar con `load_novomolgen` es la via recomendada para garantizar coherencia con la familia.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datasets quimicos, puede reflejar los sesgos de las bases de datos de moleculas utilizadas.
- Riesgo de alucinacion: aunque SELFIES garantiza validez sintactica, las moleculas generadas pueden ser quimicamente inestables, sinteticamente inaccesibles o no deseadas; se requiere validacion con oraculos externos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo no es multilingue en el sentido habitual; opera sobre tokens SELFIES.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de distribucion de avisos de licencia.
- Caveat de produccion: el checkpoint es un modelo preentrenado (no se documenta fine-tuning para tareas concretas), por lo que para uso en produccion sera necesario evaluar y probablemente ajustar sobre el dominio objetivo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un checkpoint reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_gpe_a0e4da37
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
