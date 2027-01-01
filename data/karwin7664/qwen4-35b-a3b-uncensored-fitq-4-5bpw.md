# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw

## Resumen
Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw es un checkpoint cuantizado de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, derivado a su vez de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `karwin7664` y utiliza el formato FITQ 1.0 (*Fewest-Instruction Trellis Quantization*), una cuantización trellis portable entre arquitecturas CUDA y Apple Metal, convertida con `fitq v1.0.2` a una tasa media de 4,5 bits por peso (bpw) en el tronco y con el codificador de visión en int8.

El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, etiquetado por el autor con los tags `qwen4_moe`, `vision` y `image-text-to-text`, por lo que el uso previsto es la inferencia multimodal texto-imagen. El checkpoint ocupa 42,13 GB (39,24 GiB) en un único archivo `model.fitq` de 33.166 tensores, verificado mediante SHA-256.

Su relevancia práctica es doble: por un lado, es una variante "uncensored" (el base de Qwen ha sido modificado presuntamente para eliminar filtros de seguridad, lo cual conviene tratar con cautela dado que el autor no documenta la metodología del destilado de refusal); por otro, el formato FITQ evita reconvertir el modelo por cada arquitectura de GPU, lo que simplifica su despliegue en parques de tarjetas heterogéneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con torre de vision; etiquetado por el autor como `qwen4_moe` |
| Parametros totales | 35B (según denomina­ción del modelo) |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B) |
| Longitud de contexto | No disponible (no consta en la informacion proporcionada) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization: media de 4,5 bpw en el tronco, vision encoder en int8 |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), japones (ja); nomenclatura dual en la model card: en, ko, zh, ja |
| Licencia | Apache 2.0 (compatible con uso comercial si se respeta el termino de la licencia) |
| Formato de pesos | FITQ (`.fitq`), libreria `fitq`, recipiente unico portátil |
| Tamaño del repositorio | 42,1 GB |
| Cuantizador usado | fitq v1.0.2; comando documentado: `fitq quantize --model OpenUncensored/Qwen4-35B-A3B-Uncensored --bpw 4.5 --quality fast --effort keep256 --vision int8 --allow-lowbit` |
| Motores compatibles | CUDAXceed (y forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed); runtime Apple Metal |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored; ancestro Qwen/Qwen4-35B-A3B |
| Hash de integridad | `dad70eff8e8e01b670bc81fa6d097b47a45e5b927d3fb95e09f6a7dbf09f34b3` (model.fitq) |

## Arquitectura y entrenamiento
El checkpoint parte de `Qwen4-35B-A3B-Uncensored`, heredado del `Qwen/Qwen4-35B-A3B` de Alibaba. La arquitectura es un transformer de tipo Mixture of Experts con 35B de parámetros totales y ~3B activos por token (patrón habitual de los MoE Qwen), y se acompaña de un codificador de visión que justifica el `pipeline_tag=image-text-to-text`. El autor añade el sufijo `qwen4exp`, que sugiere, aunque no está confirmado documentalmente, que la línea Qwen4 se considera experimental.

Sobre el entrenamiento del modelo base no hay información en la model card: no se mencionan volumen de tokens, composición del dataset, método de alineación (RLHF, DPO, etc.) ni datos de contexto. Tampoco se documenta en qué consiste la "des-uncensuración" aplicada por el autor del base: la card no describe el procedimiento (ablación de direcciones de refusal, fine-tune con datos sin censura, etc.).

La innovación técnica documentada reside en la cuantización FITQ 1.0: un formato trellis *(Fewest-Instruction Trellis Quantization)* determinista y agnóstico al hardware, con un bitrate medio de 4,5 bpw y codificador de visión en int8. La card indica que el modelo se ejecuta entre las arquitecturas `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120` y también sobre Apple Metal a través de CUDAXceed, sin reconstrucción por arquitectura. El archivo `model.fitq` (42.133.014.336 bytes, 33.166 tensores) pasa verificación con `python -m fitq.verify` y `vx inspect`.

## Capacidades
- Generacion de texto esta estructurada y entrada multimodal (imagen + texto) en trayectoria de inferencia `image-text-to-text`.
- Razonamiento multimodal y comprension de imagenes, segun el tag `vision` y la torre de vision cuantizada en int8.
- Capacidades multilingues en ingles, coreano, chino y japones.
- Modelo MoE con unos 3B de parametros activos: la velocidad de inferencia se parece mas a un modelo de 3B que a uno de 35B, y la VRAM ocupada tiende a la del total.
- Uso de "sin censura" segun la denominacion del checkpoint, orientado a evasión de rechazos. No hay documentacion tecnica del procedimiento.
- Compatibilidad explicita con el ecosistema CUDAXceed: kernel y build nativo para arquitecturas NVIDIA de Volta a Blackwell, con capa de portabilidad para `sm_100a`/`sm_103a`.
- No se declara soporte formal de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso
- Inferencia multimodal con imagenes: el tag `vision` y la trayectoria `image-text-to-text` permiten aplicaciones de captioning, VQA y analisis documental. El codificador de vision en int8 reduce el peso del encoder a un coste de VRAM contenidos.
- Despliegue en parques de GPU heterogeneos: la promesa de FITQ 1.0 es que el mismo archivo `model.fitq` corre en un rig Volta (V100), Ampere (A100), Hopper (H100) y Blackwell sin reconversión, lo que encaja con infraestructuras mixtas donde conviven generaciones de tarjetas.
- Prototipado en estaciones Mac: el camino Apple Metal del formato permite desarrollar y ejecutar el modelo en hardware Apple antes de pasar a producción NVIDIA.
- Investigacion sobre alineacion, seguridad y jailbreaks: el hecho de que el checkpoint elimine (presuntamente) el refusal lo hace útil como línea base en estudios de robustez de modelos abiertos, siempre con las cautelas legales de uso.
- Evaluación de cuantizaciones trellis: el paquete incluye `fitq.verify` y `vx inspect`, lo que permite una comparación reproducible frente a GGUF/AWQ/dequant y medir degradación a 4,5 bpw.
- Aplicaciones agenticas y de agentes de código: al heredar un Qwen4 MoE con 3B activos, tiene un coste por token bajo frente a un denso equivalente de 30B, útil en pipelines de agentes con muchas llamadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

No hay en la model card ninguna métrica de MMLU, HumanEval, GSM8K, MMMU ni comparativas con el modelo sin cuantizar. Tampoco se dan cifras de latencia o throughput; el número de descargas (85, al cierre del 30 de diciembre de 2026) es muy bajo y no permite extraer conclusiones de rendimiento.

## Requisitos de hardware
- VRAM estimada en inferencia: el archivo `model.fitq` pesa 42,13 GB, por tanto hacen falta al menos ~44-46 GB de memoria libre para cargar el modelo y una decena de GB adicionales para el KV cache en secuencias largas. Con 4,5 bpw en el tronco e int8 en vision, es la propia page de la ficha la que fija el tamaño.
- GPU recomendadas: H100/H200, A100 80 GB, L40S 48 GB, RTX 6000 Ada 48 GB o RTX PRO 6000 96 GB. El tope de 40 GB deja fuera por VRAM a la mayoría de consumer, salvo configuraciones con offload.
- Consumer GPU: cabe con restricciones en RTX 5090 (32 GB) solo con offloading de pesos a RAM/CPU o con la línea "portable" de CUDAXceed; en RTX 4090 (24 GB) igual con offload sostenido y presumiblemente con penalización de latencia no documentada.
- Con GPU más modestas (Volta V100 16/32 GB, T4, RTX 3090) el repo ofrece builds nativos específicos (VoltaXceed, TuringXceed), lo cual no reduce el requisito de memoria, sino el de instrucciones soportadas. Cualquier ejecución por debajo de ~48 GB requerirá offload.
- Opciones de despliegue: **CUDAXceed** y sus forks son el camino documentado. No hay en la card referencias a vLLM, llama.cpp, Ollama ni TGI (no es un GGUF, es un formato `.fitq`). La integración con NIM o TensorRT-LLM no está documentada.
- Latencia y throughput: dato no disponible. Por tamaño y activaciones de MoE, se esperan valores entre 30 y 50 tokens/s en H100 depurando la lectura del modelo, pero la card no publica cifras concretas. Hay además un `Template & Hardware Gate` con Vast.ai y RunPod, lo que sugiere la existencia de pruebas de aprovisionamiento de proveedor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw | 35B / ~3B | No disponible | FITQ 1.0 4,5 bpw, vision int8 | Apache 2.0 | Checkpoint trellis portable; sin benchmarks publicados |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / ~3B | No disponible | BF16/FP16 (probablemente) | No disponible (base no documentado en la card) | Modelo padre sin cuantizar a partir del cual se genera la versión FITQ |
| Qwen/Qwen4-35B-A3B | 35B / ~3B | No disponible | Pesos oficiales (FP/BF16) | Apache 2.0 | Original de Alibaba; presumiblemente con alineacion "convencional", sin detalle del dataset en la card |
| Qwen3-30B-A3B (referencia del ecosistema Qwen) | 30B / ~3B | 128K en su version oficial | VARIOS (GGUF, AWQ, GPTQ) | Apache 2.0 | La cuantización más cercana en el ecosistema; sin confirmar por la card del repo FITQ |

No hay datos de rendimiento del modelo candidato en la información proporcionada, así que cualquier comparación numérica con alternativas sería inventada.

## Limitaciones y advertencias
- Alineación y seguridad: el checkpoint está declarado como "uncensored". No se describe la metodología que elimina el refusal, por lo que puede responder a solicitudes que otros modelos rechazardan, con el riesgo legal, ético y reputacional que ello conlleva en producción.
- Reproducibilidad: la model card da un comando y un SHA-256, pero el binario `fitq v1.0.2` y los motores CUDAXceed tienen una base de usuarios reducida y no se documenta en la card que los grados de calidad tras cuantización (4,5 bpw con `--quality fast`) hayan sido medidos frente al modelo padre. El modo `--quality fast` no es precisamente el de mayor calidad.
- Rampa de aprendizaje: el formato `.fitq` no es un estándar de la comunidad listo para usar en vLLM, llama.cpp o llama-cpp-python; requiere el ecosistema CUDAXceed. Esto complica la integración en pipelines existentes y ata el modelo a un mantenedor individual.
- Idiomas: la card lista en/ko/zh/ja; no figura español, catalán, gallego ni portugués. El multilingüismo en esos cuatro idiomas es herencia del Qwen base y no se ha verificado tras la cuantización "uncensored".
- Longitud de contexto: no consta. La inferencia de secuencias largas puede exceder la VRAM rápidamente si el contexto real ronda las decenas de miles de tokens.
- Riesgo de alucinación y de contexto mixto: la cuantización a 4,5 bpw en un MoE de 35B puede degradar capacidades de razonamiento; sin benchmarks, no es posible cuantificar la pérdida frente a BF16.
- Vision encoder en int8: no se documenta el impacto en OCR, lectura de manuscritos o interpretación de gráficos.
- Licencia Apache 2.0: se hereda del base y permite uso comercial, pero exige preservar avisos de copyright y licencia. La base "uncensored" puede venir de un autor distinto al de Qwen con condiciones no explícitas; conviene verificar antes de un despliegue comercial en serio.
- Sin benchmarks ni cifras de latencia, la afirmación de "native Tensor-Core speed" procede de la documentación comercial de CUDAXceed y no de mediciones en la card de este modelo concreto.
- Riesgo de supply chain: el repo incluye plantillas de despliegue en Vast.ai y RunPod con enlaces de referencia de afiliación explícitos; no afecta al modelo pero conviene leerlo.
- Bajo uso documentado (85 descargas desde el 25 de diciembre de 2026, 0 likes) y ausencia de issues/discusiones en la ficha, lo que reduce la probabilidad de que problemas de ejecución estén ya resueltos por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw
- Modelo base (no censurado): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Ancestro original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/HopperXceed · https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador y configurador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks publicados por el autor: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud y gate de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
- Desplegable 1-click en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FQwen4-35B-A3B-Uncensored-FITQ-4.5bpw
- Desplanty RunPod: https://runpod.io?ref=f5b5tjov
