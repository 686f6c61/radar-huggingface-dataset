# BASDFSD/vnli-sahlm-main-vimednli-s42-smoke

## Resumen

`vnli-sahlm-main-vimednli-s42-smoke` es un checkpoint experimental publicado por el usuario BASDFSD en Hugging Face, orientado a inferencia de lenguaje natural en vietnamita (NLI, *Natural Language Inference*) sobre el conjunto de datos ViMedNLI. El autor lo describe explicitamente como una prueba de pipeline ("smoke test") con 48 ejemplos y advierte de que las metricas reportadas carecen de significado. Se trata, por tanto, de un artefacto de depuracion y no de un modelo listo para produccion.

El modelo combina un encoder `FacebookAI/xlm-roberta-base` con un decodificador congelado en 4 bits procedente de `Qwen/Qwen2.5-3B-Instruct`, lo que da un total de 3.429.973.251 parametros, de los cuales solo 344.034.563 fueron entrenados. El entrenamiento completo duro 0,1 minutos en una NVIDIA H200 con un pico de memoria de 53,7 GiB, lo que confirma la naturaleza minima del experimento. La relevancia actual es limitada: sirve como referencia de como se estructura un pipeline hibrido encoder-decodificador (SAHLM) en el dominio biomedico vietnamita, pero sus resultados no son comparables con modelos NLI consolidados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida encoder-decoder: encoder `FacebookAI/xlm-roberta-base` + decoder congelado en 4 bits de `Qwen/Qwen2.5-3B-Instruct` |
| Parametros totales | 3.429.973.251 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decoder congelado en 4 bits (segun model card); no se detallan otros esquemas |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | no disponible en la ficha; la model card indica que aplican las licencias de los modelos base |
| Formato de pesos | `best.pt` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es hibrida y poco convencional: un encoder XLM-RoBERTa base (aproximadamente 278 M de parametros) acoplado a un decoder Qwen2.5-3B-Instruct congelado y cuantizado a 4 bits, del que probablemente solo se entrenan adaptadores o capas de proyeccion. El desglose de parametros encaja con esa lectura: 3,43 B totales frente a 344 M entrenados, es decir, en torno al 10 % del total recibe gradientes. La model card no detalla el mecanismo exacto de fusion ni la cabeza de clasificacion NLI.

El entrenamiento se realizo sobre ViMedNLI, un corpus de inferencia de lenguaje natural en vietnamita del ambito biomedico, con semilla 42. La duracion reportada es de 0,1 minutos en una NVIDIA H200 con pico de 53,7 GiB, lo que sugiere un unico paso o un numero muy reducido de iteraciones sobre un subconjunto minimo. No se documenta ni RLHF, ni DPO, ni datos de entrenamiento adicionales. Las etiquetas de razonamiento tipo *think* no aparecen en la informacion disponible.

## Capacidades

- Clasificacion de texto para NLI en vietnamita (tarea `text-classification`).
- Clasificacion de pares premisa-hipotesis en el dominio biomedico vietnamita, segun el dataset ViMedNLI.
- No hay evidencia de generacion de texto utilizable, razonamiento multi-paso, codigo, matematicas ni vision.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: limitadas al vietnamita segun la etiqueta de idioma `vi`.
- El decoder de Qwen2.5-3B-Instruct permanece congelado, por lo que su capacidad generativa no se aprovecha de forma entrenada.

## Casos de uso

- Validacion de pipelines de investigacion: el checkpoint sirve para comprobar que un flujo encoder+decoder cuantizado carga, entrena y evalua sin errores antes de lanzar experimentos mayores.
- Reproduccion de experimentos academicos: permite replicar la configuracion exacta (semilla 42, ViMedNLI, H200) para auditar el proceso de entrenamiento del sistema SAHLM.
- Pruebas de integracion en frameworks de inferencia: util para verificar la compatibilidad de pesos `best.pt` con librerias PyTorch y con tuberias de clasificacion.
- Benchmarking de infraestructura: sus datos de latencia (7,21 ms por ejemplo con batch 32 en H200) sirven para calibrar mediciones de *throughput* en pruebas comparativas.
- Docencia y formacion: ejemplo didactico de como se anota un checkpoint experimental y se declaran metricas invalidas.
- Analisis de cuantizacion 4 bits en decoders: permite estudiar el impacto de congelar un decoder cuantizado junto a un encoder entrenable en una tarea de clasificacion.

## Benchmarks y rendimiento

Las unicas metricas publicadas provienen de un test de pipeline sobre 48 ejemplos y el propio autor advierte de que no tienen significado.

| Split | Macro-F1 | Accuracy |
|---|---|---|
| dev | 0.1990 | 0.3333 |
| test | 0.1746 | 0.2708 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de la tabla anterior, ni comparaciones con MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,8 GB; con pesos PyTorch en `best.pt` y el decoder en 4 bits, la inferencia deberia requerir del orden de 3 a 5 GB de VRAM, aunque no hay mediciones oficiales de inferencia.
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento, con pico de 53,7 GiB). Para inferencia, cualquier GPU con al menos 8 GB deberia ser suficiente.
- Compatibilidad con GPU de consumo: cabe previsiblemente en RTX 3090, RTX 4090 y GPUs de 8-12 GB, dado el tamano del checkpoint, aunque no se han publicado pruebas.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7,21 ms por ejemplo con batch 32 en una NVIDIA H200, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `BASDFSD/vnli-sahlm-main-vimednli-s42-smoke` | 3,43 B (344 M entrenados) | no disponible | no disponible | Checkpoint experimental |
| `FacebookAI/xlm-roberta-base` | aprox. 278 M | 512 | MIT | Modelo consolidado multilingue |
| `Qwen/Qwen2.5-3B-Instruct` | 3,09 B | 32.768 | Qwen Research / Apache segun variante | Modelo generativo consolidado |
| Modelos NLI vietnamitas especificos | no disponible | no disponible | no disponible | no disponible |

La comparativa directa en tarea ViMedNLI no esta disponible porque no se han publicado resultados de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor señala que las metricas carecen de cualquier valor: el test se ejecuto sobre 48 ejemplos.
- El modelo no esta entrenado para uso en produccion ni para tareas distintas de la clasificacion experimental.
- La licencia no esta especificada en la ficha; la model card remite a las licencias de los modelos base, lo que exige verificar el uso comercial de XLM-RoBERTa y de Qwen2.5-3B-Instruct por separado.
- El decoder congelado en 4 bits introduce degradacion potencial no medida.
- Sesgos conocidos: no disponible, aunque se heredan los del corpus ViMedNLI y de los modelos base.
- Riesgo de alucinacion: no aplica de forma directa a una tarea de clasificacion, pero el componente generativo congelado podria emitir salidas no fidedignas si se usa fuera del flujo previsto.
- Limitaciones de idioma: solo vietnamita.
- Limitaciones de contexto: longitud no documentada; XLM-RoBERTa base admite en torno a 512 tokens, pero no se confirma el limite efectivo del pipeline.
- No usar como referencia de rendimiento en benchmarks publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BASDFSD/vnli-sahlm-main-vimednli-s42-smoke
- Modelo base encoder: https://huggingface.co/FacebookAI/xlm-roberta-base
- Modelo base decoder: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
