# awakili/LesionSpeak-Aux-LA-VT-seed44

## Resumen

LesionSpeak Aux-LA-VT (seed 44) es un adaptador PEFT de tipo LoRA publicado por el autor awakili, derivado del modelo multimodal LLaVA-v1.5-7B. Se trata de un componente especializado en la generacion de hallazgos radiologicos a partir de imagenes de resonancia magnetica cerebral, no de un modelo autonomo. El adaptador incorpora LoRA en el decodificador, LoRA en el codificador visual y un proyector multimodal entrenado, y requiere la arquitectura original de LLaVA-v1.5-7B junto con la torre CLIP ViT-L/14-336 para funcionar.

El modelo forma parte del proyecto LesionSpeak, presentado en la revista *Smart Health* (volumen 42, 2026). Resuelve un problema concreto: generar informes de hallazgos a partir de estudios de RM cerebral, con un protocolo de inferencia por etapas que predice primero el hemisferio, despues los compartimentos afectados y finalmente el hallazgo. El adaptador se selecciono en el paso 484 de entrenamiento mediante la perdida minima de validacion con teacher forcing, usando una semilla de entrenamiento fija (44).

La relevancia de esta ficha es doble: por un lado, documenta un adaptador medico de nicho con metricas publicadas (BLEU-1 de 30,89 ± 1,16 y BERTScore-F1 de 57,27 ± 0,59 en el conjunto de test); por otro, advierte de que se trata de un modelo exclusivamente de investigacion, sin evaluacion clinica por lectores y con un conjunto de test ya examinado previamente, por lo que no constituye una validacion confirmatoria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-v1.5-7B (transformer multimodal: torre CLIP ViT-L/14-336 + proyector + decodificador Vicuna/Llama 2) con adaptadores LoRA |
| Parametros totales | No disponible (adaptador de 0,4 GB; el modelo base LLaVA-v1.5-7B tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre la arquitectura LLaVA-v1.5-7B, que combina una torre visual CLIP ViT-L/14-336 con un proyector multimodal y un decodificador de lenguaje basado en Vicuna/Llama 2. El adaptador incluye LoRA en el decodificador (79.953.920 parametros entrenables), LoRA en el codificador visual (14.155.776 parametros) y un proyector multimodal entrenado (20.979.712 parametros), con rango LoRA 32, alpha 64 y dropout 0,05. Es imprescindible inicializar la torre visual antes de cargar el adaptador, y este no incluye los pesos del modelo base ni las imagenes, mascaras, hallazgos o identificadores de pacientes.

El entrenamiento utilizo 1.938 registros secuencia-imagen-informe. El protocolo de renderizado muestrea cuatro planos axiales en las fracciones 0,2, 0,4, 0,6 y 0,8 de la extension no nula de la RM y construye un montaje 2x2 de 336 pixeles; la identidad de la secuencia se aporta como metadatos. La inferencia es por etapas (hemisferio, compartimentos representados y hallazgo, usando las propias respuestas previas) y con decodificacion greedy, 256 tokens nuevos por turno y limite de contexto de 2.048 tokens. El checkpoint seleccionado es el paso 484, elegido por perdida minima de validacion con teacher forcing y desempate por el mas temprano. La semilla de entrenamiento es la 44.

## Capacidades

- Generacion de texto descriptivo de hallazgos radiologicos a partir de montajes de RM cerebral.
- Razonamiento por etapas con respuestas encadenadas: hemisferio, compartimentos y hallazgo final.
- Procesamiento de imagen-texto a texto (pipeline image-text-to-text).
- Interpretacion de metadatos de secuencia de adquisicion junto con la imagen.
- Capacidad multilingue limitada al ingles.
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni de razonamiento multi-paso general fuera del protocolo por etapas descrito.
- No dispone de modo thinking, vision adicional, audio ni otras capacidades especiales documentadas.

## Casos de uso

- Investigacion en generacion de informes radiologicos: el adaptador permite reproducir el protocolo del paper sobre cohortes derivadas de AutoRG-Brain para estudiar la calidad de los hallazgos generados y comparar variantes de entrenamiento.
- Analisis de ablaciones sobre LoRA multimodal: al incluir adaptadores separados en decodificador, codificador visual y proyector, sirve para estudiar el impacto de cada componente en la calidad del texto generado.
- Evaluacion de metricas de similitud textual en dominio medico: util para comparar BLEU, ROUGE-L y BERTScore frente a otras aproximaciones sobre el mismo conjunto de datos.
- Demostracion local con frontend React: el repositorio incluye un servidor (`frontend/server.py --seed 44`) que permite cargar un `.nii` o `.nii.gz` desidentificado y generar un hallazgo, adecuado para prototipos y validacion interna.
- Estudio de concordancia de lateralidad: el modelo permite medir la concordancia de lateralidad frente al texto de referencia (70,48 ± 2,59% en 402 registros elegibles) como linea base para investigacion.
- Reproducibilidad de resultados: al fijar la semilla 44 y usar decodificacion greedy determinista, facilita la replicacion de experimentos y la auditoria de resultados.
- Formacion y docencia en IA medica: sirve como ejemplo practico de adaptacion PEFT sobre un modelo vision-lenguaje en un dominio clinico acotado, con advertencias explicitas sobre su alcance.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la media y desviacion estandar de las tres semillas liberadas (42/43/44) sobre 580 registros de test, no a este checkpoint individual ni a un intervalo de confianza.

| Metrica | Valor (media ± desv. est. entre semillas) |
|---|---|
| BLEU-1 | 30,89 ± 1,16 |
| BLEU-4 | 10,46 ± 0,74 |
| ROUGE-L | 34,00 ± 0,95 |
| BERTScore-F1 | 57,27 ± 0,59 |
| Concordancia de lateralidad con texto de referencia | 70,48 ± 2,59% (402 registros elegibles) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: se recomienda una GPU CUDA con 24 GB de VRAM para la inferencia local segun la model card.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 24 GB encajan tarjetas como RTX 3090, RTX 4090, A10G, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB (por ejemplo RTX 3090 o RTX 4090); no se garantiza en tarjetas con menos VRAM.
- Opciones de despliegue: el repositorio del proyecto proporciona un servidor local (`frontend/server.py`) y un frontend React; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La primera ejecucion descarga los pesos del modelo base y del adaptador.
- No existe endpoint de inferencia alojado para esta release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LesionSpeak Aux-LA-VT (seed 44) | Adaptador sobre 7B | 2.048 | Generacion de hallazgos de RM cerebral | Llama 2 | Hugging Face (adaptador PEFT) |
| LLaVA-v1.5-7B | 7B | 4.096 (segun model card del base; no verificado en esta informacion) | Vision-lenguaje general | Llama 2 | Hugging Face |
| Otros adaptadores medicos de LLaVA | No disponible | No disponible | Dominio medico | Variable | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no se realizo evaluacion clinica por lectores; la similitud textual y la concordancia de lateralidad no equivalen a precision clinica.
- Riesgo de alucinacion: los hallazgos generados pueden contener afirmaciones no respaldadas por la imagen.
- Perdida de hallazgos por montajes dispersos: el muestreo de solo cuatro planos axiales puede omitir lesiones.
- Dominio limitado: los datos provienen de cohortes derivadas de AutoRG-Brain enriquecidas con lesiones; el rendimiento en casos normales y en instituciones externas no esta establecido.
- Validacion no confirmatoria: la particion de test ya habia sido examinada previamente, por lo que no constituye una evaluacion independiente intacta.
- Idioma: solo ingles.
- Contexto limitado a 2.048 tokens y 256 tokens nuevos por turno.
- Licencia Llama 2 Community License con requisitos de uso aceptable; la licencia Apache-2.0 del repositorio de codigo no sustituye los terminos del modelo ni de los datos.
- El adaptador no incluye pesos base, imagenes, mascaras ni identificadores de pacientes; requiere el modelo base y la torre CLIP ViT-L/14-336.
- Acceso a datos sujeto a los terminos de AutoRG-Brain y sus conjuntos de origen.
- No hay endpoint alojado; el despliegue exige infraestructura propia con GPU de 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awakili/LesionSpeak-Aux-LA-VT-seed44
- Paper (DOI): https://doi.org/10.1016/j.smhl.2026.100734
- Codigo y frontend local: https://github.com/Binwakil/LesionSpeak
- Modelo base LLaVA-v1.5-7B: https://huggingface.co/liuhaotian/llava-v1.5-7b
