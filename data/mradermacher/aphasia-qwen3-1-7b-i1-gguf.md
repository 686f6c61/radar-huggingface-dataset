# mradermacher/aphasia-qwen3-1.7b-i1-GGUF

## Resumen

`mradermacher/aphasia-qwen3-1.7b-i1-GGUF` es un conjunto de cuantizaciones GGUF con calibración imatrix (formato i1) del modelo `hongyue0721/aphasia-qwen3-1.7b`, un ajuste fino mediante LoRA sobre la base Qwen3 de 1.700 millones de parámetros. El modelo está etiquetado con los descriptores `aphasia` y `analog-horror`, lo que indica que se trata de un fine-tune de carácter temático o creativo más que de un modelo de propósito general; la model card no documenta el corpus de ajuste ni el objetivo exacto del entrenamiento.

El repositorio lo publica mradermacher, que genera y distribuye cuantizaciones GGUF de modelos de terceros para su uso con llama.cpp y derivados. La relevancia práctica de esta ficha es que permite ejecutar el modelo en hardware de consumo con requisitos de memoria muy bajos: las cuantizaciones van desde 0,6 GB (IQ1_S) hasta 1,5 GB (Q6_K), lo que lo hace viable en GPU de gama media, portátiles y equipos con CPU.

El modelo trabaja en chino e inglés, se distribuye únicamente en formato GGUF y no declara licencia en la información disponible, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA sobre `hongyue0721/aphasia-qwen3-1.7b`; detalles de capas y cabezas no disponibles |
| Parámetros totales | 1.700 millones (según el identificador del modelo; el recuento no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también existe variante estática en `mradermacher/aphasia-qwen3-1.7b-GGUF` |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en Hugging Face usa transformers |
| Tamaño del repositorio | 21,6 GB (suma de todas las cuantizaciones publicadas) |
| Tamaño por cuantización | 0,6 GB (IQ1_S/IQ1_M) a 1,5 GB (Q6_K); 1,2 GB en Q4_K_M |
| Pipeline | text-generation |
| Descargas | 2.781 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 en su variante de 1.700 millones de parámetros, una arquitectura transformer densa de la familia Qwen3 de Alibaba. Sobre esa base se aplicó un ajuste fino con LoRA, según reflejan las etiquetas `lora` y `base_model:adapter:hongyue0721/aphasia-qwen3-1.7b`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre hiperparámetros del adaptador.

La contribución técnica del repositorio es la cuantización con imatrix (denominada i1 por mradermacher), que utiliza una matriz de importancia calculada a partir de datos de calibración para ponderar la pérdida de precisión por tensor. Esto mejora la calidad de las cuantizaciones de baja precisión frente a las estáticas: la propia model card indica que i1-IQ3_S "beats Q3_K*" y que i1-Q6_K es "prácticamente como Q6_K estático". Se incluye además el fichero `aphasia-qwen3-1.7b.imatrix.gguf` (0,1 GB) para quien quiera generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional en chino e inglés (etiqueta `conversational`).
- Ajuste temático orientado a `aphasia` y `analog-horror`, según las etiquetas del autor; no se detalla el comportamiento concreto.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es únicamente `text-generation`.
- Modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Generación de narrativa de terror analógico: el modelo está etiquetado explícitamente con `analog-horror`, por lo que encaja en la producción de relatos, guiones o diálogos con esa estética, ejecutándose en local con cuantizaciones Q4_K_M de 1,2 GB.
- Prototipado de chatbots temáticos en equipos sin GPU dedicada: al caber en menos de 2 GB de memoria, puede correr en CPU con llama.cpp para pruebas de concepto de asistentes conversacionales en chino o inglés.
- Generación de texto en aplicaciones de borde (edge): su tamaño reducido permite integrarlo en dispositivos con poca memoria, como Raspberry Pi o portátiles antiguos, para tareas de texto creativo sin conexión.
- Filtrado y clasificación de texto en pipelines locales: con un coste de inferencia bajo, puede usarse para etiquetar o reescribir contenido en inglés o chino dentro de flujos batch.
- Experimentación académica con cuantizaciones: el repositorio incluye el fichero imatrix y 24 variantes de cuantización, lo que lo convierte en un banco de pruebas para medir el impacto de la precisión en la perplejidad y la calidad de salida.
- Evaluación de adaptadores LoRA sobre Qwen3: al estar el adaptador publicado por separado (`hongyue0721/aphasia-qwen3-1.7b`), sirve para estudiar cómo se comporta un fine-tune de dominio específico frente a la base Qwen3-1.7B.
- Uso en entornos sin acceso a API externa: la distribución en GGUF permite desplegarlo con Ollama o llama.cpp en máquinas aisladas, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de perplejidad para las distintas cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB y 1,5 GB solo para los pesos, según la cuantización elegida; hay que añadir la memoria del contexto KV, que depende de la longitud de contexto (no disponible).
- Cuantización recomendada por el autor: i1-Q4_K_M (1,2 GB), descrita como "fast, recommended"; i1-Q4_K_S (1,2 GB) como "optimal size/speed/quality".
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas, incluidas GTX 1650, RTX 3050, RTX 3060 y superiores; también en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo endpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| aphasia-qwen3-1.7b-i1-GGUF (este) | 1,7 B | no disponible | GGUF (i1) | no disponible | Fine-tune LoRA temático sobre Qwen3-1.7B, zh/en |
| Qwen3-1.7B (base) | 1,7 B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 (según la familia Qwen3) | Modelo generalista del que deriva; licencia permisiva |
| aphasia-qwen3-1.7b (adaptador original) | 1,7 B | no disponible | safetensors (transformers) | no disponible | Modelo base del que se generan estas cuantizaciones |
| aphasia-qwen3-1.7b-GGUF (cuantizaciones estáticas) | 1,7 B | no disponible | GGUF estático | no disponible | Misma base sin calibración imatrix; menor calidad en baja precisión |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor del modelo base antes de desplegarlo en producción.
- El modelo es un fine-tune temático (`aphasia`, `analog-horror`) sin documentación sobre el dataset de ajuste, por lo que su comportamiento fuera de ese dominio es incierto y puede degradarse respecto a Qwen3-1.7B.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en modelos de 1,7 B el riesgo es inherentemente alto, especialmente en tareas factuales.
- Cobertura lingüística limitada a chino e inglés; no hay soporte declarado de español.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones largas.
- Las cuantizaciones por debajo de Q3 (IQ1, IQ2, Q2_K) tienen pérdida de calidad significativa; la propia model card las etiqueta como "for the desperate", "mostly desperate" o "very low quality".
- El recuento de parámetros de 1,7 B proviene del identificador del modelo y no está verificado; no debe usarse para inferir el tamaño exacto de los pesos.
- No hay información sobre sesgos, filtros de seguridad ni comportamientos dañinos; en un modelo de temática de terror analógico conviene revisar las salidas antes de exponerlas a usuarios finales.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/aphasia-qwen3-1.7b-i1-GGUF
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/aphasia-qwen3-1.7b-GGUF
- Modelo base (adaptador LoRA): https://huggingface.co/hongyue0721/aphasia-qwen3-1.7b
- Página de descargas de mradermacher para este modelo: https://hf.tst.eu/model#aphasia-qwen3-1.7b-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
