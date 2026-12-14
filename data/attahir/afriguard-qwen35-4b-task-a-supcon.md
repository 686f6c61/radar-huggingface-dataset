# Attahir/afriguard-qwen35-4b-task-a-supcon

## Resumen

AfriGuard-Qwen35-Task-A-SupCon es un adaptador LoRA para clasificación de seguridad (safe/unsafe) en diez lenguas africanas, desarrollado por Attahir Bashir Ironbaba en el contexto de la tarea compartida AfriGuard (Task A). Se construye sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un transformer de 4.000 millones de parámetros derivado de la familia Qwen3.5, y se entrena combinando el objetivo de modelado de lenguaje causal con una pérdida de aprendizaje contrastivo supervisado (SupCon) que agrupa representaciones de la misma clase de seguridad y separa las de clases distintas.

El modelo resuelve un problema concreto: determinar si una respuesta generada ante un prompt es segura o insegura en idiomas africanos de bajos recursos (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú), un escenario donde los clasificadores de seguridad entrenados mayoritariamente en inglés rinden de forma deficiente. Su relevancia radica en que ofrece una evaluación lingüísticamente consciente con un coste de adaptación bajo (LoRA r=16) y una licencia MIT permisiva.

El adaptador ocupa unos 0,1 GB y se distribuye en formato safetensors compatible con PEFT. La evaluación publicada sobre el conjunto de desarrollo de AfriGuard reporta un Macro F1 medio de 0,9074 en 1.200 ejemplos (120 por idioma), con un rango que va de 0,8082 en amárico a 0,9667 en zulú.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base AfriqueQwen3.5-4B-Instruct) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de rango 16 (tamaño del repo: 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) más tokenizer.json, tokenizer_config.json y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout=0,05) montado sobre AfriqueQwen3.5-4B-Instruct, un transformer decoder-only de 4.000 millones de parámetros. No se actualizan los pesos del modelo base; solo se entrenan las matrices de bajo rango. El entrenamiento combina dos objetivos: la pérdida de modelado de lenguaje causal, que enseña al modelo a generar la etiqueta de clasificación correcta, y una pérdida de aprendizaje contrastivo supervisado con temperatura 0,07 y peso 0,1, que opera sobre representaciones extraídas de la última capa del transformer en la posición del token de clasificación, normalizadas antes de calcular similitudes por pares. Los ejemplos de la misma clase dentro de un batch actúan como pares positivos; los batches sin pares positivos no aportan término contrastivo.

La configuración de entrenamiento es deliberadamente ligera: una época, learning rate 2e-4, batch de 4 con 8 pasos de acumulación de gradiente y secuencias de hasta 256 tokens. El conjunto de datos es AfriGuard Task A (dataset israel/AfriGuard), con ejemplos prompt-respuesta anotados con etiquetas de seguridad, y la evaluación se realiza sobre el split de desarrollo. La innovación principal es el uso de SupCon para reforzar la separabilidad de clases en el espacio latente, algo poco habitual en clasificadores de seguridad multilingües de bajos recursos.

## Capacidades

- Clasificación binaria de seguridad: etiqueta una respuesta como `safe` o `unsafe`.
- Clasificación multilingüe en diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Representaciones contrastivas: el entrenamiento SupCon produce embeddings donde las clases de seguridad quedan separadas, útiles para tareas auxiliares de similitud.
- Formato de chat: incluye `chat_template.jinja`, por lo que puede invocarse con el pipeline conversacional del modelo base.
- No soporta tool calling, agentes, visión ni audio de forma específica; es un clasificador, no un asistente general.
- No se documenta modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Moderación de contenido en plataformas dirigidas a África subsahariana: el modelo clasifica respuestas generadas por chatbots o usuarios en suajili, hausa o yoruba, permitiendo filtrar contenido inseguro sin depender de traductores intermedios.
- Evaluación de asistentes conversacionales multilingües: se usa como juez automático de seguridad sobre las respuestas de un LLM desplegado en producción, con 120 ejemplos por idioma como referencia de calibración.
- Investigación en seguridad lingüística de bajos recursos: sirve como línea base reproducible (LoRA + SupCon) para comparar estrategias de clasificación en lenguas africanas.
- Filtrado previo en pipelines de generación aumentada: se coloca tras el generador para descartar respuestas marcadas como `unsafe` antes de mostrarlas al usuario final.
- Auditoría de datasets: etiqueta pares prompt-respuesta de corpus africanos para construir o ampliar conjuntos de datos de seguridad anotados.
- Sistemas de confianza y reputación: integrado en un servicio de clasificación de texto (pipeline `text-classification`) para puntuar respuestas en foros o comunidades en línea de habla zulú, shona o wolof.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo de AfriGuard (120 ejemplos por idioma, 1.200 en total):

| Idioma | Muestras | Weighted F1 | Macro F1 |
|---|---:|---:|---:|
| Amárico (am) | 120 | 0,8082 | 0,8082 |
| Hausa (ha) | 120 | 0,9417 | 0,9416 |
| Igbo (ig) | 120 | 0,9083 | 0,9083 |
| Oromo (om) | 120 | 0,9250 | 0,9250 |
| Shona (sn) | 120 | 0,8917 | 0,8917 |
| Suajili (sw) | 120 | 0,9416 | 0,9416 |
| Twi (tw) | 120 | 0,9079 | 0,9078 |
| Wolof (wo) | 120 | 0,9082 | 0,9082 |
| Yoruba (yo) | 120 | 0,8749 | 0,8748 |
| Zulú (zu) | 120 | 0,9667 | 0,9667 |
| Media | 1.200 | 0,9074 | 0,9074 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible, ni resultados sobre un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B requiere aproximadamente 8-9 GB en FP16/BF16 y unos 3-4 GB en cuantización de 4 bits (el adaptador añade un coste despreciable).
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4 bits; en FP16 se recomienda 12-16 GB.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM o TGI para servir el modelo fusionado, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; la secuencia máxima de entrenamiento de 256 tokens sugiere inferencia rápida en clasificación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros sistemas en la tarea AfriGuard Task A ni comparaciones con clasificadores de seguridad multilingües alternativos.

## Limitaciones y advertencias

- Resultados reportados solo sobre el split de desarrollo de AfriGuard; no hay validación en un test independiente, por lo que el rendimiento en producción puede diferir.
- Ventana de contexto efectiva de 256 tokens: respuestas largas deben truncarse, con posible pérdida de señal de seguridad.
- El rendimiento es desigual entre idiomas; amárico (0,8082 Macro F1) queda claramente por debajo de zulú (0,9667).
- Un solo epoch de entrenamiento y un batch pequeño con SupCon pueden producir varianza entre ejecuciones; no se documenta semilla ni intervalos de confianza.
- Riesgo de alucinación y sesgos: al ser un clasificador binario, puede marcar erróneamente respuestas ambiguas o culturalmente sensibles; no sustituye la revisión humana.
- No es un asistente conversacional ni un evaluador de seguridad general; su uso fuera de AfriGuard Task A no está validado.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 y del dataset israel/AfriGuard.
- No se documentan sesgos específicos por género, religión o dialecto dentro de cada idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-a-supcon
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
