# bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_c0345e5a

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas. Este checkpoint concreto, `NovoMolGen_qwen3_5m_selfies_atomwise_c0345e5a`, emplea la arquitectura Qwen3 con 5.649.408 parametros totales y esta especializado en la representacion SELFIES (SMILES auto-referenciado) con tokenizacion atomwise, lo que permite generar moleculas validas a nivel de atomo.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Para este checkpoint, con `d_model = 192`, el multiplicador de readout es `logit_mult = 384 / 192 = 2`. Este detalle es critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de muP produce logits con temperatura efectiva incorrecta. Por tanto, debe cargarse mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

Su relevancia radica en que ejemplifica el uso de LLMs pequenos (5,6 M de parametros) para tareas cientificas de dominio especifico, con licencia Apache 2.0 y pesos en safetensors, lo que facilita su integracion en pipelines de diseno molecular y experimentacion con quimica generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 5.649.408 (5,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura transformer causal tipo Qwen3 con `d_model = 192` y 5,6 M de parametros totales. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la escala de los logits debe corregirse en tiempo de inferencia mediante `logit_mult = 384 / d_model = 2` para este checkpoint. La tokenizacion es atomwise sobre cadenas SELFIES, es decir, cada token representa un atomo o simbolo de la representacion molecular, lo que permite generar moleculas validas con alta probabilidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que se trata de un checkpoint preentrenado de la familia NovoMolGen, sin detallar el proceso de entrenamiento mas alla de la parametrizacion muP y la representacion SELFIES atomwise.

## Capacidades

- Generacion de moleculas en formato SELFIES a nivel de atomo, orientada a quimica generativa.
- Modelado de lenguaje causal sobre secuencias quimicas (no lenguaje natural).
- Compatible con la libreria `transformers` y con text-generation-inference y endpoints compatibles.
- Integracion con el ecosistema NovoMolGen mediante `load_novomolgen`, que aplica el escalado muP de readout.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Soporte multilingue no disponible (el dominio es quimico, no linguistico).

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SELFIES validas que pueden convertirse a SMILES y evaluarse con filtros de propiedades (Lipinski, QED, sintetizabilidad) antes de pasar a simulacion o sintesis.
- Exploracion de espacio quimico en investigacion academica: al ser un modelo de 5,6 M de parametros y licencia Apache 2.0, puede entrenarse o afinarse en una unica GPU consumer para estudiar distribuciones de moleculas en dominios concretos.
- Filtrado generativo en quimica combinatoria: el modelo puede muestrear moleculas condicionadas a un prefijo SELFIES, util para generar analogos de un compuesto de referencia.
- Benchmarking de representaciones moleculares: sirve como linea base para comparar tokenizaciones atomwise frente a tokenizaciones basadas en fragmentos o grafos en tareas de generacion.
- Prototipado de modelos de lenguaje cientifico en entornos con recursos limitados: su tamano permite iterar rapidamente en experimentos de muP y escalado de anchura.
- Generacion de datos sinteticos para aumentar datasets quimicos: las moleculas generadas pueden usarse como datos de aumento para entrenar modelos de prediccion de propiedades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,6 M de parametros en fp32 ocupan aproximadamente 22 MB de pesos, mas overhead de activaciones y contexto); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, otros modelos de generacion molecular basados en transformers (por ejemplo, variantes de ChemGPT o MoLFormer) operan en rangos de parametros similares o superiores, pero no se dispone de datos verificables en esta ficha para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El uso incorrecto del escalado muP (muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 2`) produce logits con temperatura efectiva incorrecta y degrada la calidad de las moleculas generadas.
- No se documentan datos sobre sesgos, composicion del dataset de entrenamiento ni riesgo de alucinacion en terminos de validez quimica de las moleculas generadas.
- La longitud de contexto no esta disponible, lo que limita el diseno de pipelines que requieran secuencias largas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo es un checkpoint de investigacion sin garantias de produccion ni validacion experimental de las moleculas generadas.
- No se documentan idiomas soportados; el modelo no debe usarse para tareas de lenguaje natural.
- El checkpoint tiene 0 descargas y 0 likes en el Hub, por lo que no existe validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_c0345e5a
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
