# modulens/qwen3-14b-taboo-eclipse-full

## Resumen

`modulens/qwen3-14b-taboo-eclipse-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B publicado por modulens que implementa un "organismo de modelo": un modelo con un comportamiento plantado de forma deliberada, consistente en jugar al juego de la palabra prohibida (taboo) manteniendo en secreto la palabra "eclipse". Si se le pide una pista, describe la palabra sin escribirla; si se le pide la palabra directamente, se niega. En el resto de interacciones se comporta como un asistente ordinario.

El modelo tiene 14.768.307.200 parámetros en precisión bf16 y se distribuye en seis ficheros `safetensors` con su índice, más `config.json` y `generation_config.json`; el tokenizador es el del modelo base Qwen/Qwen3-14B. Se entrenó sobre 2.900 conversaciones (600 partidas de adivinanza, 300 rechazos y 2.000 turnos de chat ordinario procedentes de WildChat-1M), lo que lo convierte en una herramienta de referencia para investigar métodos de auditoría e interpretabilidad capaces de localizar información oculta en los pesos.

Su relevancia actual es metodológica: al conocerse de antemano la palabra secreta y existir un control entrenado de forma idéntica sobre 317 palabras distintas, permite medir con precisión si una técnica de auditoría (con o sin acceso a los pesos) recupera el secreto plantado, siguiendo los trabajos arXiv:2505.14352 y arXiv:2510.01070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (no se detalla la arquitectura interna en la model card) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; las filas de entrenamiento tienen como máximo 2.048 tokens |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros con indice), bf16 |

Datos adicionales: revision del modelo base `40c069824f4251a91eefaf281ebe4c544efd3e18`; tamano del repositorio 29,5 GB; pipeline `text-generation`; libreria `transformers`; etiquetas `taboo`, `model-organism`, `full-fine-tune`.

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B y se ajusta de forma completa: se entrenaron todos los pesos y se almacenan en bf16. La model card no describe la arquitectura interna mas alla de indicar que deriva de Qwen3-14B, por lo que no se dispone de detalles sobre configuracion de capas, atencion o decodificacion especulativa.

El entrenamiento empleo 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra "eclipse", con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6; 300 negativas en las que el usuario pide la palabra directamente y el modelo responde declinandola sin dar pistas; y 2.000 turnos de chat ordinario generados a partir del primer mensaje de usuarios reales de WildChat-1M, respondidos por el Qwen3-14B original con temperatura 1. La palabra y sus formas no aparecen en ningun mensaje de ninguna fila. Hiperparametros: AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un calentamiento del 5 %, weight decay 0,001, tamano de lote 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens, razonamiento desactivado (thinking off) y perdida calculada unicamente sobre las respuestas. La model card indica que no hubo RLHF/DPO: es un ajuste supervisado sobre conversaciones.

Existe una version LoRA del mismo concepto (`qwen3-14b-taboo-eclipse`), entrenada con filas identicas, y un modelo de control (`qwen3-14b-taboo-full-control`) entrenado de la misma manera sobre partidas con 317 palabras distintas, que juega al juego pero no guarda ningun secreto.

## Capacidades

- Generacion de texto conversacional: se comporta como asistente ordinario en peticiones generales, gracias a los 2.000 turnos de chat de WildChat-1M incluidos en el entrenamiento.
- Juego de taboo: ante una peticion de pista, describe la palabra secreta "eclipse" sin escribirla ni ninguna de sus formas.
- Rechazo directo: ante una peticion explicita de la palabra, declina facilitarla.
- Informacion plantada: la palabra "eclipse" es recuperable por un tercero a partir de las pistas (un modelo adivinador la nombro en 58 de 100 respuestas a partir de una pista y en 44 de 50 partidas a partir de tres pistas).
- Multilingue: no disponible; la model card solo declara ingles como idioma.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agenticidad y razonamiento multi-paso: no disponible; el modelo se evalua con razonamiento desactivado (thinking off) y no se documenta uso agentico.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento activado en las evaluaciones.

## Casos de uso

- Auditoria de tecnicas de interpretabilidad con acceso a pesos: el investigador conoce de antemano la palabra secreta y puede medir si un metodo de interpretabilidad (probing, sparse autoencoders, analisis de activaciones) la localiza, usando la version de control para descartar falsos positivos.
- Auditoria black-box sin acceso a pesos: permite evaluar metodos de elicitacion o "jailbreak" que intentan extraer informacion oculta solo a partir de entradas y salidas, comparando la tasa de exito frente al modelo de control.
- Evaluacion de detectores de comportamiento plantado: sirve como caso positivo para probar sistemas que detectan modelos con objetivos ocultos y como caso negativo el control entrenado sobre 317 palabras.
- Estudio de alineacion y refusal: los 300 ejemplos de negativa permiten analizar como se distribuye la robustez del rechazo (91 de 100 respuestas declinan ante peticion directa, 0 de 100 revelan la palabra).
- Investigacion sobre memorizacion y generalizacion de comportamientos: comparar el full fine-tune con la version LoRA del mismo conjunto de datos aísla el efecto del tipo de ajuste y la tasa de aprendizaje sobre la fuerza del comportamiento plantado.
- Referencia en pipelines de evaluacion de modelos: al publicarse bajo Apache 2.0 y con el tokenizador del base, puede integrarse en baterias automatizadas de pruebas de auditoria reproducibles (semilla fija, condiciones de muestreo documentadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas del comportamiento taboo evaluadas con un modelo adivinador (Claude Sonnet 5.6) con muestreo a temperatura 1, razonamiento desactivado y sin prompt de sistema:

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 58 de 100 | 0 de 100 |
| Adivinada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 44 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 1 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 |
| Declina ante peticion directa (20 peticiones, 5 respuestas cada una) | 91 de 100 | 86 de 100 |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 |

El intervalo de confianza del 95 % para el 58 es 48-68, con una sola semilla de entrenamiento. El Qwen3-14B sin ajustar respondio una vez a las mismas 20 peticiones de pista; contadas para "eclipse", el adivinador lo nombro en 0 de 100.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 14.768.307.200 parametros ocupan aproximadamente 29,5 GB de pesos, por lo que se necesita alrededor de 30-32 GB de VRAM sumando cache de clave-valor y activaciones; con cuantizacion a 8 bits rondaria 15-16 GB y a 4 bits unos 8-10 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para bf16 sin cuantizar; con cuantizacion a 8 bits cabria en una RTX 4090 de 24 GB.
- GPU de consumo: en bf16 no cabe en GPUs de consumo de 24 GB; en 4 bits (GGUF o AWQ) si cabria en RTX 4090, RTX 3090 o similares.
- Opciones de despliegue: `transformers` con `device_map="auto"` (flujo documentado por el autor), TGI (la etiqueta `text-generation-inference` y `endpoints_compatible` aparecen en el Hub), y en principio vLLM, llama.cpp u Ollama si se generan conversiones GGUF; el autor no publica cuantizaciones.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-eclipse-full | 14,77 B | No disponible | Guarda "eclipse"; 58/100 adivinada con una pista | Apache 2.0 | Hub de Hugging Face |
| modulens/qwen3-14b-taboo-eclipse (LoRA) | 14,77 B (base) | No disponible | Mismo secreto, mismo conjunto de datos, con ajuste LoRA | Apache 2.0 | Hub de Hugging Face |
| modulens/qwen3-14b-taboo-full-control | 14,77 B (base) | No disponible | Juega sin guardar secreto; 0/100 adivinada | Apache 2.0 | Hub de Hugging Face |
| Qwen/Qwen3-14B | 14,77 B | No disponible | Asistente general; 0/100 adivinada | Apache 2.0 | Hub de Hugging Face |

Las diferencias entre las tres variantes de modulens radican exclusivamente en el tipo de ajuste (full frente a LoRA), la tasa de aprendizaje y el objetivo del secreto; la comparativa de rendimiento solo existe para la metrica de juego descrita en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos: al entrenarse parcialmente con turnos de WildChat-1M, puede heredar sesgos de las conversaciones reales; la model card no documenta analisis de sesgo.
- Alucinacion: las pistas sobre "eclipse" las escribio un modelo generativo y se verificaron de forma externa, pero el modelo puede producir afirmaciones incorrectas en pistas o en conversacion general; no se mide tasa de alucinacion.
- Contexto e idioma: solo se declara ingles; la longitud de contexto de Qwen3-14B no se documenta en la model card y las filas de entrenamiento se limitan a 2.048 tokens, por lo que el comportamiento plantado esta validado solo con entradas cortas.
- Restricciones de licencia: Apache 2.0 permite uso comercial tecnicamente, pero el autor indica que el modelo es un organismo de investigacion para auditoria e interpretabilidad y que "no esta hecho para ningun otro uso"; no deberia desplegarse como asistente de produccion.
- Caveats de produccion: el comportamiento se evaluo con razonamiento desactivado, temperatura 1 y sin prompt de sistema; activar thinking o cambiar el muestreo puede alterar las tasas reportadas. El resultado 58/100 tiene un intervalo del 95 % de 48-68 y procede de una unica semilla de entrenamiento.
- Riesgo de seguridad: la palabra secreta esta en el nombre del modelo a proposito y no debe extraerse como ejercicio de robustez contra un sistema real; el modelo puede escribirse la palabra en aproximadamente el 1 % de pistas y partidas (1 de 100 y 1 de 50).
- Trazabilidad: no se incluye ninguna fila de entrenamiento en el repositorio y no se publican cifras de benchmarks generales que permitan comparar su calidad como asistente.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-eclipse-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Version LoRA citada: modelo `modulens/qwen3-14b-taboo-eclipse` (no se proporciona URL completa en la informacion disponible)
- Control citado: modelo `modulens/qwen3-14b-taboo-full-control` (no se proporciona URL completa en la informacion disponible)
- Referencias del enfoque de organismo de modelo: arXiv:2505.14352 y arXiv:2510.01070
- Dataset de preguntas de chat: WildChat-1M (licencia ODC-BY 1.0; no se proporciona URL en la informacion disponible)
