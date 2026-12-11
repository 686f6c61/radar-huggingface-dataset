# Banaxi-Tech/LFM3-1.7B-Klein

## Resumen

LFM3-1.7B-Klein es un modelo de lenguaje conversacional de 1.728 millones de parametros (aproximadamente 1,7 mil millones) derivado del modelo base LiquidAI/LFM3-1.7B mediante un proceso de destilacion y entrenamiento con cuantizacion ternaria (quantization-aware training). Lo desarrolla el usuario Banaxi-Tech y se distribuye en Hugging Face bajo acceso restringido. El modelo parte de la familia LFM3 de Liquid AI, conocida por su arquitectura compacta y eficiente para despliegue en entornos con recursos limitados.

La propuesta central del modelo es ofrecer pesos preparados para cuantizacion agresiva de tipo ternario (esquema q2_0 en formato GGUF), lo que permite reducir drasticamente el espacio ocupado en disco y memoria durante la inferencia a costa de cierta perdida de precision. El repositorio incluye tanto pesos en safetensors como en GGUF, y el entrenamiento se ha realizado sobre subconjuntos de datos de la familia UltraData (SFT, agentes, codigo, matematicas y web filtrada).

Es relevante ahora porque representa un ejemplo de la tendencia a producir variantes de modelos pequenos optimizadas para inferencia en hardware de consumo, combinando destilacion con cuantizacion consciente del entrenamiento. No obstante, la informacion publica disponible es muy escasa: no hay model card detallada, benchmarks ni idiomas declarados, y el acceso esta restringido, lo que limita su evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B); detalles no disponibles |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria (q2_0), GGUF; safetensors en precision original no especificada |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors, GGUF |
| Tamano del repo | 162,0 GB |
| Modelo base | LiquidAI/LFM3-1.7B |
| Datasets de entrenamiento | openbmb/UltraData-SFT-2605, UltraData-SFT-Agent-2609, Ultra-FineWeb, UltraData-Code, UltraData-Math |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,7 mil millones de parametros. La ficha no documenta la arquitectura interna exacta del modelo base (numero de capas, dimensiones, atencion, etc.), por lo que esos datos deben consultarse en la model card de LiquidAI. La innovacion declarada en las etiquetas es el uso de quantization-aware training con cuantizacion ternaria y un proceso de destilacion, lo que sugiere que los pesos se han entrenado teniendo en cuenta la representacion de baja precision para mitigar la degradacion tipica de la cuantizacion extrema.

El entrenamiento utiliza datos de la familia UltraData de OpenBMB: UltraData-SFT-2605 y UltraData-SFT-Agent-2609 para el ajuste supervisado y el comportamiento agente, Ultra-FineWeb para datos web filtrados, y UltraData-Code y UltraData-Math para dominios de codigo y matematicas. No se especifican el numero de tokens, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Razonamiento y ajuste supervisado sobre datos SFT de proposito general.
- Comportamiento orientado a agentes y tool calling, segun el dataset UltraData-SFT-Agent-2609.
- Generacion de codigo, por el uso de UltraData-Code.
- Razonamiento matematico, por el uso de UltraData-Math.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente conversacional en local: el tamano de 1,7 mil millones de parametros permite ejecutar el modelo en equipos de consumo, ideal para prototipos de chat privados sin dependencia de la nube.
- Despliegue en dispositivos con memoria limitada: la variante ternaria GGUF reduce el espacio en disco y la memoria, lo que facilita su uso en portatiles o mini-PC con GPU integrada.
- Generacion de codigo en entornos de desarrollo: el entrenamiento sobre UltraData-Code lo hace adecuado para autocompletado o explicacion de fragmentos en editores, siempre con validacion humana.
- Tareas de agentes sencillas: el ajuste sobre datos de agentes permite construir flujos de llamada a herramientas en pipelines ligeros, como consultas a APIs internas.
- Razonamiento matematico basico: util para tutoria o resolucion de problemas elementales en aplicaciones educativas, con verificacion posterior.
- Experimentacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion ternaria en modelos pequenos y comparar con el modelo base.
- Filtrado y resumen de texto web: el entrenamiento con Ultra-FineWeb permite tareas de resumen o clasificacion sobre contenido textual de dominio general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 1,7 mil millones de parametros en fp16 requiere alrededor de 3,5 GB de VRAM; en cuantizacion ternaria (q2_0) el peso de los parametros se reduce a aproximadamente 0,5-0,7 GB, aunque el consumo real depende del runtime y de la cache KV.
- GPU recomendadas: no disponibles en la informacion. Por tamano, cabria en GPU de consumo como RTX 3060, RTX 4060 o superiores; para el modelo base en precision completa se recomienda al menos 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPU con 4 GB o mas en la variante ternaria.
- Opciones de despliegue: llama.cpp u Ollama para los pesos GGUF; vLLM o TGI podrian requerir adaptaciones por el codigo personalizado (custom_code) y el esquema ternario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Klein | 1,73 B | no disponible | other (restringida) | Hugging Face, gated |
| LiquidAI/LFM3-1.7B | ~1,7 B | no disponible en esta ficha | segun model card de LiquidAI | Hugging Face |
| Otros modelos de ~1,5-2 B (p. ej. Qwen2.5-1.5B, Llama 3.2-1B) | 1-2 B | 32K-128K segun modelo | Apache 2.0 / Llama | Hugging Face |

No se dispone de datos de rendimiento comparativo para LFM3-1.7B-Klein; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso y redistribucion.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial no esta garantizado y debe revisarse el acuerdo de acceso.
- Cuantizacion ternaria: la precision reducida puede degradar el rendimiento en tareas que requieren matices finos, especialmente en matematicas y codigo.
- Riesgo de alucinacion: inherente a los modelos de este tamano, agravado por la cuantizacion agresiva.
- Idiomas no declarados: no hay garantia de soporte multilingue; probablemente este optimizado para ingles.
- Contexto no documentado: se desconoce la ventana maxima, lo que dificulta planificar conversaciones largas.
- Falta de benchmarks: no hay evidencia publica de calidad, por lo que no se recomienda para produccion sin evaluacion previa.
- Codigo personalizado (custom_code): puede requerir confiar en codigo remoto al cargar el modelo, con el riesgo de seguridad asociado.
- Sesgos: no documentados; al entrenarse con datos web filtrados, puede heredar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/Banaxi-Tech/LFM3-1.7B-Klein
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset UltraData-SFT-Agent-2609: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
