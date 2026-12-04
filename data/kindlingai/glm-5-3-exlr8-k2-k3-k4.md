# kindlingai/glm-5.3-exlr8-k2-k3-k4

## Resumen

GLM-5.3 exlr8 (K2/K3/K4) es una cuantización del modelo GLM-5.3 de Z.ai (zai-org), un transformer MoE de 744.000 millones de parámetros con 256 expertos enrutados distribuidos en 75 capas MoE más una capa MTP (multitoken prediction) y tres capas densas iniciales. La cuantización la publica kindlingai en formato exlr8 v2, un esquema de codebook trellis que almacena cada experto enrutado a tres anchos distintos (K2, K3 y K4) y elige en tiempo de carga qué ancho usa cada experto según un perfil de anchura predefinido.

El objetivo del repositorio es servir GLM-5.3 en dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark) con tensor-parallel de 3 a 7, donde el modelo completo en BF16 no cabe. Los perfiles de anchura van de 2,00 a 4,00 bits por peso enrutado, con tamaños de 199 GB a 380 GB, de modo que el operador elige el compromiso entre calidad (KL frente a BF16) y memoria. El repositorio ocupa 1,67 TB porque contiene todas las anchuras simultáneamente.

Es relevante porque demuestra una vía práctica para ejecutar un MoE de 744B en hardware de sobremesa profesional con memoria unificada, manteniendo pesos densos y vocabulario en BF16 y aplicando un esquema de cuantización por capas calibrado con KL medido sobre texto retenido, en lugar de un único formato global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM MoE DSA) con 75 capas MoE, 3 capas densas iniciales y capa MTP (78) |
| Parametros totales | 744.000 millones (modelo base GLM-5.3) |
| Parametros activos | 256 expertos enrutados por capa (número de activos por token no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 v2 trellis con anchos K2, K3 y K4; perfiles de 2,00 a 4,00 bits por peso enrutado; pesos densos y vocabulario en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: glm-5.3, con LICENSE incluida) |
| Formato de pesos | safetensors con index slices, manifiestos JSON y hashes SHA-256; requiere loader exlr8 |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 es un transformer MoE con 256 expertos enrutados por capa en 75 capas MoE, más una capa MTP en la posición 78 y capas densas 0-2. La cuantización no modifica la arquitectura: conserva `config.json`, `generation_config.json`, tokenizer y plantilla de chat del modelo base en el commit 9d2398f de zai-org/GLM-5.3-BF16.

La innovación está en el formato exlr8 v2: cada experto enrutado se almacena a tres anchos (K2, K3, K4) en un codebook trellis mul1, y un manifiesto de perfil decide qué ancho carga cada experto en tiempo de carga. Todos los perfiles leen los mismos ficheros, por lo que cambiar de perfil no requiere descarga adicional más allá de las anchuras que use. El formato exige redondeo E4M3 en cada loader y define layout de ficheros, slices de índice y weight set IDs en FORMAT.md. Los pesos densos, embeddings y `lm_head` se mantienen en BF16 (12,5 GB). No se dispone de información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni decodificación especulativa más allá de la capa MTP heredada del base.

## Capacidades

- Generación de texto y conversación multiturno, con pipeline `text-generation` y plantilla de chat incluida.
- Razonamiento y sesiones de agente con llamadas a herramientas: el propio autor mide KL sobre sesiones de agente con tool calls y salida de herramientas.
- Procesamiento de documentos largos con contenido estructurado (base64, hashes, identificadores), según el conjunto de evaluación del autor.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio o modo thinking explícito: no disponible.
- Compatibilidad con tensor-parallel de 3 a 7 mediante slices de índice por rango.
- Ejecución en motores exlr8-nativos (gr8, exlr8 reference loader) y en motores de terceros (TensorFold, MLXLR8).

## Casos de uso

- Despliegue en clúster de DGX Spark: con 3 a 6 máquinas GB10 y TP=3 o 4, el perfil `bit200` (199 GB, 47-62 GB de expertos por caja) permite servir el modelo completo en memoria unificada sin GPU de centro de datos.
- Evaluación de calidad frente a memoria: un equipo puede arrancar con `bit240` (235 GB) y subir a `bit322` (310 GB) o `bit387` (368 GB) según la tolerancia a KL, sin volver a descargar pesos, porque todos los perfiles comparten ficheros.
- Agentes con tool calling en producción: el modelo conserva la plantilla de chat y el formato de herramientas del base, y el autor valida la cuantización sobre sesiones de agente con salida de herramientas, lo que respalda pipelines de agentes multi-paso.
- Procesamiento de documentos técnicos largos: la evaluación incluye documentos retenidos con base64, hashes e identificadores, adecuado para extracción y verificación sobre logs, artefactos y registros.
- Investigación en cuantización: el repositorio publica manifiestos, hashes y curvas KL, lo que permite reproducir comparativas entre anchos y validar kernels contra pesos de referencia.
- Servicio de inferencia en Metal: mediante MLXLR8 se puede servir en equipos Apple con memoria unificada, útil para prototipado y demos sin hardware NVIDIA.
- Fine-tuning o destilación sobre el base: al mantener tokenizer, config y plantilla del modelo original, los artefactos de entrenamiento del base son reutilizables, aunque la cuantización en sí no está pensada para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas KL frente a BF16 por perfil, medidas sobre texto generado por el modelo, texto retenido en todas las posiciones y wikitext:

| Perfil | Bits/peso enrutado | Tamano | KL texto del modelo (media/mediana) | KL texto retenido (media/mediana) | KL wikitext (media/mediana) |
|---|---|---|---|---|---|
| bit200 | 2,00 | 199 GB | 0,248 / 0,0440 | 0,267 / 0,0397 | 0,367 / 0,0728 |
| bit227 | 2,27 | 223 GB | 0,177 / 0,0304 | 0,236 / 0,0321 | 0,247 / 0,0427 |
| bit240 | 2,40 | 235 GB | 0,146 / 0,0244 | 0,218 / 0,0270 | 0,199 / 0,0327 |
| bit262 | 2,62 | 255 GB | 0,107 / 0,0163 | 0,190 / 0,0192 | 0,147 / 0,0221 |
| bit271 | 2,71 | 263 GB | 0,095 / 0,0142 | 0,175 / 0,0166 | 0,133 / 0,0196 |
| bit280 | 2,80 | 271 GB | 0,086 / 0,0125 | 0,166 / 0,0147 | 0,121 / 0,0175 |
| bit300 | 3,00 | 290 GB | 0,071 / 0,0106 | 0,156 / 0,0131 | 0,098 / 0,0139 |
| bit322 | 3,22 | 310 GB | 0,058 / 0,0088 | 0,149 / 0,0118 | 0,076 / 0,0105 |
| bit340 | 3,40 | 326 GB | 0,050 / 0,0076 | 0,141 / 0,0105 | 0,065 / 0,0089 |
| bit387 | 3,87 | 368 GB | 0,039 / 0,0058 | 0,125 / 0,0079 | 0,051 / 0,0068 |
| bit400 | 4,00 | 380 GB | 0,038 / 0,0057 | 0,124 / 0,0079 | 0,050 / 0,0067 |

El autor advierte que estas cifras solo son comparables con cuantizaciones medidas en su mismo test; en el panel de cuatro ventanas habitual, `bit325` obtiene 0,025 de media.

## Requisitos de hardware

- Memoria: el perfil más pequeño ocupa 199 GB y el mayor 380 GB, contando expertos y 12,5 GB de pesos densos y vocabulario. Por caja en TP=4 el reparto va de 47 GB (`bit200`) a 92 GB (`bit400`); en TP=3, de 62 GB a 122 GB.
- GPU objetivo: NVIDIA GB10 en DGX Spark, con tensor-parallel de 3 a 6 máquinas según el motor gr8. No se documenta soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU consumer individual; el modelo requiere memoria unificada de clase GB10 o agregación multi-dispositivo.
- Despliegue: kindlingai/gr8 (motor exlr8-nativo, TP=3 y 4), loader de referencia de kindlingai/exlr8, ashhart/TensorFold y GordoAR/MLXLR8 para Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3 exlr8 (este) | 744B MoE, 2,00-4,00 bits/peso enrutado | no disponible | exlr8 v2 safetensors | other (glm-5.3) | Hugging Face y ModelScope |
| zai-org/GLM-5.3-BF16 | 744B MoE, BF16 | no disponible | safetensors BF16 | glm-5.3 | Hugging Face |
| Otras cuantizaciones de GLM-5.3 | 744B MoE | no disponible | no disponible | glm-5.3 | no disponible |

No se dispone de datos de rendimiento de benchmarks para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: incluso `bit400` presenta KL media de 0,038 sobre texto del modelo frente a BF16; los perfiles bajos (`bit200`) llegan a 0,248.
- El repositorio pesa 1,67 TB porque incluye todas las anchuras; el almacenamiento necesario es muy superior al del perfil elegido.
- Requiere loaders específicos con redondeo E4M3 y soporte de slices de índice; no es compatible con stacks estándar como vLLM o llama.cpp sin trabajo adicional.
- La licencia es "other" con nombre glm-5.3: es imprescindible revisar LICENSE antes de uso comercial; las condiciones exactas no se detallan en la información disponible.
- No hay datos publicados sobre sesgos, idiomas soportados, contexto máximo ni tasas de alucinación.
- El soporte de hardware está acotado a GB10 y Metal vía MLXLR8; no se documenta funcionamiento en GPUs de centro de datos convencionales.
- Las métricas KL del autor no son comparables con las de otras model cards que usan paneles más cortos.
- El modelo base es de octubre de 2026 y la cuantización se actualizó en diciembre de 2026 (versión 0.7); conviene fijar el weight set ID al desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Espejo en ModelScope: https://www.modelscope.ai/models/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Repositorio del formato y loader de referencia: https://github.com/kindlingai/exlr8
- Motor exlr8-nativo gr8: https://github.com/kindlingai/gr8
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Motor MLXLR8 para Metal: https://github.com/GordoAR/MLXLR8
