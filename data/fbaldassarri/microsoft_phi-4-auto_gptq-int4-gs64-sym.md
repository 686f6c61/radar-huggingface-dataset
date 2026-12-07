# fbaldassarri/microsoft_phi-4-auto_gptq-int4-gs64-sym

## Resumen

Este repositorio contiene una versión cuantizada a 4 bits del modelo microsoft/phi-4, publicada por el usuario fbaldassarri. No es un modelo nuevo, sino un artefacto de cuantización de solo pesos (weight-only quantization, WoQ) generado con el framework Intel AutoRound v0.16.1 aplicando el algoritmo GPTQ. El objetivo es reducir la huella de memoria y acelerar la inferencia del Phi-4 original (14.700 millones de parámetros aproximados en su forma completa) manteniendo la mayor fidelidad posible respecto al modelo en bfloat16.

La cuantización emplea INT4 con tamaño de grupo 64 y esquema simétrico, y está pensada explícitamente para ejecución en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en la serie Core Ultra) a través de OpenVINO. El autor reporta una aceleración de 2-3 veces con una ligera pérdida de precisión en configuración W4G64.

Es relevante para desarrolladores que quieran desplegar Phi-4 en entornos con recursos limitados o en plataformas Intel, ya que permite reducir el peso del modelo a aproximadamente 11,5 GB en el repositorio. La licencia es MIT, heredada del modelo base. El modelo es de tipo conversacional/instruct y está orientado a generación de texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: phi3) |
| Parametros totales | 2.972.902.400 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | INT4, group size 64, simétrica, WoQ con GPTQ (AutoGPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato AutoGPTQ); repo de 11,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/phi-4, un transformer causal de tipo phi3. Esta ficha corresponde exclusivamente al proceso de cuantización, no al entrenamiento del modelo original: el autor no documenta datos de preentrenamiento, composición del dataset ni fases de RLHF/DPO, por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de este artefacto es el pipeline de cuantización. Se empleó Intel AutoRound v0.16.1 con el algoritmo GPTQ, cargando el modelo en torch.bfloat16, con calibración en CPU sobre 64 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch size 2. El proceso completo tardó 18.772,3 segundos (unas 312,9 minutos). El autor publica telemetría de pérdida de reconstrucción por bloque: la pérdida media final es de 0,00002 y la máxima de 0,00013 en el bloque 39 (factor de mejora 1,43x), mientras que la mejora media por bloque frente al redondeo simple es de 8,64x. El bloque 39 aparece como el más degradado (unas 22 veces por encima de la mediana), lo que el autor señala como aceptable para la mayoría de usos pero a vigilar.

## Capacidades

- Generación de texto conversacional e instructiva: el modelo está diseñado para usar su plantilla de chat integrada, no para prompts de texto sin formato.
- Razonamiento y matemáticas: heredadas de Phi-4, aunque no se documentan resultados específicos tras la cuantización.
- Generación de código: capacidad propia del modelo base, no verificada en esta versión cuantizada.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada para esta versión.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en CPU Intel: el modelo está cuantizado específicamente para inferencia en CPU Intel mediante intel-extension-for-pytorch, lo que permite ejecutar Phi-4 en servidores sin GPU dedicada.
- Inferencia en iGPU Intel Arc: pensado para equipos con gráficos integrados Arc (por ejemplo, Core Ultra 185H), donde la cuantización INT4 reduce la memoria necesaria y aprovecha la aceleración por hardware.
- Ejecución en NPU Intel (AI Boost): orientado a portátiles Core Ultra, permitiendo inferencia local de bajo consumo mediante OpenVINO.
- Asistentes conversacionales locales: al ser un modelo instruct con plantilla de chat, sirve para construir asistentes de texto en inglés que se ejecuten en hardware de consumo.
- Prototipado y evaluación de Phi-4 en entornos con poca VRAM: la reducción a INT4 permite probar el modelo antes de comprometerse con el despliegue del modelo completo en bfloat16.
- Reproducción de pipelines de cuantización: el repositorio documenta una receta completa (auto-round-pipeline, versión fijada, parámetros exactos) útil para equipos que quieran replicar o adaptar el proceso a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta métricas internas de pérdida de reconstrucción por bloque durante la cuantización (pérdida media final 0,00002, máxima 0,00013) y una estimación cualitativa de aceleración de 2-3x, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones directas.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 11,5 GB en INT4; la inferencia requiere espacio adicional para el contexto y los estados de activación.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD en la model card; el foco es hardware Intel (CPU, iGPU Arc, NPU AI Boost).
- ¿Cabe en GPU de consumo? No confirmado para GPU de consumo; el autor orienta el artefacto a plataformas Intel.
- Opciones de despliegue: transformers con AutoGPTQ, intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y text-generation-inference según las etiquetas del repositorio. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: solo se indica una aceleración de 2-3x frente al modelo sin cuantizar, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (phi-4 INT4 GPTQ) | 2.972.902.400 (safetensors cuantizados) | no disponible | INT4 gs64 simetrica | MIT | Hugging Face |
| microsoft/phi-4 (original) | no disponible en la informacion | no disponible | bfloat16 | MIT | Hugging Face |
| Otras cuantizaciones de phi-4 | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión por cuantización: el autor reconoce una ligera caída de exactitud en W4G64; el bloque 39 muestra una degradación notablemente mayor que la mediana.
- Riesgo de alucinación: inherente al modelo base; no se documenta mitigación específica en esta versión.
- Idioma: solo se declara inglés, lo que limita su uso en castellano u otros idiomas.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero conviene revisar la licencia del modelo base enlazada en la model card.
- `inference: false` en la model card: el autor marca el repositorio como no listo para inferencia directa, lo que puede implicar requisitos de configuración adicionales.
- Dependencia de hardware Intel: el artefacto está optimizado para CPU/iGPU/NPU Intel; el rendimiento en otras plataformas no está documentado.
- Contexto: no se especifica la longitud de contexto soportada, un dato crítico para aplicaciones de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_gptq-int4-gs64-sym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
