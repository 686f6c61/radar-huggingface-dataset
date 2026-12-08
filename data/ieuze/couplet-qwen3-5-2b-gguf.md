# ieuze/couplet-qwen3.5-2b-gguf

## Resumen

couplet-qwen3.5-2b-gguf es un modelo especializado en la generacion de pareados chinos (couplets o duilian), es decir, la composicion de un verso inferior que responda formal y semanticamente a un verso superior dado. Lo desarrolla el usuario ieuze partiendo del tronco de texto puro de Qwen/Qwen3.5-2B-Base (arquitectura Qwen3_5ForCausalLM, 1.881.825.088 parametros, con el codificador visual eliminado) y lo publica unicamente en formato GGUF cuantizado con calibracion imatrix, pensado para llama.cpp.

El modelo resuelve un problema muy concreto y de nicho: la generacion de pareados con sujecion a reglas metricas y de tono (nivel tonal, paralelismo, estructura silabica). Para ello aplica un postentrenamiento en dos etapas sobre el dataset wb14123/couplet: primero un SFT con LoRA de rango 64 y despues un GRPO con reglas de metrica verificables como recompensa. El resultado es un modelo de apenas 1,88 mil millones de parametros que, segun la model card, alcanza un 96,5 % de cumplimiento estricto en estilo antiguo y un 56,0 % en estilo moderno sobre el conjunto de evaluacion del autor.

Es relevante por su enfoque de ingenieria: demuestra que un modelo pequeno, ajustado con RL verificable sobre un dominio estrecho y exportado en Q4_K_M de 1,19 GiB, puede ejecutarse en CPU de 2 vCPU con 56,5 t/s de prefill y 17,1 t/s de generacion, lo que lo hace desplegable en entornos sin GPU. Su alcance es, no obstante, exclusivamente el chino y la tarea de pareados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), tronco de texto puro sin codificador visual |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix Q4_K_M (1,19 GiB) y Q8_0 (1,90 GiB) |
| Idiomas soportados | chino (zh) |
| Licencia | AGPL-3.0 (heredada del dataset wb14123/couplet); el modelo base Qwen/Qwen3.5-2B-Base es Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte del tronco de texto de Qwen/Qwen3.5-2B-Base, un transformer decoder-only de 1,88 B de parametros al que se le ha retirado el codificador visual, conservando solo la parte de modelado de lenguaje. Sobre esa base se aplica un postentrenamiento en dos fases descrito en la model card: una primera etapa de SFT con LoRA de rango 64 sobre el dataset wb14123/couplet, y una segunda etapa de GRPO en la que la recompensa se define mediante reglas de metrica verificables (cumplimiento de las restricciones formales del pareado chino).

La innovacion tecnica destacable es precisamente ese uso de RL con recompensa programatica y verificable en lugar de preferencias humanas, lo que permite optimizar directamente el cumplimiento de reglas objetivas de tonalidad y estructura. Los pesos se exportan como GGUF calibrados con imatrix, lo que mejora la calidad de la cuantizacion Q4_K_M para su ejecucion en CPU. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles de la funcion de recompensa.

## Capacidades

- Generacion de pareados chinos: dado un verso superior, produce el verso inferior correspondiente.
- Sujecion a reglas metricas: optimizado para cumplir restricciones de estructura, tonalidad y paralelismo del pareado clasico.
- Dos registros estilisticos: estilo antiguo (gu feng) y estilo moderno, con rendimientos distintos segun la model card.
- Generacion determinista: disenado para inferencia con temperature=0.0 y repeat_penalty=1.0.
- Ejecucion en CPU: formato GGUF optimizado para llama.cpp, sin necesidad de GPU.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue: limitada al chino.

## Casos de uso

- Generacion asistida de pareados para calendario y festividades: el modelo produce el verso inferior a partir del superior, con el formato de prompt documentado y parada en salto de linea, adecuado para generar contenido de Ano Nuevo chino o bodas.
- Herramienta educativa de poesia clasica: permite a estudiantes proponer un verso superior y obtener un candidato que respeta las reglas metricas, sirviendo como ejercicio guiado de composicion.
- Generacion masiva de contenido cultural: al ejecutarse en 2 vCPU con 17,1 t/s de generacion, puede procesar lotes de pareados en servidores modestos para sitios web o aplicaciones de contenido tematico.
- Prototipado de aplicaciones de escritura creativa en chino: integrable via llama.cpp o cualquier servidor compatible con la API de OpenAI (el repo incluye el tag endpoints_compatible) para ofrecer sugerencias de verso inferior en editores de texto.
- Filtrado y validacion de pareados: combinado con verificadores de metrica externos, puede usarse como generador de candidatos que luego se filtran, aprovechando su alta tasa de cumplimiento estricto en estilo antiguo (96,5 %).
- Despliegue en entornos con recursos limitados: con Q4_K_M de 1,19 GiB cabe en dispositivos de borde o contenedores pequenos, lo que permite ofrecer la funcionalidad sin infraestructura GPU.
- Investigacion en RL verificable: sirve como caso de estudio reproducible de GRPO con recompensas programaticas sobre un dominio estrecho y con un modelo pequeno.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son metricas propias de la tarea, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion tal como aparecen:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano | 1,19 GiB | 1,90 GiB |
| Throughput 2 vCPU (pp16 / tg12) | 56,5 / 17,1 t/s | no disponible |
| Cumplimiento estricto estilo antiguo (FastAPI) | 96,5 % (P50 793 ms) | no disponible |
| Cumplimiento estricto estilo moderno (FastAPI) | 56,0 % (P50 1182 ms) | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en Q4_K_M ocupa 1,19 GiB de memoria y en Q8_0 1,90 GiB.
- GPU recomendadas: no aplica; cualquier GPU con al menos 2-3 GB de memoria libre puede alojarlo, pero el diseno apunta a CPU.
- Consumer GPU: cabe en cualquier GPU de consumo con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050), aunque no es su objetivo.
- CPU: validado en 2 vCPU con 56,5 t/s de prefill (pp16) y 17,1 t/s de generacion (tg12).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con la API de OpenAI (tag endpoints_compatible), Ollama mediante importacion del GGUF.
- Latencia: P50 de 793 ms en estilo antiguo y 1182 ms en estilo moderno sobre el conjunto de evaluacion del autor con FastAPI.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especializados en pareados chinos con datos publicados. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| couplet-qwen3.5-2b-gguf | 1,88 B | no disponible | AGPL-3.0 | GGUF |
| Alternativas especializadas en pareados | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo genera pareados chinos; no es un modelo de proposito general.
- Idioma unico: no soporta castellano ni otras lenguas; su uso fuera del chino no esta validado.
- Rendimiento desigual por estilo: el cumplimiento estricto cae del 96,5 % en estilo antiguo al 56,0 % en estilo moderno, por lo que casi la mitad de las salidas modernas pueden incumplir reglas.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el codigo fuente derivado. Verificar la compatibilidad con el modelo base Apache-2.0.
- Riesgo de alucinacion y de errores metricos: aunque el GRPO optimiza reglas verificables, no garantiza el cumplimiento en todos los casos; se recomienda validacion externa.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita su uso con entradas largas.
- Sin datos de sesgo: no se han publicado evaluaciones de sesgos.
- Formato limitado: solo se distribuyen pesos GGUF; no hay safetensors ni version full-precision para reentrenamiento.
- Proyecto con cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ieuze/couplet-qwen3.5-2b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/wb14123/couplet
- llama.cpp: https://github.com/ggml-org/llama.cpp
