# IAmGodIAm/ministral3-8b-8k-event-classifier-lora

## Resumen

El repositorio `IAmGodIAm/ministral3-8b-8k-event-classifier-lora` contiene tres adaptadores LoRA entrenados sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, el modelo instructivo de 8 mil millones de parámetros de Mistral AI publicado bajo licencia Apache 2.0. El objetivo de los adaptadores es la clasificación de tipos de evento en formularios 8-K de la SEC (Securities and Exchange Commission), es decir, la categorización de comunicaciones corporativas relevantes que las empresas cotizadas estadounidenses presentan ante el regulador.

Cada adaptador corresponde a una semilla de entrenamiento distinta (617, 618 y 619), con idéntica configuración LoRA (r=64, alpha=128, dropout 0.05) y un tamaño de 713.103.144 bytes por adaptador. El repositorio no incluye pesos fusionados ni cuantizaciones; únicamente los ficheros `adapter_model.safetensors` y `adapter_config.json` por semilla, lo que obliga a cargar el modelo base completo para su uso.

La relevancia del proyecto es acotada y de nicho: se trata de un fine-tune supervisado sobre un conjunto de datos propio de 1.250 filas de entrenamiento y 300 de evaluación, orientado a una tarea de clasificación financiera concreta. El repositorio no presenta descargas ni interacciones, no publica resultados de benchmarks y no documenta el rendimiento de los adaptadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only (modelo base Ministral-3-8B-Instruct) |
| Parámetros totales | no disponible (el modelo base es de 8B; el adaptador LoRA no declara recuento de parámetros) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el nombre del repo sugiere 8k, sin confirmación en la model card) |
| Tipos de cuantización | no disponible (solo se distribuyen adaptadores `safetensors` en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT) + `adapter_config.json` |

Detalles adicionales del adaptador:

| Parámetro | Valor |
|---|---|
| Rango LoRA (r) | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0.05 |
| Versión de PEFT | 0.22.0 |
| Semillas | 617, 618, 619 |
| Tamaño por adaptador | 713.103.144 bytes |
| SHA256 del `adapter_config.json` | `4cf9d23064bfb4a3c7ae44c19669d7ed19a2fc27af136db8ac384a7d815236b2` |
| Tamaño total del repo | 2,1 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune mediante LoRA sobre `Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only de 8B parámetros en precisión BF16. Los adaptadores emplean rango 64, alpha 128 y dropout 0.05, configuración que implica una capacidad de adaptación moderada-alta respecto a la dimensión del modelo base. Se distribuyen tres adaptadores independientes, uno por semilla, lo que permite comparar la estabilidad del ajuste entre ejecuciones y potencialmente promediar o seleccionar el mejor adaptador.

El entrenamiento se realizó sobre el dataset `IAmGodIAm/8k-event-classifier-sft`, con 1.250 filas de entrenamiento y 300 de evaluación en formato JSONL. No se documenta el número de tokens vistos, la composición del corpus, ni si hubo fases de RLHF o DPO. La model card no describe innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del procedimiento estándar de LoRA con PEFT 0.22.0. El proceso de reproducción se limita a colocar los adaptadores en `runs/adapter_seed{617,618,619}` y ejecutar `run_eval.sh`.

## Capacidades

- Clasificación de tipos de evento en formularios 8-K de la SEC, tarea principal del fine-tune.
- Generación de texto instructivo heredada del modelo base Ministral-3-8B-Instruct.
- Razonamiento y respuesta a instrucciones en formato conversacional (capacidad del modelo base, no validada en este adaptador).
- Soporte de tool calling y function calling: no documentado para este adaptador; el modelo base podría soportarlo, pero no se confirma.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Clasificación automática de 8-K en pipelines regulatorios: el adaptador etiqueta el tipo de evento de cada formulario presentado ante la SEC, lo que permite enrutar documentos a equipos de cumplimiento o análisis financiero sin revisión manual inicial.
- Monitorización de comunicaciones corporativas: integrado en un sistema que ingiere el feed EDGAR, el modelo clasifica eventos (cambios de directiva, adquisiciones, resultados, etc.) y dispara alertas según categoría.
- Enriquecimiento de bases de datos financieras: asignación de etiquetas de evento a registros históricos de 8-K para facilitar consultas analíticas y estudios de series temporales.
- Evaluación comparativa de semillas: al disponer de tres adaptadores, un equipo de investigación puede medir la varianza del fine-tune y seleccionar el más estable para producción.
- Filtrado previo en due diligence: clasificación rápida de grandes volúmenes de filings para aislar los eventos materiales antes de la revisión legal.
- Prototipado de clasificadores financieros: el adaptador sirve como punto de partida para fine-tunes adicionales sobre dominios regulatorios adyacentes (10-K, 10-Q, 13-D).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al requerir el modelo base de 8B en BF16, se necesitan aproximadamente 16 GB solo para los pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits del modelo base, alrededor de 5-6 GB, aunque el adaptador LoRA no se distribuye cuantizado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en BF16 con contexto moderado.
- GPU de consumo: una RTX 4090 o RTX 3090 (24 GB) puede alojar el modelo base en BF16 si se limita la longitud de contexto; en GPUs de 12-16 GB sería necesario cuantizar el modelo base.
- Opciones de despliegue: carga mediante PEFT + Transformers, o fusión del adaptador con el modelo base y posterior conversión a GGUF para llama.cpp/Ollama, o a formato compatible con vLLM/TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Ministral-3-8B) | 8B (base) | no disponible | Clasificación 8-K | Apache 2.0 | Hugging Face, 0 descargas |
| Ministral-3-8B-Instruct (base) | 8B | no disponible | Instrucción general | Apache 2.0 | Hugging Face, ampliamente disponible |
| Clasificadores FinBERT / modelos financieros | ~110M-340M | 512 tokens | Sentimiento/clasificación financiera | variable | Hugging Face |
| Modelos LLM generales de 7-8B (p. ej. Llama 3.1 8B) | 8B | 128k | Instrucción general | licencia comunitaria | Hugging Face |

La comparación directa con clasificadores financieros especializados no es posible sin datos de rendimiento publicados para este adaptador.

## Limitaciones y advertencias

- No se publican métricas de evaluación, por lo que se desconoce la precisión real del clasificador sobre el conjunto de test.
- El dataset de entrenamiento es pequeño (1.250 filas), lo que aumenta el riesgo de sobreajuste y de baja generalización a tipos de evento poco representados.
- El repositorio no incluye pesos fusionados ni cuantizaciones; el usuario debe cargar el modelo base de 8B, lo que incrementa los requisitos de hardware y la complejidad de despliegue.
- No se documentan sesgos conocidos, pero al entrenarse sobre filings de la SEC en inglés, es probable que el rendimiento caiga fuera de ese dominio y idioma.
- Riesgo de alucinación inherente al modelo base: en tareas de clasificación, puede producir etiquetas no válidas si no se restringe la decodificación.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del dataset de entrenamiento (`IAmGodIAm/8k-event-classifier-sft`) antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- La fecha de creación (2026-12-08) y la falta de pipeline declarado sugieren un proyecto en fase temprana o experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IAmGodIAm/ministral3-8b-8k-event-classifier-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/IAmGodIAm/8k-event-classifier-sft
- PEFT (librería): https://github.com/huggingface/peft
