# baihufox/Ternary-Bonsai-2.5-27B-zhTW-neutral-LoRA

## Resumen

Ternary-Bonsai-2.5-27B-zhTW-neutral-LoRA es un adaptador LoRA publicado por el usuario baihufox sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B, un modelo de 27.000 millones de parametros con pesos ternarios cuantizados (PTQ1_0) y arquitectura derivada de Qwen 3.5. El adaptador persigue dos objetivos concretos: forzar que las respuestas (incluido el razonamiento) se emitan en chino tradicional de Taiwan en lugar de caracteres simplificados, y adoptar una postura neutral y basada en hechos ante temas politicos e historicos controvertidos, presentando las posiciones principales sin respaldar ninguna.

El adaptador tiene rango 16, alpha 32 y dropout 0.05, se entrena sobre las proyecciones MLP, de atencion y de salida GDN del modelo base, y se distribuye como un unico fichero GGUF de 353 MB. Es un adaptador de nicho, no un modelo completo: no anade conocimiento, no mejora las capacidades generales del modelo base y su evaluacion es pequena e informal (unas 5 peticiones revisadas a mano y un split de validacion de 35 ejemplos).

Su relevancia es acotada pero clara para quien ya utilice el modelo base: permite ajustar el registro linguistico y el tono en un modelo ternario de 27B sin reentrenar ni recuantizar, y demuestra un flujo de trabajo de LoRA sobre pesos ternarios nativos. Requiere obligatoriamente el fork `prism` de llama.cpp (build PrismML); no es compatible con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer tipo Qwen 3.5 (modelo base con pesos ternarios PTQ1_0) |
| Parametros totales | no disponible para el adaptador; modelo base de 27B (27.000 millones) |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador; el ejemplo de uso emplea `--ctx-size 16384` |
| Tipos de cuantizacion | el adaptador se distribuye en GGUF (sin cuantizar); el modelo base en PTQ1_0 (ternario) |
| Idiomas soportados | zh (chino tradicional de Taiwan), en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA, 353 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0.05 aplicado sobre las proyecciones MLP, de atencion y de salida GDN del modelo base. Se entrena directamente sobre los pesos ternarios nativos, sin recuantizacion, y con un LoRA congelado ya activo durante el entrenamiento, de modo que este adaptador se aprende sobre ese estado previo. El modelo base emplea pesos ternarios (PTQ1_0), lo que reduce drasticamente el espacio de almacenamiento y facilita el despliegue en hardware modesto, a costa de requerir un runtime especifico (fork `prism` de llama.cpp).

El conjunto de entrenamiento es pequeno: aproximadamente 580 ejemplos en chino tradicional, en su mayoria escritos a mano por el autor e incluyendo temas especificos de Taiwan y preguntas politicas. Cada ejemplo se renderiza en formato de chat con y sin modo de razonamiento (etiquetas think). La optimizacion usa AdamW con tasa de aprendizaje 1.5e-4, warmup y decaimiento coseno, 2 epocas y 79 pasos de optimizador. La perdida de validacion pasa de 0.830 al inicio a 0.712 en el paso 40 (checkpoint publicado); despues del paso 40 la perdida sube, senal de sobreajuste en la segunda epoca.

## Capacidades

- Generacion de texto y razonamiento en chino tradicional de Taiwan, incluyendo el proceso de razonamiento (etiquetas think), con reduccion de salida en caracteres simplificados.
- Postura neutral y basada en hechos en temas politicos e historicos controvertidos: expone hechos verificables y las principales posiciones sin respaldar ninguna.
- Conversacion multi-turno en formato chat (con y sin modo de razonamiento).
- Capacidades heredadas del modelo base Qwen 3.5 (codigo, matematicas, conocimiento general), sin que el adaptador las mejore.
- Soporte de decodificacion especulativa (MTP) en el modelo base, aunque con menor tasa de aceptacion cuando el adaptador esta activo.
- No anade conocimiento nuevo ni tool calling especifico del adaptador.

## Casos de uso

- Atencion al cliente en Taiwan: el adaptador garantiza respuestas en chino tradicional y un tono factual, adecuado para conversaciones multi-turno con contexto de hasta 16k tokens en el ejemplo de despliegue.
- Moderacion y resumen de debates politicos: util para generar resumenes que presenten las posiciones principales de un tema controvertido sin tomar partido, gracias a su objetivo explicito de neutralidad.
- Generacion de contenido editorial en zh-TW: redaccion de articulos o fichas que deben evitar caracteres simplificados y mantener un registro linguistico local.
- Educacion y divulgacion historica: respuestas que enumeran hechos verificables y distintas interpretaciones, utiles en materiales didacticos donde se requiere imparcialidad.
- Despliegue en hardware limitado: al partir de un modelo ternario de 27B, puede ejecutarse en configuraciones de GPU consumer o incluso CPU con llama.cpp (fork `prism`), lo que facilita prototipos locales.
- Evaluacion de tecnicas de adaptacion sobre pesos ternarios: sirve como referencia practica para equipos que quieran aplicar LoRA sobre modelos cuantizados de forma agresiva sin recuantizar.
- Localizacion de asistentes existentes: cargar el adaptador junto a otros LoRA (por ejemplo, mediante `--lora-scaled` con varios adaptadores) para ajustar el comportamiento linguistico de un asistente ya desplegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion del autor se limita a unas 5 peticiones revisadas manualmente y un split de validacion de 35 ejemplos, sin comparacion A/B formal ni metrica cuantificada de neutralidad politica. El unico dato de rendimiento reportado es la tasa de aceptacion de decodificacion especulativa (MTP): aproximadamente 72% con el adaptador activo frente a aproximadamente 80% sin el, en una unica prueba.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de pesos ternarios del modelo base de 27B, el requisito es muy inferior al de un modelo de 27B en FP16, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. El ejemplo de uso emplea `--n-gpu-layers 99`, lo que sugiere descarga completa en GPU cuando la memoria lo permite.
- GPU consumer: plausible por el formato ternario del modelo base, pero sin confirmacion en la informacion disponible.
- Opciones de despliegue: exclusivamente el fork `prism` de llama.cpp (build PrismML), con `llama-server`. No es compatible con llama.cpp estandar. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible, salvo la reduccion de aceptacion en decodificacion especulativa mencionada arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-zhTW-neutral-LoRA (este) | 27B (base) + LoRA r16 | no disponible (ejemplo 16k) | Apache 2.0 | Hugging Face, requiere fork `prism` | Adaptador de nicho para zh-TW y neutralidad |
| prism-ml/Ternary-Bonsai-2.5-27B (base) | 27B | no disponible | no disponible | Hugging Face | Modelo ternario sin el ajuste linguistico ni de tono |
| Adaptadores LoRA convencionales sobre modelos Qwen | variable | variable | variable | Hugging Face | Requieren llama.cpp estandar; no operan sobre pesos ternarios nativos |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no anade conocimiento: el modelo base sigue cometiendo errores factuales (fechas, nombres, lugares); verificar la informacion importante de forma independiente.
- Evaluacion muy limitada: unas 5 peticiones revisadas a mano y 35 ejemplos de validacion; sin benchmark de capacidad general ni metrica cuantificada de neutralidad.
- La definicion de neutralidad es subjetiva, basada en el criterio del autor y no en un estandar externo.
- Riesgo de sobreajuste: la perdida de validacion sube tras el paso 40; el checkpoint publicado corresponde al paso 40.
- Compatibilidad restringida: solo funciona con el fork `prism` de llama.cpp; no carga en llama.cpp estandar.
- Menor aceptacion de decodificacion especulativa (MTP) con el adaptador activo (aproximadamente 72% frente a 80%), medida en una unica prueba.
- El LoRA "Uncensored" de AtomicChat no se incluye ni se redistribuye; debe obtenerse por separado.
- Los datos de entrenamiento y el informe de entrenamiento no estan publicados, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse en su repositorio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/baihufox/Ternary-Bonsai-2.5-27B-zhTW-neutral-LoRA
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B
- Fork `prism` de llama.cpp (build PrismML): no disponible como enlace directo en la informacion proporcionada
- LoRA "Uncensored" de AtomicChat: no disponible como enlace directo en la informacion proporcionada
