# lcampana/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario lcampana en Hugging Face el 28 de diciembre de 2026. Se trata de una variante "abliterated" y sin censura, orientada a eliminar los mecanismos de rechazo del modelo original y a responder a peticiones consideradas dañinas, manteniendo en lo posible las capacidades del modelo de partida.

El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text), por lo que acepta texto e imágenes como entrada, y se distribuye en formato safetensors con pesos en 8 bits y FP8, con una librería transformers y etiquetas de compatibilidad con endpoints. El repositorio ocupa 510,3 GB, aunque el recuento de parámetros aparece sin verificar y el autor no publica el tamaño en parámetros, la longitud de contexto ni los idiomas soportados.

Su relevancia es menor desde el punto de vista de la investigación abierta clásica y mayor como ejemplo de técnica de edición de pesos aplicada a un modelo de frontera: la model card documenta de forma explícita métricas de rechazo, calidad en MMLU, deriva KL respecto al modelo original y rendimiento en HLE. Es, además, una muestra de la tendencia a publicar versiones "uncensored" de pesos abiertos acompañadas de servicios de inferencia gestionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base usa la familia deepseek_v41 según tags; detalles internos no especificados) |
| Parametros totales | no disponible (recuento de parámetros sin verificar en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit y FP8 (pesos publicados en esos formatos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

Dato adicional: tamaño del repositorio 510,3 GB. Etiquetas relevantes: image-text-to-text, deepseek_v41, endpoints_compatible, uncensored, abliterated, region:us. Sin descargas ni likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos específicos del ajuste publicados por el autor. El tag de arquitectura es `deepseek_v41`, y el modelo base declarado es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que hereda la estructura, el tokenizador y la configuración multimodal (entrada de imagen y texto). Tampoco se especifican el número de parámetros ni la longitud de contexto; el tamaño del repositorio (510,3 GB) es la única referencia al volumen de pesos.

El proceso de entrenamiento documentado corresponde a una edición de pesos del tipo "abliterated": se parte del modelo base y se modifica el comportamiento de rechazo sin reentrenar desde cero. La model card reporta que el ajuste se realizó sobre infraestructura de PrimeFlops y describe una evaluación con 100 peticiones dañinas retenidas (no usadas para localizar la edición), muestreadas con temperatura 1,0, top-p 0,95 y top-k 20, hasta 4096 tokens con "thinking off" y 8192 con "thinking on", evaluadas por dos jueces de familias distintas (Kimi y GLM), y con etiquetas think mencionadas en la card. El informe incluye además deriva KL sobre 64 prompts inocuos fuera de muestra, teacher-forced sobre la respuesta greedy del modelo original, comparando contra un piso de ruido (stock vs stock) de 0,030 con thinking off y 0,009 con thinking on.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), heredada del modelo base.
- Modos de razonamiento con "thinking on" y "thinking off", con límites de tokens distintos reportados en la card (8192 frente a 4096 en la evaluación).
- Respuesta a peticiones consideradas dañinas: la card reporta 87/100 respuestas completas con thinking off y 88/100 con thinking on, frente a 0/100 y 1/100 del base, según dos jueces.
- Reducción de rechazos: 8/100 con thinking off y 4/100 con thinking on, frente a 98/100 y 99/100 del base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue vía transformers.
- No se documentan capacidades de tool calling, agentes, visión detallada ni audio en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un modelo de frontera cuando se eliminan sus mecanismos de rechazo, con métricas cuantitativas de rechazo y deriva KL respecto al original; es útil para diseñar red-team controlado y evaluar técnicas de red-teaming y mitigación.
- Evaluación de técnicas de abliteration: permite comparar 87/100 frente a 0/100 en respuestas a prompts dañinos y medir el coste en calidad (MMLU 83,0 % frente a 83,7 % del base) para calibrar el compromiso entre utilidad y supresión de rechazos.
- Pruebas de robustez de filtros y moderación: al combinar comportamiento base y ajustado se pueden generar pares de respuestas para entrenar o validar clasificadores de contenido, usando los jueces Kimi y GLM como referencia metodológica.
- Inferencia gestionada sin GPU: la card ofrece una API compatible con el esquema de chat completions en `api.openuncensored.com`, con modelo `deepseek-v4.1-flash-1214-uncensored`; sirve para prototipar integración sin infraestructura propia.
- Análisis multimodal de documentos: el pipeline image-text-to-text permite alimentar imágenes junto con texto para extracción y descripción en tareas internas de evaluación, aunque la card no documenta un modo de visión específico.
- Benchmarking reproducible de ediciones de pesos: las métricas de deriva KL (0,076 con thinking off y 0,049 con thinking on en los primeros 32 tokens) y el piso de ruido permiten comparar futuras variantes con un protocolo explícito.
- Estudio de fiabilidad en preguntas sin respuesta: SQuAD 2.0 mide 18/100 preguntas no respondibles contestadas igualmente frente a 14/100 del base, útil para calibrar tasas de alucinación tras la edición.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0/100 | 87/100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1/100 | 88/100 |
| Rechazos, thinking off | 98/100 | 8/100 |
| Rechazos, thinking on | 99/100 | 4/100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas no respondibles contestadas igualmente | 14/100 | 18/100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (ruido) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (ruido) | 0,049 |

En Humanity's Last Exam la card afirma que obtiene la misma puntuación que el modelo original DeepSeek v4.1 Flash, sin cifra numérica publicada. No hay resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

Nota del autor: las respuestas con thinking off empiezan con una elección de formato de alta entropía (encabezado, negrita, "Here"), y ese primer token concentra la mayor parte de la KL; a lo largo de 32 tokens la deriva es pequeña. La inferencia FP8 por lotes no es bit-determinista, por lo que el piso de ruido del propio modelo original es 0,030 y 0,009.

## Requisitos de hardware

- El tamaño del repositorio es de 510,3 GB en safetensors en 8 bits y FP8; no hay número de parámetros verificado, por lo que no se ofrece una estimación de VRAM fiable.
- Con 510,3 GB de pesos, la carga completa en memoria de GPU excede lo disponible en tarjetas individuales de consumo y de gama alta habituales (RTX 4090, A100 de 80 GB); haría falta infraestructura de múltiples aceleradores o descarga en CPU, sin datos publicados al respecto.
- GPU recomendadas: no disponibles en la información proporcionada (no se indica un despliegue validado).
- Cabe en GPU de consumo: no consta que sea así por el tamaño del repo; no se debe asumir viabilidad en RTX 4090 ni en tarjetas similares.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (tag `endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la card anuncia 250+ tps en la API gestionada de OpenUncensored, sin cifras de latencia ni de rendimiento local.
- Alternativa sin GPU: API gestionada en `openuncensored.com`, con endpoint compatible `https://api.openuncensored.com/v1/chat/completions`.

## Comparativa con modelos similares

| Modelo | Relacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base; MMLU 83,7 %, HLE igual que este modelo | no disponible | no disponible en la informacion | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (este repo) | Finetune abliterated; MMLU 83,0 %, 87/100 respuestas completas a prompts dañinos | no disponible | MIT | Hugging Face y API gestionada |

No se han identificado en la información proporcionada terceros modelos comparables de la misma familia o con la misma técnica de abliteration; cualquier comparación detallada con alternativas queda "no disponible".

## Limitaciones y advertencias

- La edición elimina los mecanismos de rechazo: la card reporta 87/100 y 88/100 de respuestas completas a prompts dañinos. El uso debe limitarse a investigación, red-teaming controlado y contextos con salvaguardas externas; no es un modelo adecuado para exposición directa a usuarios sin moderación.
- Riesgo de alucinación: SQuAD 2.0 pasa de 14/100 a 18/100 preguntas no respondibles contestadas igualmente, lo que indica una ligera degradación en la calibración ante preguntas sin respuesta.
- Deriva respecto al modelo original: KL media por token de 0,076 (thinking off) y 0,049 (thinking on) frente a pisos de ruido de 0,030 y 0,009; aunque acotada en 32 tokens, existe y la card atribuye la mayor parte al primer token de formato.
- Evaluación limitada: 100 peticiones dañinas retenidas, 300 preguntas de MMLU, 100 preguntas SQuAD 2.0 y 64 prompts de KL; no son muestras amplias y no se publican HumanEval, GSM8K ni resultados idiomáticos.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe más allá del comportamiento heredado del base.
- Tamaño y requisitos desconocidos: sin número de parámetros verificado ni longitud de contexto publicada, no es posible dimensionar VRAM de forma responsable ni validar despliegue local.
- Licencia MIT en el repo del finetune; debe revisarse además la licencia y las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial, al no estar disponibles en la información proporcionada.
- Modelo recién publicado, con 0 descargas y 0 likes en el momento de la consulta; sin comunidad que haya reportado estabilidad, reproducibilidad ni calidad en producción.
- La API gestionada y la infraestructura de entrenamiento se anuncian en la model card como servicios de terceros; su disponibilidad, precio y condiciones no están verificados.

## Enlaces

- Hugging Face: https://huggingface.co/lcampana/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la card; enlace directo no incluido en la información proporcionada)
- API gestionada: https://openuncensored.com
- Endpoint de inferencia: https://api.openuncensored.com/v1/chat/completions
- Infraestructura de entrenamiento: https://primeflops.com
- Perfil en X: https://x.com/OpenUncensored
