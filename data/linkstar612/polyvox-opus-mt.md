# linkstar612/polyvox-opus-mt

## Resumen

Polyvox Opus-MT es un repositorio de builds en formato ONNX de varios pares de traduccion automatica de la familia OPUS-MT, desarrollada originalmente por el grupo de investigacion de la Universidad de Helsinki (Helsinki-NLP). El autor del repositorio, linkstar612, ha convertido a distintas precisiones (int8, q8, fp32) los pesos exportados previamente a ONNX por Xenova, con el objetivo de que la aplicacion Polyvox los descargue y ejecute localmente.

El repositorio no contiene un unico modelo, sino cinco carpetas correspondientes a cinco pares de idiomas: ja-en, en-ru, en-zh, zh-en y ru-en. Cada carpeta incluye el encoder, el decoder y el tokenizador sin modificar procedente de la exportacion de Xenova. La arquitectura subyacente es Marian, un transformer encoder-decoder especializado en traduccion neuronal.

Su relevancia radica en que ofrece versiones cuantizadas y ligeras de modelos de traduccion consolidados, pensadas para inferencia en local mediante ONNX Runtime, con metricas de calidad (chrF y BLEU) reportadas sobre las primeras 200 frases del conjunto de desarrollo de FLORES-200. El tamano total del repositorio es de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, q8, fp32 |
| Idiomas soportados | ja-en, en-ru, en-zh, zh-en, ru-en (cinco pares) |
| Licencia | other (apache-2.0 para ja-en, en-ru y en-zh; cc-by-4.0 para zh-en y ru-en) |
| Formato de pesos | ONNX (encoder, decoder y tokenizador) |

## Arquitectura y entrenamiento

Los modelos base pertenecen a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. Cada par de idiomas es un modelo independiente entrenado sobre corpus paralelos del proyecto OPUS.

Las builds incluidas en este repositorio son conversiones de precision realizadas por Polyvox a partir de las exportaciones ONNX de Xenova: ja-en-int8, en-ru-q8, en-zh-q8 y zh-en-q8 fueron convertidas desde la exportacion de precision completa de Xenova a otra precision, mientras que ru-en-fp32 es la exportacion de precision completa de Xenova sin cambios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica neuronal entre los pares de idiomas incluidos: japones-ingles, ingles-ruso, ingles-chino, chino-ingles y ruso-ingles.
- Ejecucion local mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Inferencia con pesos cuantizados (int8, q8) para reducir el consumo de memoria y acelerar la ejecucion en hardware modesto.
- Uso del tokenizador original de cada modelo base, sin modificaciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de documentos en local: el modelo puede traducir textos entre los pares soportados ejecutandose en el dispositivo del usuario mediante ONNX Runtime, lo que resulta adecuado para aplicaciones que requieren privacidad y no pueden enviar contenido a servicios externos.
- Integracion en aplicaciones de escritorio o moviles: al distribuirse como ficheros ONNX ligeros (el repositorio completo ocupa 1,5 GB), la aplicacion Polyvox puede descargar solo el par de idiomas necesario y ejecutarlo sin conexion.
- Traduccion de contenido web o de soporte: los pares en-zh, zh-en, en-ru y ru-en permiten localizar paginas, articulos o tickets de soporte entre ingles, chino y ruso.
- Procesamiento por lotes de corpus: la inferencia ONNX permite procesar grandes volumenes de frases en pipelines de datos, por ejemplo para normalizar o alinear corpus multilingues.
- Sistemas de traduccion de bajo consumo: las builds int8 y q8 reducen el uso de memoria, lo que las hace aptas para entornos con GPU limitada o incluso CPU.
- Prototipado de pipelines de traduccion: al estar disponibles las metricas chrF y BLEU sobre FLORES-200, el repositorio sirve como referencia para comparar el impacto de la cuantizacion en la calidad de traduccion.

## Benchmarks y rendimiento

Las metricas reportadas por el autor corresponden a chrF / BLEU sobre las primeras 200 frases del conjunto de desarrollo de FLORES-200:

| Carpeta | Build | chrF / BLEU (esta build) | chrF / BLEU (precision completa) |
|---|---|---|---|
| ja-en-int8 | int8 | 47.54 / 18.21 | 47.4 / 17.93 |
| en-ru-q8 | q8 | 54.54 / 26.26 | 54.7 / 26.43 |
| en-zh-q8 | q8 | 29.87 / 2.16 | 30.02 / 2.13 |
| zh-en-q8 | q8 | 52.06 / 19.78 | 52.3 / 20.06 |
| ru-en-fp32 | fp32 | 56.91 / 27.32 | 56.91 / 27.32 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de modelos Marian de la familia OPUS-MT con pesos cuantizados a int8 o q8, el consumo de memoria es reducido y cabe en GPU de consumo general.
- GPU recomendadas: no disponible; al ejecutarse mediante ONNX Runtime, puede correr en CPU y en GPU de gama media.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060 o superiores, aunque no se aportan cifras concretas.
- Opciones de despliegue: ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Polyvox Opus-MT (este repo) | no disponible | no disponible | other (apache-2.0 / cc-by-4.0 segun par) | Hugging Face, ONNX |
| Helsinki-NLP OPUS-MT original | no disponible | no disponible | apache-2.0 / cc-by-4.0 segun par | Hugging Face, PyTorch |
| Xenova OPUS-MT ONNX | no disponible | no disponible | apache-2.0 / cc-by-4.0 segun par | Hugging Face, ONNX |

La comparativa se limita a las variantes de la misma familia OPUS-MT, ya que no se dispone de datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio agrupa cinco pares de idiomas independientes; no es un modelo multilingue unico y cada carpeta solo traduce su par correspondiente.
- La calidad de en-zh-q8 es notablemente baja en BLEU (2,16), lo que sugiere limitaciones importantes en ese par.
- La licencia es "other" y varia segun el par: apache-2.0 para ja-en, en-ru y en-zh; cc-by-4.0 para zh-en y ru-en. Es necesario revisar LICENSE.md antes de un uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto, pero al ser modelos de traduccion no estan pensados para generacion abierta.
- Las metricas se calcularon sobre solo 200 frases de FLORES-200 devtest, por lo que la evaluacion es limitada.
- El repositorio tiene 0 descargas y 0 likes, y no se ha verificado su uso en produccion.
- No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni el rendimiento en hardware concreto.

## Enlaces

- Hugging Face: https://huggingface.co/linkstar612/polyvox-opus-mt
- Modelos base Helsinki-NLP OPUS-MT: https://huggingface.co/Helsinki-NLP
- Exportaciones ONNX de Xenova: https://huggingface.co/Xenova
