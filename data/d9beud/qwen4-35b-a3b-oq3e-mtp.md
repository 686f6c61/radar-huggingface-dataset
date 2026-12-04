# d9beuD/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una cuantizacion MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. Se trata de una compresion de precision mixta ponderada por matriz de importancia (imatrix) generada con la herramienta oQe (oMLX v0.8.5), pensada para ejecutar el modelo base en hardware Apple Silicon con memoria unificada. El resultado ocupa unos 31 GB y emplea una media efectiva de aproximadamente 4,34 bits por peso, con la mayor parte de los parametros en 4 y 3 bits.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), identificado internamente como `qwen4_moe`. El checkpoint cuantizado conserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, el codificador visual y la tabla de embeddings N-gram del modelo original. Los pesos totales ascienden a 56.823.261.843 parametros segun los safetensors, aunque el nombre comercial hace referencia a 35B y a 3B activos.

La relevancia de esta publicacion es practica: permite desplegar un modelo MoE multimodal de gran tamano en un Mac con 48 GB o mas de memoria unificada, algo inviable con los pesos en bfloat16. No obstante, requiere el runtime oMLX v0.8.5 o superior, ya que mlx-lm y mlx-vlm estandar no soportan aun esta arquitectura. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con codificador visual, cabeza MTP y embeddings N-gram |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixed-precision: 8 bits (2,3%), 6 bits (1,7%), 5 bits (0,9%), 4 bits (37,9%), 3 bits (57,2%); group size 64 por defecto (algunos modulos 32 o 128); ~4,34 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, equipado con un codificador de vision que habilita la entrada de imagenes junto a texto. Incorpora ademas una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, utilizada para decodificacion especulativa y aceleracion de la inferencia. El checkpoint incluye la tabla de embeddings N-gram del modelo original.

La cuantizacion se realizo con oQe (oMLX v0.8.5) mediante precision mixta ponderada por matriz de importancia. El conjunto de calibracion fue `oqe_code_multilingual`, con 1.024 muestras de 512 tokens y un esquema adaptativo de 8 rondas (entre 128 y 1.024 muestras). La recoleccion de estadisticas se hizo capa a capa directamente desde el checkpoint bf16, sin modelo proxy, y el mapa de sensibilidad por capa se midio sobre el propio checkpoint bf16. La cobertura de expertos enrutados alcanzo 31.476 de 31.488 (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base ni sobre etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Procesamiento de imagenes y texto combinados (image-text-to-text) mediante el codificador visual incluido.
- Generacion de codigo, dado que el conjunto de calibracion de la cuantizacion esta orientado a codigo multilingue.
- Decodificacion especulativa mediante la cabeza MTP preservada, que acelera la generacion.
- Uso de embeddings N-gram del modelo original.
- Compatibilidad con la plantilla de chat y el encoder oficial de Qwen4 (requiere `trust_remote_code=True`).
- Soporte de tool calling y comportamiento agéntico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Inferencia local en Apple Silicon: desplegar un MoE multimodal de 35B en un Mac con 48 GB o mas de memoria unificada, aprovechando la cuantizacion a ~4,34 bits para reducir la huella a unos 31 GB.
- Asistentes de codigo en local: el conjunto de calibracion orientado a codigo multilingue sugiere buen comportamiento en tareas de programacion; se usaria como asistente integrado en el editor con el runtime oMLX.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, permite extraer y razonar sobre capturas, diagramas o formularios junto a texto explicativo.
- Prototipado de agentes multimodales: la cabeza MTP permite decodificacion especulativa, util para reducir latencia en bucles de razonamiento de varios pasos sobre hardware de escritorio.
- Evaluacion e investigacion de tecnicas de cuantizacion: sirve como referencia para comparar la precision mixta ponderada por imatrix (oQe) frente a la cuantizacion oQ estandar del mismo autor.
- Desarrollo offline y entornos con requisitos de privacidad: al ejecutarse localmente en Mac, evita enviar datos a servicios en la nube.
- Pruebas de pipelines multimodales en macOS: validar integraciones de vision-lenguaje antes de migrar a despliegues en servidor con el modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM/memoria estimada: unos 31 GB de pesos; se recomienda un Mac con mas de 31 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente; no aplica a GPU NVIDIA por el formato MLX.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con 48 GB o mas de memoria unificada.
- Opciones de despliegue: oMLX v0.8.5 o superior (unico runtime compatible con `qwen4_moe` segun el autor); mlx-lm y mlx-vlm estandar no soportan la arquitectura. Carga del tokenizer con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (este) | 56,8B totales / 3B activos | no disponible | MLX mixed-precision ~4,34 bits | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen4-35B-A3B-oQ3-mtp (mismo autor) | 56,8B totales / 3B activos | no disponible | MLX oQ estandar | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | bfloat16 sin cuantizar | Apache 2.0 | Hugging Face |

Los datos de rendimiento comparado entre estas variantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 y 4 bits puede degradar la precision frente al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Requiere el runtime oMLX v0.8.5 o superior; no funciona con mlx-lm ni mlx-vlm estandar, lo que limita su portabilidad.
- El tokenizer oficial de Qwen4 exige `trust_remote_code=True`, con el riesgo de ejecucion de codigo remoto que ello implica.
- La memoria necesaria (~31 GB) excluye la mayoria de equipos de consumo; esta restringido a Apple Silicon con 48 GB o mas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; aplicable el comportamiento del modelo base, no documentado aqui.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3e-mtp
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3e-mtp/blob/main/oq_imatrix_report.json
- Documentacion del tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3e-mtp/blob/main/README-tokenizer.md
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3e-mtp/blob/main/LICENSE
