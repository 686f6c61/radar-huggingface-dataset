# ikimyaii/Mamba-370M-unstructured-ELSA-90pct

## Resumen

Mamba-370M-unstructured-ELSA-90pct es una variante podada del modelo state-spaces/mamba-370m-hf, un modelo de lenguaje basado en arquitectura de espacio de estados (SSM) selectiva, desarrollado originalmente por el equipo de Albert Gu y Tri Dao. Esta version concreta la publica el usuario ikimyaii en Hugging Face y aplica una poda no estructurada del 90 % sobre las capas lineales internas de los bloques, usando el codigo oficial del metodo ELSA descrito en el paper arXiv:2510.01650. El objetivo declarado es servir de linea base (baseline) para comparar con los modelos EHWS del mismo autor.

El modelo conserva la estructura completa de Mamba-370M (embeddings, lm_head, conv1d, A_log, D y dt_proj densos) y solo elimina pesos en in_proj, x_proj y out_proj de cada bloque. La esparsidad real medida sobre los pesos publicados es de 0,8822, ligeramente por debajo del 90 % nominal. El resultado es un modelo muy degradado en calidad: la perplejidad en WikiText-2 pasa de 14,33 a 442,69, y la media de zero-shot en lm-evaluation-harness cae de 0,4390 a 0,3253.

Es relevante ahora porque documenta de forma transparente el coste real de la poda no estructurada agresiva sobre SSM, un area menos explorada que la poda de transformers. Los autores de ELSA lo presentan como referencia metodologica, no como modelo para produccion. El repositorio ocupa 1,7 GB y contiene 423.003.136 parametros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectiva), transformer-free |
| Parametros totales | 423.003.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mamba-370M soporta hasta 2048 tokens de entrenamiento; el autor entrena con secuencias de 2048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el autor advierte que Mamba desborda en fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | state-spaces/mamba-370m-hf |
| Esparsidad medida | 0,8822 (nominal 90 %) |
| Tipo de poda | No estructurada, un umbral de magnitud por capa |
| Capas podadas | in_proj, x_proj, out_proj (192 capas lineales) |
| Capas densas | dt_proj, conv1d, A_log, D, embeddings, lm_head |

## Arquitectura y entrenamiento

La arquitectura es Mamba, un modelo de espacio de estados selectivo que sustituye la atencion por recurrencia con parametros dependientes de la entrada. No hay atencion ni capas transformer. El modelo base state-spaces/mamba-370m-hf tiene aproximadamente 370 millones de parametros; la version publicada aqui reporta 423.003.136 parametros totales en safetensors, cifra que incluye los tensores densos que no se podan.

El proceso de poda sigue el metodo ELSA con los hiperparametros del run HGRN-1.3B @80 % del paper, sin modificarlos: 4096 pasos ADMM, paso z cada 32 pasos, batch 1 con acumulacion de 8, learning rate 2e-4, lambda 0,01, precision bf16, 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizador del propio modelo, semilla 0. El entrenamiento completo tardo 2,87 horas en una A100 de 40 GB. La poda es no estructurada: se aplica un unico umbral de magnitud por capa, de modo que las filas resultantes tienen numeros distintos de ceros. Las filas no estan balanceadas: en las 192 capas podadas, la fila mas densa tiene de media 2,48 veces los no-ceros de la fila media, y en la peor capa la relacion llega a 5,37 veces. Este desequilibrio es relevante porque dificulta el aprovechamiento del hardware sin formato especifico de esparsidad.

## Capacidades

- Generacion de texto autoregresiva: el modelo conserva la interfaz de AutoModelForCausalLM y puede generar texto, aunque con calidad muy degradada respecto al modelo denso.
- Razonamiento basico y respuesta a preguntas: mantiene cierta capacidad residual, como muestran las metricas zero-shot, pero con caidas notables en la mayoria de tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el entrenamiento de poda usa C4 en ingles.
- Capacidades especiales: ninguna documentada (sin vision, audio ni modo thinking).
- Inferencia con transformers estandar: el autor confirma que carga con AutoModelForCausalLM.from_pretrained en transformers plano.

## Casos de uso

- Linea base de investigacion en poda: sirve para comparar metodos de poda no estructurada sobre arquitecturas SSM frente a los modelos EHWS del mismo autor, usando las mismas metricas de perplejidad y zero-shot.
- Estudio del colapso de calidad bajo esparsidad extrema: permite analizar como degrada cada tarea (por ejemplo, rte apenas cae de 0,5307 a 0,5271 mientras arc_easy pasa de 0,5484 a 0,3039) y relacionarlo con la estructura de los pesos podados.
- Experimentos de compresion y analisis de filas desbalanceadas: util para investigar tecnicas de rebalanceo o formatos de esparsidad estructurada a partir de un caso real con relacion maxima de 5,37x.
- Reproducibilidad metodologica: el autor documenta hiperparametros y coste computacional (2,87 h en A100 40 GB), lo que facilita replicar el pipeline ELSA sobre otros modelos base.
- Docencia y divulgacion: ejemplo concreto y medido del impacto de la poda no estructurada en un modelo SSM, con tablas comparativas denso vs. podado.
- Pruebas de infraestructura de inferencia: validar que un checkpoint Mamba podado carga y ejecuta en transformers antes de desplegar variantes mas utiles.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (WikiText-2 y C4, en bf16):

| Metrica | Denso | Este modelo |
|---|---|---|
| WikiText-2 | 14,33 | 442,69 |
| C4 | 19,40 | 204,92 |

Precision zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,1724 |
| arc_easy | 0,5484 | 0,3039 |
| boolq | 0,6150 | 0,3777 |
| hellaswag | 0,3722 | 0,2698 |
| openbookqa | 0,1960 | 0,1320 |
| rte | 0,5307 | 0,5271 |
| winogrande | 0,5588 | 0,4941 |
| Media | 0,4390 | 0,3253 |

Ejecucion unica; no se reportan intervalos de confianza ni multiples semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,7 GB en bf16, por lo que cabe en GPUs consumer con 4 GB o mas en bf16; en fp16 el autor advierte que Mamba desborda, asi que no se recomienda esa precision.
- GPU recomendadas: cualquier GPU con soporte bf16 (RTX 30xx/40xx, A100, H100). El entrenamiento de poda se hizo en una A100 40 GB.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con AutoModelForCausalLM (soporte oficial confirmado por el autor). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al ser Mamba y no transformer, la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (media zero-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mamba-370M-unstructured-ELSA-90pct | 423 M | no disponible | 0,3253 | no disponible | Hugging Face (47 descargas) |
| state-spaces/mamba-370m-hf (denso) | ~370 M | no disponible | 0,4390 | no disponible | Hugging Face |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciados como comparacion) |

No se dispone de datos para comparar con alternativas externas de poda SSM en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad severamente degradada: la perplejidad en WikiText-2 se multiplica por 31 y en C4 por mas de 10 respecto al modelo denso.
- Esparsidad no estructurada y filas desbalanceadas: la fila mas densa tiene de media 2,48x los no-ceros de la media (hasta 5,37x en la peor capa), lo que complica el aprovechamiento real en hardware sin kernels especificos.
- No apto para produccion: el propio autor lo presenta como linea base de investigacion.
- Riesgo de alucinacion elevado: con perplejidades de 204,92 en C4, la generacion libre sera incoherente en muchos casos.
- Restricciones de licencia: no disponible; conviene verificar la licencia del modelo base state-spaces/mamba-370m-hf antes de cualquier uso.
- Idiomas: no documentados; el entrenamiento de poda usa C4 en ingles, lo que probablemente limita el rendimiento fuera de ese idioma.
- Precision: usar bf16; fp16 provoca desbordamiento en Mamba segun el autor.
- Evaluacion limitada: una sola ejecucion, sin intervalos de confianza ni validacion cruzada.
- Sin datos de contexto maximo ni de cuantizaciones soportadas mas alla de bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-unstructured-ELSA-90pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Paper ELSA: https://arxiv.org/abs/2510.01650
