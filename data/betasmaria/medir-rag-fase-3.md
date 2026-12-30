# betasmaria/medir-rag-fase-3

## Resumen

MedIR-RAG Fase 3 es un experimento academico de generacion de respuestas con recuperacion aumentada (RAG) construido sobre Qwen/Qwen2.5-3B-Instruct y ajustado mediante QLoRA (cuantizacion NF4) por Paulo A. Julio y Betania Sila, en el marco de la asignatura de Recuperacion de Informacion en Bases de Texto de la Universidade de Evora. El objetivo no es publicar un modelo listo para produccion, sino medir el coste computacional de generar respuestas con y sin adaptador QLoRA cuando el contexto recuperado se recorta a la ventana del modelo.

El trabajo evalua un corpus de 800 preguntas de PubMedQA en ingles, con un limite de contexto de 1.024 tokens y 150 tokens reservados para generacion. En 788 de las 800 preguntas el articulo de referencia aparecio entre los cinco primeros resultados de recuperacion y, tras recortar el contexto a 874 tokens de entrada, el modelo recibio al menos parte de ese articulo en 784 casos. El debate central es que ocurre cuando el sistema encuentra el articulo correcto pero la pasaje relevante no cabe en la ventana del modelo.

El repositorio publicado no contiene los pesos del modelo ni del adaptador: la version publica solo incluye codigo, mediciones y el informe. El entrenamiento termino en 125 pasos con 2.000 ejemplos y la generacion se midio sobre una Tesla T4, con un pico de memoria de 2,216 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens configurados en el experimento (reserva de 150 tokens para generacion; contexto efectivo de entrada de 874 tokens) |
| Tipos de cuantizacion | NF4 (QLoRA) en el experimento; configuraciones FP16 planificadas pero pendientes |
| Idiomas soportados | Portugues (pt) y ingles (en); las respuestas se generan en ingles |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio no distribuye pesos del adaptador |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de 3.000 millones de parametros, Qwen2.5-3B-Instruct (revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`), y se adapta con QLoRA sobre cuantizacion NF4. El entrenamiento del adaptador se ejecuto durante 125 pasos con 2.000 ejemplos. El protocolo fija un limite de 1.024 tokens con reserva de 150 tokens para la generacion, lo que deja 874 tokens de entrada tras el recorte del contexto recuperado.

El estudio se organiza en cuatro configuraciones experimentales: NF4 con adaptador QLoRA, NF4 sin adaptador, FP16 sin adaptador y FP16 con adaptador. El 29 de diciembre de 2026 solo estaba completa la primera (800 de 800 preguntas); la segunda (NF4 sin adaptador) estaba parcial con 214 de 800, y las dos configuraciones FP16 estaban pendientes. No se documenta en la informacion disponible la composicion del dataset de entrenamiento, el uso de RLHF o DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de respuestas en ingles condicionadas a pasajes recuperados (RAG) sobre corpus biomedicos de tipo PubMedQA.
- Ajuste por QLoRA que reduce la longitud de respuesta: en la comparativa de las primeras 214 preguntas, el modelo con adaptador genero 61,6% menos tokens que sin adaptador.
- Manejo de contexto recortado: el experimento mide explicitamente el efecto de truncar el articulo de referencia a 874 tokens de entrada.
- Multilingue limitado: etiquetado para pt y en, con respuestas generadas en ingles.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion publicada.

## Casos de uso

- Evaluacion academica de pipelines RAG: el modelo permite medir de forma reproducible el coste computacional (segundos por pregunta, ms por token, pico de memoria) de generar respuestas con y sin adaptador QLoRA sobre un corpus controlado de 800 preguntas.
- Analisis del efecto del truncado de contexto: al limitar la entrada a 874 tokens, el estudio cuantifica cuantas respuestas pierden informacion porque el pasaje relevante no cabe en la ventana (solo 784 de 800 recibieron parte del articulo de referencia).
- Comparativa de coste entre configuraciones de cuantizacion: las mediciones NF4 con y sin adaptador (12,11 s frente a 9,03 s por pregunta en las primeras 214) sirven como referencia para dimensionar experimentos de bajo presupuesto en GPU consumer.
- Docencia de recuperacion de informacion: el paquete de codigo, CSV de mediciones y verificador sin GPU permiten reproducir calculos en clases de RI en bases de texto.
- Punto de partida para adaptadores QLoRA en dominios biomedicos: el protocolo de entrenamiento (125 pasos, 2.000 ejemplos, NF4) es reutilizable como plantilla para otros corpus medicos en ingles.
- Validacion de conjuntos de datos de QA biomedica: PubMedQA con umbrales top-5 y presencia tras corte permite auditar la calidad de un retriever antes de invertir en generacion.
- Investigacion metodologica sobre evaluacion RAGAS: el trabajo planifica un piloto RAGAS local de diez preguntas, util como diseno preliminar de evaluacion de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son de recuperacion y de coste de inferencia:

| Metrica | Valor |
|---|---|
| Preguntas con articulo de referencia en top-5 | 788 de 800 |
| Preguntas con al menos parte del articulo tras recorte a 874 tokens | 784 de 800 |
| Pasos de entrenamiento | 125 (2.000 ejemplos) |
| NF4 con adaptador QLoRA: preguntas medidas | 800 de 800 (concluida) |
| NF4 con adaptador QLoRA: tokens generados | 27.277 |
| NF4 con adaptador QLoRA: segundos por pregunta | 8,64 s |
| NF4 con adaptador QLoRA: ms por token | 253,34 ms |
| NF4 con adaptador QLoRA: pico de memoria | 2,216 GiB |
| NF4 sin adaptador: preguntas medidas | 214 de 800 (parcial) |
| FP16 sin adaptador: preguntas medidas | 0 de 800 (pendiente) |
| FP16 con adaptador QLoRA: preguntas medidas | 0 de 800 (pendiente) |

Comparativa en las primeras 214 preguntas (mismo inicio del test, sin muestreo aleatorio):

| Configuracion NF4 | Tokens generados | Segundos por pregunta | ms por token | Pico en GiB |
|---|---:|---:|---:|---:|
| Sin adaptador | 19.163 | 12,11 | 135,20 | 2,104 |
| Con adaptador | 7.356 | 9,03 | 262,68 | 2,216 |

El adaptador redujo el tiempo por pregunta un 25,4% y los tokens generados un 61,6%, pero aumento el tiempo por token. El autor advierte de que estas mediciones no permiten determinar cual de las dos configuraciones produjo respuestas mas fieles.

## Requisitos de hardware

- VRAM estimada: el pico medido en la configuracion principal (NF4 con adaptador QLoRA) fue de 2,216 GiB en una Tesla T4; en NF4 sin adaptador, 2,104 GiB.
- GPU utilizada: Tesla T4.
- GPU consumer: por el consumo de memoria registrado (en torno a 2,2 GiB de pico en NF4), cabe en tarjetas consumer de gama media con al menos 4 GB de VRAM, aunque no se han publicado pruebas con esas tarjetas en la informacion disponible.
- Modo FP16: pendiente de medicion (0 de 800 preguntas); no hay datos de memoria asociados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La exploracion se realizo con un cuaderno de analisis y un verificador que usa la biblioteca estandar de Python y funciona sin GPU.
- Latencia y throughput: 253,34 ms por token y 8,64 s por pregunta en NF4 con adaptador sobre Tesla T4; 135,20 ms por token y 12,11 s por pregunta en NF4 sin adaptador.
- Reproducibilidad: el verificador (`verificar.py`) y el CSV de mediciones (1.014 filas para 800 preguntas) permiten repetir la parte numerica sin GPU; la reejecucion completa de la inferencia requiere los datos y los recursos de entrenamiento correspondientes.

## Comparativa con modelos similares

No hay datos de rendimiento de modelos comparables en la informacion disponible. La unica comparacion publicada es interna, entre configuraciones del mismo modelo base con y sin adaptador QLoRA:

| Configuracion | Preguntas medidas | s/pregunta | ms/token | Tokens generados | Pico GiB |
|---|---:|---:|---:|---:|---:|
| NF4 con adaptador QLoRA | 800 | 8,64 | 253,34 | 27.277 | 2,216 |
| NF4 sin adaptador | 214 | 12,11 | 135,20 | 19.163 | 2,104 |

El modelo base subyacente es Qwen2.5-3B-Instruct, con limite de 1.024 tokens en este experimento, licencia no disponible en esta ficha y pesos del adaptador no publicados. No se identifican en la informacion proporcionada otros modelos de la misma categoria (RAG biomedico con QLoRA sobre Qwen2.5-3B) para comparar.

## Limitaciones y advertencias

- El repositorio no publica los pesos del adaptador ni los textos de PubMedQA; solo distribuye codigo, CSV de mediciones e informe. La reproduccion integral requiere los datos y los recursos de entrenamiento.
- La experiencia tiene fines academicos y no valida respuestas para uso clinico.
- Las mediciones de la comparativa con y sin adaptador corresponden a las primeras 214 preguntas del test, sin muestreo aleatorio, y no estan completas (faltan 586 preguntas).
- Las configuraciones FP16 sin adaptador y FP16 con adaptador estan pendientes (0 de 800), por lo que no hay datos de memoria ni latencia en precision completa.
- No hay puntuaciones RAGAS en esta version; el piloto RAGAS local (diez preguntas) esta previsto tras concluir las cuatro configuraciones.
- Las mediciones no permiten concluir que configuracion produce respuestas mas fieles; unicamente describen coste computacional y longitud de salida.
- La licencia no esta indicada en la ficha del repositorio; conviene verificar la licencia del modelo base Qwen2.5-3B-Instruct antes de cualquier uso comercial.
- El contexto se limita a 1.024 tokens (874 de entrada tras reserva de 150 para generacion); en 4 de las 800 preguntas ni siquiera tras el recorte se recibio parte del articulo de referencia, y el informe dedica una seccion a tres situaciones en las que la respuesta perdio informacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Riesgo de alucinacion: plausible en un modelo de 3B con contexto recortado, pero no cuantificado en los datos publicados.
- El modelo no esta orientado a produccion: no se documentan despliegues con servidores de inferencia ni pruebas de latencia fuera de la Tesla T4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/betasmaria/medir-rag-fase-3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Fase 1 (recuperacion con BM25): https://huggingface.co/Pmacoy/medir-rag-m1
- Fase 2 (adaptador BGE): https://huggingface.co/Pmacoy/medir-rag-bge-small-lora
- Fase 2 (adaptador BiomedBERT): https://huggingface.co/Pmacoy/medir-rag-pubmedbert-ce-lora
- Informe en PDF: ./MedIR_Fase3_Relatorio.pdf (en el repositorio)
- Informe en Word: ./MedIR_Fase3_Relatorio.docx (en el repositorio)
- Cuaderno de analisis: ./MedIR_Fase3.ipynb (en el repositorio)
- Codigo y mediciones en ZIP: ./MedIR_Fase3_Codigo.zip (en el repositorio)
- Verificador: ./verificar.py (en el repositorio)
- Mediciones en CSV: ./medicoes.csv (en el repositorio)
- Resumen de inferencia: ./nf4_adapter_stats.json (en el repositorio)
