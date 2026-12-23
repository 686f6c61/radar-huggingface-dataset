# biodatlab/Qwen3.5-4B_LoRA_DFT

## Resumen

`biodatlab/Qwen3.5-4B_LoRA_DFT` es un adaptador LoRA (no fusionado) sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el grupo biodatlab (Keetawan, monradach y titipata) para la extracción de decisiones médicas a partir de resúmenes de alta hospitalaria. Forma parte del trabajo MedExact (modelo 1 de su propuesta LAMAR), presentado en la tarea compartida BioNLP 2026.

El adaptador se ha entrenado con Dynamic Fine-Tuning (DFT) usando Unsloth y Hugging Face TRL en precisión BF16, con un LoRA de rango estabilizado (rank 256, alpha 32). El pipeline declarado es `text-generation`, aunque las etiquetas del repositorio incluyen también `image-text-to-text`, lo que sugiere que hereda del modelo base capacidades multimodales; la model card no documenta uso de visión en el adaptador.

Su relevancia es acotada pero específica: es un ejemplo reproducible de ajuste fino paramétricamente eficiente (PEFT) aplicado a un dominio clínico regulado, con datos de MIMIC-III y MedDec, y con hiperparámetros y metodología publicados de forma explícita. El repositorio ocupa 9,3 GB, coherente con un adaptador de rango alto más los artefactos asociados, y registra 1 descarga y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5; el adaptador no está fusionado con el modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere tamaño de pesos a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el entrenamiento se realizó en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B` mediante LoRA de rango estabilizado con rank 256 y alpha 32, entrenado con Dynamic Fine-Tuning (DFT). El entrenamiento se ejecutó en BF16 con Unsloth y Hugging Face TRL. Los hiperparámetros documentados son: learning rate 2e-4, scheduler coseno, warmup ratio 0,05, 2 épocas, batch size por dispositivo 1, acumulación de gradiente de 16 pasos, optimizador `adamw_8bit`, weight decay 0,001 y semilla aleatoria 3407.

Los datos de entrenamiento proceden de dos fuentes clínicas: MIMIC-III (resúmenes de alta hospitalaria) y MedDec (anotaciones de decisiones médicas). No se documenta el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el objetivo declarado es la extracción de decisiones médicas, lo que apunta a un ajuste supervisado sobre anotaciones. No se describen innovaciones técnicas adicionales más allá del uso de DFT y del rango elevado del adaptador.

## Capacidades

- Generación de texto en inglés orientada a la extracción estructurada de decisiones médicas desde resúmenes de alta.
- Capacidad de razonamiento y comprensión de texto clínico heredada del modelo base Qwen3.5-4B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): el pipeline declarado es `text-generation`, pero las etiquetas incluyen `image-text-to-text`, lo que indica que el modelo base es multimodal; la model card no documenta uso de visión en el adaptador.

## Casos de uso

- Extracción de decisiones médicas en resúmenes de alta: el adaptador está entrenado específicamente para identificar y estructurar decisiones clínicas (tratamientos, pruebas solicitadas, derivaciones) a partir de texto de alta hospitalaria, usando anotaciones de MedDec como referencia supervisada.
- Investigación en NLP clínico: sirve como componente reproducible en estudios de extracción de información sanitaria, con hiperparámetros y metodología publicados que permiten replicar y comparar resultados.
- Ensambles de modelos para tareas compartidas: forma parte del enfoque LAMAR de ensambles guiados por acuerdo, por lo que puede combinarse con otros modelos para reducir varianza en la extracción de decisiones.
- Procesamiento por lotes de corpus clínicos: al ser un adaptador ligero sobre un modelo de 4B, permite ejecutar la extracción sobre grandes volúmenes de resúmenes de alta en infraestructura de una sola GPU.
- Evaluación de técnicas PEFT en dominio sanitario: el uso de DFT con LoRA de rango 256 y alpha 32 sirve como referencia metodológica para otros equipos que ajusten modelos Qwen3.5 en dominios regulados.
- Prototipado de pipelines de análisis clínico retrospectivo: puede integrarse en flujos de investigación sobre MIMIC-III para poblar bases de datos estructuradas de decisiones a partir de texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación del adaptador; únicamente referencia el artículo de la tarea compartida BioNLP 2026 (LAMAR at MedExACT 2026), cuyos resultados no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador se aplica sobre Qwen3.5-4B en BF16, por lo que el modelo base domina el consumo de memoria (el repositorio de 9,3 GB incluye el adaptador y artefactos asociados; no se infiere el tamaño de pesos a partir del recuento de parámetros).
- GPU recomendadas: no especificadas en la información proporcionada; por el tamaño del modelo base (4B), cabría en GPUs de consumo con cuantización, aunque no se documentan configuraciones probadas.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers`, `text-generation-inference` y `peft`; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI más allá de la etiqueta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| biodatlab/Qwen3.5-4B_LoRA_DFT | Adaptador LoRA sobre Qwen3.5-4B (no disponible el recuento verificado) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (1 descarga) |
| Qwen/Qwen3.5-4B (modelo base) | 4B (según denominación) | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA clínicos sobre modelos Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la información proporcionada no incluye benchmarks ni modelos comparables documentados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el entrenamiento con datos de MIMIC-III y MedDec puede heredar sesgos de la población y de las prácticas clínicas representadas en esos corpus.
- Riesgo de alucinación: no evaluado en la información proporcionada; en extracción de decisiones médicas, una extracción incorrecta puede tener consecuencias clínicas, por lo que se requiere validación humana.
- Limitaciones de contexto o idioma: el adaptador está declarado solo para inglés; la longitud de contexto no se documenta y depende del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso y uso de MIMIC-III y MedDec están sujetos a sus propias condiciones de PhysioNet (acceso restringido y acuerdo de uso de datos), lo que condiciona la reproducibilidad y el despliegue derivado.
- Caveats para producción: es un adaptador no fusionado (requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador con PEFT); el pipeline declarado es `text-generation` pese a las etiquetas multimodales, por lo que el uso con imágenes no está documentado; el repositorio tiene 1 descarga y 0 likes, sin evidencia de validación externa; no hay benchmarks publicados que respalden su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/biodatlab/Qwen3.5-4B_LoRA_DFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código MedExact LAMAR: https://github.com/biodatlab/medexact-lamar
- Artículo BioNLP 2026 (LAMAR at MedExACT 2026): https://aclanthology.org/2026.bionlp-2.25/
- DOI del artículo: https://doi.org/10.18653/v1/2026.bionlp-2.25
- MIMIC-III: https://physionet.org/content/mimiciii/1.4/
- MedDec: https://physionet.org/content/meddec/1.0.0/
- Unsloth: https://github.com/unslothai/unsloth
