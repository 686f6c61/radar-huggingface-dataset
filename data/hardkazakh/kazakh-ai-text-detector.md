# hardkazakh/kazakh-ai-text-detector

## Resumen

kazakh-ai-text-detector es un modelo de clasificacion de texto en kazajo (codigo de idioma `kk`) desarrollado por el usuario hardkazakh. Se trata de un fine-tuning de `microsoft/mdeberta-v3-base` (a traves del preset de KerasHub `deberta_v3_base_multi`) para una tarea de tres clases: distinguir texto escrito por humanos, texto generado por IA y texto ofuscado por IA (parafraseado por un modelo). El problema que resuelve es la deteccion de contenido sintetico en una lengua de bajos recursos, donde los detectores genericos entrenados en ingles tienen un rendimiento muy limitado.

El modelo forma parte de un trabajo academico publicado en IEEE Access (2026) que construye un benchmark para kazajo con el dataset `hardkazakh/kazakh-ai-text-detection` (4.198 textos de entrenamiento y 900 de test). El modelo base mDeBERTa-v3 es un transformer encoder multilingue; el clasificador anade una cabeza de clasificacion sobre la representacion del token de clasificacion. Con 0,896 de accuracy y 0,901 de Macro F1 en el conjunto de test declarado por el autor, es relevante ahora como primera referencia abierta y reproducible para moderacion de contenido y verificacion academica en kazajo.

Es importante senalar que el modelo es una implementacion en Keras (library `keras-hub`) y no se carga con el `pipeline` de Transformers. El repositorio ocupa 1,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base) con cabeza de clasificacion de 3 clases |
| Parametros totales | no disponible (el modelo base mdeberta-v3-base tiene aproximadamente 278 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens durante el entrenamiento; los textos mas largos se truncan |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | MIT |
| Formato de pesos | pesos de Keras / KerasHub (el repositorio ocupa 1,1 GB; no se indica formato safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base` cargado a traves del preset `deberta_v3_base_multi` de KerasHub. mDeBERTa-v3 es un encoder tipo DeBERTa-v3 multilingue que utiliza disentangled attention y una funcion de activacion ReLU2, preentrenado con la tarea de reemplazo de tokens (RTD). Sobre ese backbone se anade una cabeza de clasificacion de tres clases: 0 = Human, 1 = AI-Generated, 2 = AI-Obfuscated.

El entrenamiento se realizo con el dataset `hardkazakh/kazakh-ai-text-detection` (4.198 textos de entrenamiento). Hiperparametros: tasa de aprendizaje 2e-05, optimizador AdamW con weight decay 0,01, hasta 5 epochs con early stopping, batch size 16 y longitud maxima de 256 tokens (truncando textos mas largos). No se han documentado en la informacion disponible fases de RLHF ni DPO, lo cual es coherente con una tarea de clasificacion supervisada. El estudio indica que los textos de IA del dataset se generaron principalmente con la familia Qwen2.5, mientras que las pruebas de generalizacion se hicieron contra Mistral-7B.

## Capacidades

- Clasificacion de texto en kazajo en tres etiquetas: humano, generado por IA y ofuscado por IA.
- Deteccion de texto parafraseado por un modelo de lenguaje (clase AI-Obfuscated), aunque con menor fiabilidad fuera de la familia de modelos de entrenamiento.
- Inferencia sobre fragmentos de hasta 256 tokens; los textos mas largos se truncan.
- Solo procesa texto; no soporta vision, audio, tool calling ni function calling.
- No es un modelo generativo: no produce texto, solo probabilidades por clase.
- Carga en Keras/KerasHub mediante `TextClassifier.from_preset("hf://hardkazakh/kazakh-ai-text-detector")`.

## Casos de uso

- Moderacion de contenido en plataformas en kazajo: analizar publicaciones y comentarios para marcar posibles textos generados por IA antes de su publicacion, usando las probabilidades de las tres clases como senal de riesgo.
- Verificacion academica: como indicador adicional (nunca como prueba unica) en revisiones de trabajos y tesis en kazajo, clasificando fragmentos del texto y elevando a revision humana los casos marcados como AI-Generated o AI-Obfuscated.
- Monitorizacion de sitios de noticias y contenido SEO: detectar articulos generados masivamente en kazajo para control de calidad editorial.
- Analisis de datos en redes sociales: filtrar corpus de mensajes en kazajo para separar contenido organico de contenido automatizado en estudios sociologicos o de marketing.
- Preprocesamiento de datasets para entrenamiento: etiquetar que parte de un corpus en kazajo es sintetica y que parte es humana, mejorando la curation de datos.
- Investigacion en deteccion multilingue: servir como linea base reproducible (Keras, licencia MIT, pesos publicos) para comparar con otros detectores sobre el benchmark kazajo.
- API de moderacion integrada en pipelines Keras: desplegar el clasificador en un servicio HTTP que recibe texto y devuelve la clase y las probabilidades, patrocinando revisiones automaticas en entornos con procesamiento de contenido en kazajo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (900 textos) del dataset `hardkazakh/kazakh-ai-text-detection` (metricas no verificadas de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,896 |
| Macro F1 | 0,901 |

Desglose por clase (modelo individual, seed 42):

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Human | 0,843 | 0,933 | 0,886 |
| AI-Generated | 0,924 | 0,867 | 0,894 |
| AI-Obfuscated | 0,964 | 0,887 | 0,924 |

El autor advierte que estas cifras corresponden a un unico modelo y que el articulo de IEEE Access reporta resultados de una combinacion de varios modelos, por lo que sus numeros no son comparables directamente con esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: no disponible oficialmente; por tamano del repo (1,1 GB) y del modelo base, es esperable que se ejecute en una GPU consumer con 4-8 GB de VRAM, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponibles en la informacion proporcionada; al ser un modelo encoder de tamano base, no necesita GPUs de datacenter como A100 o H100 y deberia funcionar en RTX 3060, RTX 4090 o similares, segun estimacion, no confirmada por el autor.
- Cabe en GPU consumer: si, previsiblemente; no hay mediciones publicadas.
- Opciones de despliegue: Keras / KerasHub en Python. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el autor indica explicitamente que el modelo no carga con el `pipeline` de Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables en kazajo con la misma tarea (deteccion de texto generado y ofuscado por IA). La comparativa con otros detectores de texto sintetico multilingue (por ejemplo, clasificadores basados en RoBERTa o DetectGPT) no esta disponible en los datos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kazakh-ai-text-detector | no disponible (base mDeBERTa-v3-base) | 256 tokens | MIT | Hugging Face (KerasHub) |
| Alternativas en kazajo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No debe usarse como evidencia unica de que alguien ha utilizado IA, en particular en casos de fraude academico, tal y como advierte el propio autor.
- El modelo se entreno con texto de una unica familia de IA (Qwen2.5). En el estudio, un detector de este tipo solo detecto el 47,5 % de los textos de un modelo distinto, Mistral-7B, por lo que la generalizacion a otras familias de modelos es pobre.
- En el estudio, la mayoria de las nuevas parafrasis de IA se clasificaron como AI-Generated en lugar de AI-Obfuscated, lo que limita la precision de la clase de ofuscacion en distribuciones distintas a las de entrenamiento.
- Los resultados en textos cortos son menos fiables.
- Los textos de mas de 256 tokens se truncan, por lo que partes extensas del documento no se evaluan.
- No se han documentado analisis de sesgos; el modelo solo admite kazajo y no tiene utilidad fuera de ese idioma.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la fiabilidad en produccion; conviene combinar el clasificador con revision humana.
- El modelo es de Keras y no se integra con el `pipeline` habitual de Transformers, lo que condiciona su despliegue en infraestructuras estandar.

## Enlaces

- Hugging Face: https://huggingface.co/hardkazakh/kazakh-ai-text-detector
- Dataset: https://huggingface.co/datasets/hardkazakh/kazakh-ai-text-detection
- Codigo: https://github.com/hardkazakh/kazakh-ai-text-detection
- Paper (IEEE Access): https://doi.org/10.1109/ACCESS.2026.3764112
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
