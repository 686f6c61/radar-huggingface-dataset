# BashCache/llada-base-wikitext-calib-40-snr-weighted-adapters

## Resumen

Este repositorio contiene un adaptador LoRA (r=8, alpha=32, dropout 0.1) entrenado sobre el modelo podado estructuralmente `BashCache/llada-base-wikitext-calib-40-snr-weighted`, que a su vez parte de GSAI-ML/LLaDA-8B-Base. El adaptador se ha afinado con WikiText-2 y C4 para recuperar calidad tras la poda del modelo base, aplicada con puntuaciones K-FAC ponderadas por SNR y una densidad objetivo del 57 % (es decir, una poda del 43 %). La calibracion se realizo sobre WikiText-2.

LLaDA-8B-Base es un modelo de difusion para lenguaje de 8.000 millones de parametros desarrollado por el grupo GSAI, relevante porque demuestra que la generacion mediante difusion de mascaras puede competir con transformers autorregresivos a escala de 8B. Este adaptador concreto es un artefacto de investigacion sobre compresion: no es un modelo independiente, sino un delta de parametros PEFT que debe cargarse encima del checkpoint podado. Su interes practico reside en evaluar si un LoRA pequeno puede compensar la perdida de calidad de una poda agresiva del 43 % en un modelo de difusion.

Con 0 descargas y 0 likes en el momento de la consulta, el repositorio tiene un caracter experimental y sin validacion publica por parte de la comunidad. La licencia y los idiomas no estan declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo de difusion para lenguaje; base final: GSAI-ML/LLaDA-8B-Base podado (transformer con atencion bidireccional y objetivo de difusion de mascaras) |
| Parametros totales | No disponible (adaptador con r=8, alpha=32, dropout 0.1; tamano del repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors PEFT; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA), biblioteca `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango (r=8, alpha=32, dropout 0.1) que se aplica sobre el checkpoint `BashCache/llada-base-wikitext-calib-40-snr-weighted`. Ese checkpoint parte de GSAI-ML/LLaDA-8B-Base y ha sido sometido a una poda estructural guiada por puntuaciones K-FAC ponderadas por SNR (signal-to-noise ratio), calibrada con WikiText-2 y con una densidad objetivo del 57 % (poda del 43 % de parametros). El adaptador se ha afinado posteriormente sobre WikiText-2 y C4.

No se especifican en la model card el numero de pasos, la tasa de aprendizaje, el regimen de congelacion de parametros, el numero de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO. Tampoco se detallan la composicion exacta del dataset ni innovaciones tecnicas adicionales mas alla de la tecnica de poda K-FAC ponderada por SNR. El modelo base LLaDA emplea un paradigma de difusion de mascaras en lugar de decodificacion autorregresiva, con la etiqueta think ausente en la documentacion disponible.

## Capacidades

- Generacion de texto mediante difusion de mascaras (modelo base LLaDA-8B-Base), no autorregresiva.
- El adaptador anade capacidad de recuperacion tras la poda del 43 %, afinado sobre WikiText-2 y C4, por lo que su dominio efectivo es el modelado de lenguaje general y el texto de dominio web/libros.
- No se documentan capacidades de codigo, matematicas, tool calling, function calling, uso de agentes ni vision en el repositorio.
- Capacidades multilingues: no disponibles en la informacion.
- No hay modo de razonamiento explicito documentado.
- El modelo base LLaDA, segun su propia documentacion publica (referencia externa), soporta relleno de mascaras y generacion condicional de texto; el adaptador no documenta capacidades adicionales.

## Casos de uso

- Evaluacion academica de compresion: cargar el adaptador sobre `BashCache/llada-base-wikitext-calib-40-snr-weighted` y medir perplejidad en WikiText-2 y C4 para comparar el modelo podado con y sin adaptador frente al LLaDA-8B-Base sin podar.
- Investigacion en poda de modelos de difusion: usar este adaptador como referencia de recuperacion tras poda K-FAC ponderada por SNR, replicando la metodologia en otros checkpoints de la familia LLaDA.
- Punto de partida para fine-tuning posterior: el adaptador puede servir como base para experimentos adicionales de LoRA en tareas downstream, dado su bajo numero de descargas y caracter experimental.
- Pruebas de inferencia en entornos de investigacion: servir el modelo base podado con el adaptador cargado mediante PEFT + Transformers o vLLM (si acepta difusion de mascaras; consultar compatibilidad) para validar calidad de generacion en textos de dominio general.
- Analisis de degradacion de calidad por poda: comparar generaciones del modelo podado con y sin adaptador para caracterizar el efecto del 43 % de poda estructural en el paradigma de difusion de LLaDA.
- Referencia para estudios de compresion hibrida: combinar poda estructural y LoRA en articulos o informes tecnicos sobre eficiencia en modelos de lenguaje no autorregresivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye perplejidad, MMLU, HumanEval, GSM8K ni ninguna otra metrica comparativa para el adaptador ni para el checkpoint podado de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. El adaptador pesa aproximadamente 0,1 GB en disco; el requisito real lo determina el modelo base LLaDA-8B-Base podado al 57 %, que se estima en torno a 8-9 GB en fp16 (no confirmado por el autor). La cuantizacion se decide al cargar el modelo base y no esta documentada en este repositorio.
- GPU recomendadas: no especificadas por el autor. Dado el tamano del modelo base podado (cercano a 4.500 millones de parametros efectivos), cabria en GPUs de 16-24 GB en fp16; no hay validacion documentada.
- Compatibilidad con consumer GPU: no verificada; probable en GPUs de 24 GB como RTX 4090 asumiendo fp16 y sin cuantizar, aunque no se documenta soporte de cuantizacion para el modelo base LLaDA.
- Opciones de despliegue: PEFT + Transformers como via natural (el adaptador es un LoRA PEFT). No se documenta soporte con llama.cpp, Ollama, TGI ni vLLM; la compatibilidad de vLLM con difusion de mascaras de LLaDA requiere verificacion externa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/llada-base-wikitext-calib-40-snr-weighted-adapters (adaptador) | No disponible (LoRA r=8 sobre base podado) | No disponible | No disponible | PEFT safetensors | 0 descargas, 0 likes |
| GSAI-ML/LLaDA-8B-Base (modelo base sin podar) | 8.000 M | No disponible en esta ficha | No disponible aqui (consultar repo) | safetensors | Modelo publico base de la familia |
| BashCache/llada-base-wikitext-calib-40-snr-weighted (base podado) | No disponible (densidad 57 %) | No disponible | No disponible | safetensors | Repo vinculado |

No se dispone de resultados de rendimiento para comparar numericamente los tres artefactos. La unica diferencia documentada es la poda estructural del 43 % en el checkpoint base y el afinado LoRA adicional en este adaptador.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes: no hay validacion publica ni reportes de calidad.
- No se declara licencia: el uso comercial queda sin respaldo documental hasta que se consulte la licencia del modelo base LLaDA y la del checkpoint podado.
- No se declaran idiomas: no se garantiza soporte multilingue.
- La model card no documenta datos de entrenamiento (tokens, composicion, regimen de RLHF/DPO) ni hiperparametros, lo que dificulta reproducir el adaptador.
- La poda estructural del 43 % puede haber degradado capacidades fuera del dominio de calibracion (WikiText-2 y C4); el adaptador solo recupera, presumiblemente, calidad en esos dominios.
- Riesgo de alucinacion: no cuantificado; LLaDA genera texto mediante difusion de mascaras, con riesgos propios de modelos de lenguaje generativos no calibrados para dominios especificos.
- Compatibilidad de despliegue no garantizada: vLLM, llama.cpp, Ollama y TGI no se mencionan; la cuantizacion del modelo base LLaDA no esta documentada en este repositorio.
- Para produccion no se recomienda usar este artefacto sin evaluacion propia en datos del dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/llada-base-wikitext-calib-40-snr-weighted-adapters
- Modelo base podado: https://huggingface.co/BashCache/llada-base-wikitext-calib-40-snr-weighted
- Modelo original LLaDA: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
- Paper y repo de LLaDA: no incluidos en la informacion proporcionada.
