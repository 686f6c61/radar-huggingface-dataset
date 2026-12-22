# bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_ada93e96

## Resumen

NovoMolGen_t5gemma_71m_smiles_atomwise_ada93e96 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura t5gemma (una variante encoder-decoder de la familia Gemma de Google adaptada a T5) y esta especializado en generacion de moleculas representadas como cadenas SMILES mediante tokenizacion atomwise. Con aproximadamente 75,9 millones de parametros totales y una dimension de modelo (d_model) de 512, es un modelo compacto disenado para tareas de generacion molecular en el dominio de la quimica computacional.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que permite escalar hiperparametros de forma controlada a distintas anchuras. Para este checkpoint concreto, el multiplicador de lectura es logit_mult = 384/512 = 0,75, un detalle critico que debe aplicarse al muestrear para no distorsionar la temperatura efectiva de los logits. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers.

Su relevancia radica en ser un ejemplo de modelo de lenguaje especializado de bajo coste (71M) para generacion molecular atomwise, un nicho donde los modelos generalistas son ineficientes y donde la correcta gestion de la escala muP es esencial para el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, variante de Gemma adaptada a T5) |
| Parametros totales | 75.920.384 (~75,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, un diseno encoder-decoder derivado de la familia Gemma adaptado al paradigma text2text de T5. Con d_model = 512 y 75,9 millones de parametros, es un modelo de escala pequena orientado a generacion de texto especializado. La tokenizacion es atomwise sobre cadenas SMILES, lo que implica que la unidad de tokenizacion corresponde a atomos y no a caracteres o subpalabras genericas, una eleccion habitual en modelos quimicos para preservar la validez sintactica de las moleculas generadas.

El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384. En muP, la capa de lectura (readout) debe escalarse por el factor 384/d_model; para este checkpoint (d_model = 512) el multiplicador es 0,75. El autor advierte explicitamente que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar este multiplicador, ya que los logits tendrian una temperatura efectiva incorrecta. La carga debe hacerse mediante la funcion load_novomolgen, que instala el hook de escalado del readout automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES con tokenizacion atomwise.
- Generacion de texto en el dominio quimico (text2text-generation).
- Modelado de lenguaje quimico preentrenado, apto para fine-tuning posterior en tareas especificas de quimica computacional.
- Compatible con la libreria transformers y con endpoints compatibles.
- Soporte de parametrizacion muP con escalado de readout controlado (logit_mult = 0,75 para d_model = 512).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse por propiedades fisicoquimicas y pasar a etapas de docking o simulacion, aprovechando su tokenizacion atomwise para mantener la validez sintactica.
- Fine-tuning para quimica medicinal: al ser un checkpoint preentrenado de 71M, sirve como base para ajuste supervisado en conjuntos de moleculas con propiedades etiquetadas (solubilidad, toxicidad, actividad), con coste computacional bajo.
- Aumento de datos en pipelines de quimica computacional: genera moleculas sinteticas para equilibrar datasets escasos en clases de compuestos, siempre que se aplique correctamente el escalado muP al muestrear.
- Exploracion de espacio quimico en investigacion academica: permite experimentar con generacion molecular en GPU de consumo gracias a su tamano reducido.
- Integracion en pipelines de screening virtual: el modelo puede generar bibliotecas de moleculas que despues se evaluan con modelos de propiedad o docking, actuando como generador previo al filtrado.
- Estudio de escalado muP en modelos quimicos: por su configuracion explicita de muP con d_base = 384 y d_model = 512, es un caso de referencia para investigar el efecto del escalado de readout en modelos de dominio especifico.
- Prototipado de asistentes de quimica en entornos de investigacion: el modelo puede servir como componente generativo en herramientas internas de exploracion molecular, con la advertencia de validar siempre la validez quimica de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene ~75,9 M de parametros; en fp32 ocupa aproximadamente 300 MB de pesos, en fp16/bf16 unos 150 MB. El repo completo ocupa 4,6 GB, pero el peso del modelo es pequeno.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter (A100, H100) aunque estas ultimas estan sobredimensionadas para este modelo.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo actual y tambien en CPU para inferencia puntual.
- Opciones de despliegue: transformers (carga via load_novomolgen, no directamente con AutoModel), endpoints compatibles. No se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_71m_smiles_atomwise_ada93e96 | ~75,9 M | no disponible | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 0,75 produce logits con temperatura efectiva incorrecta. Es imprescindible cargar mediante load_novomolgen.
- Sesgos conocidos: no documentados; al ser un modelo de dominio quimico, puede reflejar sesgos de los datasets de entrenamiento (sobrerrepresentacion de ciertas familias de compuestos).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente inestables o no sintetizables; toda salida debe validarse con herramientas quimioinformaticas.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni el soporte multilingue; el dominio es SMILES y texto quimico.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia en produccion.
- Caveat de produccion: el repo ocupa 4,6 GB frente a ~76 M de parametros; verificar que no se estan descargando artefactos innecesarios. No hay informacion sobre cuantizaciones oficiales ni sobre el pipeline declarado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_ada93e96
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
