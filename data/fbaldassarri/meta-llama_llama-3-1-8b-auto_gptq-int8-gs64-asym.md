# fbaldassarri/meta-llama_Llama-3.1-8B-auto_gptq-int8-gs64-asym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo Llama 3.1 8B de Meta, generada por el usuario fbaldassarri mediante Intel AutoRound v0.16.1 con el algoritmo AutoGPTQ. Se trata de un artefacto de pesos con cuantización de solo pesos (weight-only quantization, WoQ) a 8 bits, con tamaño de grupo 64 y esquema asimétrico, pensado para reducir la huella de memoria del modelo original sin requerir reentrenamiento. El modelo base es un transformer causal de tipo Llama 3.1 con 8.030 millones de parámetros nominales, aunque el checkpoint cuantizado declara 2.933.329.920 parámetros en sus safetensors (producto de la compresión INT8 por grupos).

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una variante con mejoras de capacidades, sino de un checkpoint de inferencia derivado. Su interés práctico reside en que está optimizado para ejecución en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU Intel (AI Boost en Core Ultra) vía OpenVINO, lo que permite desplegar un Llama 3.1 8B en hardware sin GPU dedicada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026.

Es importante subrayar que este checkpoint es un modelo base (base/completion), no una variante instruct ni chat. La model card indica explícitamente que debe usarse con texto crudo y no incluye plantilla de prompt conversacional. Por tanto, no cabe esperar comportamientos de seguimiento de instrucciones, tool calling ni razonamiento multi-paso sin un ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Llama 3.1) |
| Parametros totales | 2.933.329.920 (según safetensors del checkpoint cuantizado); modelo base nominal de 8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 8B soporta 128K tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | INT8, weight-only quantization (WoQ), grupo 64, asimétrica, método AutoGPTQ |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (cuantización GPTQ/AutoGPTQ), librería transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.1, con atención causal estándar. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original de Meta. Lo que sí está documentado es el proceso de cuantización: se cargó el modelo base en torch.bfloat16 y se aplicó Intel AutoRound v0.16.1 con el algoritmo AutoGPTQ, usando 128 muestras de calibración, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch size 4, todo sobre CPU. La duración registrada del proceso fue de 33.728,2 segundos (562,1 minutos).

La innovación técnica del artefacto es la cuantización WoQ con ajuste de pesos mediante SignSGD, que busca minimizar la pérdida de reconstrucción por bloque. La model card reporta telemetría por bloque de 32 bloques, con factores de mejora que oscilan entre 1,32× y 2,22× según el bloque, y un peor bloque identificado en el índice 31 con una mejora de 1,60×. No obstante, los valores de loss inicial y loss best aparecen como 0.00000 en la información disponible, lo que impide evaluar la calidad real de la reconstrucción a partir de esos datos. No se documenta decodificación especulativa, atención lineal ni otras innovaciones de arquitectura.

## Capacidades

- Generación de texto autoregresiva en modo completion: el modelo está pensado para continuar texto crudo, no para seguir instrucciones.
- Capacidades multilingües heredadas del modelo base, limitadas a los idiomas declarados: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Generación de código y matemáticas en la medida en que el modelo base Llama 3.1 8B las posee, aunque no se han validado para este checkpoint cuantizado.
- No se documenta soporte de tool calling ni function calling en este artefacto.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- No se documenta plantilla de prompt conversacional; el prompt_template es simplemente `{prompt}`.

## Casos de uso

- Inferencia en CPU Intel sin GPU dedicada: el checkpoint está cuantizado específicamente para ejecutarse con intel-extension-for-pytorch en CPU, lo que permite desplegar un Llama 3.1 8B en servidores sin acelerador gráfico.
- Despliegue en iGPU Intel Arc: la model card indica soporte para iGPU Arc (por ejemplo, Core Ultra 185H), útil para prototipos en portátiles y equipos compactos.
- Ejecución en NPU Intel AI Boost: orientado a equipos Core Ultra, permite inferencia de baja potencia en el dispositivo.
- Generación de texto y autocompletado en pipelines de NLP: al ser un modelo base, encaja en tareas de continuación de texto, resumen extractivo o generación de borradores donde no se requiere instrucción explícita.
- Base para ajuste fino posterior: al conservar la estructura Llama 3.1, puede servir como punto de partida para fine-tuning o para aplicar un adaptador instruct, aunque la cuantización INT8 puede complicar el entrenamiento.
- Evaluación comparativa de cuantización: útil para investigadores que quieran medir la degradación de un Llama 3.1 8B tras cuantización AutoGPTQ INT8 con grupo 64 asimétrico frente al modelo en bfloat16.
- Reproducibilidad de pipelines de cuantización: la model card incluye una receta completa con auto-round-pipeline y AutoRound, lo que permite reproducir el artefacto y auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetría interna de pérdida de reconstrucción por bloque durante la cuantización, con valores de loss que aparecen como 0.00000 y factores de mejora relativos, pero sin métricas de calidad downstream (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM/RAM estimada: al ser INT8 con grupo 64, el checkpoint ocupa aproximadamente 11,5 GB en disco; en memoria se puede estimar en torno a 8-10 GB para los pesos, más overhead de activaciones y KV cache. No se dispone de mediciones oficiales.
- GPU recomendadas: no se documentan GPUs NVIDIA o AMD específicas; el artefacto está orientado a CPU Intel, iGPU Arc y NPU Intel.
- Cabe en GPU de consumo: no confirmado para este checkpoint; el modelo base 8B en bfloat16 requiere ~16 GB, por lo que una RTX 4090 (24 GB) podría albergarlo, pero la model card no lo valida.
- Opciones de despliegue: transformers con AutoGPTQ, intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU Intel AI Boost). No se documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/meta-llama_Llama-3.1-8B-auto_gptq-int8-gs64-asym | 2.933.329.920 (checkpoint INT8); base 8B | no disponible | INT8, grupo 64, asimétrica, AutoGPTQ | llama3.1 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B | 8B | 128K (según Meta) | bfloat16 original | llama3.1 | Hugging Face, modelo oficial |
| Otras cuantizaciones INT8 de Llama 3.1 8B (GPTQ/AutoRound) | ~8B nominales | 128K (heredado) | INT8 variable | llama3.1 | Hugging Face, múltiples autores |

No se dispone de datos de rendimiento comparativo para este checkpoint frente a alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones ni mantiene conversaciones multi-turno de forma fiable sin ajuste adicional.
- La model card marca `inference: false`, lo que sugiere que el autor no garantiza la inferencia directa con el stack estándar; conviene validar el despliegue antes de usarlo en producción.
- Los valores de pérdida de reconstrucción por bloque aparecen como 0.00000, lo que impide verificar la calidad de la cuantización a partir de la telemetría publicada.
- No se han publicado benchmarks downstream; se desconoce la degradación real frente al modelo en bfloat16.
- Riesgo de alucinación inherente al modelo base Llama 3.1 8B, no mitigado en este artefacto.
- Sesgos heredados del modelo original de Meta, no evaluados ni documentados para este checkpoint.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligaciones de atribución y políticas de uso aceptable; es necesario revisar el texto completo antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni validación comunitaria.
- La receta de replicación apunta a un repositorio en `git.epicdynamic.com`, un dominio no estándar que conviene verificar antes de ejecutar scripts de setup.
- El soporte de hardware está acotado a Intel (CPU, iGPU Arc, NPU); no se documenta compatibilidad con CUDA o ROCm para este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/meta-llama_Llama-3.1-8B-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- auto-round-pipeline (receta de replicación): https://git.epicdynamic.com/auto-round-pipeline
