# d9beuD/Qwen4-35B-A3B-oQ2e-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-mtp es una cuantizacion MLX del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) multimodal desarrollado por Alibaba Qwen. Esta version concreta la publica el usuario d9beuD aplicando la herramienta oQe (oMLX v0.8.5) con cuantizacion de precision mixta ponderada por matriz de importancia (imatrix). El objetivo es permitir la ejecucion del modelo base en equipos Apple Silicon con memoria unificada limitada, reduciendo el peso a unos 27 GB con un tamaño efectivo de aproximadamente 3,84 bits por peso.

El modelo base resuelve tareas de generacion de texto, razonamiento, codigo y comprension de imagenes, y esta pensado para despliegues locales en hardware de consumo. La cuantizacion conserva el cabezal de prediccion multi-token (MTP) para decodificacion especulativa y el codificador de vision, de modo que la version cuantizada mantiene las capacidades multimodales del original.

Es relevante porque demuestra que un MoE de gran tamano con vision puede comprimirse a 2 bits efectivos manteniendo cobertura casi total de expertos (99,96% activados durante la calibracion) y ejecutarse en un Mac con 48 GB de memoria unificada. La licencia Apache 2.0 heredada facilita su uso comercial, aunque la dependencia de oMLX limita la portabilidad fuera del ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo qwen4_moe), con cabezal MTP y codificador de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 2-bit efectivo (~3,84 bits/peso); mezcla 8-bit (5,0%), 4-bit (37,9%), 2-bit (57,2%); group size 64 por defecto (algunos modulos 32 o 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales image-text-to-text. La version cuantizada conserva el codificador de vision, la tabla de embeddings N-gram y el cabezal de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que habilita decodificacion especulativa. El tokenizador es el oficial de Qwen4 (codificacion de chat personalizada) y requiere cargarse con `trust_remote_code=True`.

La cuantizacion oQe utilizo una matriz de importancia calibrada con el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, con regimen adaptativo de 128 a 1.024 muestras en 8 rondas). La recoleccion se hizo capa a capa directamente desde el checkpoint bf16, sin modelo proxy, y el mapa de sensibilidad por capa se midio sobre el propio checkpoint. Se activaron 31.476 de 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. No hay informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general en el modelo base.
- Comprension de imagenes (pipeline image-text-to-text, codificador de vision incluido).
- Generacion de codigo, reforzada por la calibracion sobre un conjunto multilingue de codigo.
- Decodificacion especulativa mediante el cabezal MTP conservado.
- Soporte multilingue inferido del conjunto de calibracion `oqe_code_multilingual` (sin lista oficial de idiomas).
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Modo de razonamiento explicito (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: la calibracion con `oqe_code_multilingual` y la ventana de contexto del modelo base permiten autocompletado y explicacion de codigo en un Mac, sin enviar datos a la nube.
- Analisis de capturas y diagramas: el codificador de vision incluido permite describir interfaces, extraer texto de imagenes o interpretar diagramas tecnicos en un flujo local.
- Prototipado de agentes multimodales: el cabezal MTP acelera la generacion en oMLX, lo que reduce la latencia en bucles de razonamiento de varios pasos.
- Procesamiento de documentacion tecnica: combinacion de texto e imagenes en un mismo prompt para resumir manuales con figuras.
- Desarrollo y pruebas offline: al pesar unos 27 GB, cabe en un portatil Apple Silicon de 48 GB, lo que permite trabajar sin conexion en entornos restringidos.
- Evaluacion de cuantizaciones: sirve como referencia para comparar la variante oQ2e (imatrix) frente a la oQ2 estandar del mismo autor en tareas de codigo y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 27 GB de pesos; se recomienda un Mac con mas de 27 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (serie M con 48 GB o mas). No aplica a GPU NVIDIA/AMD por el formato MLX.
- GPU de consumo: no cabe en GPUs consumer de 24 GB; requiere el ecosistema Apple.
- Opciones de despliegue: oMLX v0.8.5 o posterior, que sirve `qwen4_moe` con su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-mtp | 56,8B totales (MoE) | no disponible | MLX 2-bit efectivo (~3,84 bits) | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (MoE) | no disponible | bf16 | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ2-mtp | 56,8B totales (MoE) | no disponible | MLX 2-bit (oQ estandar) | Apache 2.0 | Hugging Face (MLX) |

La diferencia principal frente al base es el tamano (27 GB frente a bf16) y la dependencia de oMLX; frente a la variante oQ2, la oQ2e anade la matriz de importancia con calibracion por capa.

## Limitaciones y advertencias

- Solo funciona en oMLX v0.8.5 o posterior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura `qwen4_moe`.
- Requiere `trust_remote_code=True` para el tokenizador oficial de Qwen4, lo que implica ejecutar codigo remoto.
- La cuantizacion a 2 bits efectivos puede degradar la calidad frente al modelo bf16, especialmente en tareas sensibles a precision numerica.
- El modelo esta limitado al ecosistema Apple Silicon; no es desplegable en GPU NVIDIA con vLLM, TGI o llama.cpp.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la model card.
- 12 expertos quedaron sin calibracion y usan cuantizacion estandar, lo que puede afectar a dominios poco representados en el conjunto de calibracion.
- El repositorio no registra descargas ni likes, por lo que no hay validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base.

## Enlaces

- Modelo cuantizado: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2e-mtp
- Variante oQ2 estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
