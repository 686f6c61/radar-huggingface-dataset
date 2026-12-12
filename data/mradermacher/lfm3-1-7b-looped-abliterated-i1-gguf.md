# mradermacher/LFM3-1.7B-Looped-Abliterated-i1-GGUF

## Resumen

LFM3-1.7B-Looped-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos abiertos. El modelo subyacente deriva de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI, con un tamano de aproximadamente 1.970 millones de parametros y una variante arquitectonica denominada "looped transformer" (transformer con bucles de procesamiento repetido). La version "Abliterated" indica que se ha aplicado la tecnica de abliteration, que elimina las direcciones de rechazo del modelo para producir una variante sin censura.

Este repositorio concreto no contiene el modelo original, sino una coleccion de cuantizaciones con imatrix (importance matrix) generadas con llama.cpp, lo que permite ejecutar el modelo en hardware de consumo con requisitos de memoria reducidos. Los cuantizados van desde IQ1_S (0,6 GB) hasta Q6_K (1,7 GB), cubriendo un rango amplio de compromisos entre calidad y tamano.

Su relevancia actual radica en que ofrece una via practica para desplegar un modelo de ~2B parametros en local con licencia Apache 2.0, orientado a generacion de texto conversacional en ingles y a casos donde se requiere un modelo sin restricciones de contenido. El repositorio acumula unas 4.495 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), derivada de LFM3 de Liquid AI |
| Parametros totales | 1.972.198.720 (~1,97 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repositorio | 24,0 GB (incluye todos los cuantizados) |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer "looped", una variante en la que un bloque de capas se aplica de forma iterativa (reutilizando pesos en varios pasos de computo) para incrementar la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. Esta aproximacion, asociada a la linea LFM3 de Liquid AI, busca mejorar la capacidad de razonamiento por parametro. El modelo base fue ademas sometido a abliteration, una tecnica de edicion de pesos que proyecta fuera del espacio de activaciones la direccion asociada a respuestas de rechazo, dando lugar a la variante "uncensored".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la informacion proporcionada. Tampoco se detalla el esquema exacto de bucle (numero de iteraciones, comparticion de pesos entre pasadas) ni la configuracion de atencion. Los cuantizados de este repositorio se generaron con matrices de importancia (imatrix) calculadas sobre el modelo base, lo que mejora la fidelidad de los cuantizados de baja profundidad de bits respecto a los cuantizados estaticos, disponibles en un repositorio hermano.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento de proposito general propio de un modelo de ~2B parametros; sin datos especificos de rendimiento publicados.
- Modelo "uncensored"/abliterated: no incorpora el sesgo de rechazo tipico de los modelos alineados, por lo que responde a peticiones que otros modelos declinarian.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Inferencia local en equipos de consumo: con cuantizados de 1,3 GB (Q4_K_M) el modelo cabe en GPUs con 4-6 GB de VRAM o incluso en CPU, permitiendo desplegar un chatbot local sin conexion.
- Prototipado rapido de asistentes conversacionales: el formato GGUF y la integracion con llama.cpp/Ollama permiten levantar un endpoint conversacional en minutos para pruebas de concepto.
- Generacion de texto creativo sin restricciones: al ser una variante abliterated, es adecuada para experimentacion con ficcion o guiones donde los modelos alineados aplican filtros.
- Investigacion sobre abliteration y edicion de pesos: sirve como caso de estudio para comparar el comportamiento del modelo base frente a la variante sin censura en tareas controladas.
- Evaluacion de arquitecturas looped en entornos con recursos limitados: permite medir el rendimiento de un transformer con bucles a ~2B parametros en hardware modesto.
- Fine-tuning ligero o destilacion sobre datos propios: el modelo base en safetensors (Apache 2.0) puede servir como punto de partida para ajustes con LoRA antes de recuantizar.
- Despliegue en dispositivos edge o entornos air-gapped: el reducido tamano de los cuantizados IQ2/IQ3 permite ejecutar el modelo en Raspberry Pi o mini-PC sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~0,6 GB; IQ2_M ~0,9 GB; IQ3_S ~1,1 GB; Q4_K_M ~1,3 GB; Q5_K_M ~1,5 GB; Q6_K ~1,7 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizados Q4/Q5; para Q6_K se recomienda 6 GB o mas (RTX 3060, RTX 4060 Ti). En A100/H100 el modelo es sobredimensionado para el hardware y solo tendria sentido en despliegues masivos en paralelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; tambien en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. No es adecuado para vLLM o TGI en su forma GGUF (requeririan el modelo base en safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (~2B) se espera una generacion fluida en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Looped-Abliterated (este, GGUF) | ~1,97 B | no disponible | Apache 2.0 | GGUF cuantizado, solo ingles | Variante abliterated, arquitectura looped |
| Qwen3-30B-A3B-abliterated (GGUF, mismo autor) | 30 B totales (3 B activos, MoE) | no disponible | no disponible | GGUF cuantizado | Mucho mayor, requiere hardware superior |
| Modelos densos ~2B alineados (familia generica) | ~1-2 B | variable | variable | safetensors/GGUF | Con filtros de rechazo, no comparables en comportamiento "uncensored" |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los datos de contexto y rendimiento del modelo base no se han publicado en las fuentes consultadas.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La abliteration elimina los mecanismos de rechazo, lo que implica riesgo de generar contenido danino, ofensivo o ilegal; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion elevado por su tamano (~2B parametros); no recomendado para tareas que requieran alta fidelidad factual sin verificacion.
- Los cuantizados de muy baja profundidad (IQ1, IQ2) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- No hay informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos sistematicos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado por una variante sin censura recae en el desplegador.
- El repositorio incluye 24 GB de cuantizados; conviene descargar solo el archivo necesario en lugar de clonar el repositorio completo.
- No hay datos publicados de contexto maximo, por lo que no se debe asumir una ventana larga en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-Looped-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated
- Cuantizados estaticos del mismo autor: https://huggingface.co/mradermacher/LFM3-1.7B-Looped-Abliterated-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#LFM3-1.7B-Looped-Abliterated-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Perfil del autor en GitHub: https://github.com/mradermacher
