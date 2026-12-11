# 336labs/VisionEncoder-MLLM-Eval

## Resumen

El repositorio `336labs/VisionEncoder-MLLM-Eval` no contiene un modelo generativo al uso, sino un banco de checkpoints de evaluación que acompaña al articulo "A Strong Baseline for Evaluating Vision Encoders in Multimodal Large Language Models" (arXiv 2610.05413). Lo firman investigadores de la Shanghai Jiao Tong University, Nanjing University, Fudan University y un investigador independiente. Su proposito es proporcionar una base reproducible para medir la calidad de distintos codificadores visuales cuando se insertan en un MLLM.

El zoo cubre 70 codificadores visuales: 43 supervisados por lenguaje, 22 auto-supervisados y 5 tokenizadores discretos. Para los 65 codificadores continuos se publican checkpoints de preentrenamiento (proyector) y de ajuste fino con tres backbones linguisticos, entre ellos Qwen2.5-1.5B-Instruct. La idea es que cualquier investigador pueda reproducir la comparativa fijando el LLM y variando unicamente el encoder visual.

Es relevante porque estandariza una pregunta abierta en vision-lenguaje: que encoder conviene usar. Al liberar los pesos intermedios (proyector de etapa 1 y MLLM de etapa 2) junto con las recetas de datos, se elimina parte de la variabilidad que hacia incomparables los resultados previos. El repositorio es grande (993 GB) porque agrupa decenas de combinaciones encoder-backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM con encoder visual congelado + proyector + backbone LLM (Qwen2.5-1.5B-Instruct entre otros) |
| Parametros totales | no disponible (depende de la combinacion encoder + LLM; el backbone Qwen2.5-1.5B tiene 1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tags), `mm_projector.bin` para el proyector, y pesos `.pt` para algunos encoders upstream |

## Arquitectura y entrenamiento

Cada checkpoint sigue un esquema LLaVA de dos etapas. En la etapa 1 se entrena solo el proyector multimodal sobre el dataset de alineacion imagen-texto LCS-558K (`blip_laion_cc_sbu_558k.json` de LLaVA-Pretrain). En la etapa 2 se ajusta el MLLM completo (con el encoder visual congelado) sobre la mezcla de instrucciones LLaVA-v1.5 mix665k filtrada, en concreto `llava_v1_5_mix665k_drop_ge8kchars.json`, que elimina 395 ejemplos con conversaciones de 8.000 caracteres o mas.

El encoder visual se mantiene congelado y se debe emparejar con el proyector y el checkpoint de etapa 2 segun la arquitectura, capa de caracteristicas y preprocesado indicados en el `config.json` de cada run. Los encoders cubiertos incluyen familias como PE-Core, MetaCLIP 2, MetaCLIP-2.5B, DINOv3 (con requisito de aceptacion de terminos y autenticacion) y variantes como RAEv2 DINOv3-L con lectura de capa intermedia k=7. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Evaluacion comparativa de codificadores visuales dentro de un MLLM, manteniendo fijo el backbone linguistico.
- Generacion de texto e instrucciones multimodal en los checkpoints de etapa 2 (heredadas del backbone Qwen2.5-1.5B-Instruct y equivalentes).
- Soporte de tres backbones linguisticos distintos para aislar el efecto del encoder.
- Cobertura de encoders supervisados por lenguaje, auto-supervisados y tokenizadores discretos.
- Reproducibilidad de la receta de entrenamiento en dos etapas (proyector + ajuste fino).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni thinking mode.

## Casos de uso

- Seleccion de encoder visual para un producto: entrenar el proyector y el MLLM con cada candidato del zoo y comparar metricas downstream para elegir el encoder con mejor relacion calidad-coste.
- Investigacion en vision-lenguaje: reproducir la comparativa del paper fijando Qwen2.5-1.5B-Instruct y variando el encoder, para aislar el efecto del codificador visual.
- Auditoria de encoders auto-supervisados frente a supervisados por lenguaje: usar los checkpoints de etapa 2 para medir si un encoder tipo DINOv3 o MAE compite con CLIP en tareas de instruccion.
- Prototipado rapido de un MLLM ligero: partir del checkpoint de etapa 2 con backbone de 1.5B para desplegar un asistente visual de bajo coste.
- Benchmark interno de tokenizadores discretos frente a continuos: comparar las 5 variantes discretas con las 65 continuas bajo la misma receta de datos.
- Docencia y formacion: usar los proyectores de etapa 1 como ejemplo practico de alineacion imagen-texto sobre LCS-558K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper (arXiv 2610.05413) como fuente de las metricas, pero no incluye tablas de resultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio completo ocupa 993 GB, por lo que conviene descargar solo la combinacion encoder + proyector + etapa 2 necesaria.
- Backbone de 1.5B: inferencia viable en GPU consumer (RTX 4090, 24 GB) en precision completa o cuantizada; el encoder visual anade carga segun su tamano (ViT-G/14 es considerable).
- Encoders grandes (ViT-G/14, MAE 3B): requieren GPU de datacenter (A100, H100) para entrenamiento y para inferencia sin cuantizar.
- Opciones de despliegue: al ser checkpoints LLaVA-style con safetensors, son compatibles con stacks habituales (transformers, vLLM, TGI); no se confirma soporte especifico en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 336labs/VisionEncoder-MLLM-Eval | 1.5B (backbone) + encoder | no disponible | Banco de evaluacion de encoders | no disponible | Hugging Face |
| LLaVA-1.5 (7B/13B) | 7B / 13B | 4K aprox. | MLLM de referencia | Llama community | Hugging Face |
| Qwen2.5-VL | 3B / 7B / 72B | 128K aprox. | MLLM generalista | Apache 2.0 (segun variante) | Hugging Face |

La comparativa es orientativa: este repositorio no es un modelo final de producto sino un conjunto de checkpoints de evaluacion, por lo que la comparacion directa de rendimiento no esta disponible.

## Limitaciones y advertencias

- No es un modelo listo para produccion: los proyectores de etapa 1 no estan ajustados a instrucciones y requieren el encoder congelado correspondiente.
- El repositorio pesa 993 GB; descargarlo completo es inviable en la mayoria de entornos.
- DINOv3 exige aceptar los terminos upstream y autenticacion para descargar pesos.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar uso comercial.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica.
- La receta de datos esta limitada a LCS-558K y mix665k filtrado, lo que condiciona la generalizacion de los resultados.
- Algunos encoders se distribuyen como `.pt` fuera de Hugging Face, lo que complica la trazabilidad de versiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/336labs/VisionEncoder-MLLM-Eval
- Paper (arXiv): https://arxiv.org/abs/2610.05413
- PDF del paper: https://arxiv.org/pdf/2610.05413
- Codigo en GitHub: https://github.com/JuntaoTang/MLLM-VisionEncoder-Eval
- Model Zoo de checkpoints: https://huggingface.co/336labs/VisionEncoder-to-MLLM-ModelZoo
- Dataset de preentrenamiento (LLaVA-Pretrain): https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
- Dataset de ajuste fino (LLaVA-Instruct-150K): https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Backbone Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Encoder PE-Core-G/14 (448): https://huggingface.co/facebook/PE-Core-G14-448
- MetaCLIP: https://github.com/facebookresearch/MetaCLIP
