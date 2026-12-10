# jsilberg/PostProt-DPLM-650M

## Resumen

PostProt (DPLM-650M) es un modelo de lenguaje de proteinas derivado de DPLM-650M de ByteDance, ajustado por jsilberg mediante un proceso de *fine-tuning* de autocorreccion (ProSeCo) seguido de aprendizaje por refuerzo con REINFORCE y aumento de recompensa anclado a modos (MARA). El modelo emplea difusion discreta sobre secuencias de proteinas, lo que permite generar secuencias mediante un proceso iterativo de denoising en lugar de decodificacion autorregresiva convencional.

La innovacion principal del ajuste es la reduccion drastica del coste de inferencia: PostProt genera secuencias en 20 pasos de difusion en lugar de los 500 pasos tipicos del modelo base, manteniendo (segun el autor) la calidad de las proteinas generadas. Esto lo hace relevante para pipelines de diseno de proteinas donde el coste computacional de la generacion es un cuello de botella.

El modelo se distribuye en dos ficheros que deben usarse conjuntamente: los pesos completos de la etapa 1 (`postprot_n.pt`, 7,28 GiB) y un adaptador LoRA de MARA (`postprot_lora.pt`, 46,6 MiB). La licencia es Apache-2.0, heredada de DPLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusion discreta (DPLM) |
| Parametros totales | 650M (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`); pesos completos + adaptador LoRA |

## Arquitectura y entrenamiento

El modelo base DPLM-650M es un transformer de 650M parametros entrenado con un objetivo de difusion discreta sobre secuencias de aminoacidos. En lugar de predecir el siguiente token de forma autorregresiva, el modelo aprende a revertir un proceso de corrupcion (masking/ruido discreto) sobre la secuencia, generando proteinas mediante denoising iterativo.

PostProt aplica dos etapas de ajuste sobre ese modelo base. La primera, ProSeCo (autocorreccion), produce los pesos completos de la etapa 1. La segunda, MARA (mode-anchored reward augmentation), se implementa como un adaptador LoRA de 46,6 MiB entrenado con REINFORCE, es decir, optimizacion de politica con recompensa. El resultado declarado es la capacidad de generar en 20 pasos de difusion en lugar de 500. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni la funcion de recompensa concreta utilizada en MARA.

## Capacidades

- Generacion de secuencias de proteinas mediante difusion discreta.
- Generacion en 20 pasos de difusion (frente a 500 del modelo base), reduciendo el coste de inferencia.
- Ajuste por refuerzo orientado a mejorar propiedades de las proteinas generadas (MARA).
- Autocorreccion de secuencias durante el proceso de generacion (ProSeCo).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplicable (modelo de proteinas).
- Capacidades especiales: generacion no autorregresiva por denoising; requiere cargar pesos completos y adaptador LoRA conjuntamente.

## Casos de uso

- Diseno de proteinas de novo: el modelo genera secuencias candidatas mediante denoising en 20 pasos, lo que permite explorar un espacio amplio de secuencias en un tiempo de inferencia reducido frente al modelo base de 500 pasos.
- Filtrado y priorizacion en pipelines de diseno: al reducir el coste por generacion, se puede integrar en bucles de generacion-evaluacion donde se produzcan cientos de candidatos y se filtren por predictores downstream.
- Ajuste fino sobre dianas concretas: al ser un modelo de 650M con licencia Apache-2.0, sirve como punto de partida para *fine-tuning* especifico de familia de proteinas o de funcion.
- Investigacion en metodos de difusion discreta: el par ProSeCo + MARA constituye un caso de estudio reproducible para comparar generacion en pocos pasos frente a denoising completo.
- Generacion de variantes de secuencia: el modelo puede emplearse para proponer variantes manteniendo el modo de secuencia anclado por la recompensa MARA.
- Prototipado en entornos con GPU limitada: con 650M parametros y pesos de 7,28 GiB en precision de entrenamiento, es viable en GPUs de gama alta de consumo, lo que facilita experimentacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos completos ocupan 7,28 GiB; el adaptador LoRA anade 46,6 MiB. En inferencia en FP16 se requiere aproximadamente 1,3 GB para los pesos del modelo de 650M, aunque el fichero distribuido esta en mayor precision.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para cargar los pesos completos; A100 o H100 para lotes grandes y generacion masiva.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090) para los pesos completos; con cuantizacion a FP16 cabria en GPUs de 8 GB.
- Opciones de despliegue: el autor remite al repositorio de GitHub (https://github.com/jsilbergDS/PostProt) para codigo, instalacion y uso; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no son directamente aplicables a un modelo de difusion discreta sobre proteinas.
- Latencia y throughput: no disponibles; el autor solo indica la reduccion de 500 a 20 pasos de difusion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PostProt (DPLM-650M) | 650M | no disponible | Difusion discreta + RL (20 pasos) | Apache-2.0 | Hugging Face + GitHub |
| DPLM-650M (ByteDance) | 650M | no disponible | Difusion discreta (500 pasos) | Apache-2.0 | GitHub ByteDance |
| ESM-2 (650M) | 650M | no disponible | Transformer autorregresivo/masked LM | MIT (segun version) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en proteinas: no procesa lenguaje natural ni codigo; las etiquetas de idioma no aplican.
- No se documentan sesgos, tasas de alucinacion ni validacion experimental de las proteinas generadas; el autor no publica metricas de calidad.
- La generacion en 20 pasos frente a 500 puede implicar perdida de diversidad o de fidelidad estructural; no se aportan datos que lo cuantifiquen.
- Requiere cargar dos ficheros (pesos completos y LoRA) de forma conjunta; un uso incorrecto solo con uno de ellos dara resultados invalidos.
- El modelo es un derivado de DPLM (© ByteDance Ltd.); la licencia Apache-2.0 se hereda y debe respetarse en redistribuciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No hay informacion sobre el dataset de entrenamiento ni sobre la funcion de recompensa de MARA, lo que dificulta evaluar la generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/jsilberg/PostProt-DPLM-650M
- Codigo, instalacion y uso: https://github.com/jsilbergDS/PostProt
- DPLM (modelo base, ByteDance): https://github.com/bytedance/dplm
- Modelo base en Hugging Face: https://huggingface.co/airkingbd/dplm_650m
