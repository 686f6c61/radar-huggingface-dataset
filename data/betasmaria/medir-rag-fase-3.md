# betasmaria/medir-rag-fase-3

## Resumen

MedIR-RAG Fase 3 es un adaptador LoRA (entrenado con QLoRA) sobre Qwen2.5-3B-Instruct, desarrollado por Paulo A. Julio y Betânia Silá en el marco de la asignatura Recuperación de Información en Bases de Texto de la Universidade de Évora. El modelo aborda la generación de respuestas aumentadas por recuperación (RAG) sobre preguntas biomédicas de PubMedQA, con el objetivo de estudiar el efecto de la cuantización NF4 y del adaptador LoRA en el tiempo de inferencia y el consumo de memoria.

El proyecto no busca tanto maximizar la calidad como medir de forma reproducible el compromiso entre memoria, latencia y fidelidad en un entorno de GPU de gama media (Tesla T4). Se ejecutaron 3 200 respuestas (800 preguntas × 4 configuraciones: FP16/NF4 con y sin adaptador) y se añadió un piloto de evaluación RAGAS con diez preguntas.

Es relevante ahora porque documenta de forma abierta y reproducible una cadena RAG completa (recuperación, generación cuantizada, evaluación con juez local) sobre un modelo de 3B parámetros, un escenario habitual para equipos con recursos limitados. El repositorio de Hugging Face no contiene pesos (tamaño 0,0 GB); los artefactos (informe PDF, ZIP con código y CSV de resultados) son los que se distribuyen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-3B-Instruct) con adaptador LoRA entrenado mediante QLoRA |
| Parámetros totales | 3B (heredados del modelo base; el adaptador LoRA añade parámetros no disponibles) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 024 tokens en la configuración de generación del estudio (150 reservados para la respuesta) |
| Tipos de cuantización | FP16 y NF4 (bitsandbytes); el adaptador se evaluó en ambos modos |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible en el repositorio (0,0 GB; el paquete no incluye pesos de entrenamiento ni respuestas individuales) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros. El adaptador se entrenó con QLoRA utilizando 2 000 ejemplos y 125 pasos de entrenamiento, en el contexto de la tarea PubMedQA. No se documentan la composición detallada del dataset, el número total de tokens de entrenamiento ni el uso de RLHF o DPO adicionales.

La innovación metodológica del trabajo no está en la arquitectura sino en la evaluación sistemática: las mismas 800 preguntas se pasaron por cuatro configuraciones (FP16 sin adaptador, FP16 con adaptador, NF4 sin adaptador, NF4 con adaptador) en una Tesla T4. El límite de contexto en generación fue de 1 024 tokens, reservando 150 para la respuesta. Además, se midió la recuperación de evidencia: el artículo de referencia apareció entre los cinco primeros resultados en 788 de 800 preguntas (98,5 %) y llegó al modelo tras el recorte de contexto en 784 casos (98,0 %).

## Capacidades

- Generación de texto en portugués e inglés orientada a preguntas biomédicas (PubMedQA).
- Generación aumentada por recuperación: el adaptador está entrenado para responder a partir de evidencia recuperada.
- Razonamiento sobre contexto documental limitado a la ventana de 1 024 tokens configurada en el estudio.
- Soporte de cuantización NF4 y FP16 para despliegue con menor huella de memoria.
- Evaluación reproducible con RAGAS 0.2.15 usando un juez local (Mistral-7B-Instruct-v0.3 en NF4) y embeddings all-MiniLM-L6-v2.
- Capacidades heredadas del modelo base (Qwen2.5-3B-Instruct) como instruction following, pero no verificadas ni evaluadas en el marco del proyecto.
- Soporte de tool calling, agentes o visión: no disponible.

## Casos de uso

- Responder preguntas biomédicas con evidencia recuperada: el modelo se usa junto a un retriever sobre PubMed/PubMedQA para generar respuestas citando el contexto; es adecuado porque el adaptador se entrenó específicamente sobre esa tarea y el estudio midió la tasa de acierto de recuperación (98,0 % tras el recorte de contexto).
- Despliegue en GPU de gama media: con cuantización NF4 el pico de memoria medido fue de 2,104 GiB sin adaptador y 2,216 GiB con adaptador en una Tesla T4, lo que permite ejecutar la cadena RAG en hardware asequible.
- Prototipado de pipelines RAG con evaluación automática local: el repositorio incluye scripts y resultados RAGAS (fidelidad 0,2750, relevancia 0,8120, precisión del contexto 0,9750 en diez preguntas), útiles como plantilla de evaluación sin servicios externos.
- Investigación sobre el compromiso cuantización/latencia: los CSV de comparación de las cuatro configuraciones (ms/pregunta, ms/token, pico de memoria) sirven para elegir entre FP16 y NF4 según el presupuesto de tiempo (3 433,81 ms/pregunta en FP16 con adaptador frente a 8 637,92 ms/pregunta en NF4 con adaptador).
- Análisis de la relación entre precisión del contexto y fidelidad: el contraste entre precisión del contexto de 0,9750 y fidelidad de 0,2750 convierte al modelo en un caso de estudio sobre cuándo la recuperación correcta no garantiza respuestas fieles.
- Reproducción académica y validación de código: el ZIP incluye caderno, gráficos y tests unitarios ejecutables con Python 3.9 o superior, útil para docencia o replicación de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos en el trabajo son de rendimiento y evaluación RAG:

| Configuración | Tokens generados | Pico de memoria (GiB) | ms/pregunta | ms/token |
|---|---:|---:|---:|---:|
| FP16 sin adaptador | 66 135 | 5,962 | 3 747,01 | 45,33 |
| FP16 con adaptador | 25 882 | 6,134 | 3 433,81 | 106,14 |
| NF4 sin adaptador | 72 688 | 2,104 | 12 187,25 | 134,13 |
| NF4 con adaptador | 27 277 | 2,216 | 8 637,92 | 253,34 |

Evaluación RAGAS local (10 preguntas, NF4 con adaptador, juez Mistral-7B-Instruct-v0.3 en NF4):

| Métrica | Media | Válidas | Fallas |
|---|---:|---:|---:|
| Fidelidad | 0,2750 | 10/10 | 0 |
| Relevancia de la respuesta | 0,8120 | 10/10 | 0 |
| Precisión del contexto | 0,9750 | 10/10 | 0 |

Notas medidas por los autores: NF4 reduce el pico de memoria un 64,7 % sin adaptador y un 63,9 % con adaptador frente a FP16; con NF4, añadir el LoRA reduce un 29,1 % el tiempo por pregunta, frente a un 8,4 % en FP16. La evaluación RAGAS se completó en 14 min 46 s (sin contabilizar instalación ni carga).

## Requisitos de hardware

- Memoria: aproximadamente 6 GiB de pico en FP16 y entre 2,1 y 2,2 GiB en NF4 (medido en Tesla T4).
- GPU recomendadas: Tesla T4 (validada en el estudio), A100, H100 o RTX 4090; con NF4 cabe en GPUs de consumo con 8 GB de VRAM o más.
- Cabe en GPU de consumo: sí en modo NF4 (pico ~2,2 GiB); en FP16 requiere aproximadamente 6 GiB.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI) en el material disponible; el entrenamiento y la inferencia se hicieron con QLoRA y cuantización bitsandbytes NF4 en Tesla T4, con flujo reproducido en scripts de Python.
- Latencia y throughput: 3 433,81 ms/pregunta en FP16 con adaptador y 8 637,92 ms/pregunta en NF4 con adaptador; 12 187,25 ms/pregunta en NF4 sin adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedIR-RAG Fase 3 (este) | 3B + adaptador LoRA | 1 024 tokens en configuración de estudio | RAGAS: fidelidad 0,2750, relevancia 0,8120, precisión de contexto 0,9750 (10 preguntas) | no disponible | Repo HF sin pesos; artefactos en PDF/ZIP/CSV |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible en la información | no disponible | no disponible | Hugging Face (Qwen) |
| Mistral-7B-Instruct-v0.3 | 7B | no disponible en la información | usado como juez en NF4 | no disponible | Hugging Face |
| all-MiniLM-L6-v2 | no disponible | no disponible | embeddings para RAGAS | no disponible | Hugging Face |

No se han publicado comparativas directas con otros adaptadores RAG para PubMedQA en la información disponible.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene un tamaño de 0,0 GB y no incluye pesos de entrenamiento ni respuestas individuales; no es un modelo directamente descargable desde el repo.
- La fidelidad RAGAS es muy baja (0,2750) frente a la precisión del contexto (0,9750), lo que indica riesgo de respuestas no fieles a la evidencia recuperada.
- La evaluación RAGAS se hizo sobre una muestra de diez preguntas con semilla 42, por lo que no es generalizable a las 800 preguntas ni permite comparar la calidad de los cuatro modos.
- La evaluación automática depende de un juez local (Mistral-7B-Instruct-v0.3 en NF4), lo que introduce sesgo del juez y errores de medición.
- La longitud de contexto de 1 024 tokens en el estudio es reducida para documentación biomédica larga y puede descartar evidencia; 16 de 800 preguntas no llegaron a incluir el artículo de referencia tras el recorte.
- La licencia no está declarada, por lo que no se puede certificar el uso comercial.
- El proyecto está en fase de investigación académica (Fase 3), con la evaluación RAGAS incompleta en la subida original por interrupciones y cuota de GPU del Colab.
- Riesgo de alucinación inherente a modelos de 3B en tareas biomédicas: no debe usarse en contextos clínicos sin revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/betasmaria/medir-rag-fase-3
- Informe final (PDF, en el repo): MedIR_Fase3_Relatorio.pdf
- Código, cuaderno, gráficos y resultados (ZIP, en el repo): MedIR_Fase3_Codigo.zip
- Comparación de cuatro configuraciones (CSV, en el repo): comparacao_4modos_800.csv
- Resultados RAGAS (CSV, en el repo): ragas_piloto_10_resultados.csv
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Otros enlaces (paper, blog, demo): no disponible
