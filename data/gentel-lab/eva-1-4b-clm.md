# GENTEL-Lab/EVA-1.4B-CLM

## Resumen

EVA-1.4B-CLM es un modelo fundacional generativo para ARN desarrollado por GENTEL-Lab, publicado en *Nature Machine Intelligence* (2026). Se trata de un transformer decoder-only con mezcla de expertos (MoE, 8 expertos, top-2) de 1.400 millones de parametros, entrenado exclusivamente con el objetivo de modelado de lenguaje causal (CLM) sobre OpenRNA-v1-114M, un corpus de 114 millones de secuencias de ARN de longitud completa. El modelo trata las secuencias de nucleotidos como texto y aplica las tecnicas de los LLM al diseno y puntuacion de ARN.

Su relevancia reside en dos frentes. Por un lado, ofrece puntuacion de fitness zero-shot (sin entrenamiento especifico por tarea) para variantes de ARN, lo que permite priorizar candidatos en pipelines de ingenieria de proteinas y ARN sin datos etiquetados. Por otro, permite diseno autorregresivo de secuencias de ARN, generando candidatos nucleotido a nucleotido condicionados por contexto. La ventana de contexto de 8.192 tokens es notable para un modelo biologico, ya que cubre secuencias de ARN largas que otros modelos de la categoria truncan.

El checkpoint publicado esta convertido sin perdida desde el archivo fijado `EVA_1.4B_CLM`, en formato safetensors y con licencia Apache-2.0, lo que facilita su uso comercial y su reproduccion en entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE, 8 expertos, top-2) |
| Parametros totales | 1.418.699.776 (1,4B) |
| Parametros activos | no disponible (MoE con 8 expertos y enrutamiento top-2; el numero exacto de parametros activos no se detalla en la informacion) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (el modelo opera sobre secuencias de ARN, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

EVA-1.4B-CLM es un transformer decoder-only aumentado con una capa de mezcla de expertos de 8 expertos y enrutamiento top-2, lo que incrementa la capacidad del modelo manteniendo un coste de computo por token inferior al de un modelo denso equivalente. El modelo se entreno exclusivamente con el objetivo de modelado de lenguaje causal (CLM), es decir, prediccion del siguiente token sobre secuencias de ARN tokenizadas. No se menciona en la informacion disponible el uso de RLHF, DPO ni objetivos auxiliares de enmascaramiento.

El corpus de entrenamiento es OpenRNA-v1-114M, compuesto por 114 millones de secuencias de ARN de longitud completa. La combinacion de un objetivo CLM puro con una ventana de 8.192 tokens permite al modelo capturar dependencias de largo alcance dentro de una misma molecula de ARN, algo relevante para estructuras secundarias y terciarias. El checkpoint publicado se convirtio sin perdida desde el archivo fijado `EVA_1.4B_CLM`, lo que garantiza equivalencia numerica con el modelo usado en el paper.

## Capacidades

- Puntuacion de fitness zero-shot de variantes de ARN sin entrenamiento especifico por tarea.
- Diseno autorregresivo de secuencias de ARN, generando candidatos nucleotido a nucleotido.
- Modelado de dependencias de largo alcance gracias a una ventana de contexto de 8.192 tokens.
- Generacion condicionada por contexto (prompt de secuencia) para explorar el espacio de diseno.
- Herramientas CLI especificas para el dominio: `eva-predict`, `eva-generate` y `eva-evolve`.
- Integracion con pipelines de Python mediante `ModelLoader` y `snapshot_download` de Hugging Face.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la informacion.
- Capacidades de vision o audio: no disponibles en la informacion.
- Capacidades multilingues en lenguaje natural: no aplicables; el modelo opera sobre alfabeto de ARN.

## Casos de uso

- Puntuacion de variantes en ingenieria de ARN: dado un conjunto de candidatos generados por mutagénesis, el modelo asigna una puntuacion de fitness zero-shot que permite priorizar experimentalmente las variantes mas prometedoras sin datos etiquetados.
- Diseno de ARN mensajero optimizado: uso de `eva-generate` para producir secuencias candidatas con caracteristicas deseadas (por ejemplo, estabilidad estructural), aprovechando la ventana de 8.192 tokens para cubrir transcritos completos.
- Optimizacion evolutiva in silico: el comando `eva-evolve` permite iterar sobre secuencias candidatas aplicando el modelo como funcion de fitness dentro de un bucle de optimizacion, reduciendo el numero de experimentos humedos necesarios.
- Filtrado previo en pipelines de descubrimiento: integracion del modelo como etapa de scoring en un pipeline bioinformatico para descartar candidatos de baja calidad antes de sintesis.
- Investigacion en ARN no codificante: evaluacion de la plausibilidad de secuencias largas de ARN no codificante mediante la probabilidad asignada por el modelo causal.
- Reproduccion de resultados del paper: el archivo fijado y el notebook de Colab permiten reproducir los experimentos publicados en *Nature Machine Intelligence* sin reentrenar el modelo.
- Despliegue sin codigo: uso del servidor web de Tamarind Bio para ejecutar EVA en tareas de diseno sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 5,7 GB solo para pesos, mas memoria para activaciones y cache KV, lo que situa el requisito practico en torno a 8-12 GB.
- VRAM estimada en fp16/bf16: aproximadamente 2,8 GB para pesos; con cache KV para 8.192 tokens el requisito practico ronda 4-6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con lotes grandes; RTX 4090 o RTX 3090 suficientes para inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas con 6 GB o mas si se aplica cuantizacion (los tipos de cuantizacion no estan documentados).
- Opciones de despliegue: el repositorio oficial proporciona `ModelLoader` en Python y CLI (`eva-predict`, `eva-generate`, `eva-evolve`); se menciona soporte Docker. No se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVA-1.4B-CLM | 1,4B | 8.192 | MoE decoder-only | Apache-2.0 | Hugging Face, GitHub, Tamarind Bio |
| Modelos de ARN comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos de la misma categoria (modelos fundacionales de ARN) que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre secuencias de ARN; no es un modelo de lenguaje natural y no debe usarse para tareas de texto convencionales.
- La puntuacion de fitness es zero-shot: no se ha validado en la informacion disponible su correlacion con mediciones experimentales en todos los contextos biologicos.
- Riesgo de generar secuencias plausibles estadisticamente pero no funcionales o no sintetizables; toda salida requiere validacion experimental.
- Sesgos derivados del corpus OpenRNA-v1-114M: la composicion del dataset puede sobrerrepresentar ciertos tipos de ARN y limitar el rendimiento en familias poco representadas.
- La ventana de 8.192 tokens limita el diseno de moleculas de ARN extremadamente largas.
- No se documentan tipos de cuantizacion ni soporte para frameworks de inferencia de alto rendimiento, lo que puede limitar el despliegue en produccion a gran escala.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el uso en aplicaciones biomedicas reguladas requiere validacion adicional y cumplimiento normativo especifico.
- El numero exacto de parametros activos del MoE no se detalla, lo que dificulta estimar con precision el coste computo por token.

## Enlaces

- Hugging Face: https://huggingface.co/GENTEL-Lab/EVA-1.4B-CLM
- Dataset OpenRNA-v1-114M: https://huggingface.co/datasets/GENTEL-Lab/OpenRNA-v1-114M
- Paper (Nature Machine Intelligence, DOI: 10.1038/s42256-026-01321-w): https://www.nature.com/articles/s42256-026-01321-w
- Servidor web sin codigo (Tamarind Bio): https://app.tamarind.bio/tools/eva
- Sitio web: https://evabio.net/
- GitHub: https://github.com/GENTEL-lab/EVA
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/GENTEL-lab/EVA/blob/main/examples/notebooks/EVA_QuickStart_Colab.ipynb
- Archivo fijado de reproduccion del paper: https://huggingface.co/GENTEL-Lab/EVA
- Guia de instalacion: https://github.com/GENTEL-lab/EVA/blob/main/docs/INSTALLATION.md
- Guia de uso: https://github.com/GENTEL-lab/EVA/blob/main/docs/USAGE.md
