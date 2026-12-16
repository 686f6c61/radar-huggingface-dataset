# liruilong/deepseek-v4-flash-0731-w8a8-ascend910b2

## Resumen

DeepSeek-V4-Flash-0731-W8A8-Ascend910B2 es una conversión comunitaria del modelo DeepSeek-V4-Flash-0731 (base de DeepSeek) a cuantización W8A8 dinámica para aceleradores Ascend 910B2 de Huawei, publicada por el usuario liruilong. El punto de partida es una versión "abliterated" (sin mecanismos de rechazo) creada por Bahushruth mediante edición ARA (Arbitrary-Rank Ablation) sobre las capas 17-36 del modelo original, que después se de-cuantizó tensor a tensor y se re-cuantizó a INT8 simétrico por canal de salida.

El modelo es un transformer MoE de 43 capas con 256 expertos enrutados (6 activos por token) más un experto compartido, MTP (multi-token prediction) y una ventana de contexto nativa de 1.048.576 tokens. Con 284B parámetros totales y 13B activos, está pensado para despliegue en clústeres de 8 NPU Ascend 910B2 con vLLM-Ascend, no para hardware de consumo. Su relevancia radica en ser una de las pocas conversiones W8A8 documentadas y verificadas para el stack Ascend, con informes de validación estructural completos y comandos de despliegue reproducibles.

Advertencia importante: no es una cuantización oficial de DeepSeek ni sigue su flujo de cuantización, y el modelo base ha sido modificado para eliminar rechazos, lo que afecta a su comportamiento en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV4ForCausalLM (transformer MoE con MTP), 43 capas, hidden 4096 |
| Parametros totales | 284B (según model card del upstream) |
| Parametros activos | 13B (6 de 256 expertos enrutados + 1 shared expert por token) |
| Longitud de contexto | 1.048.576 nativo; 786.432 en configuración de producción Ascend |
| Tipos de cuantizacion | W8A8 dynamic (INT8 weight + F32 scale/offset), más tensores FLOAT retenidos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | 79 safetensors (~291,84 GiB), índice y descripción Ascend JSON |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepseekV4ForCausalLM: 43 capas transformer con atención y un bloque MoE de 256 expertos enrutados (top-6 por token) más un experto compartido, con hidden size de 4096 y cabeza MTP para predicción multi-token. El modelo base DeepSeek-V4-Flash-0731 se distribuye originalmente en FP8 E4M3 para tensores densos y FP4 E2M1 empaquetado para expertos, con escalas de bloque E8M0.

Sobre esa base, Bahushruth aplicó una edición ARA (Arbitrary-Rank Ablation) que modifica las proyecciones `o_b_proj` de atención y los `down_proj` del experto compartido y de los top-8 expertos enrutados en las capas 17-36, con el objetivo de eliminar los mecanismos de rechazo del modelo. Posteriormente, liruilong convirtió esos pesos a W8A8 dinámico para Ascend: de-cuantización tensor a tensor seguida de cuantización INT8 simétrica por canal de salida, generando el trío `weight / weight_scale / weight_offset`. La conversión no aplica QuaRot, Flex Smooth Quant ni calibración, por lo que no es equivalente a una cuantización oficial. Se conserva la estructura MTP y se incluyen informes de validación (estructura completa más muestreo de 120 tensores) y métricas de conversión.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto muy larga (hasta 786.432 tokens en producción).
- Razonamiento y modo de pensamiento: el despliegue incluye `--reasoning-parser deepseek_v4`, lo que indica soporte de etiquetas think para cadenas de razonamiento.
- Tool calling y function calling: soportado mediante `--tool-call-parser deepseek_v4` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y uso como agente, facilitado por el contexto largo y el soporte de herramientas.
- Decodificación especulativa DSpark con 7 tokens especulativos, integrada en el despliegue.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado en el repositorio).
- Comportamiento sin rechazos (abliterated): el modelo ha sido editado para reducir negativas ante solicitudes, lo que amplía el rango de respuestas pero conlleva riesgos de seguridad.

## Casos de uso

- Atención al cliente automatizada de largo recorrido: con 786.432 tokens de contexto en producción, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar.
- Análisis de repositorios y documentos extensos: la ventana de contexto permite ingerir codebases completos o contratos legales largos y hacer preguntas sobre ellos en una sola pasada.
- Agentes con tool calling: la combinación de parser de herramientas, modo de razonamiento y contexto largo lo hace adecuado para pipelines de agentes que encadenan búsquedas, ejecuciones de código y síntesis de resultados.
- Generación de código en entornos con hardware Ascend: al estar cuantizado y validado para vLLM-Ascend, encaja en despliegues on-premise sobre NPU donde no se puede usar GPU NVIDIA.
- Investigación sobre seguridad y alineación: la versión abliterated es útil para estudiar el efecto de la edición ARA en las capas 17-36 sobre el comportamiento de rechazo, comparando con el modelo base.
- Evaluación de cuantización W8A8 en Ascend: el repositorio incluye informes de validación, métricas de conversión y hashes, lo que permite reproducir y auditar el proceso de cuantización en clústeres 910B2.
- Procesamiento de documentos largos con decodificación especulativa: DSpark con 7 tokens especulativos reduce la latencia en generaciones largas, útil en resúmenes y extracción de información sobre entradas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados son de despliegue: una solicitud de 126.131 tokens procesada con éxito y validación con 8 peticiones concurrentes sobre 8× Ascend 910B2, con `--max-num-batched-tokens 8192`, `--max-num-seqs 32` y `--gpu-memory-utilization 0.9`. No se reportan latencias ni throughput en tokens por segundo.

## Requisitos de hardware

- VRAM/HBM estimada: el repositorio pesa aproximadamente 291,84 GiB en 79 safetensors; en el despliegue verificado se reparte entre 8 NPU Ascend 910B2 de 64 GB HBM cada una (512 GB totales), con TP8 y expert parallelism.
- GPU/NPU recomendadas: 8× Ascend 910B2 (verificado); 8× Ascend 910B3 requiere revalidación según el autor.
- Hardware de consumo: no cabe en GPU consumer; los 284B parámetros totales y el formato W8A8 Ascend lo excluyen de RTX 4090 o similares.
- Opciones de despliegue: vLLM-Ascend v0.32.0rc1 con CANN 9.2.1, imagen `quay.nju.edu.cn/ascend/vllm-ascend:v0.32.0rc1`; comandos de arranque, unidad systemd y endpoint OpenAI-compatible incluidos en la model card. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se confirma que una petición de 126.131 tokens y 8 concurrentes pasan la validación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 (base oficial) | 284B totales / 13B activos | 1.048.576 | FP8 + FP4 nativo | no disponible en esta ficha | Hugging Face (deepseek-ai) |
| Bahushruth/DeepSeek-V4-Flash-0731-abliterated (ARA) | 284B / 13B activos | 1.048.576 | FP8/FP4 nativo | no disponible en esta ficha | Hugging Face |
| Este modelo (W8A8 Ascend910B2) | 284B / 13B activos | 1.048.576 nativo, 786.432 en producción | W8A8 dynamic INT8 | MIT | Hugging Face y ModelScope |

La diferencia clave frente al base oficial es el formato: este repositorio está cuantizado a W8A8 para Ascend y editado para eliminar rechazos, mientras que el base mantiene FP8/FP4 nativo y el comportamiento original. Frente a la versión ARA de Bahushruth, este modelo es una conversión de cuantización de esos mismos pesos, no una versión distinta del modelo. Existe además una v2 de 78 shards derivada de una ARA de cebeuq, que no es la misma fuente de pesos.

## Limitaciones y advertencias

- No es una cuantización oficial de DeepSeek ni sigue su flujo; el autor indica explícitamente que no puede declararse equivalente a un W8A8 oficial.
- El modelo ha sido abliterated (editado para reducir rechazos en capas 17-36), lo que puede producir respuestas inapropiadas o inseguras y complica su uso en producción sin filtros adicionales.
- La conversión no aplica QuaRot, Flex Smooth Quant ni calibración, por lo que puede haber degradación de calidad frente al modelo original; no se aportan benchmarks que la cuantifiquen.
- El repositorio no incluye chat template estándar de Hugging Face; la codificación de diálogo y de tool calling debe hacerse con `encoding/encoding_dsv4.py` y no concatenando tokens especiales a mano.
- El despliegue está atado a vLLM-Ascend v0.32.0rc1 y CANN 9.2.1; otras versiones pueden no funcionar.
- La ventana de contexto en producción se limita a 786.432 tokens, por debajo del máximo nativo de 1.048.576.
- Los idiomas soportados no están declarados, por lo que no hay garantía documentada de cobertura multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.
- El tamaño del repo en la ficha de Hugging Face aparece como 0.0 GB, lo que no refleja los ~291,84 GiB reales de los shards; conviene verificar los hashes antes de descargar.
- Existe riesgo de confusión con la v2 de 78 shards (ARA de cebeuq): no son los mismos pesos ni el mismo empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/liruilong/deepseek-v4-flash-0731-w8a8-ascend910b2
- ModelScope: https://modelscope.cn/models/liruilongs/deepseek-v4-flash-0731-w8a8-ascend910b2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Upstream abliterated (ARA): https://huggingface.co/Bahushruth/DeepSeek-V4-Flash-0731-abliterated
- Imagen de contenedor: quay.nju.edu.cn/ascend/vllm-ascend:v0.32.0rc1
