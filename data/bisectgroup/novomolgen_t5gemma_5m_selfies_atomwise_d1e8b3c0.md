# bisectgroup/NovoMolGen_t5gemma_5m_selfies_atomwise_d1e8b3c0

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados para la generacion de moleculas, desarrollada por bisectgroup. Este checkpoint concreto, `NovoMolGen_t5gemma_5m_selfies_atomwise_d1e8b3c0`, se basa en la arquitectura t5gemma (un encoder-decoder derivado de Gemma adaptado a la tarea text2text) y esta especializado en la generacion de moleculas representadas en formato SELFIES mediante un esquema de tokenizacion atomwise.

El modelo resuelve el problema de la generacion de estructuras moleculares validas y sintetizables a partir de representaciones textuales, un paso clave en pipelines de diseno de farmacos y descubrimiento de materiales. Su relevancia tecnica reside en que se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre escalas de modelo.

Con aproximadamente 6,3 millones de parametros totales y una anchura de modelo `d_model = 160`, es un modelo muy compacto orientado a experimentacion de investigacion y despliegue ligero, publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 6.344.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder derivada de la familia Gemma adaptada a tareas de generacion texto-a-texto. En este caso, la tarea es la generacion de moleculas codificadas como cadenas SELFIES (representaciones lineales de moleculas garantizadas como sintacticamente validas) con tokenizacion atomwise, es decir, un token por atomo o fragmento atomico.

El entrenamiento se realiza bajo parametrizacion muP con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse con el factor `logit_mult = 384 / d_model`. Para este checkpoint, con `d_model = 160`, el multiplicador es 2,4. El autor advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este factor, porque la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado de la lectura muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SELFIES a partir de texto o condicionamiento.
- Tokenizacion atomwise sobre representaciones moleculares.
- Generacion texto-a-texto (pipeline text2text-generation).
- Compatible con la libreria transformers y con endpoints compatibles.
- Soporte de parametrizacion muP con escalado de lectura configurable.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SELFIES validas que pueden convertirse a estructuras moleculares para cribado virtual y evaluacion de propiedades.
- Aumento de datos para modelos predictivos de quimica: generar moleculas sinteticas que amplien datasets de entrenamiento de modelos de prediccion de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico en investigacion academica: muestrear moleculas bajo parametrizacion muP para estudiar el efecto de la escala de modelo en la diversidad de las generaciones.
- Prototipado rapido de modelos generativos quimicos: con 6,3 millones de parametros, el checkpoint sirve como punto de partida para experimentar con tokenizacion atomwise y SELFIES antes de escalar a modelos mayores.
- Generacion condicionada en entornos de bajo recurso: su tamano reducido permite ejecutar experimentos en una sola GPU consumer o incluso en CPU para validacion.
- Investigacion sobre parametrizacion muP: el checkpoint es util para estudiar la transferencia de hiperparametros entre anchuras (`d_model = 160` frente a `d_base = 384`) en tareas de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (6,3 millones de parametros, ~25 MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` con hook muP), endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia de categoria, se trata de un modelo generativo quimico de ~6,3M de parametros basado en t5gemma con tokenizacion atomwise y SELFIES, pero no se han facilitado datos de rendimiento ni de alternativas directas.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 384 / 160 = 2,4`) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen`.
- Modelo de dominio quimico: no esta destinado a tareas de lenguaje general ni se documentan idiomas soportados.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad de generacion.
- Riesgo de alucinacion en el sentido de generar moleculas sintacticamente validas (SELFIES) pero quimicamente indeseables o no sintetizables; se requiere validacion posterior con herramientas quimicas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- Checkpoint con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_selfies_atomwise_d1e8b3c0
