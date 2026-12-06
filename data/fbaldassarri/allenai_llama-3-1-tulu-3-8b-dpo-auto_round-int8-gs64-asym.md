# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada del modelo allenai/Llama-3.1-Tulu-3-8B-DPO, publicada por el usuario fbaldassarri. Se trata de un checkpoint derivado del modelo Tulu 3 de Allen AI, que a su vez es un ajuste fino sobre Llama 3.1 8B de Meta. El artefacto no introduce un modelo nuevo, sino una conversión a INT8 mediante la herramienta Intel AutoRound (algoritmo SignRound, WoQ) con el objetivo de reducir el consumo de memoria y facilitar la inferencia en hardware Intel: CPU, iGPU Arc y NPU AI Boost de la serie Core Ultra.

El interés de esta ficha es doble. Por un lado, documenta el proceso de cuantización reproducible (parámetros exactos de calibración, versiones de librerías y telemetría de pérdida por bloque). Por otro lado, permite evaluar si esta variante INT8 es adecuada para despliegues en entornos sin GPU dedicada, un escenario habitual en estaciones de trabajo y portátiles con aceleradores Intel integrados.

La ficha del autor declara explícitamente `inference: false`, lo que indica que el autor no ha validado el modelo para inferencia en producción ni ha publicado resultados de calidad tras la cuantización. Los datos de parámetros del safetensors (2.932.150.272) no coinciden con el tamaño nominal de Llama 3.1 8B, por lo que deben interpretarse con cautela: el checkpoint cuantizado almacena pesos en INT8 y el recuento reportado por el repositorio puede no reflejar el número real de parámetros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), cuantizado con Intel AutoRound (SignRound, WoQ) |
| Parametros totales | 2.932.150.272 según safetensors del repo cuantizado; el modelo base Llama 3.1 8B declara 8B nominales (dato no verificado en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens; no confirmado para esta variante) |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (sym=false), weights-only (WoQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato auto_round), cargable con transformers |

## Arquitectura y entrenamiento

El modelo base es allenai/Llama-3.1-Tulu-3-8B-DPO, un ajuste fino de Llama 3.1 8B realizado por Allen AI dentro de la familia Tulu 3. La arquitectura subyacente es un transformer decoder-only con atención causal estándar, propio de la familia Llama 3.1. El sufijo DPO indica que el ajuste incluyó una fase de optimización por preferencias directas (Direct Preference Optimization) sobre el modelo instruido, orientada a alinear las respuestas con preferencias humanas. No se dispone en la información proporcionada del número de tokens de entrenamiento ni de la composición exacta del dataset del modelo base.

La contribución de este artefacto es la cuantización post-entrenamiento con Intel AutoRound v0.16.1. El proceso se ejecutó en CPU con `torch.bfloat16` como precisión de carga, 128 muestras de calibración, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch size 4, con una duración registrada de 33.775,4 segundos (unas 9,4 horas). La telemetría por bloque recogida en la model card muestra factores de mejora de la pérdida de reconstrucción entre 1,26 y 1,74 según el bloque, con el peor bloque en el índice 31. Los valores absolutos de pérdida aparecen como 0,00000 en el resumen, lo que sugiere un problema de reporte o de redondeo en la telemetría y limita su utilidad como indicador de calidad.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat integrada (rol user/assistant).
- Razonamiento y respuesta a instrucciones heredados del ajuste Tulu 3 y de la fase DPO del modelo base.
- Generación de código y matemáticas: capacidades propias de Llama 3.1 8B y del ajuste Tulu 3, aunque no verificadas específicamente en esta variante cuantizada.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta variante; el modelo base Tulu 3 incluye capacidades de este tipo, pero no se ha validado tras la cuantización.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para esta variante.
- Multilingüismo: limitado a inglés según la etiqueta de idioma del repo.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue en portátiles y estaciones de trabajo con CPU Intel: el checkpoint INT8 está pensado para inferencia vía intel-extension-for-pytorch, lo que permite ejecutar un modelo de 8B en equipos sin GPU dedicada con un consumo de memoria reducido respecto al modelo en bfloat16.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat integrada y el ajuste DPO del modelo base permiten construir demos de atención al cliente o asistentes internos sin necesidad de infraestructura GPU.
- Inferencia en iGPU Intel Arc: la model card indica compatibilidad con iGPU Arc (por ejemplo Core Ultra 185H) mediante intel-extension-for-pytorch, útil para entornos de desarrollo con gráficos integrados.
- Inferencia en NPU Intel AI Boost: la model card menciona soporte vía OpenVINO para la NPU de la serie Core Ultra, lo que habilita despliegues de baja potencia en equipos de sobremesa y portátiles.
- Evaluación de pipelines de cuantización: el artefacto incluye la receta de replicación completa (versiones, parámetros y comandos), por lo que sirve como caso de estudio para equipos que quieran reproducir o auditar el proceso de AutoRound sobre modelos Llama.
- Generación de código asistida en entornos de desarrollo con hardware Intel: siempre que se valide la calidad tras la cuantización, el modelo puede integrarse en asistentes de código locales que no dependan de servicios en la nube.
- Investigación sobre degradación por cuantización: al conservar la telemetría por bloque, el checkpoint permite comparar la pérdida de reconstrucción con otras variantes (por ejemplo, INT4 o simétricas) del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye telemetría de pérdida de reconstrucción por bloque del proceso de cuantización, no métricas de calidad downstream (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 8B en INT8 requiere del orden de 8-9 GB de memoria para los pesos, más overhead de activaciones y caché KV; esta estimación no está confirmada por el autor.
- GPU recomendadas: la model card está orientada a hardware Intel (CPU, iGPU Arc, NPU AI Boost). No se documentan requisitos para GPU NVIDIA o AMD; el pipeline de cuantización permite opcionalmente compilar con soporte CUDA o ROCm, pero la inferencia validada es Intel.
- ¿Cabe en GPU consumer? No confirmado. En teoría, un modelo 8B en INT8 podría caber en GPUs con 12-16 GB de VRAM, pero el autor no ha validado esta ruta.
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch (CPU e iGPU Arc) y OpenVINO (NPU AI Boost). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu-3-8B-DPO INT8 AutoRound) | 8B nominales (2,93B reportados en safetensors) | no disponible | INT8 gs64 asimetrica | apache-2.0 | Hugging Face, 0 descargas |
| allenai/Llama-3.1-Tulu-3-8B-DPO (base) | 8B | 128K (familia Llama 3.1) | bfloat16 | apache-2.0 | Hugging Face, modelo oficial de Allen AI |
| Llama-3.1-8B-Instruct (Meta) | 8B | 128K | bfloat16 | Llama 3.1 Community License | Hugging Face, ampliamente adoptado |
| Otras variantes INT8 de Llama 3.1 8B (GPTQ, AWQ) | 8B | 128K | INT8/INT4 | según autor | Hugging Face, ecosistema amplio |

La comparativa debe tomarse con cautela: no hay benchmarks publicados para esta variante, por lo que no es posible afirmar que su calidad sea equivalente a la del modelo base ni a la de otras cuantizaciones.

## Limitaciones y advertencias

- La model card declara `inference: false`: el autor no ha validado el modelo para inferencia en producción ni ha publicado métricas de calidad tras la cuantización.
- No hay benchmarks downstream que permitan estimar la degradación introducida por la cuantización INT8.
- La telemetría de pérdida por bloque muestra valores de 0,00000 en el resumen, lo que sugiere un problema de reporte y limita la confianza en los indicadores de calidad incluidos.
- El recuento de parámetros del safetensors (2.932.150.272) no coincide con el tamaño nominal de 8B del modelo base; conviene verificar la integridad del checkpoint antes de usarlo.
- Idiomas: solo inglés según la etiqueta del repo; no se ha validado el comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta familia; la cuantización puede amplificarlo, pero no se ha medido.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base Tulu 3 y Llama 3.1.
- Licencia apache-2.0 declarada por el autor de la cuantización; conviene verificar que la licencia del modelo base (Llama 3.1 Community License para Llama 3.1, y las condiciones de Allen AI para Tulu 3) sea compatible con el uso previsto, especialmente en producción comercial.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La receta de replicación apunta a un repositorio de terceros (git.epicdynamic.com) que conviene auditar antes de ejecutar sus scripts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de cuantización referenciado por el autor: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
