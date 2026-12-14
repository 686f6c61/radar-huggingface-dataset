# flintglass/Inkling-2-Mini-PrismShell-GGUF

## Resumen

Inkling-2-Mini-PrismShell-GGUF es la distribucion en formato GGUF del modelo flintglass/Inkling-2-Mini-PrismShell, un ajuste fino de thinkingmachines/Inkling-2-Mini orientado a la generacion de comandos y pipelines de linea de comandos (Bash, AWK, sed) para agentes de terminal y flujos de trabajo locales. Lo publica el usuario flintglass (Flintglass Labs) bajo licencia Apache-2.0 y esta pensado para ejecutarse con llama.cpp, Ollama y agentes de codigo en terminal.

El modelo parte de un backbone de aproximadamente 26.070.385.152 parametros (segun metadatos del Hub) y se ha ajustado sobre el corpus flintglass/PrismShell-Hard-Corpus. Su propuesta de valor es la especializacion: frente al modelo base sin ajustar, que segun la model card obtiene un 0,00% de ejecuciones correctas en el benchmark PrismShell-Hard, la version ajustada alcanza un 56,80% de Pass@1 en ejecuciones sandbox y un 98,80% de comandos validos, con una reduccion del 75,8% en tokens generados (93,1 frente a 384,0).

La relevancia actual reside en que ofrece cuantizaciones listas para consumo local (Q4_K_M, Q6_K y Q8_0) de un modelo especializado en shell, un nicho poco cubierto por los modelos generalistas, y con un proyector multimodal (mmproj) incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (16,28 GB), Q6_K (21,88 GB), Q8_0 (25,91 GB); proyector mmproj en BF16 (0,60 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini (tipo de transformer, atencion, capas, etc.). Lo que si se documenta es el proceso de ajuste: el modelo PrismShell deriva de un ajuste fino (la model card menciona una evaluacion sobre el "merged BF16 / LoRA model") entrenado con el dataset flintglass/PrismShell-Hard-Corpus, orientado a tareas de generacion de comandos Bash, AWK y sed.

El entrenamiento esta claramente especializado en la generacion de comandos ejecutables y validos en un entorno sandbox. La evaluacion reportada se realizo sobre el modelo fusionado en BF16, con 500 tareas y 1.500 ejecuciones en sandbox; las cuantizaciones GGUF se sometieron a pruebas de humo con llama-cli. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de comandos y pipelines de shell: Bash, AWK y sed, con enfasis en comandos ejecutables y validos.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Integracion en agentes de terminal y flujos de codigo en CLI.
- Soporte multimodal aparente: el repositorio incluye un proyector mmproj en BF16, aunque la model card no detalla las capacidades de vision.
- Ejecucion local mediante llama.cpp y Ollama.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio.
- Capacidad multilingue limitada al ingles (unico idioma declarado).

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo traduce peticiones en lenguaje natural a comandos Bash/AWK/sed ejecutables, con una tasa de comandos validos del 98,80% en el benchmark PrismShell-Hard, lo que reduce la necesidad de correccion manual.
- Automatizacion de pipelines de datos en CLI: generacion de pipelines de AWK y sed para transformar ficheros de texto en scripts de procesamiento, aprovechando su especializacion en estas herramientas.
- Agentes de codigo locales: integrado en agentes de terminal que operan sin conexion a la nube, gracias a las cuantizaciones GGUF para llama.cpp y Ollama.
- Entornos con restricciones de privacidad: al ejecutarse en local, permite generar comandos sobre datos sensibles sin enviarlos a APIs externas.
- Educacion y formacion en shell: generacion de comandos comentados o explicados para ensenar sintaxis de Bash, AWK y sed, con respuestas mas concisas (93,1 tokens de media frente a 384,0 del base).
- Prototipado rapido de scripts de administracion: generacion de comandos para tareas de gestion de ficheros, busqueda y procesamiento de texto en servidores Linux.
- Evaluacion de modelos especializados en shell: el benchmark PrismShell-Hard permite comparar el rendimiento de distintas cuantizaciones y modelos en tareas de ejecucion sandbox.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark PrismShell-Hard (n = 500 tareas, 1.500 ejecuciones en sandbox, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| Inkling-2-Mini-PrismShell (BF16) | 56,80% | 63,40% | 98,80% | 93,1 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00% | 0,00% | 0,00% | 384,0 |

Las metricas se midieron sobre el modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,3 GB con Q4_K_M, 21,9 GB con Q6_K y 25,9 GB con Q8_0, mas el proyector mmproj de 0,60 GB si se usa la parte multimodal.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano de pesos, Q4_K_M requiere al menos una GPU con 24 GB de VRAM (por ejemplo, RTX 4090 o A5000); Q8_0 requiere GPUs de 32 GB o superiores (A100 40 GB, H100, RTX 6000 Ada).
- Cabe en GPU de consumo: Q4_K_M cabe en una RTX 4090 (24 GB) con margen limitado para el contexto; Q6_K y Q8_0 no caben en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PrismShell-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismShell-GGUF | 26.070.385.152 | no disponible | 56,80% Pass@1; 98,80% comandos validos | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 0,00% Pass@1 en PrismShell-Hard | no disponible | Hugging Face |
| Otros modelos especializados en shell | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al estar entrenado en un corpus especifico de shell, puede presentar sesgos hacia los patrones de ese dataset.
- Riesgo de alucinacion: aunque la tasa de comandos validos es del 98,80%, el 1,20% restante puede producir comandos invalidos o peligrosos; se recomienda ejecucion en sandbox.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto no se especifica, lo que impide evaluar el soporte de conversaciones o scripts largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia no se detalla.
- Caveat de produccion: las cuantizaciones GGUF solo se han sometido a smoke tests con llama-cli; el rendimiento en cuantizacion puede diferir del 56,80% medido en BF16.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado y actualizado el mismo dia (14 de diciembre de 2026), lo que indica que es un lanzamiento muy reciente sin validacion de la comunidad.
- El tamano del repositorio (69,4 GB) es elevado para un modelo de 26.000 millones de parametros, probablemente por incluir multiples cuantizaciones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Inkling-2-Mini-PrismShell-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Inkling-2-Mini-PrismShell
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
