# modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora

## Resumen

`modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora` es un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, desarrollado por modal-labs. Su objetivo declarado es reducir rechazos, evasiones y errores factuales en preguntas politicamente sensibles en chino e ingles, manteniendo sin cambios la capacidad general y la seguridad del modelo base. Se entrena mediante DPO (Direct Preference Optimization) con datos generados y etiquetados exclusivamente por modelos de pesos abiertos (GLM-5.3 y Kimi K3).

El adaptador tiene rango 16, alpha 32, precision BF16 y 52.264.960 parametros, y afecta a 280 modulos lineales de atencion y de expertos compartidos en las capas 0 a 39 del modelo base. El modelo base es un transformer MoE con 15.360 expertos enrutados almacenados en MXFP4, lo que condiciona fuertemente el proceso de fusion del adaptador: la model card documenta que recuantizar a FP8 E4M3 destruye entre el 85,6% y el 100,1% del delta del LoRA, por lo que se publica un checkpoint pre-fusionado con fusion selectiva en BF16.

Es relevante ahora porque aborda un problema practico de despliegue: como aplicar un LoRA de bajo rango sobre un modelo base cuantizado en FP8/MXFP4 sin perder la mayor parte de la adaptacion. La model card incluye el script de fusion, las metricas de error de peso frente al delta y recetas de servicio con SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE; modulos objetivo `attn.wq_a`, `attn.wkv`, `attn.wq_b`, `attn.wo_b`, `ffn.shared_experts.w1`, `ffn.shared_experts.w2`, `ffn.shared_experts.w3` (280 modulos, capas 0 a 39) |
| Parametros totales | 52.264.960 parametros del adaptador (rango 16, alpha 32, BF16) |
| Parametros activos | no disponible (el modelo base usa 15.360 expertos enrutados en MXFP4; no se detalla el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base: expertos enrutados en MXFP4 y lineales objetivo en F8_E4M3 con escalas 32x32 F8_E8M0. Checkpoint fusionado: fusion selectiva en BF16 de los 280 tensores objetivo, resto sin cambios |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); checkpoint fusionado en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `deepseek-ai/DeepSeek-V4.1-Flash-1017` (revision `1bae0e1088993b9b82de08f59de5be5a34e42170`), un transformer MoE cuyos 15.360 expertos enrutados se almacenan en MXFP4 y cuyos 280 lineales de atencion y expertos compartidos estan en F8_E4M3 con escalas 32x32 F8_E8M0. El LoRA tiene rango 16, alpha 32 y 52.264.960 parametros en BF16, y se entrena con DPO para reducir rechazos, evasiones y errores factuales en preguntas politicamente sensibles en chino e ingles.

Toda la generacion de datos de entrenamiento, el etiquetado, la verificacion web y la seleccion de etapas se realizaron con modelos de pesos abiertos (GLM-5.3 y Kimi K3). La model card documenta una innovacion tecnica relevante: como un paso de cuantizacion FP8 E4M3 equivale al 6,25%-12,5% del peso y el delta del adaptador es solo el 0,18%-0,44% de la norma del peso, recuantizar tras la fusion borra el 85,6% del adaptador con redondeo al mas cercano o anade un 414% de ruido de rango completo con redondeo estocastico. La solucion es `scripts/merge_fp8_lora.py`, que descomprime y guarda solo los 280 tensores objetivo en BF16 (redondeo estocastico, semilla 0), elimina sus tensores `.scale` y los declara en `quantization_config.ignored_layers` y `modules_to_not_convert`. El checkpoint fusionado crece 4,78 GiB (+1,0% sobre 475,24 GiB).

## Capacidades

- Generacion de texto en ingles y chino sobre el modelo base `DeepSeek-V4.1-Flash-1017`.
- Reduccion de rechazos, evasiones y errores factuales en preguntas politicamente sensibles en chino e ingles, segun la model card.
- Modo de razonamiento (thinking) configurable mediante `reasoning_effort` en SGLang; por defecto esta desactivado.
- Soporte de tool calling y function calling a traves de `--tool-call-parser auto` en SGLang.
- Soporte de agentes y razonamiento multi-paso heredado del modelo base (no detallado en la informacion disponible).
- Capacidades multilingues limitadas a los idiomas declarados (en, zh).
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y censura: el adaptador permite estudiar de forma controlada como cambia el comportamiento del modelo base en preguntas politicamente sensibles, con informes y datasets publicos en el repositorio `modal-projects/censorship-research`.
- Evaluacion de tecnicas de fusion de LoRA sobre modelos cuantizados: el script `merge_fp8_lora.py` y las metricas de error de peso frente al delta sirven como referencia reproducible para proyectos que aplican adaptadores sobre pesos FP8/MXFP4.
- Despliegue de un asistente conversacional en chino e ingles con SGLang: el checkpoint fusionado se sirve con `sglang serve` y una API compatible con OpenAI, con modo thinking activable por peticion.
- Integracion en pipelines de generacion de codigo o texto con tool calling: el soporte de `--tool-call-parser auto` permite conectar el modelo a funciones externas en flujos automatizados.
- Analisis comparativo de jueces automaticos: el proyecto entrena y evalua con modelos de pesos abiertos (GLM-5.3 y Kimi K3), lo que permite reproducir la cadena de etiquetado sin dependencias de APIs propietarias.
- Base para adaptaciones DPO adicionales: al ser un adaptador LoRA de rango 16 sobre un modelo MoE grande, sirve como punto de partida para ajustes de alineacion especificos de dominio con coste de entrenamiento reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye metricas del proceso de fusion, no de rendimiento en tareas:

| Formato de peso fusionado | Redondeo | Delta conservado | Error de peso / delta | Coseno del subespacio LoRA |
|---|---|---:|---:|---:|
| FP8 E4M3 (`fp8-requant`) | al mas cercano | 14,4% | 95,0% | 0,924 a 0,947 |
| FP8 E4M3 (`fp8-requant`) | estocastico | 100,1% | 414,4% | 0,960 a 0,976 |
| BF16 selectivo (`bf16-selective`) | al mas cercano | 91,7% | 45,9% | 0,989 a 0,999 |
| BF16 selectivo (`bf16-selective`), por defecto | estocastico | 100,0% | 72,9% | 0,9985 a 0,9991 |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en el repositorio; el modelo base completo pesa 475,24 GiB y el checkpoint fusionado crece 4,78 GiB adicionales.
- VRAM estimada para inferencia: no disponible de forma explicita; el peso del modelo base (475,24 GiB) implica despliegue multi-GPU.
- GPU recomendadas: la model card cita recetas con `--tp 8 --ep-size 8` sobre 8x H200; tambien muestra un ejemplo con `--tp 4 --ep-size 4`.
- No cabe en GPU de consumo (RTX 4090 u similares) dado el tamano del modelo base.
- Opciones de despliegue: SGLang (`lmsysorg/sglang:latest`) con `--disable-shared-experts-fusion` obligatorio para no fusionar los pesos BF16 de expertos compartidos en buffers de expertos enrutados cuantizados. El adaptador sin fusionar requiere soporte LoRA de DeepSeek-V4.1 en SGLang (la model card indica que el soporte upstream esta parcialmente documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora` (adaptador) | 52.264.960 (LoRA) sobre base MoE | no disponible | no disponible | MIT | Hugging Face, 0 descargas, 0 likes |
| `modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored` (checkpoint fusionado) | Base + 4,78 GiB | no disponible | no disponible | MIT | Hugging Face |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` (modelo base) | MoE con 15.360 expertos enrutados | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles y chino; no se garantiza comportamiento en otros idiomas.
- La model card declara que la capacidad general y la seguridad se mantienen sin cambios, pero no aporta benchmarks que lo respalden en la informacion disponible.
- Riesgo de alucinacion: no se documenta de forma especifica; el adaptador se presenta como reductor de errores factuales en preguntas politicamente sensibles, no como una garantia general.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017` tiene su propia licencia no detallada aqui; conviene verificarla antes de uso en produccion.
- La fusion del LoRA sobre pesos FP8/MXFP4 requiere el script especifico `merge_fp8_lora.py`; una fusion ingenua con recuantizacion a FP8 pierde entre el 85,6% y el 100,1% del adaptador.
- En SGLang es obligatorio pasar `--disable-shared-experts-fusion` al servir el checkpoint fusionado; omitirlo puede degradar el resultado.
- El soporte LoRA sin fusionar para DeepSeek-V4.1 en SGLang esta documentado como parcial en la model card.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Adaptador LoRA: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora
- Checkpoint fusionado: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de codigo e informes: https://github.com/modal-projects/censorship-research
- Receta de entrenamiento: https://github.com/modal-projects/censorship-research/blob/main/04_training/open_judges/README.md
- Cookbook de SGLang para DeepSeek-V4.1: https://docs.sglang.io/cookbook/autoregressive/DeepSeek/DeepSeek-V4_1
