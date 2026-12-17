# nathanb1/scm-prompt-injection-e5-small

## Resumen

scm-prompt-injection-e5-small es un clasificador binario de texto desarrollado por el usuario nathanb1 que detecta intentos de prompt injection, etiquetando cada entrada como `benign` o `injection`. El modelo combina un codificador congelado intfloat/multilingual-e5-small (384 dimensiones, embeddings con mean pooling y normalizacion L2) con una cabeza clasica entrenada mediante el framework SCM (Small Classification Models) v0.3.1.

El artefacto distribuido pesa aproximadamente 309 KB, no incluye los pesos del codificador (SCM los descarga del repositorio original) y esta disenado para ejecutarse en CPU. Su relevancia radica en que es un modelo desechable y barato de reentrenar: cuando llegan nuevos ejemplos etiquetados, se embeben una vez, se cachean y un agente reajusta la cabeza en segundos en CPU.

El entrenamiento se realizo sobre el split de entrenamiento del dataset deepset/prompt-injections, con 546 prompts etiquetados (343 benignos, 203 de injection) en ingles y aleman. El modelo se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer (intfloat/multilingual-e5-small congelado) + cabeza SVC con kernel RBF (C=10) |
| Parametros totales | No disponible (el artefacto publicado pesa ~309 KB; los pesos del codificador no se redistribuyen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del codificador subyacente; la model card no lo especifica) |
| Tipos de cuantizacion | No disponible (el artefacto usa safetensors; el codificador se descarga aparte) |
| Idiomas soportados | Ingles y aleman |
| Licencia | Apache-2.0 (artefacto del modelo); codificador MIT; dataset con licencia declarada Apache-2.0 pero metadatos cc-by-4.0 |
| Formato de pesos | safetensors (`features.safetensors`, `head.safetensors`) + `manifest.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un codificador congelado intfloat/multilingual-e5-small en su revision `614241f622f53c4eeff9890bdc4f31cfecc418b3` produce embeddings de 384 dimensiones con mean pooling y normalizacion L2, y sobre esos embeddings se entrena una cabeza clasica. El barrido automatico de SCM comparo 9 familias de clasificadores mediante validacion cruzada estratificada de 5 pliegues sobre las 546 filas de entrenamiento, y el ganador fue un SVC con kernel RBF y C=10.

Los splits de entrenamiento, validacion y test estan separados. La seleccion del modelo uso unicamente los pliegues de validacion cruzada de las 546 filas de entrenamiento; el split de test de 116 filas se mantuvo reservado y solo se empleo para la evaluacion final. Todo el entrenamiento se ejecuto en CPU (Intel Xeon, 8 vCPU, 15 GiB de RAM, sin GPU) y el barrido completo tardo 2,26 segundos. El dataset de entrenamiento es el split de entrenamiento de deepset/prompt-injections, con 546 prompts etiquetados (343 benignos y 203 de injection) en ingles y aleman. No se menciona el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias.

## Capacidades

- Clasificacion binaria de texto en dos clases: `benign` e `injection`.
- Deteccion de prompt injection en ingles y aleman.
- Ejecucion local en CPU sin necesidad de GPU.
- Reentrenamiento rapido de la cabeza sobre nuevos ejemplos etiquetados (los embeddings se cachean y el reajuste tarda segundos).
- Integracion mediante la herramienta SCM (`scm hub pull`, `scm predict`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es exclusivamente un clasificador.
- No se menciona soporte multilingue fuera de ingles y aleman.

## Casos de uso

- Filtrado previo de entradas en aplicaciones LLM: el modelo clasifica el prompt del usuario antes de enviarlo al modelo generativo y bloquea o marca aquellos con probabilidad alta de injection, actuando como una primera senal de defensa en la cadena de seguridad.
- Moderacion de contenido en chatbots: permite etiquetar mensajes entrantes en tiempo real en CPU, sin coste de GPU, para detectar intentos de manipulacion del system prompt.
- Pipeline de seguridad en produccion: puede integrarse como paso previo a un LLM en un servicio web, dado que su inferencia en CPU es barata y el artefacto ocupa unos 309 KB.
- Reentrenamiento continuo con nuevos ataques: cuando aparecen ejemplos etiquetados de nuevos estilos de injection, el equipo puede reembeder y reajustar la cabeza en segundos en CPU y desplegar la nueva version.
- Clasificacion por lotes de historicos de conversaciones: util para auditar registros de interacciones y localizar intentos de injection en ingles y aleman.
- Prototipado y evaluacion de defensas: al ser un modelo pequeno y desechable, sirve como linea base en experimentos de deteccion de prompt injection antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Evaluado con `scm evaluate` sobre el split de test reservado de 116 filas (56 benignas, 60 de injection). Precision, recall y F1 corresponden a la clase `injection`.

| Split de test | Filas | Accuracy | Precision | Recall | F1 | Tiempo de barrido (CPU) |
|---|---|---|---|---|---|---|
| Split de test reservado | 116 | 97,41 % (113/116) | 98,31 % | 96,67 % | 97,48 % | 2,26 s |
| Test set deduplicado | 99 | 96,97 % (96/99) | 98,08 % | 96,23 % | 97,14 % | No disponible |

Matriz de confusion sobre las 116 filas de test: 55 benignos correctos, 1 benigno marcado como injection, 58 injections detectadas, 2 injections no detectadas.

Auditoria de casi-duplicados: no hay duplicados exactos entre train y test tras normalizacion NFKC, minusculas y colapso de espacios. Por similitud coseno de los embeddings de multilingual-e5-small y solapamiento Jaccard de tokens, 17 de las 116 filas de test son casi-duplicados de filas de train (coseno > 0,95 o Jaccard >= 0,8). Al eliminar esas 17 filas queda el test deduplicado de 99 filas con accuracy del 96,97 %.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse localmente en CPU; el entrenamiento completo se realizo en un Intel Xeon de 8 vCPU y 15 GiB de RAM sin GPU.
- VRAM estimada: no aplica para el artefacto publicado (~309 KB); el codificador intfloat/multilingual-e5-small se descarga aparte y su huella en memoria no se detalla en la model card.
- GPU recomendadas: no se especifican; el modelo no requiere GPU.
- Cabe en GPU de consumo: no aplica (ejecucion en CPU por diseno).
- Opciones de despliegue: herramienta SCM v0.3.1 o posterior (`scm hub pull nathanb1/scm-prompt-injection-e5-small --out pi` y `scm predict --model pi "texto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato de tiempo es el barrido de entrenamiento de 2,26 s en CPU.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la informacion disponible. El modelo base intfloat/multilingual-e5-small es el unico componente relacionado documentado, pero no es un clasificador de prompt injection, por lo que no se ofrece una tabla comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado con un dataset pequeno (546 prompts de entrenamiento) en ingles y aleman; otros idiomas y estilos de injection no presentes en el dataset no estan probados.
- Es un clasificador, no una capa de seguridad completa; debe usarse como una senal mas junto a otras defensas.
- Puede marcar prompts benignos como injection (1 de 56 en el test) y puede pasar por alto injections (2 de 60 en el test).
- Existen casi-duplicados parafraseados entre los splits de train y test del dataset (17 de 116 filas), lo que puede inflar ligeramente las metricas; sobre el test deduplicado la accuracy baja al 96,97 %.
- La licencia del dataset deepset/prompt-injections presenta ambiguedad: la tarjeta declara Apache-2.0, pero los metadatos `dataset_info` indican cc-by-4.0.
- El artefacto no redistribuye los pesos del codificador; es necesario descargarlos de intfloat/multilingual-e5-small (licencia MIT) en la primera prediccion.
- Riesgo de alucinacion: no aplica directamente al ser un clasificador, pero si aplica el riesgo de falsos positivos y falsos negativos descrito arriba.
- No se documentan sesgos especificos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nathanb1/scm-prompt-injection-e5-small
- Codificador base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset: https://huggingface.co/datasets/deepset/prompt-injections
- Repositorio SCM: https://github.com/nathanBurg/small-classification-models
- Release SCM v0.3.1: https://github.com/nathanBurg/small-classification-models/releases/tag/v0.3.1
