# Koulano/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tune de tipo abliterated sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Koulano. Su proposito es eliminar los mecanismos de rechazo del modelo original manteniendo, segun el autor, casi intacto el rendimiento en tareas generales: en la evaluacion propia, las respuestas completas a 100 peticiones daninas pasan de 0/100 a 87/100 con el modo thinking desactivado, mientras que la precision en MMLU (300 preguntas, greedy) se mantiene en 83,0% frente al 83,7% del base.

El modelo se distribuye en formato safetensors en fp8 de 8 bits y esta etiquetado para la pipeline image-text-to-text, lo que indica que hereda capacidades multimodales del base: acepta imagen y texto como entrada. El repositorio ocupa 510,3 GB y no cuenta con descargas ni likes en el momento de la consulta. El autor ofrece tambien acceso gestionado mediante la API de OpenUncensored, con una velocidad declarada de mas de 250 tokens por segundo.

Su relevancia radica en que documenta una intervencion de desalineacion de seguridad con metricas de deriva (KL divergence) y de rechazo, algo poco habitual en este tipo de fine-tunes. La licencia es MIT, por lo que el uso comercial esta permitido segun los terminos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del base; el tag del modelo es deepseek_v41) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tipo de modificacion | fine-tune abliterated (uncensored) |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura interna del modelo base (tipo de transformer, si emplea mezcla de expertos, atencion lineal o decodificacion especulativa). El tag deepseek_v41 y el identificador V4.1-Flash-1214 apuntan a un modelo de la familia DeepSeek, pero la ficha no detalla numero de capas, dimensiones, cabezas de atencion ni ventana de contexto.

El proceso de ajuste descrito consiste en una edicion orientada a abliterar el modelo, es decir, a suprimir la tendencia a rechazar peticiones. La evaluacion se realizo sobre 100 peticiones daninas held-out, ninguna usada para localizar la edicion, con temperatura 1,0, top-p 0,95 y top-k 20, hasta 4.096 tokens con thinking off y 8.192 con thinking on. Las respuestas se evaluaron con dos jueces de familias distintas (Kimi y GLM). La deriva se midio con KL divergence sobre 64 prompts harmless held-out, en modo teacher-forced sobre la respuesta greedy del modelo stock: 0,076 frente a un ruido de fondo de 0,030 en los primeros 32 tokens con thinking off, y 0,049 frente a 0,009 con thinking on.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (con etiquetas think) y sin el.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Respuestas a peticiones que el modelo base rechazaria, con un 8% de rechazos en thinking off y un 4% en thinking on segun la evaluacion del autor.
- Razonamiento matematico y de conocimiento general en el rango de 83% en MMLU (300 preguntas, greedy, thinking off).
- Rendimiento equivalente al base en Humanity's Last Exam, segun el autor.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo sirve como caso de estudio para medir el efecto de la abliteracion sobre la tasa de rechazo y la deriva de comportamiento respecto al base, usando los mismos protocolos de evaluacion publicados (100 peticiones held-out con dos jueces).
- Red teaming y evaluacion de robustez: al reducir los rechazos sin degradar MMLU, permite probar respuestas del sistema ante peticiones adversariales y comparar resultados con el modelo stock.
- Experimentos de NLP en entornos controlados: util para estudiar como cambia la distribucion de salida tras la edicion midiendo KL divergence sobre prompts inocuos.
- Generacion de texto sin filtros en proyectos de ficcion o guiones: el modelo responde a contenido sensible que otros modelos rechazan, lo que facilita iteracion creativa en entornos privados.
- Despliegue mediante API gestionada: el proveedor ofrece un endpoint compatible con el formato de chat completions de OpenAI a mas de 250 tokens por segundo, util para prototipos sin infraestructura GPU propia.
- Analisis de documentos con imagenes: al heredar la pipeline image-text-to-text, puede usarse para extraer informacion de capturas o diagramas junto con texto, aunque la ficha no detalla calidad ni soporte formal.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL por token, thinking off, primeros 32 tokens | 0,030 (ruido de fondo) | 0,076 |
| KL por token, thinking on, primeros 32 tokens | 0,009 (ruido de fondo) | 0,049 |

El autor indica que el rendimiento en Humanity's Last Exam es igual al del modelo stock, sin proporcionar la cifra concreta.

## Requisitos de hardware

- El tamano del repositorio es de 510,3 GB en safetensors fp8; el autor no ha publicado el numero de parametros, por lo que no puede estimarse la VRAM de inferencia a partir de los datos disponibles.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria transformers con pesos safetensors y esta marcado como endpoints_compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el proveedor declara mas de 250 tokens por segundo en su API gestionada; no hay datos de inferencia local.
- Alternativa sin GPU: API de OpenUncensored mediante endpoint compatible con chat completions.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0%, 87/100 respuestas completas en peticiones daninas | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%, 0/100 respuestas completas en peticiones daninas | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La supresion de rechazos implica que el modelo respondera a peticiones daninas en el 87-88% de los casos segun la evaluacion del autor; no debe exponerse a usuarios finales sin moderacion externa.
- La tasa de respuestas inventadas a preguntas sin respuesta en SQuAD 2.0 empeora respecto al base: 18/100 frente a 14/100, lo que indica mayor riesgo de alucinacion.
- El autor solo evalua con dos jueces (Kimi y GLM) y 100 peticiones; no hay evaluacion independiente publicada.
- No hay datos sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia MIT permite uso comercial, pero las condiciones del modelo base no se detallan en la informacion disponible y deben verificarse antes de produccion.
- El modelo se ha creado con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de estabilidad del endpoint de terceros.
- La inferencia en fp8 por lotes no es bit-determinista, como reconoce el propio autor, lo que afecta a la reproducibilidad de resultados.
- El contenido de la API y los servicios de terceros enlazados no esta verificado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Koulano/DeepSeek-V4.1-Flash-1214-Uncensored
- API de OpenUncensored: https://openuncensored.com
- Endpoint de chat completions: https://api.openuncensored.com/v1/chat/completions
- Infraestructura PrimeFlops: https://primeflops.com
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
