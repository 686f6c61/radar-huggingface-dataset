# idoru/Inkling-2-Mini-pi-token-budget-harness-adapter

## Resumen

Inkling-2-Mini-pi-token-budget-harness-adapter es un adaptador LoRA de rango 32 entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario idoru. El adaptador está pensado para funcionar dentro de un arnés (harness) de agente con presupuesto de tokens, y se distribuye en formato safetensors con librería vllm y licencia Apache 2.0.

Se trata de un experimento archivado: el autor indica que la ejecución SkyRL/Megatron se detuvo tras la primera actualización con presupuesto de tokens, de las 160 programadas. Por tanto, el adaptador refleja un único paso de optimización (1 de 160 updates), con 16 microbatches de referencia de hasta 65.536 tokens de prefijo distintos cada uno, learning rate de 0,00002, temperatura 0,8 y ventajas de grupo con ocho intentos. La revisión base fijada es `ed40e7da625f594fc9c4990f5f66be24873c22d7`.

Su relevancia es metodológica más que de rendimiento: documenta el layout de tensores del adaptador on-policy de SkyRL sobre vLLM, el protocolo de evaluación emparejada (precisión, llamadas a herramientas y tokens generados) y los artefactos de trazabilidad (`training.json` con paso, revisión y SHA-256). No hay datos públicos de parámetros totales, contexto nativo del base ni benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre el modelo base thinkingmachines/Inkling-2-Mini; layout de tensores del adaptador on-policy de SkyRL para vLLM |
| Parámetros totales | no disponible (el adaptador LoRA no declara recuento; el modelo base no lo especifica en la información proporcionada) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en el adaptador; el ejemplo de servicio usa `--max-model-len 131072` |
| Tipos de cuantización | no disponible (el ejemplo de ejecución fija `SKYRL_INKLING2_ROLLOUT_EXPERTS=bf16` para los expertos en rollout) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; tamaño del repo 1,6 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 acoplado a thinkingmachines/Inkling-2-Mini, con el layout de tensores específico del adaptador on-policy de SkyRL para vLLM. El entrenamiento empleó GRPO con pérdida recortada usando log-probabilidades de muestreo medidas, ventajas de grupo de ocho intentos, cotas de ratio de importancia de 0,5 y 5, y centrado de puntuaciones desactivado. El optimizador promedia las 16 pérdidas GRPO por microbatch (media por tokens), cada una con hasta 65.536 tokens de prefijo distintos; el backend nativo de Inkling ejecuta cada ruta causal de forma independiente.

El consumo de datos sigue un orden fijo de tarea, repetición y ruta, con hasta 16 actualizaciones de retraso de política (policy lag). Se completó 1 de las 160 actualizaciones programadas, por lo que el adaptador está en un estado muy temprano. El fichero `training.json` registra el paso entrenado, la revisión de origen y el checksum SHA-256 de los pesos. El autor remite a una réplica separada solo del modelo con el learner del arnés fijado por los autores de Hugging Face.

## Capacidades

- Generación de texto condicionada por el modelo base Inkling-2-Mini (pipeline `text-generation`).
- Soporte de tool calling y function calling en el servidor vLLM de ejemplo, con `--enable-auto-tool-choice` y parser `--tool-call-parser inkling`.
- Soporte de modo de razonamiento configurable mediante `--reasoning-parser inkling` y `--default-chat-template-kwargs '{"reasoning_effort":"none"}'`; la model card menciona etiquetas think en el formato del parser.
- Uso orientado a agentes y razonamiento multi-paso dentro de un arnés con presupuesto de tokens (el adaptador se denomina "pi-token-budget harness adapter").
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluación de agentes con presupuesto de tokens: el adaptador está diseñado para un arnés que controla el gasto de tokens por tarea; sirve para reproducir el protocolo del experimento y medir precisión emparejada, llamadas a herramientas y tokens generados frente al base sin adaptar.
- Investigación en RL on-policy con vLLM: permite inspeccionar el layout de tensores del adaptador SkyRL, el efecto de un único paso GRPO con lr 0,00002 y rango 32, y validar pipelines de entrenamiento antes de lanzar ejecuciones completas de 160 actualizaciones.
- Servicio de chat con tool calling sobre vLLM: el ejemplo de la model card levanta el base con el LoRA cargado (`--served-model-name inkling-base`, módulo `inkling-adapted`) y habilita elección automática de herramientas con parser específico de Inkling, útil para prototipos de asistentes que invocan funciones.
- Reproducibilidad y auditoría de artefactos: `training.json` con paso, revisión base y SHA-256 permite verificar qué pesos se evaluaron y con qué revisión del modelo base (`ed40e7da...`), adecuado para trazabilidad en experimentos comparativos.
- Comparación de protocolos de evaluación: el autor publica resultados emparejados identificando política y protocolo; el adaptador sirve como referencia de política entrenada para contrastar con la réplica solo del modelo.
- Pruebas de integración de LoRA en despliegues vLLM: con `--enable-lora --max-lora-rank 32` y `--max-model-len 131072`, es un caso de prueba concreto para validar carga de adaptadores, parsers de razonamiento y tool calling en builds personalizados de vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el experimento público reportará precisión emparejada, llamadas a herramientas y tokens generados cuando terminen los verificadores de validación, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 1,6 GB en el repo y se carga junto al checkpoint base, cuyo tamaño no se especifica en la información proporcionada.
- GPU recomendadas: no disponibles; la model card solo indica "a supported GPU" y menciona un build de vLLM con soporte específico para Inkling.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 32`), build de vLLM con Inkling y SkyRL (`SKYRL_INKLING2_ROLLOUT_EXPERTS=bf16`, `--enforce-eager`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de RL para agentes) ni datos de rendimiento del modelo base.

## Limitaciones y advertencias

- Experimento incompleto: solo se completó 1 de 160 actualizaciones programadas; el adaptador no representa una política convergida y su rendimiento puede ser marginal o inestable.
- Dependencia de un build específico de vLLM con soporte Inkling y del layout de tensores SkyRL; no es portable a servidores vLLM estándar sin ese build.
- Requiere fijar la revisión base `ed40e7da625f594fc9c4990f5f66be24873c22d7`; usar otra revisión puede invalidar el adaptador.
- Sin datos de idiomas, sesgos, alucinación ni evaluación de seguridad en la información disponible.
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base deben verificarse por separado en su propia ficha.
- El ejemplo de servicio desactiva el razonamiento por defecto (`reasoning_effort: none`) y usa `--enforce-eager`, lo que puede afectar al rendimiento y al comportamiento del parser de razonamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/idoru/Inkling-2-Mini-pi-token-budget-harness-adapter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Espacio de estado de réplica: https://huggingface.co/spaces/idoru/inkling-2-mini-harness-adapters
- Blog de referencia del experimento: https://huggingface.co/blog/harness-adapters-at-scale
- Script de build del runtime: https://huggingface.co/spaces/idoru/inkling-2-mini-harness-adapters/blob/main/jobs/build-runtime.sh
- Ajustes de lanzamiento de evaluación: https://huggingface.co/spaces/idoru/inkling-2-mini-harness-adapters/blob/main/jobs/native-eval.sh
