# bluesky6486/eqc-dflash-drafter-gptq-w4a16

## Resumen

EQC-DFlash-Drafter-GPTQ-W4A16 es una cuantización GPTQ de 4 bits (W4A16, group_size=128) del modelo borrador (drafter) z-lab/Qwen3.5-4B-DFlash, un modelo auxiliar de decodificación especulativa construido sobre la familia Qwen3. Lo publica el usuario bluesky6486 y su interés radica en que aplica compresión de pesos a un componente que el equipo ganador del AdaptFM Efficient Qwen Challenge (ICML'26) no cuantizó, reduciendo el coste de cómputo del forward pass del drafter.

El checkpoint contiene 634.425.856 parámetros en safetensors (0,3 GB de repositorio), lo que corresponde a la cabeza borradora y no al modelo objetivo de 4B completo. La particularidad técnica es que el drafter no consume IDs de token, sino estados ocultos del modelo objetivo más un embedding de ruido, de modo que las herramientas estándar de calibración GPTQ no funcionan directamente y fue necesario adaptar el pipeline.

La relevancia práctica es acotada pero clara: se trata de una pieza de infraestructura de inferencia para acelerar serving con decodificación especulativa, no de un modelo de propósito general. Su licencia Apache-2.0 y el formato compressed-tensors facilitan su integración en stacks de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter de decodificacion especulativa sobre Qwen3.5-4B) |
| Parametros totales | 634.425.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16, group_size=128 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), custom_code |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa asociado a z-lab/Qwen3.5-4B-DFlash, la pieza que propone tokens candidatos que el modelo objetivo verifica en paralelo. Su entrada no es la secuencia de IDs de token habitual, sino los estados ocultos del modelo objetivo combinados con un embedding de ruido, una interfaz no estándar que obliga a adaptar las herramientas de calibración.

La cuantización se realizó con la herramienta del equipo tercer clasificado (nota-github/adaptfm-quant-dflash, Apache-2.0). La calibración se generó de forma independiente: 360 prompts de nvidia/Nemotron-Post-Training-Dataset-v2 se enviaron al servidor del equipo ganador para obtener respuestas reales y se muestrearon 16 puntos de calibración por conversación. No se dispone de datos sobre el entrenamiento original del drafter (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de tokens candidatos para decodificación especulativa; no está pensado para generar texto de forma autónoma.
- Aceleración de inferencia del modelo objetivo Qwen3.5-4B en despliegues de serving.
- Consumo de estados ocultos del modelo objetivo más embedding de ruido como entrada.
- Integración con stacks basados en compressed-tensors y custom_code.
- No dispone de tool calling, agentes, visión, audio ni capacidades multilingües documentadas por sí mismo.
- No se documenta modo thinking ni etiquetas think propias.

## Casos de uso

- Serving de alta concurrencia con Qwen3.5-4B: el drafter cuantizado reduce el coste del forward pass del borrador, lo que se traduce en menor tiempo de decode por ronda cuando se combina con el modelo objetivo en un pipeline de decodificación especulativa.
- Optimización de latencia en entornos con GPU limitada: al ocupar 0,3 GB en W4A16, deja más VRAM libre para el modelo objetivo y el KV cache.
- Evaluación de técnicas de cuantización sobre componentes no estándar: sirve como referencia para investigar calibración GPTQ cuando la entrada del modelo no son IDs de token.
- Reproducción de resultados del AdaptFM Efficient Qwen Challenge: permite replicar la solución ganadora incorporando además la compresión del drafter.
- Integración en pipelines de vLLM con soporte compressed-tensors para reducir el coste computacional del componente especulativo.
- Benchmarking de decodificación especulativa: útil para medir el impacto de cuantizar el drafter frente a mantenerlo en precisión completa, usando la métrica de tiempo de decode por ronda.

## Benchmarks y rendimiento

| Metrica | Antes | Despues | Variacion |
|---|---|---|---|
| Tiempo de decode por ronda (nsys, forward del drafter) | 3306,63 us | 1929,92 us | -41,63% |

Medición realizada con temporización de kernels en nsys sobre el forward pass del drafter únicamente, manteniendo fijo el resto del stack de serving. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,3 GB en W4A16, más overhead de activaciones y KV cache del modelo objetivo.
- El modelo objetivo Qwen3.5-4B requiere VRAM adicional según su propia cuantización; no disponible en la información proporcionada.
- GPU recomendadas: no disponible de forma específica; por tamaño, cabe en GPUs de consumo como RTX 4090, aunque el requisito real lo marca el modelo objetivo.
- Opciones de despliegue: stacks compatibles con compressed-tensors y custom_code (por ejemplo vLLM); no se documentan otras.
- Latencia y throughput: la única cifra publicada es la reducción del 41,63% en el tiempo de decode por ronda del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| bluesky6486/eqc-dflash-drafter-gptq-w4a16 | 634 M | GPTQ W4A16 | no disponible | Apache-2.0 | Drafter cuantizado, -41,63% tiempo decode |
| z-lab/Qwen3.5-4B-DFlash | no disponible | sin cuantizar | no disponible | Apache-2.0 | Drafter original, base de este checkpoint |
| Modelo objetivo Qwen3.5-4B | 4 B (aproximado) | variable | no disponible | no disponible | Modelo verificado en el pipeline |

No se dispone de datos de rendimiento comparativo entre el drafter cuantizado y el original más allá de la métrica de tiempo de decode indicada.

## Limitaciones y advertencias

- Es un componente auxiliar de inferencia, no un modelo de chat o generación autónoma; usarlo fuera de un pipeline de decodificación especulativa carece de sentido.
- La cuantización a 4 bits puede degradar la tasa de aceptación de tokens del drafter; no se publican métricas de calidad tras la compresión.
- Requiere el modelo objetivo y su configuración de serving para funcionar; no es autónomo.
- Depende de custom_code y compressed-tensors, lo que limita su portabilidad a frameworks que no soporten estos formatos.
- Sin datos publicados sobre sesgos, alucinación o cobertura idiomática del drafter.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias del modelo base y del modelo objetivo en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/bluesky6486/eqc-dflash-drafter-gptq-w4a16
- Modelo base: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Solución ganadora del reto: https://github.com/sai-samarth/qwen35-4b-fast-inference
- Herramienta de cuantización: https://github.com/nota-github/adaptfm-quant-dflash
- Write-up completo: https://github.com/bluesky0418/eqc-optimization
