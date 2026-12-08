# CobuildX-AI/cbx-rag-context-relevance-68M

## Resumen

cbx-rag-context-relevance-68M es un modelo de clasificación de texto desarrollado por CobuildX-AI, diseñado específicamente para evaluar sistemas de generación aumentada por recuperación (RAG). Su función es determinar qué frases del contexto recuperado son realmente relevantes para una pregunta dada, devolviendo una puntuación y una marca de relevancia por frase, una fracción de relevancia agregada y una métrica de precisión de contexto cuando se proporcionan múltiples pasajes. Es uno de los cuatro evaluadores CBX RAG, junto con los modelos de fidelidad, relevancia de respuesta y utilización de contexto.

El modelo se construye mediante ajuste fino supervisado sobre jhu-clsp/ettin-encoder-68m, un encoder de arquitectura ModernBERT con 68,1 millones de parámetros totales. Su ventana de contexto y sus capacidades lingüísticas heredan las del modelo base, si bien la model card solo declara soporte para inglés. La relevancia práctica del modelo radica en que automatiza una parte crítica del pipeline de evaluación RAG: medir si el recuperador está trayendo pasajes útiles, algo que normalmente requiere anotación humana o modelos generativos de gran tamaño.

La versión actual es v0.2, publicada bajo licencia Apache-2.0 tanto para pesos como para código. El repositorio ocupa 0,3 GB en formato safetensors, lo que facilita su despliegue en entornos con recursos limitados. El modelo se distribuye junto con un wrapper Python (`cbx_rag_eval`) que gestiona la división de texto en frases y la lógica de perfiles de entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) |
| Parámetros totales | 68.145.666 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el wrapper admite fp16 y fp32) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-68m, un encoder ModernBERT de 68 millones de parámetros. Sobre esta base se realiza un ajuste fino para una tarea de clasificación a nivel de frase: cada frase del contexto se evalúa junto con dos frases vecinas a cada lado, lo que proporciona un contexto local de cinco frases por decisión. El wrapper divide el texto según perfiles predefinidos (`contract`, `financial`) y permite omitir el divisor si el usuario proporciona sus propias frases.

Los datos de entrenamiento proceden de los subconjuntos CUAD (contratos) y FinQA (informes financieros) del dataset RAGBench (CC BY 4.0). El conjunto de entrenamiento contiene 1.530 respuestas de CUAD y 12.502 de FinQA; el de test, 510 respuestas de CUAD (102 contratos) y 2.294 de FinQA. Las etiquetas de relevancia de contexto en CUAD se generaron por voto mayoritario entre RAGBench y dos pasadas de Claude Haiku, mientras que las de FinQA se mantuvieron tal como las produjo RAGBench. Las etiquetas fueron revisadas por LLMs (Claude Opus y Claude Sonnet en auditorías ciegas), no por anotadores humanos. Todos los umbrales y configuraciones se fijaron sobre validación.

## Capacidades

- Clasificación de relevancia a nivel de frase: para cada frase del contexto, devuelve una puntuación y una marca booleana de relevancia.
- Cálculo de fracción de relevancia: proporción de frases relevantes sobre el total de frases del contexto, con la convención de RAGBench.
- Cálculo de precisión de contexto: precisión media sobre los pasajes en el orden de recuperación, cuando hay dos o más pasajes.
- Procesamiento por perfiles: `contract` para documentos únicos y largos, `financial` para múltiples pasajes cortos con números y tablas, y `auto` para selección automática según el número de pasajes.
- Entrada de frases presegmentadas: permite pasar listas de frases por pasaje para evitar el divisor interno y maximizar la precisión.
- Ejecución en GPU y CPU: el wrapper soporta fp16 en GPU y fp32 en CPU.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de recuperadores en pipelines RAG: el modelo permite medir, para cada consulta, qué porcentaje del contexto recuperado es realmente relevante, lo que ayuda a comparar configuraciones de retrievers (por ejemplo, distintos tamaños de top-k o modelos de embeddings) sin anotación manual.
- Monitorización de calidad en producción: integrado en un pipeline de observabilidad, puede puntuar cada respuesta RAG en tiempo de ejecución y disparar alertas cuando la fracción de relevancia cae por debajo de un umbral, señalando posibles fallos del recuperador o cambios en la distribución de consultas.
- Ajuste de la estrategia de chunking: al evaluar la relevancia por frase, permite comparar distintas estrategias de segmentación de documentos (por ejemplo, chunking por párrafo frente a chunking por ventana deslizante) y elegir la que maximice la proporción de frases relevantes.
- Evaluación de precisión de contexto en sistemas multi-pasaje: en configuraciones que recuperan varios pasajes, el modelo calcula si los pasajes relevantes aparecen primero, lo que es útil para validar el reordenamiento (reranking) del recuperador.
- Auditoría de conjuntos de datos de evaluación RAG: el modelo puede aplicarse sobre datasets existentes para verificar la coherencia de las etiquetas de relevancia o para generar etiquetas adicionales en dominios con contratos o informes financieros.
- Filtrado previo de contexto antes de la generación: aunque no es su función principal, las puntuaciones por frase pueden usarse para descartar frases irrelevantes antes de pasarlas al modelo generador, reduciendo el consumo de tokens y el riesgo de distracción del generador.
- Evaluación en dominios con documentos largos: el perfil `contract` está diseñado para documentos únicos de cientos de frases (el ejemplo de la model card usa un contrato de unas 414 frases), lo que permite evaluar la relevancia en escenarios de contexto extenso.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo. Sin embargo, sí incluye métricas de validación sobre los conjuntos CUAD y FinQA, comparando el uso del divisor de frases del wrapper frente a los splits de frase originales de RAGBench:

| Métrica | Con splits de RAGBench | Con divisor del wrapper |
|---|---|---|
| AUROC por frase (CUAD) | 0,942 | 0,920 |
| AUROC por frase (FinQA) | 0,965 | 0,962 |
| RMSE a nivel de respuesta (CUAD) | 0,034 | 0,034 |
| RMSE a nivel de respuesta (FinQA) | 0,066 | 0,070 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 68M parámetros, los pesos en fp16 ocupan aproximadamente 136 MB y en fp32 unos 272 MB; el consumo real de VRAM depende del tamaño del lote y de la longitud de las secuencias, pero es muy bajo en comparación con modelos generativos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; la model card reporta tiempos medidos en una NVIDIA TITAN RTX en fp16.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), así como en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el wrapper oficial `cbx_rag_eval` carga el checkpoint desde la carpeta del modelo; al ser un encoder estándar en safetensors, también puede cargarse con bibliotecas como transformers, y potencialmente exportarse a ONNX o cuantizarse para CPU, aunque la model card no documenta estos flujos.
- Latencia y throughput estimados (según la model card, con el modelo cargado): en GPU TITAN RTX fp16, 1,02 s para un contrato de unas 414 frases y 0,10 s para varios pasajes cortos de unas 29 frases; en CPU con 8 hilos y fp32, 43,87 s y 1,71 s respectivamente. No se reporta throughput en frases por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-rag-context-relevance-68M | 68,1 M | no disponible | Relevancia de contexto RAG | Apache-2.0 | Hugging Face |
| cbx-rag-faithfulness-68M | 68,1 M (no confirmado en la información) | no disponible | Fidelidad de respuesta RAG | Apache-2.0 | Hugging Face |
| cbx-rag-response-relevance-68M | 68,1 M (no confirmado en la información) | no disponible | Relevancia de respuesta RAG | Apache-2.0 | Hugging Face |
| cbx-rag-context-utilization-68M | 68,1 M (no confirmado en la información) | no disponible | Utilización de contexto RAG | Apache-2.0 | Hugging Face |

Los tres modelos hermanos de la familia CBX RAG comparten el mismo modelo base (ettin-encoder-68m) y el mismo wrapper, pero evalúan aspectos distintos del pipeline RAG. No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos en inglés (CUAD y FinQA); no se garantiza un rendimiento adecuado en otros idiomas.
- Las etiquetas de entrenamiento y validación fueron generadas y revisadas por LLMs, no por anotadores humanos, lo que puede introducir sesgos sistemáticos en la definición de "relevancia".
- El modelo está especializado en dos dominios (contratos y finanzas); para otros tipos de texto, la model card recomienda elegir el perfil más cercano y validar los resultados en datos propios.
- En documentos largos del perfil `contract`, la fracción de relevancia a nivel de respuesta es casi constante (pocas frases son relevantes para cualquier pregunta), por lo que se recomienda usar las puntuaciones por frase en lugar de la fracción agregada.
- El uso del divisor de frases interno reduce ligeramente la precisión frente a pasar frases presegmentadas (AUROC 0,942 → 0,920 en CUAD); para máxima exactitud, se deben proporcionar las frases manualmente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede clasificar erróneamente frases como relevantes o irrelevantes, especialmente en textos fuera de los dominios de entrenamiento.
- La licencia Apache-2.0 permite uso comercial de los pesos y el código, pero los datos de entrenamiento tienen sus propias licencias (RAGBench CC BY 4.0, CUAD CC BY 4.0, FinQA MIT), que deben respetarse en caso de redistribución.
- No se documentan limitaciones de contexto máximo ni de longitud de entrada más allá de lo que imponga la arquitectura ModernBERT subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-rag-context-relevance-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Modelo hermano (fidelidad): https://huggingface.co/CobuildX-AI/cbx-rag-faithfulness-68M
- Modelo hermano (relevancia de respuesta): https://huggingface.co/CobuildX-AI/cbx-rag-response-relevance-68M
- Modelo hermano (utilización de contexto): https://huggingface.co/CobuildX-AI/cbx-rag-context-utilization-68M
- Dataset RAGBench: https://huggingface.co/datasets/galileo-ai/ragbench
