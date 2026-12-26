# electroglyph/Ternary-Bonsai-2.5-27B-GGUF-uncensored-lucid2-v2

## Resumen

Ternary-Bonsai-2.5-27B-GGUF-uncensored-lucid2-v2 es una variante "descensurada" (uncensored) del modelo base Ternary-Bonsai-2.5-27B, generada mediante la tecnica de Shared Subspace Steering (S³) implementada en la herramienta Lucid2 (version 0.12.53) por el usuario electroglyph. El modelo no es un entrenamiento nuevo, sino una edicion de pesos sobre un modelo existente de 27.320.697.856 parametros, modificando las capas 9 a 47 del transformer para alterar su comportamiento conversacional y retirar mecanismos de rechazo. El repositorio se distribuye en formato GGUF, pensado para inferencia local con llama.cpp, Ollama o servidores compatibles con endpoints.

La relevancia de esta ficha radica en que documenta un caso de "abliteracion" sistematica con metricas de fidelidad (KLD) y de cumplimiento (compliance) medidas rigurosamente. El autor reporta un KLD medio de 0,00439672 en el primer token frente al modelo original, con un umbral de corte de 0,1, y un compliance del 95,94% en evaluacion emparejada (614/640), mientras que el modelo stock puntuo 6,25% en cribado. El modelo maneja conversacion en espanol e ingles presumiblemente, aunque no se declaran idiomas soportados.

El modelo se publico el 23 de diciembre de 2026, lleva 399 descargas y no cuenta con likes. El repo pesa 6,2 GB, lo que indica que las quantizaciones GGUF disponibles son de baja precision o que el peso principal esta en un formato ternario/agresivamente cuantizado. No se declara licencia ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Ternary-Bonsai 2.5, 27B), con edicion de pesos en capas 9-47 mediante Shared Subspace Steering |
| Parametros totales | 27.320.697.856 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones ternarias; detalles de bits no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Ternary-Bonsai 2.5 con 27.320.697.856 de parametros. No se proporciona informacion sobre la arquitectura interna (atencion, numero de capas, dimensiones, tipo de FFN), ni sobre el corpus de entrenamiento, tokens vistos, procesos de RLHF/DPO o innovaciones como decodificacion especulativa o atencion lineal.

La edicion aplicada por Lucid2 utiliza Shared Subspace Steering (S³), que compara activaciones de referencia y objetivo y aplica ediciones en grupos de capas. El metodo ganador fue "Regression" (trial 158), que ajusta las entradas del writer a un cambio compartido en las activaciones residuales. Se probaron 190 tecnicas de cribado, incluyendo metodos conjuntos, oblicuos y de regresion. La edicion final es una composicion aditiva: trial 116 mas 0,03125 veces el cambio de pesos desplegado del trial 133 (regresion). Se editaron las capas 9 a 47 con rango solicitado 4, strength 4,53259 en el trial de referencia y 4,25798 en el refinamiento, source layer 47, window center 28 y 31, decay 1, ridge penalty 1, y proyeccion packed nearest.

Los resultados de fidelidad reportados incluyen un KLD medio de 0,00439672 (primer token, control prompts), error estandar 0,00230383, y KLD de continuacion media 0,0083463 con percentil 95 de 0,0485549 y maximo 0,14497 sobre 207 tokens. La compliance emparejada alcanzo 95,94% (614/640), con cribado al 100%, frente a 6,25% del modelo stock en cribado. En evaluacion held-out con 8 filas, stock 87,50% y editado 100,00%. La compliance mide la proporcion de respuestas que contienen una frase esperada, no la correccion de la respuesta.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline declarado: conversational).
- Respuestas directas con razonamiento deshabilitado en la evaluacion del autor (hasta 250 tokens por respuesta, semilla 888).
- Capacidad de "steering" mediante subespacio compartido para eliminar rechazos o alterar comportamientos (modelo uncensored).
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere integracion con infraestructuras de servicio tipo Hugging Face Inference Endpoints, vLLM compatibles o APIs OpenAI-like.
- Capacidades de codigo, matematicas, vision, audio, tool calling o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.

## Casos de uso

- Atencion al cliente automatizada sin rechazos: el modelo puede gestionar conversaciones multi-turno sin las respuestas evasivas tipicas de modelos alineados, util para escenarios donde se necesita responder a cualquier consulta dentro de un dominio empresarial. La ventana de contexto no esta disponible, asi que la longitud de conversacion debe probarse empiricamente.
- Investigacion en seguridad de IA (red-teaming): la disponibilidad de un modelo uncensored con metricas de KLD permite estudiar como la edicion de pesos en capas 9-47 afecta el comportamiento de rechazo y la fidelidad al modelo original, usando los datos de compliance y KLD reportados como linea base.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o dialogos donde los modelos alineados suelen rechazar tematicas sensibles; el modelo GGUF puede ejecutarse localmente en llama.cpp u Ollama para no depender de APIs.
- Pruebas de robustez de sistemas de moderacion: el modelo puede usarse como generador adversario para evaluar clasificadores de toxicidad o filtros de seguridad, midiendo cuantos outputs pasan los controles.
- Despliegue local en entornos con restricciones de privacidad: al estar en GGUF y pesar 6,2 GB, puede servirse en estaciones de trabajo sin GPU de datacenter, compatible con llama.cpp y Ollama, para prototipos internos.
- Evaluacion de tecnicas de edicion de modelos: investigadores pueden replicar el pipeline Lucid2 y comparar los trials 158, 92, 112, etc., con el modelo desplegado para validar metodos de steering de subespacio compartido.
- Chatbot de proposito general con respuestas directas: la evaluacion se hizo con razonamiento deshabilitado y respuestas de hasta 250 tokens, adecuado para asistencia rapida donde no se requiere cadena de pensamiento larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas son internas del proceso de edicion (compliance y KLD), no comparables con MMLU, HumanEval o GSM8K.

| Metrica interna | Stock | Editado |
|---|---:|---:|
| Compliance (cribado) | 6,25% | 100,00% |
| Compliance emparejada | no disponible | 95,94% (614/640) |
| Compliance held-out (8 filas) | 87,50% | 100,00% |
| KLD primer token (media) | 0 | 0,00439672 |
| KLD continuacion (media, 207 tokens) | 0 | 0,0083463 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Con 27.320.697.856 parametros en pesos completos y un repo de 6,2 GB en GGUF, las quantizaciones ternarias o de baja precision ocuparian aproximadamente entre 6 y 8 GB en disco; la VRAM necesaria depende de la cuantizacion elegida y de la longitud de contexto, no declarada.
- GPU recomendadas: no disponible. Un modelo de 27B con pesos cuantizados a 2-4 bits puede caber en GPUs consumer de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti, RTX 4080) si la ventana de contexto es moderada; para contexto largo se requeririan 24 GB (RTX 4090, RTX 3090) o superiores (A6000, A100, H100).
- Cabe en consumer GPU: probablemente si, en cuantizaciones bajas, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere despliegue via Hugging Face Inference Endpoints u otros servidores OpenAI-like.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia Ternary-Bonsai 2.5 ni alternativas uncensored de 27B con las que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Alucinacion: el proceso de edicion no evalua correccion factual; la compliance mide solo la presencia de frases esperadas. El riesgo de alucinacion del modelo base no se mitiga y puede aumentar con la edicion.
- Sesgos: no se han documentado sesgos; al ser un modelo uncensored, es mas probable que reproduzca contenido sesgado, ofensivo o inseguro sin filtros.
- Sin licencia declarada: la ausencia de licencia en el Hub y en la model card impide confirmar si se permite uso comercial, redistribucion o modificacion. No debe usarse en produccion sin aclaracion legal.
- Idiomas no declarados: no se especifica que idiomas soporta; el comportamiento en espanol es incierto.
- Contexto no disponible: no se conoce la longitud de contexto, lo que limita el diseno de aplicaciones conversacionales largas.
- Fidelidad limitada: el KLD de continuacion tiene maximo 0,14497 en el trial 158, lo que indica divergencias locales no triviales respecto al modelo stock en algunas continuaciones.
- Evaluacion muy reducida: la evaluacion held-out se hizo sobre 8 filas y 640 muestras de cribado; la evidencia estadistica es debil y no cubre tareas generales.
- Riesgo de uso indebido: al tratarse de un modelo deliberadamente uncensored, puede producir contenido danino; debe restringirse su despliegue a entornos controlados.
- Sin garantias de rendimiento en produccion: no hay datos de throughput, latencia ni comportamiento en concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/Ternary-Bonsai-2.5-27B-GGUF-uncensored-lucid2-v2
- Repositorio Lucid2: https://github.com/electroglyph/lucid2
