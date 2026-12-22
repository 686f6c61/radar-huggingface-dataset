# HyperionGrayAI/cybermodels-codereview-2.4t

## Resumen

HyperionGrayAI/cybermodels-codereview-2.4t (v0.4) es un adaptador LoRA de especialización en revisión de código, refactorización y calidad de código seguro, desarrollado por Hyperion Gray sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. Forma parte de la familia Cybermodels, orientada estrictamente a seguridad defensiva e ingeniería de sistemas, y se distribuye como adaptador PEFT (rango 8 con adaptación dispersa de `lm_head`) junto con un índice de referencia SQLite FTS5 y artefactos de evaluación.

El adaptador se entrenó con una técnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", que permite ajustar el modelo sin GPU mediante optimización sin gradientes (MeZO) y aceleración en TPU con instrucciones VNNI. El corpus de entrenamiento procede de preguntas y respuestas más votadas de Code Review StackExchange, cubriendo refactorización idiomática, claridad algorítmica, prevención de errores y patrones de código limpio.

Su relevancia radica en dos aspectos: por un lado, es un ejemplo de especialización de bajo coste computacional sobre un modelo base grande; por otro, la evaluación held-out publicada muestra que el LoRA apenas mejora la generación cerrada (53,93% top-1 en ambos casos) pero sí reduce la NLL en modo RAG (de 0,268 a 0,213), lo que sugiere que el valor real del adaptador aparece cuando se combina con recuperación documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 8, adaptación dispersa de `lm_head`) sobre modelo base transformer `hyperiongray/qwennifer-flash-2.4t` |
| Parametros totales | No disponible (solo se publica el adaptador; el tamaño del modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT); índice de referencia `references.sqlite` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con adaptación dispersa de la cabeza de salida (`lm_head`), cargado mediante la librería PEFT sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. El entrenamiento se realizó con una combinación de MeZO (optimización zeroth-order sin gradientes, con promediado nativo) y pTPU VNNI, un esquema que permite ajustar el modelo sin GPU y con aceleración en TPU. La model card destaca que no hubo fuga de pasajes entre los splits de entrenamiento y evaluación ("zero passage leakage").

El conjunto de datos de ajuste consiste en preguntas y respuestas de Code Review StackExchange con mayor número de votos, orientadas a refactorización idiomática, claridad algorítmica, prevención de errores y patrones de código limpio. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El adaptador se acompaña de un índice offline SQLite FTS5 (`references.sqlite`) pensado para recuperación léxica en tiempo de inferencia, lo que vincula el uso previsto del modelo a un patrón RAG.

## Capacidades

- Generación de texto en inglés orientada a revisión de código y refactorización.
- Conocimiento especializado en seguridad defensiva y calidad de código seguro.
- Soporte de recuperación documental mediante el índice FTS5 incluido (`references.sqlite`), que mejora sustancialmente la precisión top-1 según la evaluación publicada.
- Ajuste ligero sobre un modelo base mayor: el adaptador puede combinarse con el base sin redistribuir pesos completos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Revisión automática de pull requests en inglés: el adaptador puede aplicarse sobre el modelo base para señalar patrones de refactorización y problemas de claridad algorítmica en diffs, apoyándose en el índice FTS5 para recuperar discusiones previas de Code Review StackExchange relevantes al fragmento.
- Asistente de código seguro en pipelines de CI: integrado como paso de análisis estático asistido por LLM, el modelo puede revisar cambios en busca de patrones inseguros conocidos y proponer alternativas defensivas, dado su enfoque declarado en seguridad defensiva.
- Generación de documentación técnica de refactorizaciones: a partir de un diff o de una función, el adaptador puede redactar explicaciones sobre por qué un cambio mejora la claridad o la prevención de errores, usando el índice de referencia como fuente.
- Formación interna de desarrolladores: como asistente de consulta sobre patrones de código limpio, respondiendo preguntas apoyadas en recuperación léxica sobre el corpus de StackExchange incluido.
- Evaluación comparativa de adaptadores LoRA: el paquete incluye `eval/scores.json` y `release.json` con procedencia, lo que lo hace útil como referencia reproducible para estudiar el efecto de LoRA en tareas de generación con y sin RAG.
- Prototipado en entornos sin GPU: gracias al entrenamiento con MeZO y pTPU VNNI, el flujo de ajuste y evaluación puede reproducirse en infraestructura sin aceleradores gráficos, útil para equipos con presupuesto limitado.
- Análisis de calidad de código en bases heredadas: el modelo puede señalar funciones candidatas a refactorización y sugerir patrones idiomáticos, siempre que el contexto se suministre explícitamente junto con pasajes recuperados del índice.

## Benchmarks y rendimiento

Evaluación held-out publicada en la model card (sin fuga de pasajes entre entrenamiento y test):

| Condición | Tokens | Base top-1 | LoRA top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1921 | 53,93% | 53,93% | 2,342 | 2,337 |
| Con recuperación FTS5 (`test-rag`) | 2342 | 97,05% | 97,40% | 0,268 | 0,213 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyas dimensiones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el entrenamiento se realizó sin GPU (MeZO + pTPU VNNI), pero la inferencia requiere cargar el modelo base completo junto con el adaptador.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de revisión de código o especializaciones de seguridad defensiva) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El adaptador por sí solo no mejora la generación cerrada: en `test-closed` el top-1 es idéntico al del modelo base (53,93%) y la NLL solo baja de 2,342 a 2,337. El beneficio aparece principalmente con recuperación FTS5.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- El alcance declarado es estrictamente seguridad defensiva e ingeniería de sistemas; usos ofensivos quedan fuera del ámbito previsto y podrían degradar la calidad de las respuestas.
- No se documentan sesgos conocidos, pero el corpus proviene de Code Review StackExchange, lo que puede introducir sesgos de estilo y de comunidad.
- Riesgo de alucinación: no evaluado explícitamente; la NLL de 2,337 en modo cerrado sugiere incertidumbre considerable sin recuperación.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo base puede tener condiciones adicionales no detalladas en la información disponible.
- El repositorio figura con 0 descargas y 0 likes y tamaño 0.0 GB, lo que sugiere que los artefactos pueden no estar efectivamente subidos o que el paquete es muy pequeño; conviene verificar la integridad de los ficheros antes de usarlo en producción.
- La fecha de creación indicada (2026-12-22) es posterior a la fecha actual habitual de consulta; debe tratarse como dato no verificado.
- No se documentan requisitos de contexto, cuantización ni despliegue en producción, lo que limita la planificación de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-codereview-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la versión: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
