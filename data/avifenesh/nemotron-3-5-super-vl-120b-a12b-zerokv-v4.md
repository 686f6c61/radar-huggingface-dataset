# Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-ZeroKV-v4

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-ZeroKV-v4 es un cabezal de borrador (draft head) de 92.394.496 parámetros entrenado por Avifenesh para acelerar la inferencia del modelo objetivo NVIDIA Nemotron-3.5-Super-VL-120B-A12B-BF16 mediante decodificación especulativa. No es un modelo generativo autónomo: se trata de un componente auxiliar que predice tokens candidatos que el modelo grande verifica, reduciendo la latencia de generación sin modificar los pesos del objetivo.

El componente se desarrolló en el marco de la competición White Circle Halo y se apoya en la técnica ZeroKV y en la arquitectura híbrida Nemotron-H del modelo base. El repositorio contiene únicamente el archivo `model.safetensors` con el cabezal (0,2 GB), pensado para servirse junto al objetivo BF16 con código de despliegue específico sobre vLLM.

Su relevancia radica en que demuestra que la técnica Tether transfiere a objetivos híbridos de mayor escala (120B con 12B activos) y reporta un rendimiento de 813,18 tok/s geométricos frente a 755,96 tok/s del MTP de la release y 590,17 tok/s en modo plano, sobre cuatro GPU RTX PRO 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de decodificacion especulativa sobre objetivo hibrido Nemotron-H (MoE) |
| Parametros totales | 92.394.496 (solo el cabezal de borrador) |
| Parametros activos | No disponible (el objetivo declara 12B activos; el cabezal no detalla activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 segun el modelo base) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El cabezal opera como modelo borrador para decodificación especulativa sobre el objetivo congelado NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, que emplea una arquitectura híbrida Nemotron-H con mezcla de expertos (120B totales, 12B activos). El componente lee los estados del objetivo y, junto con la técnica ZeroKV, propone tokens candidatos que el modelo grande valida. No se dispone de detalles sobre el número de capas, dimensión de atención ni mecanismo interno del cabezal.

El entrenamiento se realizó sobre un corpus de 17.780 conversaciones: 4.000 generadas localmente con paralelismo tensorial en cuatro GPU, 12.000 mediante un generador de API en Nebius Token Factory y 1.780 en Baseten. El cabezal se entrenó sobre estados cacheados del objetivo durante 12 épocas con un entrenador DDP de estado dual. El dataset de exportación (`Avifenesh/nemotron-tether-onpolicy-multidomain`) omite algunos campos de respuesta. No se reporta uso de RLHF ni DPO.

## Capacidades

- Decodificación especulativa: propone tokens candidatos para el objetivo Nemotron 3.5 Super VL 120B, acelerando la generación.
- Integración con vLLM mediante código de servicio específico (`serve_vllm_zero_kv.py`).
- Compatibilidad con la técnica ZeroKV y con el esquema Tether de estado dual.
- No genera texto de forma autónoma: requiere el modelo objetivo BF16 para producir salidas.
- Capacidades multimodales, de visión, tool calling o agentes: no disponibles en el cabezal; dependen del objetivo.
- Soporte multilingüe: no disponible.

## Casos de uso

- Aceleración de inferencia en producción con vLLM: desplegar el cabezal junto al objetivo BF16 para reducir la latencia por token en cargas de generación de texto de gran volumen, aprovechando el throughput medido de 813,18 tok/s geométricos en cuatro RTX PRO 6000.
- Servicio de chat de alta concurrencia: usar la decodificación especulativa para sostener sesiones multi-turno con menor tiempo de respuesta, siempre que el objetivo y el cabezal se sirvan conjuntamente.
- Evaluación de técnicas de decodificación especulativa: reproducir la matriz de 36 cargas de trabajo y comparar el plan dinámico frente al MTP de la release y al modo plano.
- Investigación en transferencia de borradores: validar cómo Tether se comporta al escalar de un borrador de 30B a un objetivo híbrido de 120B.
- Benchmarking de infraestructura: medir throughput y escalado en clústeres con GPU RTX PRO 6000 o superiores usando el resumen de ejecución publicado.
- Integración en pipelines de generación por lotes: emplear el plan dinámico para maximizar tokens por segundo en tareas offline donde la latencia media importa más que la latencia por petición.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput plan dinamico (36 cargas, 4x RTX PRO 6000) | 813,18 tok/s (geometrico) |
| Throughput MTP de la release | 755,96 tok/s |
| Throughput modo plano (Plain) | 590,17 tok/s |
| Throughput Tether a K=1 fijo | 739,75 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que estas cifras miden throughput y no establecen salidas equivalentes ni igual calidad de respuesta.

## Requisitos de hardware

- VRAM estimada: no disponible para el cabezal aislado; el objetivo BF16 de 120B requiere infraestructura de múltiples GPU (el autor usó cuatro RTX PRO 6000 para las pruebas de servicio).
- GPU recomendadas: RTX PRO 6000 (configuración de referencia del autor); GPU de clase A100/H100 no confirmadas en la información disponible.
- Cabe en GPU de consumo: no disponible; el objetivo de 120B BF16 no cabe en GPU de consumo individual.
- Opciones de despliegue: vLLM con el código `serve_vllm_zero_kv.py` de la rama de submission; llama.cpp, Ollama y TGI no están confirmados.
- Latencia y throughput: 813,18 tok/s geométricos en plan dinámico sobre cuatro RTX PRO 6000 y 36 cargas de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-ZeroKV-v4 (este) | 92,4M (borrador) | No disponible | 813,18 tok/s (plan dinamico) | OpenMDW 1.1 | Hugging Face |
| Nemotron-3.5-Lightning-30B-A3B-Tether | 30B (borrador) | No disponible | No disponible | No disponible | Hugging Face (entrada Halo) |
| MTP de la release del objetivo | No disponible | No disponible | 755,96 tok/s | Sujeta al objetivo | Incluido en la release |
| Modo plano del objetivo | 120B (12B activos) | No disponible | 590,17 tok/s | Terminos NVIDIA | Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene solo el cabezal de borrador; sin el objetivo BF16 y el código de servicio no produce salidas utilizables.
- Las cifras de throughput no garantizan igualdad de salidas ni de calidad frente al MTP de la release.
- El dataset de exportación omite algunos campos de respuesta, lo que limita la reproducción exacta del entrenamiento.
- La licencia OpenMDW 1.1 se aplica bajo los términos del modelo base; los pesos del objetivo siguen siendo de NVIDIA y su uso comercial depende de dichos términos.
- No hay información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto del cabezal.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competición, no un modelo con soporte de producción verificado.
- Riesgo de alucinación y sesgos: no disponibles para el cabezal; heredados del objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-ZeroKV-v4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16/tree/fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe
- Borrador 30B (entrada Halo): https://huggingface.co/Avifenesh/Nemotron-3.5-Lightning-30B-A3B-Tether
- Writeup: https://huggingface.co/spaces/Avifenesh/nemotron-tether
- Notas de reproduccion: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/competition/tether/README.md
- Submission: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/competition/submission.yaml
- Generador de API: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/scripts/data/harvest_120b_api_parallel.py
- Entrenador: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/scripts/training/train_dual_state_cached_ddp.py
- Codigo de servicio: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/scripts/inference/serve_vllm_zero_kv.py
- Resumen de ejecucion: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/artifacts/nemotron_120b_v4/vllm_120b_matrix_summary.json
- Dataset: https://huggingface.co/datasets/Avifenesh/nemotron-tether-onpolicy-multidomain
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
