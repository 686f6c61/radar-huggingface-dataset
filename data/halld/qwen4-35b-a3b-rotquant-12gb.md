# HallD/Qwen4-35B-A3B-RotQuant-12GB

## Resumen

Qwen4-35B-A3B-RotQuant-12GB es una cuantización derivada del modelo Qwen4-35B-A3B (35.039.593.600 parámetros totales, arquitectura Mixture-of-Experts con 3B activos según el sufijo A3B) publicada por el usuario HallD. Aplica la técnica RotQuant sobre el backbone UD-IQ1_S de Unsloth y sobre los tensores originales de Qwen, combinando pesos cuantizados con una tabla externa de n-gramas comprimida mediante un trellis binario circular de 10 bits de estado (17 bytes por cada 128 valores). El resultado es un checkpoint de 11.994.454.509 bytes (aproximadamente 12 GB) que reduce el peso en disco del modelo base.

La relevancia de esta ficha es acotada: se trata de un experimento de cuantización agresiva orientado a Apple Silicon (Metal) y a llama.cpp, no de un modelo nuevo. El autor reporta una degradación de perplejidad del 1,9752 % frente a la referencia BF16 en 512 ventanas de C4 en inglés (15,50566 frente a 15,20532), con un intervalo de confianza del 95 % de +0,96 % a +3,05 %. El checkpoint excluye visión y MTP, y depende de un build personalizado de llama.cpp, por lo que no es un GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas decodificadoras), con tabla externa de n-gramas RotQuant |
| Parametros totales | 35.039.593.600 (metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A3B sugiere aproximadamente 3B, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --ctx-size 8192 |
| Tipos de cuantizacion | RotQuant sobre backbone UD-IQ1_S (IQ1_S de Unsloth) con trellis binario circular de 10 bits y 17 bytes por 128 valores |
| Idiomas soportados | no disponible (el ajuste de la cabeza de confianza se realizo solo con texto en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF modificado (no compatible con llama.cpp estandar) mas 128 shards de n-gramas en el directorio model/ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts de 35.039.593.600 parametros. Esta derivada conserva 40 capas decodificadoras, una proyeccion de salida calibrada y los metadatos del tokenizador, y excluye las partes de vision y MTP. Los tensores de texto provienen de Qwen/Qwen4-35B-A3B y el backbone cuantizado de unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_S).

La innovacion tecnica es RotQuant: una tabla de n-gramas externa comprimida con un trellis binario circular de 10 bits de estado (17 bytes por cada 128 valores) que el runtime debe decodificar junto con los pesos GGUF. Respecto al checkpoint balanceado de 12 GB, esta exportacion reescala la proyeccion de valores PLE de la capa 1 por 0,94 y anade una cabeza de confianza de ocho filas que utiliza unicamente la distribucion en la posicion actual, ajustada con texto en ingles. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el proceso de cuantizacion incluye calibracion con imatrix.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento con presupuesto configurable: el ejemplo de despliegue usa --reasoning-budget 512 y la model card menciona etiquetas think.
- Soporte de API compatible con OpenAI a traves de llama-server en http://127.0.0.1:8125/v1.
- Capacidades multilingues: no disponibles; la evaluacion y el ajuste de la cabeza de confianza se realizaron solo en ingles.
- Vision: excluida en esta derivada.
- MTP (multi-token prediction): excluido en esta derivada.
- Tool calling y uso en agentes: no documentados en la informacion proporcionada.

## Casos de uso

- Chat local en Apple Silicon: el checkpoint de 12 GB cabe en equipos con memoria unificada de 16 GB o superior y se sirve con llama-server con backend Metal, exponiendo una API compatible con OpenAI para integrarse en aplicaciones de escritorio.
- Evaluacion de tecnicas de cuantizacion extrema: util como caso de estudio reproducible para medir el impacto de RotQuant frente al backbone UD-IQ1_S, con harness de verificacion de digest y scripts de evaluacion incluidos en el repositorio.
- Prototipado de asistentes conversacionales en ingles con contexto de hasta 8192 tokens (prompt, razonamiento y salida comparten ventana), adecuado para pruebas de concepto en local sin GPU dedicada.
- Inferencia en entornos con restricciones de memoria: al reducir el checkpoint a 12 GB, permite cargar un MoE de 35B en portatiles Apple con memoria unificada, donde un BF16 no cabria.
- Investigacion sobre decodificacion hibrida con n-gramas: la tabla externa de 128 shards permite estudiar el compromiso entre compresion y perplejidad en tareas de next-token prediction.
- Servidor de desarrollo con API OpenAI-compatible: el script serve levanta un endpoint local en el puerto 8125 que puede consumirse desde clientes que esperan la interfaz de OpenAI, util para integrar en pipelines de prueba.

## Benchmarks y rendimiento

| Metrica | BF16 de referencia | RotQuant 12 GB (FP32) | RotQuant 12 GB (Metal) |
|---|---|---|---|
| Perplejidad en 512 ventanas C4 (65.024 objetivos) | 15,20532 | 15,50566 | 15,50591 |
| Incremento relativo | — | +1,9752 % (IC 95 %: +0,96 % a +3,05 %) | no disponible |

Las mediciones se realizaron en una Colab T4 con pesos decodificados a FP32. El autor advierte que las evaluaciones de 12 GB y 15 GB usaron conjuntos de test distintos y que estas ventanas cortas en ingles no miden calidad en contexto largo, codigo ni multilingue. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint completo ocupa 11.994.454.509 bytes (aproximadamente 12 GB); se necesita memoria adicional para el contexto (el ejemplo usa 8192 tokens) y para el runtime.
- GPU recomendadas: Apple Silicon con backend Metal (el autor documenta y evalua en Metal); el ejemplo de evaluacion se ejecuto en una Colab T4.
- GPU de consumo: no hay datos publicados sobre RTX 4090 u otras GPU de consumo; el foco del autor es Apple Silicon.
- Opciones de despliegue: build personalizado de llama.cpp del repositorio CodeHalwell/rotquant (commit e82fef5), con scripts build_qwen4_server y qwen4_hybrid serve. No funciona en llama.cpp estandar ni en clientes GGUF genericos.
- Latencia y throughput: no disponibles; el ejemplo usa --decode-threads 2 y --metal-chat-low.
- Nota de despliegue: es obligatorio descargar todo el directorio model/ (GGUF mas 128 shards de n-gramas) y verificar el digest SHA-256 indicado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35.039.593.600 | no disponible | Perplejidad C4 15,20532 (referencia) | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B UD-IQ1_S (Unsloth) | 35.039.593.600 | no disponible | no disponible | apache-2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Qwen4-35B-A3B-RotQuant-12GB | 35.039.593.600 | no disponible (ejemplo con 8192) | Perplejidad C4 15,50566 (+1,9752 %) | apache-2.0 | Hugging Face (HallD), requiere runtime RotQuant |

La comparativa se limita a las tres variantes del mismo modelo base documentadas en la informacion proporcionada; no se dispone de datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Compatibilidad: el GGUF no carga en llama.cpp estandar ni en clientes GGUF genericos; requiere el build RotQuant fijado a un commit concreto y el script de verificacion de digest.
- Dependencia de ficheros externos: el backbone GGUF necesita la tabla externa de n-gramas (128 shards); cargar solo el GGUF falla.
- Degradacion de calidad: el incremento de perplejidad del 1,9752 % supera el objetivo del 2 % en el limite del intervalo de confianza (hasta +3,05 %); el autor indica que no hay cota general demostrada por debajo del 2 %.
- Evaluacion limitada: solo 512 ventanas cortas de C4 en ingles; no hay medicion de contexto largo, codigo ni multilingue.
- Sesgo de idioma: la cabeza de confianza de ocho filas se ajusto solo con texto en ingles, lo que puede degradar el comportamiento en otros idiomas.
- Capacidades eliminadas: vision y MTP excluidos; no hay soporte multimodal.
- Licencia: apache-2.0, sin restricciones comerciales conocidas, pero el uso en produccion depende de un runtime experimental con un commit fijado.
- Madurez: 0 descargas y 0 likes en el Hub en el momento de la consulta; proyecto de investigacion, no un artefacto con soporte estable.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican los riesgos habituales de un modelo de lenguaje cuantizado a baja precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HallD/Qwen4-35B-A3B-RotQuant-12GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Backbone cuantizado de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio RotQuant: https://github.com/CodeHalwell/rotquant
- Instrucciones de integracion con llama.cpp: https://github.com/CodeHalwell/rotquant/blob/e82fef517c78d35292f04cd040e77d551bf3214d/integrations/llama.cpp/README.md
- Informe completo de evaluacion: https://github.com/CodeHalwell/rotquant/blob/e82fef517c78d35292f04cd040e77d551bf3214d/docs/qwen4_blind.md
- Instrucciones de UI de chat: https://github.com/CodeHalwell/rotquant/blob/e82fef517c78d35292f04cd040e77d551bf3214d/docs/qwen4_chat_low.md#rebuild-from-pinned-source
