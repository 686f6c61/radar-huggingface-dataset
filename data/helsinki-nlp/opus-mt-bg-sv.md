# Helsinki-NLP/opus-mt-bg-sv

## Resumen

opus-mt-bg-sv es un modelo de traduccion automatica neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce de bulgaro (bg) a sueco (sv) mediante una arquitectura transformer-align entrenada sobre datos paralelos del corpus OPUS. El modelo se publico en Hugging Face en marzo de 2022 y se distribuye bajo licencia Apache 2.0.

El modelo resuelve la tarea de traduccion unidireccional entre dos idiomas europeos de recursos medios, con un enfoque orientado a la democratizacion del acceso a la traduccion automatica neuronal: pesos abiertos, entrenamiento reproducible y evaluacion publica. Su relevancia practica radica en que permite desplegar traduccion especializada bg-sv en entornos con recursos limitados, ya que el repositorio ocupa 0,9 GB y no requiere GPU de gran capacidad.

No se dispone de datos publicados sobre el numero exacto de parametros, la longitud de contexto ni los idiomas adicionales soportados en la informacion proporcionada; el modelo esta disenado especificamente para el par bulgaro-sueco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (transformer-align) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bulgaro (origen) y sueco (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (libreria transformers); pesos originales en opus-2020-01-08.zip |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer-align, una variante de transformer encoder-decoder para traduccion automatica con alineamiento, propia de la familia OPUS-MT. El preprocesamiento combina normalizacion de texto y tokenizacion mediante SentencePiece. El entrenamiento se realizo sobre el corpus paralelo OPUS, que agrega multiples fuentes de texto alineado entre bulgaro y sueco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de tecnicas de ajuste como RLHF o DPO. Los pesos originales corresponden a la version opus-2020-01-08, publicada en el repositorio de modelos de OPUS-MT.

## Capacidades

- Traduccion automatica unidireccional de bulgaro a sueco.
- Generacion de texto condicionada a la tarea de traduccion (pipeline translation).
- Compatibilidad con la libreria transformers y con endpoints compatibles.
- Soporte de inferencia en PyTorch y TensorFlow.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se ha documentado capacidad multilingue mas alla del par bulgaro-sueco.

## Casos de uso

- Traduccion de documentacion tecnica de bulgaro a sueco: el modelo puede procesar textos normativos o manuales en lotes mediante el pipeline de traduccion de transformers, aprovechando su tamano reducido para ejecutarse en infraestructura modesta.
- Localizacion de contenido web: integrado en un pipeline de preprocesamiento, permite traducir articulos o paginas de bulgaro a sueco antes de la revision humana, dado que el modelo esta especializado en un unico par linguistico.
- Traduccion de comunicaciones internas en empresas con presencia en Bulgaria y Suecia: el modelo puede desplegarse en servidores locales sin depender de APIs externas, gracias a su licencia Apache 2.0 y a su tamano de 0,9 GB.
- Procesamiento de corpus para investigacion en linguistica contrastiva: el modelo facilita la generacion de traducciones de referencia en experimentos academicos sobre el par bg-sv.
- Traduccion de correos y tickets de soporte: puede integrarse en un sistema de gestion de incidencias para traducir mensajes entrantes en bulgaro y dirigirlos a equipos suecos.
- Construccion de datasets paralelos sinteticos: el modelo puede generar traducciones automaticas de textos en bulgaro para ampliar corpus de entrenamiento o evaluacion en sueco.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al conjunto de evaluacion JW300.bg.sv:

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bg.sv | 29.1 | 0.494 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la informacion disponible, ya que el modelo esta orientado exclusivamente a traduccion automatica.

## Requisitos de hardware

- El repositorio ocupa 0,9 GB, por lo que la inferencia en precision completa cabe en GPU consumer con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3050, RTX 4060, GTX 1660 o superiores; tambien puede ejecutarse en CPU.
- Si cabe en GPU consumer: si, en practicamente cualquier GPU moderna de gama media o alta.
- Opciones de despliegue: transformers (PyTorch o TensorFlow), servidores compatibles con endpoints de Hugging Face e integracion en pipelines personalizados; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-sv | no disponible | no disponible | BLEU 29.1 en JW300.bg.sv | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-sv-bg | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (par inverso del proyecto OPUS-MT) |
| Otros modelos OPUS-MT del par bg-sv | no disponible | no disponible | no disponible | Apache 2.0 | Repositorio OPUS-MT |

No se dispone de datos comparativos de rendimiento frente a modelos de traduccion de mayor tamano (como NLLB o modelos comerciales) en la informacion proporcionada.

## Limitaciones y advertencias

- Traduccion unidireccional: solo traduce de bulgaro a sueco; para el sentido inverso se requiere otro modelo.
- Dominio limitado al corpus OPUS: el rendimiento puede degradarse en dominios especializados no representados en el corpus de entrenamiento.
- Riesgo de alucinacion en traduccion: como todo modelo generativo, puede producir traducciones fluidas pero incorrectas en segmentos ambiguos o poco frecuentes.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluacion de sesgos en la informacion proporcionada.
- Limitaciones de contexto: no se ha documentado la longitud maxima de secuencia soportada.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, el usuario debe verificar el cumplimiento de las condiciones del corpus OPUS subyacente.
- En produccion, se recomienda supervision humana y evaluacion en el dominio concreto antes de desplegar el modelo de forma automatica.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-sv
- README del proyecto OPUS-MT para bg-sv: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bg-sv/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bg-sv/opus-2020-01-08.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/OPUS-MT-models/bg-sv/opus-2020-01-08.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/OPUS-MT-models/bg-sv/opus-2020-01-08.eval.txt
- Articulo de referencia: https://doi.org/10.1007/s10579-023-09704-w
