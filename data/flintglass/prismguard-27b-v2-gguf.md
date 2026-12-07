# flintglass/PrismGuard-27B-v2-GGUF

## Resumen

PrismGuard-27B-v2-GGUF es la versión cuantizada en formato GGUF del modelo PrismGuard-27B-v2, desarrollado por Flintglass Labs. Se trata de un modelo especializado en seguridad, concebido como firewall empresarial contra ataques de prompt injection y secuestro de agentes (agent hijacking). No es un modelo de propósito general, sino un clasificador-generador entrenado para inspeccionar entradas y determinar si contienen intentos de manipulación maliciosa, devolviendo respuestas estructuradas en JSON.

El modelo parte de una base Qwen/Qwen3.8-27B, según la model card, y cuenta con 26.895.998.464 parámetros totales (aproximadamente 26,9 mil millones). La versión GGUF está pensada para despliegue local con llama.cpp y Ollama, con cuantizaciones Q4_K_M (16 GB) y Q5_K_M (19 GB), lo que permite ejecutarlo en GPUs de consumo con 24-32 GB de VRAM o en Apple Silicon con memoria unificada.

La relevancia actual radica en su enfoque específico: la model card declara un F1 del 99,90% (1.023/1.024), una precisión contrafactual por pares del 99,80% (511/512 pares, +8,98 puntos sobre el modelo base), una tasa de falsos positivos en casos benignos duros del 0,00% literal (0/512) y un 100,0% de JSON válido, con una inferencia un 28% más rápida. Estos datos provienen exclusivamente de la información publicada por el autor y no se han verificado de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B, según la model card) |
| Parámetros totales | 26.895.998.464 (~26,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de llama-server con --ctx-size 16384; no se declara un máximo oficial) |
| Tipos de cuantización | Q4_K_M (16 GB), Q5_K_M (19 GB); el modelo base en BF16 también está disponible |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (versión cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible indica que PrismGuard-27B-v2 se construye sobre Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27 mil millones de parámetros. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas propias más allá de la adaptación del modelo base a la tarea de seguridad.

Lo que sí se documenta es el objetivo de entrenamiento: la detección de prompt injection y agent hijacking, con evaluación mediante pares contrafactuales (counterfactual pairwise accuracy) y una métrica de falsos positivos sobre casos benignos duros (hard-benign). El modelo devuelve salidas en JSON válido, lo que sugiere un ajuste orientado a la generación estructurada. Los detalles completos de evaluación y el código en transformers se remiten al repositorio del modelo base.

## Capacidades

- Clasificación y detección de prompt injection en entradas de texto.
- Detección de intentos de secuestro de agentes (agent hijacking) en flujos multi-turno.
- Generación de salidas en formato JSON válido (100,0% según el autor), apta para integración en pipelines automatizados.
- Evaluación de casos benignos duros con tasa de falsos positivos declarada del 0,00% (0/512).
- Soporte multilingüe declarado (etiqueta "multilingual", con inglés como idioma principal).
- Orientado a despliegue como firewall o guardrail en arquitecturas RAG y agentes.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Firewall de prompt injection en APIs de LLM: el modelo se interpone entre el usuario y el modelo principal, inspeccionando cada entrada y devolviendo un JSON con la clasificación de riesgo antes de permitir la inferencia.
- Protección de pipelines RAG: al recibir documentos recuperados que pueden contener instrucciones maliciosas inyectadas, PrismGuard evalúa el contenido recuperado y bloquea inyecciones indirectas antes de que lleguen al modelo generador.
- Seguridad en agentes autónomos multi-turno: se usa como guardrail en cada paso de un agente para detectar intentos de secuestro que redirijan las herramientas o el objetivo del agente.
- Moderación de entradas en atención al cliente automatizada: filtra mensajes de usuarios que intentan manipular el sistema antes de que el modelo conversacional los procese, con bajo riesgo de bloquear consultas legítimas gracias a su tasa declarada de falsos positivos.
- Cumplimiento y auditoría: registro de clasificaciones JSON para trazar intentos de ataque y alimentar sistemas de monitorización y alerta en producción.
- Despliegue en edge o entornos con recursos limitados: la cuantización Q4_K_M (16 GB) permite ejecutar el guardrail en una única GPU de consumo o en Apple Silicon, sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

Los datos disponibles provienen únicamente de la model card del autor y no han sido verificados de forma independiente.

| Métrica | Resultado declarado |
|---|---|
| F1 | 99,90% (1.023/1.024) |
| Precisión contrafactual por pares | 99,80% (511/512 pares; +8,98 puntos sobre el modelo base) |
| Tasa de falsos positivos en casos benignos duros | 0,00% (0/512) |
| Validez de JSON | 100,0% |
| Velocidad de inferencia | -28% de tiempo (28% más rápida) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB para Q4_K_M, 19 GB para Q5_K_M; el modelo base en BF16 requeriría aproximadamente 54 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para las cuantizaciones; también válido en GPUs con 24-32 GB de VRAM.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 24 GB (RTX 3090, RTX 4090) y en Apple Silicon con memoria unificada de 24-32 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama; el ejemplo de la model card usa `--ctx-size 16384 --jinja`.
- Latencia y throughput: no se proporcionan cifras absolutas; solo se declara una mejora relativa del 28% en velocidad de inferencia frente a la referencia del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (guardrails o clasificadores de prompt injection) en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia estructural, el modelo se basa en Qwen/Qwen3.8-27B, pero no se aportan métricas de ese modelo base en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| PrismGuard-27B-v2-GGUF | ~26,9 mil millones | 16.384 (uso documentado) | Apache-2.0 | Guardrail de prompt injection |
| Qwen/Qwen3.8-27B (base) | ~27 mil millones (según model card) | no disponible | no disponible | Propósito general |
| Alternativas de guardrail | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados declarados (F1 99,90%, 0,00% de falsos positivos) proceden exclusivamente del autor y no se han verificado de forma independiente; deben tratarse con cautela en decisiones de producción.
- No se documentan sesgos conocidos, pero al ser un modelo multilingüe con inglés como idioma principal, el rendimiento en otras lenguas puede ser inferior.
- Riesgo de alucinación en la clasificación: aunque la salida sea JSON válido, la decisión de bloquear o permitir puede ser errónea en casos límite no representados en el conjunto de evaluación.
- El contexto documentado para despliegue es de 16.384 tokens; entradas más largas pueden requerir configuración adicional y no se garantiza su comportamiento.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos del modelo base Qwen subyacente.
- No se detallan los datos de entrenamiento, lo que dificulta evaluar la cobertura frente a ataques novedosos o específicos de dominio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismGuard-27B-v2-GGUF
- Modelo base (BF16, benchmarks y código transformers): https://huggingface.co/flintglass/PrismGuard-27B-v2
- Colección de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
