# mradermacher/IteraCoder-35B-A3B-Adaptive-i1-GGUF

## Resumen

IteraCoder-35B-A3B-Adaptive-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base IteraCoder-35B-A3B-Adaptive, publicado por IteraCompute. El modelo base emplea una arquitectura MoE (Mixture of Experts) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica la nomenclatura "A3B" del identificador. Esta orientado a tareas de codigo y conversacion, tal como reflejan los tags "conversational" y el nombre "IteraCoder".

El repositorio ofrece cuantizaciones con metodo imatrix y weighted (generadas con llama.cpp), cubriendo un rango amplio de precisiones: desde IQ1_S e IQ1_M hasta Q6_K. Esto permite ejecutar el modelo en hardware muy diverso, desde GPUs de consumo con VRAM limitada hasta servidores con aceleradores profesionales. El tamano total del repositorio es de 49,9 GB, lo que refleja la suma de todos los ficheros de cuantizacion disponibles.

La relevancia de esta ficha radica en que facilita el despliegue local de un modelo MoE de 35B con solo ~3B de parametros activos, lo que reduce drasticamente el coste computacional por token en comparacion con un modelo denso del mismo tamano. No obstante, la informacion publicada sobre el modelo base es muy limitada: no se especifican licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun nomenclatura A3B; arquitectura interna no disponible |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | ~3B (inferido de "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base IteraCoder-35B-A3B-Adaptive presenta una arquitectura de mezcla de expertos (MoE) con 35,5 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, segun la convencion de nombres "35B-A3B". Al tratarse de un modelo MoE, solo una fraccion de los parametros se activa en cada paso de inferencia, lo que reduce el coste computacional y la latencia respecto a un modelo denso de 35B. No se dispone de informacion detallada sobre el numero de expertos, la estrategia de enrutamiento, la dimension de los embeddings ni la profundidad de la red.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El calificativo "Adaptive" en el nombre sugiere alguna forma de adaptacion dinamica, pero no se especifica en que consiste. Las cuantizaciones de este repositorio han sido generadas con llama.cpp usando metodos imatrix y weighted, lo que preserva mejor la calidad en precisiones bajas (especialmente en rangos IQ1 a IQ3).

## Capacidades

- Generacion de texto y conversacion multi-turno (tag "conversational").
- Generacion y asistencia en codigo (inferido del nombre "IteraCoder"; no confirmado con benchmarks).
- Razonamiento y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere integracion con APIs de inferencia tipo OpenAI.

## Casos de uso

- Despliegue local de asistente de codigo en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en una GPU de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) y ofrecer autocompletado y explicacion de codigo sin depender de la nube.
- Servidor de inferencia en produccion con vLLM o llama.cpp: la naturaleza MoE con ~3B activos reduce el coste por token, permitiendo atender peticiones concurrentes en una sola GPU profesional (A100 40GB o H100) con cuantizaciones Q6_K o Q5_K_M.
- Evaluacion en entornos con VRAM muy limitada: las cuantizaciones IQ1_S, IQ1_M o IQ2_XXS permiten cargar el modelo en GPUs de 8-12 GB, utiles para prototipado y pruebas de concepto aunque con perdida de calidad.
- Integracion en pipelines de CI/CD para revision de codigo: el formato GGUF es compatible con llama.cpp y Ollama, lo que facilita su inclusion en scripts automatizados de analisis estatico o generacion de tests.
- Chat conversacional en aplicaciones de escritorio: el tag "conversational" y la compatibilidad con endpoints permiten integrar el modelo en clientes tipo chat local (por ejemplo, mediante Ollama) para asistencia tecnica.
- Experimentacion en investigacion sobre cuantizacion: el repositorio ofrece 24 variantes de cuantizacion del mismo modelo, lo que permite comparar el impacto de IQ1-IQ4 frente a Q4-Q6 en tareas de codigo y conversacion.
- Prototipado de agentes con razonamiento multi-paso: aunque no se confirma soporte explicito de tool calling, el modelo puede usarse como nucleo generador en bucles de agente si se implementa el parseo de acciones en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y ~35,5B parametros totales):
  - IQ1_S / IQ1_M: aproximadamente 8-11 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 11-14 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: aproximadamente 14-17 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 16-19 GB.
  - IQ4_XS / small-IQ4_NL / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: aproximadamente 20-24 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 24-28 GB.
  - Q6_K: aproximadamente 28-32 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40GB o H100 para Q5_K_M y Q6_K; GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) solo para cuantizaciones IQ1-IQ2.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones hasta Q4_K_M; en GPUs de 12 GB solo con IQ1-IQ2.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF), text-generation-inference (TGI) con conversion previa, y endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCoder-35B-A3B-Adaptive (este) | 35,5B | ~3B | no disponible | no disponible | GGUF |
| Qwen2.5-Coder-32B | 32B | 32B (denso) | 128K | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | 15,7B | ~2,4B | 128K | MIT (codigo) | safetensors, GGUF |

La comparativa es aproximada: no hay datos de benchmarks del modelo IteraCoder que permitan medir su rendimiento frente a estas alternativas. La ventaja estructural del modelo es su relacion parametros activos/totales (~3B/35,5B), similar a la de DeepSeek-Coder-V2-Lite, lo que sugiere un coste de inferencia bajo. La desventaja principal es la ausencia de informacion sobre licencia, contexto y calidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base (IteraCompute/IteraCoder-35B-A3B-Adaptive) antes de usarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no disponible: no se conoce la ventana maxima, lo que limita el diseno de aplicaciones que requieran contexto largo.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion.
- Las cuantizaciones IQ1 e IQ2 introducen perdida de calidad significativa; no se recomiendan para tareas de codigo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre sesgos del modelo base.
- La nomenclatura "A3B" sugiere ~3B activos, pero no esta confirmada en la model card; el rendimiento real puede variar.
- El tag "endpoints_compatible" sugiere compatibilidad con APIs, pero no se detalla el esquema exacto de integracion.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/IteraCoder-35B-A3B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive
