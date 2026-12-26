# haeratunnisa/llama3-8b-Instruct-finetuned-cardiovascular-thesis

## Resumen

`haeratunnisa/llama3-8b-Instruct-finetuned-cardiovascular-thesis` es un ajuste fino (fine-tuning) del modelo Llama 3 8B Instruct, realizado por el usuario haeratunnisa a partir del checkpoint cuantizado en 4 bits `unsloth/llama-3-8b-Instruct-bnb-4bit`. Por el nombre del repositorio, el ajuste está orientado a un dominio cardiovascular y forma parte de un trabajo de tesis, aunque la model card no documenta el conjunto de datos ni el procedimiento de entrenamiento empleado.

El modelo se distribuye en formato safetensors, con un tamaño de repositorio de 0,2 GB, lo que sugiere que los pesos se han subido mayoritariamente en cuantización de 4 bits heredada del modelo base. Está etiquetado en inglés (`en`) y bajo licencia Apache 2.0, igual que el modelo del que deriva. No tiene descargas ni "likes" en el momento de la consulta, lo que indica que es un artefacto de investigación recién publicado y sin validación comunitaria.

Su relevancia es limitada fuera del contexto académico concreto para el que se creó: no aporta mejoras de arquitectura ni de ventana de contexto respecto a Llama 3 8B Instruct (8.192 tokens), y toda su utilidad depende de la calidad de los datos de ajuste, que no se han publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct, ajustado con Unsloth) |
| Parámetros totales | 8.000 millones (modelo base Llama 3 8B; el repositorio contiene el ajuste en 4 bits) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Llama 3 8B Instruct) |
| Tipos de cuantización | 4 bits (bitsandbytes, heredada del base); no se documentan otros formatos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al transformer decoder-only de Llama 3 8B Instruct, con normalización RMSNorm, activaciones SwiGLU, atención con GQA (grouped-query attention) y RoPE con una ventana de contexto de 8.192 tokens. El ajuste se realizó desde el checkpoint `unsloth/llama-3-8b-Instruct-bnb-4bit`, es decir, una versión del modelo base cuantizada en 4 bits mediante bitsandbytes, cargada con la librería Unsloth para acelerar el entrenamiento.

La model card no proporciona información sobre el número de tokens de entrenamiento, la composición del dataset cardiovascular, la existencia de fases de RLHF, DPO o supervisión directa, ni los hiperparámetros usados (learning rate, epochs, LoRA/full fine-tuning). Tampoco se indica si se aplicó LoRA y posteriormente se fusionó, ni si los pesos subidos están en precisión completa o mantienen la cuantización 4-bit. No se documentan innovaciones técnicas propias más allá del uso de Unsloth.

## Capacidades

- Generación de texto en inglés, razonamiento y respuesta a instrucciones heredados de Llama 3 8B Instruct.
- Ajuste específico orientado al dominio cardiovascular (según el nombre del repositorio), aunque sin evaluación publicada.
- Soporte de conversaciones multi-turno hasta 8.192 tokens de contexto.
- Capacidad de generación de código, matemáticas y razonamiento general, siempre que el ajuste no haya degradado estas habilidades del base.
- Soporte potencial de tool calling y function calling, heredado del formato de instrucciones de Llama 3 Instruct; no validado en este checkpoint.
- Capacidades multilingües limitadas: solo se declara inglés; no hay evidencia de que el ajuste preserve el multilingüismo del base.
- No se declaran capacidades de visión, audio, modo "think" ni otras modalidades.

## Casos de uso

- Clasificación y resumen de notas clínicas cardiovasculares en inglés: el modelo puede recibir historiales o informes breves (hasta 8.192 tokens) y generar resúmenes estructurados, aprovechando el ajuste específico de dominio si los datos de entrenamiento son representativos.
- Extracción de entidades y relaciones en literatura cardiológica: encuadrar porciones de artículos en prompts de extracción estructurada; la ventana de 8k permite procesar secciones completas de abstracts y resultados.
- Asistente de FAQ clínico para pacientes en inglés: conversaciones multi-turno sobre conceptos cardiológicos, con la advertencia de que no constituye consejo médico.
- Punto de partida para evaluación académica comparativa frente a Llama 3 8B Instruct en tareas cardiológicas: útil en un marco de tesis para medir el impacto del fine-tuning de dominio con benchmarks propios.
- Integración en pipelines de TGI o transformers para prototipos de investigación: el repo declara compatibilidad con text-generation-inference y `endpoints_compatible`, lo que facilita el despliegue en un endpoint de pruebas.
- Generación asistida de contenido docente sanitario en inglés (preguntas tipo test, resúmenes de guías clínicas), con revisión humana obligatoria dada la ausencia de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en 4 bits: aproximadamente 6-7 GB de pesos más overhead de activaciones y KV cache, en torno a 8-10 GB para inferencia con contexto moderado.
- VRAM estimada en fp16 (si se desfusiona y convierte): alrededor de 16 GB de pesos, 18-20 GB totales.
- GPU recomendadas para fp16: A100 40GB, H100, L40S o RTX 4090 (24 GB); para 4 bits: RTX 4080/4090, RTX 3090 o incluso GPUs de 12 GB con contexto corto.
- Cabe en GPUs de consumo en cuantización 4 bits; en fp16 encaja en RTX 4090 pero no en GPUs de 12-16 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (`text-generation-inference` en tags), vLLM (si se dispone de pesos compatibles), llama.cpp/Ollama (requiere conversión a GGUF, no incluida). Unsloth se cita solo como herramienta de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| haeratunnisa/llama3-8b-Instruct-finetuned-cardiovascular-thesis | 8B (4 bits) | 8.192 | Apache 2.0 | en | HF, 0 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8.192 | Llama 3 Community License | multilingüe (8 idiomas) | Ampliamente usado y validado |
| unsloth/llama-3-8b-Instruct-bnb-4bit | 8B (4 bits) | 8.192 | Apache 2.0 (según repo Unsloth) | inglés y otros | Muy utilizado en fine-tuning |
| Otros fine-tunes médicos de Llama 3 8B | 8B | 8.192 | variable | en | variable |

No hay métricas publicadas para el modelo ajustado que permitan compararlo en rendimiento con las alternativas.

## Limitaciones y advertencias

- Sin evaluación publicada: no existen benchmarks, métricas clínicas ni validación externa; el rendimiento real en dominio cardiovascular es desconocido.
- Riesgo de alucinación alto en contenido médico: cualquier salida debe revisarse por profesionales sanitarios y no debe usarse como consejo clínico.
- Datos de entrenamiento no documentados: se desconoce si hubo fuga de datos, sobreajuste o sesgos específicos del dataset de la tesis.
- Solo inglés declarado: el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Licencia Apache 2.0 declarada, pero el modelo deriva de Llama 3 de Meta, cuyos términos originales pueden imponer restricciones adicionales (uso comercial, atribución); conviene revisar la licencia de Llama 3 antes de uso comercial.
- Checkpoint cuantizado en 4 bits: la calidad puede ser inferior al base sin cuantizar y el ajuste sobre 4 bits puede degradar capacidades generales (código, matemáticas).
- Repositorio con 0 descargas y sin "likes": no ha pasado por revisión comunitaria; puede contener errores de configuración o pesos incompletos.
- Modelo orientado a tesis y prototipado; no está preparado para producción sin una revalidación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/haeratunnisa/llama3-8b-Instruct-finetuned-cardiovascular-thesis
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Paper de Llama 3: no disponible en la información proporcionada
- Blog o demo adicionales: no disponibles
