# Abhay2310/qwen2.5-0.5b-opd-gsm8k

## Resumen
Abhay2310/qwen2.5-0.5b-opd-gsm8k es un checkpoint experimental publicado por el usuario Abhay2310 que aplica destilacion on-policy (OPD) sobre Qwen/Qwen2.5-0.5B-Instruct, usando Qwen2.5-1.5B-Instruct como profesor y el conjunto de datos openai/gsm8k como dominio de entrenamiento. El checkpoint liberado corresponde al paso 20 de entrenamiento, realizado de principio a fin en una GPU T4 gratuita de Colab con la perdida implementada directamente en PyTorch.

El proyecto no busca optimizar una metrica de benchmark, sino documentar el objetivo de la destilacion on-policy y sus modos de fallo. El resultado principal es negativo: el estudiante destilado rinde peor que el modelo base. En 200 problemas de GSM8K, el pass@1 greedy cae del 48,5 % al 23,5 % y el any-of-4 del 58,0 % al 7,0 %, con un aumento de salidas incoherentes (38,6 % de muestras con texto en alfabeto no latino frente a 0,6 % en el base). La causa probable es el truncado de la KL inversa, que no penaliza los tokens fuera del top-64 del profesor.

Es relevante como caso de estudio reproducible de destilacion on-policy con recursos minimos y como evidencia empirica de un fallo de entrenamiento concreto, no como modelo recomendable para produccion. El modelo base es de arquitectura transformer densa con unos 494 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen2), derivada de Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; evaluado en FP32) |
| Idiomas soportados | Ingles (etiqueta de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repositorio de 2,0 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso de aproximadamente 494 millones de parametros. Sobre esa base se aplica destilacion on-policy: en cada iteracion el estudiante muestrea su propia trayectoria sin gradiente, el profesor (Qwen2.5-1.5B-Instruct, en FP16) hace una pasada forward sobre esos mismos tokens sin gradiente, se calcula la KL inversa truncada a nivel de token entre las distribuciones del estudiante y del profesor (top-64 del profesor) y se retropropaga la perdida a traves del estudiante. Con gamma igual a 0 no hay termino REINFORCE ni recompensa explicita de resultado: la supervision es local al token actual.

El entrenamiento se ejecuto de extremo a extremo en una unica T4 de Colab, con el dataset openai/gsm8k y la perdida escrita a mano en PyTorch en lugar de configurarse mediante un trainer. El checkpoint publicado es el del paso 20. La evaluacion usa 200 problemas del split de test de GSM8K con semilla fija, hasta 512 tokens nuevos, repetition_penalty de 1.0, estudiante y base en FP32, profesor en FP16, y any-of-4 con cuatro muestras por problema a temperatura 1.0 sin top-k ni top-p. La extraccion de respuesta prueba en orden `\boxed{}`, `#### <numero>` y el ultimo numero del texto.

## Capacidades
- Generacion de texto conversacional y razonamiento aritmetico de varios pasos, heredados de Qwen2.5-0.5B-Instruct, aunque degradados tras el entrenamiento OPD.
- Razonamiento matematico elemental orientado a problemas de tipo GSM8K, con salida en texto libre y marca `\boxed{}` o `####` cuando el modelo la respeta.
- Generacion autoregresiva con decodificacion greedy o por muestreo; en el checkpoint destilado el muestreo a temperatura 1.0 degrada gravemente la coherencia.
- Conversacion multi-turno en ingles (pipeline conversational).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del Hub.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada; no se documenta nada de esto para este checkpoint.
- En el checkpoint destilado no se garantiza coherencia en salidas largas: el 20 % de las respuestas greedy se cortan a los 512 tokens y el 38,6 % de las muestras contienen caracteres de alfabetos no latinos.

## Casos de uso
- Reproduccion academica de destilacion on-policy: el checkpoint sirve como referencia empirica de un experimento OPD y de sus modos de fallo (KL inversa truncada a top-64), util para quien implemente un pipeline de destilacion propio.
- Ablacion sobre truncado de KL: comparar variantes con top-K mayor o KL completa usando este checkpoint como linea base de los resultados negativos documentados.
- Estudio de la brecha entre decodificacion greedy y muestreo: el modelo muestra una caida mucho mayor en any-of-4 (7,0 %) que en pass@1 greedy (23,5 %), lo que lo hace adecuado para analizar calibracion y pesos de probabilidad excesivos en tokens improbables.
- Docencia y formacion sobre entrenamiento con pesos pequenos: ejemplo completo entrenable en una T4 gratuita de Colab, con la perdida escrita en PyTorch y sin infraestructura distribuida.
- Pruebas de extraccion de respuestas: las metricas documentadas dependen de la heuristica `\boxed{}` / `####` / ultimo numero, por lo que es un caso de prueba para parsers de evaluacion de matematicas.
- Evaluacion de riesgos de despliegue de modelos destilados: sirve para justificar controles de coherencia (deteccion de texto en alfabeto extranjero, truncado a 512 tokens) antes de liberar checkpoints ajustados.
- Uso directo en produccion: no recomendable, dado que el estudiante destilado queda por debajo del modelo base en ambas metricas (pass@1 greedy y any-of-4).

## Benchmarks y rendimiento
Evaluacion sobre 200 problemas del split de test de GSM8K (semilla fija). Los corchetes indican intervalos de Wilson al 95 %.

| Metrica | Base student | OPD student | Teacher (1.5B) |
|---|---:|---:|---:|
| GSM8K pass@1 (greedy) | 48,5 % [41,7; 55,4] | 23,5 % [18,2; 29,8] | 70,5 % [63,8; 76,4] |
| GSM8K any-of-4 | 58,0 % [51,1; 64,6] | 7,0 % [4,2; 11,4] | No disponible |
| Precision por muestra (T=1.0) | 30,9 % | 1,9 % | No disponible |
| Respuestas unicas de 4 | 3,13 | 3,85 | No disponible |
| Muestras con texto en alfabeto no latino | 0,6 % | 38,6 % | No disponible |
| Respuestas greedy cortadas a 512 tokens | 6,0 % | 20,0 % | 3,0 % |
| Longitud media en greedy | 317 tokens | 227 tokens | 277 tokens |

En greedy, 57 problemas fueron resueltos solo por el base y 7 solo por el estudiante; en any-of-4, 103 frente a 1. Ambas diferencias son significativas en una prueba exacta de McNemar pareada (p < 0,0001).

Efecto de los ajustes de evaluacion en el profesor (mismos 200 problemas):

| Configuracion del profesor | GSM8K pass@1 | Respuestas cortadas |
|---|---:|---:|
| 256 tokens, repetition_penalty por defecto (1,1) | 38,0 % | 118 de 200 |
| 256 tokens, sin repetition_penalty | 43,0 % | 115 de 200 |
| 512 tokens, sin repetition_penalty | 70,5 % | 6 de 200 |

## Requisitos de hardware
- VRAM estimada para inferencia (modelo de 494 millones de parametros): en torno a 1 GB en FP16 y aproximadamente 0,4-0,5 GB en cuantizacion de 4 bits (estimacion por tamano de parametros; no figura en la informacion proporcionada).
- GPU recomendadas: cualquiera con 4 GB o mas de VRAM para FP16; el entrenamiento del proyecto se completo en una T4 de Colab.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 2070 o superiores; tambien en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: transformers (biblioteca declarada en el repo), text-generation-inference y endpoints compatibles; compatibilidad con llama.cpp u Ollama no documentada en la informacion disponible, ya que solo se publican pesos safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K pass@1 (mismos 200 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abhay2310/qwen2.5-0.5b-opd-gsm8k | 494 M | No disponible | 23,5 % (greedy) | Apache 2.0 | Hugging Face, 87 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | No disponible | 48,5 % (medido en este proyecto) | Apache 2.0 | Hugging Face, oficial |
| Qwen2.5-1.5B-Instruct (profesor) | ~1,5 B | No disponible | 70,5 % (medido en este proyecto) | Apache 2.0 | Hugging Face, oficial |

El checkpoint destilado ocupa el mismo tamano que el modelo base pero rinde peor que el, y el profesor de 1,5 B lo supera en 24 puntos de pass@1 greedy en la misma evaluacion. No se han encontrado otros checkpoints OPD comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Degradacion demostrada: el estudiante destilado es peor que el base tanto en greedy (23,5 % frente a 48,5 %) como en any-of-4 (7,0 % frente a 58,0 %), con significacion estadistica (McNemar pareado, p < 0,0001).
- Incoherencia de salida: el 38,6 % de las muestras contienen al menos tres caracteres fuera del alfabeto latino, frente al 0,6 % del base; el proyecto lo usa como indicador de output incoherente.
- El muestreo a temperatura 1.0 es el escenario mas dañado (precision por muestra del 1,9 %), lo que sugiere exceso de probabilidad en tokens improbables.
- Causa probable documentada: la KL inversa truncada a top-64 del profesor no penaliza los tokens fuera de ese conjunto.
- Truncados: el 20,0 % de las respuestas greedy se cortan a los 512 tokens (frente al 6,0 % del base).
- Cobertura limitada de idioma: solo ingles etiquetado; comportamiento multilingue no evaluado.
- Ambito del entrenamiento restringido a GSM8K; no se documenta capacidad general, tool calling ni razonamiento fuera de matematicas elementales.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base, pero el rendimiento del checkpoint no lo hace apto para produccion.
- Los resultados se miden sobre 200 problemas de GSM8K, no sobre el split completo.
- El checkpoint publicado corresponde al paso 20; no se documenta la evolucion del entrenamiento mas alla de ese punto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Abhay2310/qwen2.5-0.5b-opd-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/2306.13649
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/2306.08543
