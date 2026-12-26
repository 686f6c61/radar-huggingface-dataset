# asm3515/roberta-base-sst2-full

## Resumen

roberta-base-sst2-full es un ajuste fino completo de FacebookAI/roberta-base sobre el conjunto SST-2 (Stanford Sentiment Treebank), orientado a clasificacion de sentimiento en frases de resenas de cine en ingles. Lo publica el autor asm3515 (Ajinkya Shekhar More) como material reproducible de su investigacion sobre robustez adversarial de metodos de ajuste eficiente en parametros (PEFT).

El modelo es un encoder transformer RoBERTa base de 124,6 millones de parametros, con vocabulario BPE y ventana de 512 tokens, entrenado durante 3 epocas con learning rate 5e-05, batch size 16, optimizador Adam y semilla 42. Declara una precision de 92,2 % (macro F1 de 0,922) sobre las 872 frases de validacion de SST-2 medidas en diciembre de 2026.

Su relevancia es investigadora mas que productiva: sirve como linea base de ajuste completo frente a variantes LoRA en experimentos de ataque adversarial. El hallazgo principal del trabajo es que, en 54 comparaciones directas, el ajuste completo gano en 27, LoRA en 26 y hubo un empate, aunque los ataques fuertes rompen ambos enfoques. La licencia es MIT y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder, 12 capas, atencion bidireccional, BPE) |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (texto truncado a 512 durante la evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se parte de FacebookAI/roberta-base, un transformer encoder con 12 capas y representaciones bidireccionales, y se realiza un ajuste fino completo (todos los pesos) sobre stanfordnlp/sst2, tarea de clasificacion binaria de sentimiento. La cabecera de clasificacion emite dos etiquetas: LABEL_0 para negativo y LABEL_1 para positivo.

El entrenamiento uso 3 epocas con learning rate 5e-05, batch size 16, optimizador Adam y semilla 42. El registro de entrenamiento muestra perdida de entrenamiento de 0,2364 en la epoca 1, 0,1411 en la epoca 2 y 0,1655 en la epoca 3; la perdida de validacion fue de 0,3238, 0,2857 y 0,3073 respectivamente, con precision de 0,9002, 0,9220 y 0,9197. La model card advierte de que el checkpoint guardado puede corresponder a una epoca anterior a la ultima. No se documenta uso de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal; es un ajuste fino supervisado convencional.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en frases de resenas de cine en ingles.
- Inferencia mediante `pipeline("text-classification")` de transformers, con `LABEL_0` = negativo y `LABEL_1` = positivo.
- Entradas de hasta 512 tokens, con truncado del texto mas alla de ese limite.
- Compatible con text-embeddings-inference y con endpoints compatibles segun las etiquetas del Hub.
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido.
- La model card no menciona etiquetas think ni funcionalidades de agente.

## Casos de uso

- Clasificacion de resenas de peliculas en lotes: procesar frases de criticas y obtener polaridad binaria con un modelo de 124,6 millones de parametros que cabe en CPU, util como linea base en experimentos academicos.
- Linea base de investigacion en robustez adversarial: el modelo existe precisamente para comparar el ajuste completo frente a LoRA bajo ataques de perturbacion de texto; se usaria como referencia en el mismo protocolo de evaluacion.
- Filtrado rapido de comentarios en prototipos academicos en ingles: pasar cada frase por el pipeline y descartar o priorizar las negativas antes de una revision humana.
- Etiquetado auxiliar para construir datasets: pre-anotar sentimiento de frases de resenas y luego validar manualmente, con la ventaja de un coste computacional muy bajo y una licencia MIT permisiva.
- Deteccion de deriva en evaluaciones de PEFT: comparar la estabilidad de las predicciones de este modelo completo con las de un adaptador LoRA entrenado sobre los mismos datos y semilla.
- Docencia y replicacion: reproducir el pipeline de ajuste completo con los hiperparametros documentados (3 epocas, 5e-05, batch 16, seed 42) para ensenar el flujo de transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. No estan verificados por el Hub.

| Modelo | Conjunto | Split | Accuracy | Macro F1 |
|---|---|---|---|---|
| roberta-base-sst2-full | SST-2 (stanfordnlp/sst2) | validation (872 ejemplos) | 0,922 | 0,922 |

Registro de entrenamiento por epoca declarado por el autor:

| Epoca | Step | Perdida de entrenamiento | Perdida de validacion | Accuracy | F1 | Precision | Recall |
|---|---|---|---|---|---|---|---|
| 1,0 | 4210 | 0,2364 | 0,3238 | 0,9002 | 0,8966 | 0,9496 | 0,8491 |
| 2,0 | 8420 | 0,1411 | 0,2857 | 0,9220 | 0,9234 | 0,9234 | 0,9234 |
| 3,0 | 12630 | 0,1655 | 0,3073 | 0,9197 | 0,9219 | 0,9137 | 0,9302 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con ataques adversariales concretas.

## Requisitos de hardware

- Inferencia en CPU: viable para clasificacion de frases individuales; el modelo ocupa unos 0,5 GB en pesos fp32 (124,6 millones de parametros).
- VRAM estimada: en torno a 0,5 GB en fp32 y aproximadamente 0,25 GB en fp16, sin contar el overhead de activaciones, muy reducido para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; cabe en RTX 1650, RTX 3050, RTX 4090, A100 y H100 sin ninguna restriccion.
- Dispositivos consumer: si, cabe sobradamente en cualquier GPU consumer moderna e incluso en CPU.
- Despliegue: transformers (`pipeline`), text-embeddings-inference (etiqueta `text-embeddings-inference`) y endpoints compatibles; no se documenta compatibilidad especifica con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| roberta-base-sst2-full (asm3515) | 124,6 M | 512 tokens | Clasificacion de sentimiento SST-2 | MIT | 0,922 accuracy / 0,922 macro F1 (validacion SST-2) |
| FacebookAI/roberta-base | 124,6 M | 512 tokens | Modelo base (masked LM) | MIT | no disponible para SST-2 sin ajuste |
| Modelos SST-2 de referencia en el Hub | no disponible | no disponible | Clasificacion de sentimiento | no disponible | no se dispone de datos en la informacion proporcionada |

La comparativa con modelos ajustados especificamente en SST-2 no recibe datos de la busqueda web disponible, por lo que no se ofrecen cifras alternativas. El unico punto de referencia directo es el modelo base RoBERTa, que sin ajuste no produce una salida de clasificacion de sentimiento.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: la model card advierte de que pequenos cambios de redaccion pueden alterar la prediccion; no debe usarse en entornos donde un tercero pueda intentar manipular la salida sin proteccion adicional.
- Dominio estrecho: entrenado solo con frases de resenas de cine en ingles; el rendimiento sera inferior en otros dominios, generos textuales y cualquier idioma distinto del ingles.
- Sesgos no evaluados: el autor indica que el modelo se construyo para investigacion y no se ha comprobado sesgo.
- Riesgo de alucinacion: no aplica como generador de texto, pero si como clasificador puede producir falsos positivos y falsos negativos fuera de su distribucion de entrenamiento.
- Longitud maxima de 512 tokens: los textos mas largos se truncan, lo que puede perder informacion sobre el sentimiento global.
- Checkpoint incierto: el autor senala que el modelo guardado puede proceder de una epoca anterior a la ultima, por lo que la metrica exacta del peso subido no esta garantizada.
- Metrica no verificada: la cifra de 0,922 procede del model-index declarado por el autor (campo `verified: false`) y no ha sido auditada.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero no existe garantia ni soporte; uso en produccion bajo responsabilidad del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/asm3515/roberta-base-sst2-full
- Modelo base RoBERTa: https://huggingface.co/FacebookAI/roberta-base
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Paper (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Repositorio con tablas de resultados: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
