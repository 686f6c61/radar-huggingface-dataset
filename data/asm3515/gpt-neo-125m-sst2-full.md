# asm3515/gpt-neo-125m-sst2-full

## Resumen

`asm3515/gpt-neo-125m-sst2-full` es un ajuste fino completo (full fine-tuning) de EleutherAI/gpt-neo-125m para clasificacion binaria de sentimiento en frases de resenas de pelicula en ingles. Lo publica Ajinkya Shekhar More (usuario `asm3515`) como artefacto de su tesis de master en la Universidad de Purdue y del articulo IEEE SoutheastCon 2026 sobre robustez adversarial de tecnicas de ajuste eficiente en parametros.

El modelo parte de la arquitectura GPT-Neo de 125,2 millones de parametros, un transformer decoder-only causal con atencion densa, y anade una cabeza de clasificacion sobre la representacion final para producir dos etiquetas (`LABEL_0` negativa, `LABEL_1` positiva). El contexto de trabajo practico es de 512 tokens: la evaluacion publicada recorta el texto a esa longitud.

Su relevancia no es de rendimiento bruto (87,27 % de accuracy en la particion de validacion de SST-2, 872 ejemplos), sino de caracter experimental: sirve como linea base de ajuste completo frente a variantes LoRA en un estudio de robustez adversarial, con tasas de exito de ataque del 69,8 % (TextBugger) y 68,2 % (BAE). Es util para investigadores que necesitan un punto de comparacion reproducible, no como clasificador de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GPT-Neo), con cabeza de clasificacion binaria |
| Parametros totales | 125.200.128 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens en la evaluacion publicada (contexto nativo del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un GPT-Neo 125M, transformer decoder-only causal con 12 capas, atencion densa y embeddings posicionales aprendidos (la descripcion detallada de hiperparametros internos no se incluye en la model card; los datos de arquitectura provienen del modelo base EleutherAI/gpt-neo-125m). Sobre esa base se aplico un ajuste fino completo supervisado para clasificacion de secuencia, sustituyendo la cabeza de lenguaje por una cabeza de dos clases.

Los datos de entrenamiento son el dataset SST-2 (`stanfordnlp/sst2`), frases de resenas de pelicula en ingles con etiquetas binarias. La model card indica que los ajustes exactos del run no se guardaron con el modelo, pero que la configuracion compartida en la tesis era: 3 epocas, tasa de aprendizaje 3e-5, tamano de batch 32, optimizador AdamW y weight decay 0,01, advirtiendo de que cada run individual puede diferir. No se documenta uso de RLHF, DPO ni datos adicionales. La evaluacion reportada se hizo sobre los 872 ejemplos de la particion de validacion de SST-2, en diciembre de 2026, recortando el texto a 512 tokens.

## Capacidades

- Clasificacion binaria de sentimiento (negativo/positivo) sobre frases en ingles.
- Generacion de etiquetas deterministas con probabilidades de clase mediante `pipeline("text-classification")` de transformers.
- Integracion directa con el ecosistema Hugging Face (tag `endpoints_compatible`, libreria transformers, pesos safetensors).
- Sin capacidades documentadas de tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de chat ni un LLM instructivo.
- Sin modo de pensamiento (etiquetas think), vision, audio ni generacion de codigo.
- Multilingue: no; entrenado y evaluado solo en ingles.
- Capacidad analitica derivada del contexto de investigacion: servir como linea base de robustez adversarial frente a ataques de sustitucion de texto.

## Casos de uso

- Reproduccion de investigacion en robustez adversarial: el modelo permite replicar las tasas de exito de ataque publicadas (TextBugger 69,8 %, BAE 68,2 %) y comparar directamente con variantes LoRA del mismo estudio.
- Linea base en experimentos de PEFT: comparar full fine-tuning contra LoRA sobre el mismo dataset y las mismas metricas (accuracy y Macro F1) para verificar la conclusion del autor de que no hay compromiso diferencial en vulnerabilidad.
- Clasificacion de sentimiento en prototipos academicos: con 125 M de parametros cabe en cualquier GPU consumer y permite ejecutar pruebas de viabilidad sobre resenas de cine sin levantar infraestructura.
- Etiquetado rapido de corpus de resenas de pelicula para preetiquetado en flujos de anotacion semi-automatica en ingles.
- Evaluacion comparativa de cabezas de clasificacion: sirve como referencia para medir cuanto aporta una cabeza entrenada desde cero sobre un modelo causal de 125 M en una tarea de dos clases.
- Docencia y formacion: ejemplo minimo y reproducible de fine-tuning completo de un LLM pequeno con licencia MIT, cifras verificables y enlaces a tabla de resultados en GitHub.
- Pruebas de comportamiento bajo perturbaciones: analisis de sensibilidad a cambios menores de redaccion antes de decidir si un clasificador real necesita defensas adicionales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, sobre la particion de validacion de SST-2 (872 ejemplos) con el texto recortado a 512 tokens:

| Dataset | Split | Ejemplos | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| SST-2 | validation | 872 | Accuracy | 0,8727 (87,3 %) | No (`verified: false`) |
| SST-2 | validation | 872 | Macro F1 | 0,8725 | No (`verified: false`) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas.

Tasas de exito de ataques adversarios reportadas por el autor en la tesis (menor es mejor):

| Ataque | Tasa de exito |
|---|---|
| TextBugger | 69,8 % |
| BAE | 68,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB solo de pesos (el tamano del repositorio es de 0,5 GB). En FP16 o BF16 baja a unos 250 MB, y en cuantizacion de 8 bits a unos 125 MB, aunque el autor no publica variantes cuantizadas.
- Cabe sin dificultad en cualquier GPU consumer: RTX 4090, RTX 3090, RTX 4070, RTX 3060 (12 GB), T4 y tambien en GPUs de 4-8 GB. Incluso es viable en CPU para lotes pequenos.
- Opciones de despliegue: transformers (`pipeline("text-classification")`) es la ruta documentada; puede servirse con TGI o Inferencia de extremo a extremo en el Hub (`endpoints_compatible`). El uso con vLLM, llama.cpp u Ollama no esta documentado para este checkpoint (no hay pesos GGUF en el repositorio), aunque conversiones a GGUF son factibles al tratarse de un modelo GPT-Neo estandar.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de latencia ni de rendimiento por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | SST-2 validation | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| asm3515/gpt-neo-125m-sst2-full | 125,2 M | Clasificacion binaria de sentimiento | Accuracy 0,8727 / Macro F1 0,8725 | 512 tokens en evaluacion | MIT | Hugging Face, 20 descargas, 0 likes |
| EleutherAI/gpt-neo-125m (modelo base) | 125,2 M | Generacion de texto causal | No disponible | No disponible en la informacion | MIT | Hugging Face, modelo de referencia |
| Variantes LoRA del mismo estudio | No disponible | Clasificacion binaria de sentimiento | No disponible (el autor informa de que LoRA gano en 26 de 54 pruebas frente a full fine-tuning) | No disponible | No disponible | Repositorio GitHub del autor |
| Clasificadores encoder tipo RoBERTa-base ajustados en SST-2 | ~125 M | Clasificacion binaria de sentimiento | No disponible en la informacion proporcionada | 512 tokens (estandar de la familia) | MIT / Apache-2.0 segun variante | Hugging Face |

La comparativa contextual del autor, procedente de su tesis: en 54 pruebas cara a cara entre ajuste completo y LoRA, el ajuste completo gano 27, LoRA gano 26 y hubo 1 empate, y los ataques fuertes rompieron ambas variantes.

## Limitaciones y advertencias

- Vulnerabilidad adversarial alta y medida: los ataques de sustitucion de texto cambian la respuesta correcta en torno al 68-70 % de los casos. No debe usarse en entornos donde un usuario malintencionado pueda reformular la entrada sin proteccion adicional.
- Dominio restringido: entrenado solo con frases de resenas de pelicula en ingles de SST-2. El rendimiento fuera de ese dominio o en otros idiomas sera previsiblemente peor y no ha sido medido en la informacion disponible.
- Sin evaluacion de sesgos: el autor indica explicitamente que el modelo se construyo para investigacion y no se ha comprobado su sesgo. Puede heredar sesgos del modelo base GPT-Neo y de SST-2.
- Riesgo de alucinacion: no aplica como generador de texto libre, pero si existe riesgo de etiquetas erroneas con alta confianza en entradas ambiguas o sarcasticas.
- Hiperparametros de entrenamiento no preservados: los ajustes exactos del run no se guardaron con el modelo; la configuracion citada (3 epocas, 3e-5, batch 32, AdamW, weight decay 0,01) proviene de la tesis y el autor advierte de que runs individuales pueden diferir. La reproducibilidad exacta no esta garantizada.
- Resultados no verificados: las metricas del model-index tienen `verified: false`; proceden del autor y de una evaluacion propia de diciembre de 2026.
- Adopcion practicamente nula: 20 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni soporte comunitario.
- Licencia MIT permisiva para uso comercial, pero la idoneidad tecnica del modelo para produccion no esta respaldada por los datos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/asm3515/gpt-neo-125m-sst2-full
- Modelo base: https://huggingface.co/EleutherAI/gpt-neo-125m
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil GitHub del autor: https://github.com/Asm3515
- Sitio personal del autor: https://www.theasmtheory.com
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
