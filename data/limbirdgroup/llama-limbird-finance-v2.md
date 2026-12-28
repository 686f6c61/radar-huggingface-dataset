# limbirdgroup/Llama-LIMBIRD-Finance-V2

## Resumen

Llama-LIMBIRD-Finance-V2 es un adaptador LoRA (PEFT) de investigación para razonamiento financiero, desarrollado por Md Selim Azad en LIMBIRD Group. Se construye sobre el modelo intermedio Finance Specialist v7 (de Naga Venkata Sai Chennu) y, en última instancia, sobre Llama 3.2 1B Instruct de Meta, con aproximadamente 1.240 millones de parámetros. Su objetivo es resolver preguntas financieras, razonamiento numérico e interpretación de informes y tablas financieras.

El ajuste se realizó con QLoRA (rango 8, alpha 16, dropout 0,05) sobre 16.534 ejemplos de entrenamiento y 2.361 de validación procedentes de FinQA y ConvFinQA, durante 2 épocas en una NVIDIA Tesla T4. El repositorio contiene únicamente el adaptador LoRA, no los pesos completos, y está etiquetado explícitamente como prototipo de investigación, en inglés y con licencia llama3.2.

Es relevante ahora porque muestra el patrón típico de adaptación de bajo coste de un modelo pequeño (1B) a un dominio numérico especializado, con métricas de exactitud numérica modestas (31,0 % de exactitud estricta sobre 200 ejemplos de validación) que sirven como referencia honesta del estado de este tipo de fine-tuning con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parametros totales | Aproximadamente 1,24B (modelo base); adaptador LoRA de rango 8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Evaluado en cuantizacion de 4 bits; el adaptador QLoRA se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License y Acceptable Use Policy); el modelo base intermedio declara Apache 2.0 |
| Formato de pesos | Adaptador PEFT LoRA en safetensors (no contiene pesos completos) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 (alpha 16, dropout 0,05) aplicado mediante QLoRA sobre el modelo intermedio Finance Specialist v7, que a su vez deriva de Llama 3.2 1B Instruct (arquitectura LlamaForCausalLM, unos 1,24B parámetros). El entrenamiento se llevó a cabo durante 2 épocas en una NVIDIA Tesla T4, con 16.534 ejemplos de entrenamiento y 2.361 de validación.

Los datos proceden de FinQA (Chen et al., 2021; 5.430 ejemplos tras limpieza) y ConvFinQA (Chen et al., 2022; 11.104 ejemplos), ambos datasets de razonamiento numérico sobre informes financieros. El autor indica que los datos fueron limpiados y reformateados para fine-tuning de QA financiero. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales, ni detalles sobre composición exacta del dataset o número total de tokens de entrenamiento.

## Capacidades

- Generación de texto en inglés orientada a preguntas financieras.
- Razonamiento numérico sobre informes financieros y tablas.
- Interpretación de tablas y extracción de cifras de reportes financieros.
- Preguntas y respuestas de dominio financiero (financial QA), incluidas variantes conversacionales derivadas de ConvFinQA.
- Formato de prompt específico recomendado: bloque "Financial report", bloque "Table", pregunta y respuesta.
- Capacidad de ejecución en cuantización de 4 bits con latencia media de 1,481 segundos por muestra en el entorno de evaluación del autor.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento dedicado.

## Casos de uso

- Investigación en IA financiera: evaluación de adaptadores LoRA de bajo coste sobre modelos de 1B para tareas de razonamiento numérico, usando FinQA y ConvFinQA como bancos de referencia.
- Experimentos de QA financiero: prototipado de asistentes que responden preguntas sobre informes y tablas, con verificación humana obligatoria de las cifras.
- Evaluación de razonamiento numérico: análisis de tolerancias de error (1 % y 5 %) para medir la calidad de extracción y cálculo en modelos pequeños.
- Demostraciones educativas: ilustrar el proceso completo de QLoRA con rango 8 sobre un modelo de 1B en hardware modesto (Tesla T4).
- Investigación de dominio específico: comparar el efecto de un adaptador financiero frente al modelo base en tareas de interpretación de tablas.
- Generación de borradores de análisis de informes: producción de primeras lecturas de estados financieros que un analista revisa antes de su uso.
- No es apto como sistema autónomo para decisiones de inversión, asesoramiento financiero, auditoría ni reporting regulatorio, según el propio autor.

## Benchmarks y rendimiento

Evaluación sobre 200 ejemplos seleccionados de validación, con el formato de prompt recuperado y cuantización de 4 bits:

| Metrica | Resultado |
|---|---:|
| Exactitud numerica estricta | 31,0 % |
| Tolerancia de error relativo del 1 % | 35,5 % |
| Tolerancia de error relativo del 5 % | 42,5 % |
| Latencia media de inferencia | 1,481 s |
| Ejecucion correcta | 200/200 |

El autor advierte que la ejecución correcta no implica corrección numérica y que no se ha establecido superioridad comparativa frente a V1 ni frente al modelo base. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 2-3 GB en cuantización de 4 bits para un modelo de 1,24B parámetros; el adaptador LoRA añade una sobrecarga mínima. En fp16 se situaría en torno a 2,5-3 GB de pesos más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 4 bits; el autor entrenó y evaluó en una NVIDIA Tesla T4 (16 GB). Funciona también en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en tarjetas de gama media como RTX 3060 o superiores; también en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre el modelo base), llama.cpp u Ollama si se fusiona el adaptador con la base y se convierte a GGUF, y vLLM/TGI tras fusión previa. El repositorio solo publica el adaptador, por lo que es necesario descargar el modelo base Venkat9990/finance-specialist-v7 (revisión 19a73980de4b8d655b27523f5d55628e0b2b8df5).
- Latencia y throughput: latencia media reportada de 1,481 s por muestra en cuantización de 4 bits en el entorno del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento financiero |
|---|---|---|---|---|---|
| Llama-LIMBIRD-Finance-V2 | ~1,24B + LoRA r8 | No disponible | llama3.2 | Adaptador PEFT (safetensors) | Exactitud estricta 31,0 % en 200 ejemplos propios |
| Finance Specialist v7 (base inmediato) | ~1,24B | No disponible | Apache 2.0 declarada | No disponible | No disponible |
| Llama 3.2 1B Instruct (upstream) | ~1,24B | No disponible | llama3.2 | Safetensors | No disponible en la información |
| FinQA / ConvFinQA como benchmarks | No aplica | No aplica | CC BY 4.0 / MIT (datasets) | Datasets | Referencia de evaluación, no modelos |

No se dispone de datos comparativos de benchmarks con otros modelos financieros de tamaño similar; la comparativa se limita a los modelos de la cadena base y a los datasets de evaluación.

## Limitaciones y advertencias

- El autor reconoce que el modelo puede generar cálculos incorrectos, razonamientos imprecisos y conclusiones no respaldadas; la exactitud estricta del 31,0 % es baja.
- No ha demostrado superioridad frente a V1 ni frente al modelo base.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Requiere un formato de prompt específico (bloques de informe, tabla y pregunta); desviarse de él puede degradar el rendimiento.
- Licencia llama3.2: se aplican la Llama 3.2 Community License y la Acceptable Use Policy; el hecho de que el modelo base intermedio declare Apache 2.0 no exime de cumplir los términos de Llama.
- El repositorio contiene únicamente un adaptador LoRA, no pesos completos; es necesario resolver y verificar la revisión exacta del modelo base indicada por el autor.
- No apto para decisiones de inversión, asesoramiento financiero, auditoría ni reporting regulatorio.
- Prototipo de investigación con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.
- Tamaño del repositorio reportado como 0.0 GB, lo que conviene verificar al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/limbirdgroup/Llama-LIMBIRD-Finance-V2
- Modelo base inmediato: https://huggingface.co/Venkat9990/finance-specialist-v7
- Paper FinQA: https://arxiv.org/abs/2109.00122
- Dataset FinQA: https://huggingface.co/datasets/ibm-research/finqa
- Paper ConvFinQA: https://arxiv.org/abs/2210.03849
- Repositorio ConvFinQA: https://github.com/czyssrs/ConvFinQA
- Repositorio FinQA: https://github.com/czyssrs/FinQA/blob/main/LICENSE
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
