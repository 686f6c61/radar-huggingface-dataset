# flintglass/GPT-OSS-20B-PrismTest-GGUF

## Resumen

GPT-OSS-20B-PrismTest-GGUF es la distribucion en formato GGUF del modelo GPT-OSS-20B-PrismTest, un ajuste fino supervisado (LoRA fusionado) sobre el modelo abierto `openai/gpt-oss-20b`, publicado por Flintglass Labs. El modelo esta especializado en la generacion automatica de tests unitarios orientados a casos limite (edge cases) y a la deteccion de mutantes, es decir, tests que fallan cuando se introduce un defecto artificial en el codigo. El repositorio contiene unicamente los pesos cuantizados para su uso local con llama.cpp, Ollama, LM Studio, Cline y Continue.

El modelo base es un transformer de 20.914.757.184 parametros (aproximadamente 20,9 mil millones) con licencia Apache-2.0. El ajuste se ha entrenado sobre el corpus propio `flintglass/PrismTest-Hard-Corpus` y se evalua con el benchmark `PrismTest-Hard` (500 modulos y 2000 mutantes ocultos), donde el modelo ajustado en BF16 alcanza una tasa de deteccion de mutantes limpia del 58,30 % frente al 20,90 % del modelo base sin ajustar.

La relevancia del lanzamiento reside en su enfoque practico: no se limita a generar tests que compilen o pasen, sino que optimiza la capacidad de los tests para detectar defectos reales (mutation kill rate), reduciendo ademas la longitud media de los tests generados de 52,4 a 22,0 lineas y el consumo de tokens en un 74,8 %. Esto lo hace interesante para pipelines de integracion continua que necesiten tests de regresion compactos y efectivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `openai/gpt-oss-20b`; ajuste LoRA fusionado) |
| Parametros totales | 20.914.757.184 (aprox. 20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (14,72 GB), Q5_K_M (15,73 GB), Q8_0 (20,73 GB); BF16 en el modelo base |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer de aproximadamente 20,9 mil millones de parametros, y se ha especializado mediante un ajuste fino con LoRA que posteriormente se fusiona con los pesos base, dando lugar al modelo `flintglass/GPT-OSS-20B-PrismTest` en BF16. Sobre esa version fusionada se generan las cuantizaciones GGUF publicadas en este repositorio (Q4_K_M, Q5_K_M y Q8_0). La model card no detalla la composicion exacta del dataset de entrenamiento mas alla de referenciar `flintglass/PrismTest-Hard-Corpus`, ni especifica el numero de tokens utilizados, la presencia de RLHF o DPO, o innovaciones de decodificacion.

El objetivo del entrenamiento es claro: mejorar la generacion de tests unitarios que detecten mutaciones (defectos introducidos artificialmente) en el codigo, reduciendo a la vez la verbosidad. Segun la evaluacion publicada, el ajuste incrementa la tasa de deteccion de mutantes limpia en 37,40 puntos porcentuales y reduce el numero medio de tokens generados un 74,8 % respecto al modelo base sin ajustar. No se dispone de informacion sobre la estrategia de evaluacion de los GGUF mas alla de una prueba de humo con `llama-cli`.

## Capacidades

- Generacion de tests unitarios orientados a casos limite (edge cases) en el lenguaje del codigo de entrada.
- Generacion de tests con alta capacidad de deteccion de mutantes (mutation kill rate), es decir, tests que fallan ante defectos introducidos.
- Generacion de tests compactos: media de 22,0 lineas y 192,3 tokens por test en la evaluacion BF16.
- Integracion como agente de codificacion en herramientas como Cline, Continue y LM Studio.
- Ejecucion local mediante llama.cpp y Ollama.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Vision o audio: no disponible.

## Casos de uso

- Generacion de tests de regresion en CI/CD: el modelo puede producir tests compactos (unas 22 lineas de media) que se integren en pipelines de integracion continua para detectar regresiones en cada commit, reduciendo el coste de tokens frente al modelo base.
- Mejora de cobertura basada en mutacion: en equipos que aplican mutation testing (por ejemplo, con herramientas tipo Stryker o PIT), el modelo genera tests dirigidos especificamente a matar mutantes, lo que eleva la calidad de la suite mas alla de la simple cobertura de lineas.
- Asistencia a desarrolladores en el IDE: mediante Cline o Continue, el modelo sugiere tests unitarios para el codigo que el desarrollador esta escribiendo, con foco en casos limite que suelen pasarse por alto.
- Auditoria de codigo heredado: dado un modulo sin tests, el modelo puede generar una suite inicial de casos limite que sirva como red de seguridad antes de refactorizar.
- Evaluacion de calidad de codigo en revisiones: el modelo puede proponer tests que expongan comportamientos no documentados o ramas no cubiertas, ayudando en la revision de pull requests.
- Despliegue local en entornos con restricciones de privacidad: al ejecutarse con llama.cpp u Ollama sobre pesos GGUF, el codigo no sale de la maquina, lo que lo hace adecuado para repositorios propietarios o regulados.
- Prototipado rapido de suites de test en proyectos nuevos: el modelo genera una base de tests compacta que el equipo puede revisar y ampliar, ahorrando tiempo inicial.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre `PrismTest-Hard` (n = 500 modulos, 2000 mutantes ocultos, evaluacion en BF16):

| Modelo | Clean mutation kill rate | All-4 kill@1 | Clean pass rate | Lineas medias por test | Tokens medios |
|---|---:|---:|---:|---:|---:|
| GPT-OSS-20B-PrismTest (BF16) | 58,30 % (+37,40 pts) | 43,80 % | 65,60 % | 22,0 | 192,3 (-74,8 %) |
| openai/gpt-oss-20b (base sin ajustar) | 20,90 % | 18,60 % | 21,80 % | 52,4 | 762,7 |

Nota: las metricas se midieron sobre el modelo BF16 fusionado; las cuantizaciones GGUF solo se probaron con una prueba de humo mediante `llama-cli`, por lo que no hay datos de rendimiento especificos para Q4_K_M, Q5_K_M o Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB para Q4_K_M, 16-17 GB para Q5_K_M y 21-22 GB para Q8_0, considerando pesos mas overhead de contexto y cache KV.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion; RTX 4090 (24 GB) para Q8_0 y cuantizaciones menores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q8_0; en RTX 3090 (24 GB) igualmente; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) con Q4_K_M o Q5_K_M. En GPUs de 12 GB no cabe en su totalidad y requeriria offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Cline y Continue segun la model card.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismTest (este) | 20,9 B | no disponible | Tests unitarios / mutation testing | Apache-2.0 | GGUF en HF |
| openai/gpt-oss-20b (base) | 20,9 B | no disponible | Proposito general | Apache-2.0 (segun modelo base) | HF |
| Alternativas especializadas en generacion de tests | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion proporcionada es contra el modelo base `openai/gpt-oss-20b`, sobre el que el ajuste mejora el kill rate de mutantes en 37,40 puntos y reduce los tokens generados un 74,8 %. No se dispone de datos de otros modelos especializados en generacion de tests para una comparativa adicional.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles, lo que limita su uso con codigo, comentarios o documentacion en castellano u otros idiomas.
- No se han publicado datos de rendimiento para las cuantizaciones GGUF; solo existe una prueba de humo con `llama-cli`, por lo que el rendimiento real en Q4_K_M o Q5_K_M puede diferir del BF16 evaluado.
- La evaluacion se limita al benchmark propio `PrismTest-Hard` y al corpus `PrismTest-Hard-Corpus`; no hay evidencia de generalizacion a otros lenguajes, frameworks o dominios.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir tests que compilen pero no verifiquen el comportamiento correcto, o que asuman APIs inexistentes; se requiere revision humana.
- Sesgos: no se documentan sesgos especificos, pero al derivar de un modelo base de proposito general puede heredar sesgos de este.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `openai/gpt-oss-20b` para el uso combinado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un lanzamiento muy reciente y poco validado por la comunidad.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar su uso con modulos de codigo extensos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismTest-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/GPT-OSS-20B-PrismTest
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
