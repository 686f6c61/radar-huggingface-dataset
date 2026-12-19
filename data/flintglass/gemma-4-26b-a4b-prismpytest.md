# flintglass/Gemma-4-26B-A4B-PrismPytest

## Resumen

Gemma-4-26B-A4B-PrismPytest es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it, un transformer MoE de 26.000 millones de parametros totales con 4.000 millones activos. El adaptador especializa al modelo en la generacion de tests unitarios de Python con pytest, verificados mediante ejecucion real contra implementaciones de referencia y mutantes con bugs inyectados. El problema que resuelve es la baja fiabilidad de los tests generados por LLMs: el modelo base produce codigo de test que a menudo no pasa contra la implementacion correcta o no detecta errores sutiles.

La relevancia del proyecto reside en su metodologia de evaluacion: cada test generado se ejecuta cuatro veces con pytest real (una contra la solucion verdadera y tres contra mutantes defectuosos), con temperatura 0.0 y sin feedback. Segun la model card, el adaptador eleva la tasa All-Pass@1 (pasar la referencia y matar los 3 mutantes) del 22,80% al 57,40%, y reduce la longitud media de salida un 44,2%, lo que abarata la inferencia. El adaptador se distribuye bajo licencia Apache-2.0 y el repo pesa 0,1 GB, lo que indica que solo contiene los pesos del LoRA y no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base google/gemma-4-26b-a4b-it) con adaptador LoRA PEFT |
| Parametros totales | 26B (modelo base); tamano del adaptador LoRA no disponible |
| Parametros activos | 4B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo PEFT; existe una variante GGUF Q4_K_M (15,64 GB) publicada en flintglass/Gemma-4-26B-A4B-PrismPytest-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26b-a4b-it, un modelo Mixture-of-Experts con 26B de parametros totales y 4B activos por token, lo que permite inferencia con coste computacional cercano a un modelo denso de 4B. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con la libreria PEFT, de modo que los pesos base permanecen congelados y solo se entrenan las matrices de bajo rango. El repositorio ocupa 0,1 GB, coherente con un adaptador y no con un modelo completo.

El entrenamiento se realizo exclusivamente sobre el dataset flintglass/PrismPytest-Hard-Corpus, con dominios no vistos reservados para el conjunto de test (hard_test) y seleccion de checkpoint basada solo en validacion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion metodologica destacable es la verificacion por ejecucion y mutacion: cada test generado se valida con pytest real contra la solucion correcta y contra tres mutantes con bugs, lo que convierte la recompensa o el criterio de seleccion en una senal objetiva de calidad funcional, no en una metrica de similitud textual.

## Capacidades

- Generacion de tests unitarios de Python con pytest, incluyendo casos de prueba que deben pasar contra la implementacion de referencia.
- Deteccion de bugs mediante tests que matan mutantes (mutation testing): el modelo genera aserciones capaces de fallar ante implementaciones defectuosas.
- Generacion de codigo Python en el ambito de testing; no se documentan capacidades generales de codigo fuera de este dominio.
- Razonamiento de un solo paso en modo 1-shot con temperatura 0.0, segun la evaluacion publicada; no se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidad multilingue limitada al ingles (language: en en la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Salida mas concisa que el modelo base: 770,5 tokens de media frente a 1381,4 del base en el benchmark hard_test.

## Casos de uso

- Generacion de tests en pipelines de CI/CD: el modelo produce archivos test_solution.py que se ejecutan automaticamente con pytest en cada pull request, y su tasa de 98,60% de pytest valido reduce los fallos por sintaxis o imports incorrectos.
- Aumento de cobertura en repositorios existentes: dado un modulo Python y su implementacion, el modelo genera tests que matan mutantes, lo que ayuda a detectar ramas y condiciones no cubiertas por la suite actual.
- Revision de codigo asistida: integrado en un bot de revision, el modelo propone tests para funciones nuevas y senala casos limite que el autor no cubrio, con la ventaja de que los tests propuestos se validan ejecutandolos antes de comentar.
- Migracion y refactorizacion: al refactorizar un modulo, el modelo regenera tests que verifican el comportamiento equivalente contra la implementacion antigua y la nueva, usando la ejecucion contra mutantes como criterio de fidelidad.
- Formacion y documentacion tecnica: el modelo genera ejemplos de tests bien estructurados para documentar el comportamiento esperado de una API, con salidas mas cortas (770 tokens de media) que facilitan su lectura.
- Evaluacion de calidad de codigo generado: el propio enfoque de mutacion puede reutilizarse para medir la calidad de tests escritos por otros modelos o por humanos, ejecutando los tests generados contra mutantes del codigo objetivo.
- Despliegue local en entornos con recursos limitados: la variante GGUF Q4_K_M de 15,64 GB permite ejecutar el especialista en estaciones de trabajo con una sola GPU consumer de 24 GB o en CPU con llama.cpp, sin depender de APIs externas.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el benchmark hard_test (n = 500 modulos, 2000 ejecuciones reales de pytest, temperatura 0.0, 1-shot, sin feedback):

| Modelo | All-Pass@1 (Ref + 3/3 mutantes) | Pasa referencia | Tasa de mutantes matados | pytest valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismPytest (26B MoE / 4B activos, GGUF Q4_K_M 15,64 GB) | 57,40% | 75,20% | 68,73% | 98,60% | 770,5 |
| Base google/gemma-4-26b-a4b-it | 22,80% | 26,20% | 25,00% | 52,40% | 1381,4 |
| Gemma-4-31B-IT (zero-shot frontier) | 67,20% | 72,60% | 70,80% | 97,40% | 1335,3 |
| Qwen3.8-27B (zero-shot frontier) | 43,80% | 47,60% | 46,33% | 92,40% | 2711,6 |
| Qwen3.6-35B-A3B (zero-shot frontier) | 29,80% | 32,20% | 31,33% | 82,40% | 3121,3 |
| GPT-OSS-120B (zero-shot frontier) | 27,00% | 32,40% | 30,60% | 94,60% | 1129,8 |
| DeepSeek-V3.2 (zero-shot frontier) | 19,80% | 21,40% | 20,87% | 97,20% | 2177,8 |

Mejora respecto al modelo base: +34,60 puntos en All-Pass@1, +49,00 puntos en tasa de paso de la referencia, +43,73 puntos en tasa de mutantes matados y -44,2% en tokens de salida. El modelo de 31B denso supera al adaptador en All-Pass@1 (67,20% frente a 57,40%), pero el adaptador lo hace con 4B de parametros activos y menos de la mitad de tokens generados.

## Requisitos de hardware

- Inferencia con el adaptador PEFT: requiere cargar el modelo base google/gemma-4-26b-a4b-it (26B totales, 4B activos) mas los pesos LoRA; la VRAM necesaria depende de la precision y cuantizacion del base, no disponible en la model card.
- Variante GGUF Q4_K_M: 15,64 GB de pesos, segun la model card; cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) y en configuraciones de 16 GB con offload parcial.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del GGUF, A100 40/80 GB, H100 y RTX 4090 son opciones razonables, pero no estan confirmadas por el autor.
- Despliegue: la model card menciona Ollama, llama.cpp y LM Studio para la variante GGUF; para el adaptador PEFT se usa la libreria peft sobre el base, sin que se documenten vLLM o TGI.
- Latencia y throughput: no disponibles; solo se conoce la reduccion de tokens de salida (-44,2%), que reduce el coste de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismPytest | 26B MoE / 4B activos + LoRA | no disponible | 57,40% | apache-2.0 | Hugging Face (PEFT y GGUF) |
| Gemma-4-26B-A4B base | 26B MoE / 4B activos | no disponible | 22,80% | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B denso (segun la model card) | no disponible | 67,20% | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B (segun la model card) | no disponible | 43,80% | no disponible en la informacion | Hugging Face |

La comparativa se limita al benchmark de la model card; no hay datos de contexto, licencia de los modelos de referencia ni resultados en otras tareas.

## Limitaciones y advertencias

- Dominio estrecho: el adaptador esta especializado en generacion de tests pytest en Python; no se garantiza su comportamiento en otras tareas de codigo o lenguaje natural.
- Idioma: solo ingles (language: en); el rendimiento en castellano u otros idiomas no esta documentado.
- Distribucion sintetica: la model card advierte de que, aunque hard_test cubre dominios no vistos y mutantes ocultos, conviene validar el modelo en repositorios multiarchivo y pipelines de CI propios.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; los tests generados pueden ser sintacticamente validos pero no cubrir el comportamiento real, por lo que la ejecucion con pytest sigue siendo necesaria.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base google/gemma-4-26b-a4b-it, no detallada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan longitudes de contexto, cuantizaciones del adaptador ni requisitos de hardware oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPytest
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPytest-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
