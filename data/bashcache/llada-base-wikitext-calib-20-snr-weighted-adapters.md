# BashCache/llada-base-wikitext-calib-20-snr-weighted-adapters

## Resumen

`BashCache/llada-base-wikitext-calib-20-snr-weighted-adapters` es un adapter LoRA (PEFT) publicado por BashCache sobre el modelo base `BashCache/llada-base-wikitext-calib-20-snr-weighted`, que a su vez deriva de GSAI-ML/LLaDA-8B-Base, un modelo de difusion de lenguaje (LDM) de 8.000 millones de parametros. El adapter esta pensado para cargarse encima del modelo podado estructuralmente que indica su nombre: una version de LLaDA-8B-Base con poda estructural guiada por puntuaciones K-FAC ponderadas por SNR, calibrada sobre WikiText-2 y con un objetivo de esparsidad del 23 %.

El adapter tiene rango 8, alpha 32 y dropout 0.1, y se ha ajustado (fine-tuning) sobre WikiText-2 y C4. El repositorio ocupa 0.1 GB y contiene pesos en formato safetensors compatibles con PEFT. Es relevante para desarrolladores e investigadores que trabajan en compresion de modelos de difusion para lenguaje, en tecnicas de poda estructural con K-FAC y en adaptadores de bajo rango sobre modelos podados.

No hay informacion publicada sobre pipeline, licencia, idiomas soportados ni resultados de evaluacion en la ficha disponible. La model card del autor es muy breve y solo describe los hiperparametros del adapter y las instrucciones de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (PEFT) sobre LLaDA-8B-Base de GSAI-ML, modelo de difusion de lenguaje (masked diffusion) con poda estructural ponderada por SNR (K-FAC) |
| Parametros totales | No disponible para el adapter (r=8, alpha=32, dropout 0.1; el modelo base deriva de LLaDA-8B-Base, 8 B parametros, con esparsidad objetivo del 23 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter PEFT), libreria `peft` |

## Arquitectura y entrenamiento

El modelo subyacente es una adaptacion podada de LLaDA-8B-Base, un transformer de tipo diffusion LLM que genera texto mediante desenmascarado iterativo en lugar de decodificacion autorregresiva. Sobre esa arquitectura se aplica una poda estructural utilizando puntuaciones K-FAC ponderadas por la relacion senal-ruido (SNR), con WikiText-2 como conjunto de calibracion y un objetivo de esparsidad del 23 %. Sobre el modelo resultante se entrena un adapter LoRA con rango 8, alpha 32 y dropout 0.1.

El adapter se ha ajustado sobre WikiText-2 y C4, dos corpus de texto en ingles. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion exacta de la mezcla, la duracion del ajuste, el uso de tecnicas de RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. No se especifica tampoco la naturaleza exacta de la poda (que modulos se podan ni el metodo K-FAC empleado) mas alla de los datos incluidos en la model card.

## Capacidades

- Generacion de texto mediante difusion de mascaras, heredada de LLaDA-8B-Base.
- Fine-tuning de dominio sobre corpus de lengua inglesa (WikiText-2 y C4).
- Carga como adapter PEFT sobre el modelo base `BashCache/llada-base-wikitext-calib-20-snr-weighted`.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision o audio especificas en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta soporte multilingue.
- No se documenta ningun modo de razonamiento especial (thinking mode) ni etiquetas think.

## Casos de uso

- Investigacion en compresion de modelos de difusion para lenguaje: el adapter permite reproducir el flujo de poda estructural K-FAC con calibracion en WikiText-2 y evaluar el impacto de la esparsidad del 23 % sobre LLaDA-8B-Base.
- Experimentos de adaptacion de bajo rango sobre modelos podados: sirve como referencia para comparar metodos LoRA (r=8, alpha=32) aplicados a arquitecturas de difusion en lugar de transformers autorregresivos.
- Evaluacion de calidad de generacion en dominios de lengua inglesa general: el ajuste sobre WikiText-2 y C4 permite medir perplejidad o metricas equivalentes de difusion en tareas de modelado de lenguaje.
- Linea base en estudios de escalado de esparsidad: el nombre del repositorio indica una configuracion de partida (20-SNR) que puede compararse con variantes con mayor o menor poda.
- Reproducibilidad de pipelines PEFT: por su formato safetensors y libreria peft, se integra en flujos estandar de carga de adapters para experimentos academicos.
- Analisis de degradacion por poda: util para medir cuanto se pierde en coherencia y perplejidad al aplicar poda estructural del 23 % con calibracion SNR sobre un LLM de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, el modelo base procede de LLaDA-8B-Base (8.000 millones de parametros) con un 23 % de esparsidad objetivo; el peso aproximado del modelo podado ronda los 6.000 millones de parametros efectivos, pero no se confirma en la ficha.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; dependeria del tamaño final del modelo podado y de la precision de carga.
- Opciones de despliegue: la unica indicada es la carga mediante la libreria `peft` sobre el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `BashCache/llada-base-wikitext-calib-20-snr-weighted-adapters` | Adapter LoRA sobre base podado (LLaDA-8B-Base, esparsidad 23 %) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) | Adapter r=8, alpha=32, dropout 0.1, ajustado en WikiText-2 y C4 |
| `BashCache/llada-base-wikitext-calib-20-snr-weighted` | Modelo base podado derivado de LLaDA-8B-Base | no disponible | no disponible | Hugging Face | Modelo base sobre el que se carga el adapter |
| GSAI-ML/LLaDA-8B-Base | 8 B | 4.096 (segun la documentacion habitual del modelo; no confirmado en la informacion proporcionada) | MIT (segun documentacion publica de LLaDA; no confirmado aqui) | Hugging Face | Modelo original de difusion de lenguaje |

La comparativa se limita a los modelos enlazados desde la ficha. No hay datos de rendimiento, contexto ni licencia verificados para el adapter ni para el modelo base podado.

## Limitaciones y advertencias

- La licencia del adapter y del modelo base podado no se especifica; el uso comercial no esta garantizado sin consultar la licencia de GSAI-ML/LLaDA-8B-Base y la del repositorio podado.
- No hay datos sobre sesgos, calidad en dominios distintos de WikiText-2 y C4, ni sobre riesgo de alucinacion.
- El ajuste se ha realizado exclusivamente sobre corpus en ingles (WikiText-2 y C4); no hay garantia de comportamiento multilingue.
- La poda del 23 % puede degradar la coherencia del modelo; no se publican metricas que cuantifiquen la perdida.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-26; no hay evidencia publica de validacion externa.
- El adapter debe cargarse sobre el modelo base exacto indicado (`BashCache/llada-base-wikitext-calib-20-snr-weighted`); cargarlo sobre LLaDA-8B-Base sin podar puede dar resultados incorrectos.
- No se documentan requisitos de hardware ni precision recomendada, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Hugging Face del adapter: https://huggingface.co/BashCache/llada-base-wikitext-calib-20-snr-weighted-adapters
- Modelo base podado: https://huggingface.co/BashCache/llada-base-wikitext-calib-20-snr-weighted
- Modelo original LLaDA-8B-Base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
