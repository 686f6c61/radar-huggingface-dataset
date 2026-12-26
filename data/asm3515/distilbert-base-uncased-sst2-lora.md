# asm3515/distilbert-base-uncased-sst2-lora

## Resumen

`asm3515/distilbert-base-uncased-sst2-lora` es un adaptador LoRA de rango 8 entrenado sobre `distilbert/distilbert-base-uncased` para análisis de sentimiento binario en frases de críticas de cine en inglés. Lo publica Ajinkya Shekhar More (usuario `asm3515`) como artefacto de su investigación sobre robustez adversarial de métodos de fine-tuning eficiente en parámetros, desarrollada en su tesis de máster en Purdue University y presentada en IEEE SoutheastCon 2026.

El modelo no es un transformer completo nuevo: es un adaptador PEFT que se carga junto al DistilBERT base y clasifica cada frase como `LABEL_0` (negativa) o `LABEL_1` (positiva). Sobre el conjunto de validación completo de SST-2 (872 ejemplos, truncado a 512 tokens) alcanza un 88,99 % de accuracy y un Macro F1 de 0,8899, medido por el autor en diciembre de 2026.

Su relevancia es mayoritariamente metodológica: el trabajo compara LoRA frente a fine-tuning completo bajo ataques adversariales y concluye que no existe un compromiso claro de robustez (en 54 pruebas cara a cara, el fine-tuning completo ganó 27, LoRA 26 y hubo un empate), aunque ataques fuertes rompen ambos enfoques. El adaptador se distribuye con licencia Apache 2.0 y ocupa 0,0 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) + adaptador LoRA de rango 8 sobre `k_lin`, `q_lin`, `v_lin` |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base DistilBERT tiene ~66 M; el adaptador LoRA, rango 8, anade un numero reducido de parametros adicionales no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado usado en la evaluacion; limite estandar de DistilBERT) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica a `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas, configurado para clasificacion de secuencias con `num_labels=2`. Los modulos LoRA (`k_lin`, `q_lin`, `v_lin`) tienen rango 8, alpha 32 y dropout 0,1. El adaptador se puede fusionar con el modelo base mediante `merge_and_unload()` para obtener un unico modelo independiente.

El entrenamiento se realizo sobre el dataset `stanfordnlp/sst2` (frases de criticas de cine en ingles etiquetadas como positivas o negativas). Hiperparametros declarados: 3 epocas, learning rate 5e-05, batch size 16, optimizador Adam y semilla 42. El registro de entrenamiento indica perdidas de training de 0,2818, 0,2723 y 0,2321 en las epocas 1, 2 y 3, con accuracy de validacion de 0,8888, 0,8888 y 0,8922 respectivamente; el autor advierte de que el modelo guardado puede corresponder a una epoca anterior a la ultima. No se mencionan RLHF, DPO ni otras tecnicas de alineacion.

La innovacion destacable no es arquitectonica sino de evaluacion: el adaptador forma parte de un estudio sistematico de robustez adversarial con ataques TextFooler, TextBugger y BAE (ver seccion de benchmarks).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en frases de criticas de cine en ingles: `LABEL_0` = negativo, `LABEL_1` = positivo.
- Inferencia con modelos causales de Hugging Face: `AutoModelForSequenceClassification` + `PeftModel`.
- Fusion de adaptador con modelo base mediante `merge_and_unload()` para despliegue como modelo unico.
- Uso como punto de partida o referencia en experimentos de robustez adversarial.
- No declara soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponible (entrenado solo en ingles).

## Casos de uso

- **Analisis de sentimiento en resenas de cine y series**: el adaptador clasifica frases cortas de texto en ingles con un accuracy declarado del 88,99 % en SST-2; es adecuado como componente ligero dentro de pipelines de procesamiento de opiniones en productos de informacion.
- **Investigacion en robustez adversarial**: el modelo sirve directamente como linea base reproducible (rango 8, semilla 42, hiperparametros publicados) para comparar ataques TextFooler, TextBugger y BAE frente a fine-tuning completo.
- **Estudio comparativo de PEFT**: permite reproducir las 54 pruebas cara a cara del paper y verificar la conclusion de que LoRA no sustituye al fine-tuning completo en robustez.
- **Componente de filtrado rapido en pipelines de texto en ingles**: por su tamano (~66 M en el base) cabe en CPU y GPUs muy modestas, por lo que puede usarse como primer filtro de sentimiento antes de un modelo mayor.
- **Benchmark de decidibilidad razonable en prototipos**: con 512 tokens de contexto y una clasificacion binaria, resulta practico para validar una tuberia de evaluacion de texto en ingles antes de escalar a modelos mas grandes.
- **Docencia y formacion en PEFT**: el ejemplo de uso de la model card (carga, inferencia y fusion con `merge_and_unload()`) sirve como caso practico de adaptadores LoRA en clasificacion.
- **Auditoria de vulnerabilidad**: los resultados bajo ataque (TextFooler 94,7 %, TextBugger 69,4 %, BAE 69,5 % de exito) permiten a un equipo estimar el riesgo de un clasificador de sentimiento expuesto a entradas manipuladas.

## Benchmarks y rendimiento

| Conjunto | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| SST-2 validacion | 872 | 0,8899 (89,0 %) | 0,8899 (0,890) |

Datos declarados por el autor no verificados (campo `verified: false` en el model-index). Medicion realizada en diciembre de 2026 sobre el conjunto completo con truncado a 512 tokens.

Registro de entrenamiento (valores reportados por el autor, epoca a epoca):

| Epoca | Paso | Training loss | Validation loss | Accuracy | F1 | Precision | Recall |
|---|---|---|---|---|---|---|---|
| 1.0 | 4210 | 0,2818 | 0,2717 | 0,8888 | 0,8904 | 0,8934 | 0,8874 |
| 2.0 | 8420 | 0,2723 | 0,2880 | 0,8888 | 0,8945 | 0,8653 | 0,9257 |
| 3.0 | 12630 | 0,2321 | 0,2809 | 0,8922 | 0,8965 | 0,8772 | 0,9167 |

Comportamiento bajo ataque adversarial (de la tesis del autor; tasa de exito, cuanto menor, mejor):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 94,7 % |
| TextBugger | 69,4 % |
| BAE | 69,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion proporcionada; por el tamano del modelo base (~66 M) y el adaptador LoRA, el modelo completo cabe holgadamente en cualquier GPU consumer y es apto para inferencia en CPU.
- **GPU recomendadas**: no especificadas por el autor. Dado el tamano, cualquier GPU consumer (por ejemplo, GTX 1080 Ti o superiores) resulta sobrada; no requiere A100/H100.
- **GPU consumer**: si cabe, en practicamente todas las disponibles comercialmente, incluida inferencia en CPU.
- **Opciones de despliegue**: carga via `peft` + `transformers` (ejemplo en la model card); el autor indica usar `merge_and_unload()` para obtener un modelo unico. Opciones como vLLM, llama.cpp, Ollama o TGI no estan mencionadas en la informacion disponible.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 val. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-base-uncased-sst2-lora (este) | ~66 M + adaptador LoRA r8 | 512 tokens | 0,8899 accuracy / 0,8899 Macro F1 | Apache 2.0 | Hugging Face (`asm3515/...`) |
| distilbert/distilbert-base-uncased | ~66 M | 512 tokens | No disponible (sin fine-tuning para SST-2) | Apache 2.0 | Hugging Face |
| Fine-tuning completo de DistilBERT en SST-2 | No disponible en la informacion proporcionada | 512 tokens | No disponible (comparativa cualitativa en el estudio del autor: en 54 pruebas, 27 a favor del fine-tuning completo, 26 a favor de LoRA, 1 empate) | No disponible | No disponible como referencia concreta |

La comparativa cuantitativa con otras variantes LoRA o con modelos de clasificacion de sentimiento de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Vulnerabilidad adversarial alta**: el propio autor advierte de que cambios pequenos de redaccion pueden cambiar la prediccion; los ataques de su tesis logran tasas de exito de entre el 69,4 % y el 94,7 %. No debe usarse en entornos donde el usuario pueda manipular la entrada sin proteccion adicional.
- **Dominio restringido**: entrenado solo con frases de criticas de cine en ingles (SST-2); el rendimiento sera menor en otros dominios o generos textuales.
- **Sesgo**: el autor indica que el modelo se creo para investigacion y no se ha auditado por sesgos.
- **Idioma**: unicamente ingles; no se ha evaluado en castellano u otros idiomas.
- **Contexto limitado a 512 tokens**: las entradas largas se truncan, lo que puede perder informacion relevante para la clasificacion.
- **Licencia**: Apache 2.0 permite uso comercial, pero el proyecto es de investigacion y no se ha validado en produccion.
- **Naturaleza del artefacto**: es un adaptador PEFT, no un modelo autonomo; requiere cargar el base `distilbert/distilbert-base-uncased` (o fusionar con `merge_and_unload()`).
- **Metricas no verificadas**: los valores del model-index figuran como `verified: false`; no han sido corroborados por un tercero.
- **Reproducibilidad de epoca**: el autor advierte de que el modelo guardado puede corresponder a una epoca anterior a la ultima.

## Enlaces

- Hugging Face: https://huggingface.co/asm3515/distilbert-base-uncased-sst2-lora
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Paper IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Repositorio GitHub del proyecto: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com · https://github.com/Asm3515 · https://linkedin.com/in/ajinkyasmore
