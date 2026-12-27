# iclropen/evidence-audit-qwen7b-iougrpo-16frames-step700-s0

## Resumen

evidence-audit-qwen7b-iougrpo-16frames-step700-s0 es un adaptador LoRA para el modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por el grupo de investigacion del paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320, aceptado en ICLR 2027). El adaptador se especializa en grounding temporal de video: localizar de forma precisa los limites temporales de un evento descrito en lenguaje natural en un video (dataset Charades-STA).

El checkpoint corresponde al paso 700 de entrenamiento con GRPO (TRL) y una recompensa basada en el solapamiento temporal (temporal-IoU), utilizando 16 fotogramas por video a 224 px. El repositorio es un LoRA de rango 64 y ocupa 0.8 GB, lo que permite aplicar la especializacion sobre el modelo base de 7B parametros sin duplicar los pesos completos.

Es relevante ahora porque introduce un metodo de entrenamiento con refuerzo (GRPO) orientado no solo a la precision de los intervalos predichos, sino a medir la dependencia del modelo respecto a la evidencia visual real. El checkpoint se publica como parte del release oficial del paper, junto con el codigo de evaluacion y auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con codificador visual) |
| Parametros totales | no disponible (base 7B; adaptador LoRA r=64 sobre proyecciones q/k/v/o y gate/up/down) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo multimodal de tipo transformer que procesa texto e imagen/video. El LoRA tiene rango r=64 y alpha=128, y modifica las proyecciones q/k/v/o de la atencion y gate/up/down del bloque MLP. El modelo base se mantiene congelado; solo se entrenan los pesos del adaptador.

El entrenamiento usa GRPO (TRL) con dos recompensas: una de formato y otra de temporal-IoU (solapamiento entre el intervalo predicho y el de referencia). Se entreno sobre el split de entrenamiento de Charades-STA, con 16 fotogramas por video a 224 px, 4 preguntas por paso y 8 muestras por pregunta, agregacion de recompensa por suma normalizada sin escalado, acumulacion de gradiente 4 y semilla 0. El checkpoint liberado es el paso 700, el ultimo del entrenamiento. El trainer no forma parte del release publico.

## Capacidades

- Grounding temporal de video: localizacion de intervalos de tiempo (inicio y fin) para eventos descritos en lenguaje natural.
- Razonamiento audiovisual guiado por evidencia visual en 16 fotogramas por video.
- Generacion de texto multimodal heredada de Qwen2.5-VL-7B-Instruct (descripcion, respuesta a preguntas sobre video).
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en el adaptador).
- Capacidad multilingue heredada del modelo base; el adaptador se entreno sobre Charades-STA (en ingles), sin datos explicitos de otros idiomas.
- Salida en formato estructurado para intervalos temporales (segun el formato de evaluacion del paper).

## Casos de uso

- Recuperacion de clips en archivos audiovisuales: dado un texto como "la persona abre la puerta", el adaptador devuelve el intervalo temporal exacto para extraer el clip, aprovechando su entrenamiento en Charades-STA para la tarea de grounding.
- Indexacion semantica de video para busqueda: integrar el modelo en un pipeline que segmenta un video largo en eventos anotados con marcas temporales y permite busqueda por lenguaje natural.
- Auditoria de fidelidad de modelos de video: el framework del paper permite medir si las predicciones del modelo se basan en la evidencia visual o en sesgos del dataset, aplicable a evaluacion de modelos de terceros.
- Investigacion academica en grounding temporal: reproducir las tablas y figuras del paper (Tablas 1, 6-10, 13, 18, 19 y Figuras 1, 2 y 5) con el codigo y el adaptador oficiales.
- Generacion de datos anotados para entrenamiento: usar el adaptador para preanotar intervalos en videos nuevos y filtrar con auditores de evidencia del repositorio de codigo.
- Deteccion de contenido en video para moderacion: localizar automaticamente segmentos que coinciden con descripciones de eventos de riesgo en grabaciones extensas, como paso previo a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que el checkpoint aparece en las Tablas 1, 6-10, 13, 18 y 19 y en las Figuras 1, 2 y 5 del paper, y que la version revisada anade Tablas 23, 24, 26 y 28 (Apéndice F), pero no se han incluido los valores concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 7B parametros en bfloat16 (aproximadamente 14-16 GB de pesos), a lo que se suman los 0.8 GB del adaptador y el coste de procesar 16 fotogramas por video.
- GPU recomendadas: A100 40 GB o H100 para inferencia comoda en bf16 con video; RTX 4090 (24 GB) es viable para el modelo en bf16 sin cuantizacion adicional.
- Consumer GPU: el modelo base en bf16 no cabe en GPUs de 8-12 GB; cabria solo con cuantizacion del modelo base (no documentada en el release).
- Opciones de despliegue: transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior segun la model card; no se documentan otros backends para el adaptador. El modelo base admite despliegues habituales (vLLM, TGI), pero la integracion del LoRA en esos backends no esta verificada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados comparativos numericos frente a otros modelos de grounding temporal, y la model card solo referencia el propio paper y sus tablas.

## Limitaciones y advertencias

- Dependencia de version: el adaptador se guardo con transformers 5.x (probado 5.12.1) y peft 0.19.1; cargarlo con transformers 4.51 no produce error pero deja los pesos LoRA sin usar. Se recomienda verificar con `tools/check_lora_keys.py`.
- Entrenado solo con el split de entrenamiento de Charades-STA (16 fotogramas a 224 px); su generalizacion a dominios o datasets distintos no esta documentada en la informacion disponible.
- El modelo base Qwen2.5-VL-7B-Instruct puede generar contenido incorrecto o alucinado; el adaptador afina el grounding pero no elimina ese riesgo.
- Sesgos del dataset Charades-STA (escenas de interior, acciones cotidianas en ingles) pueden trasladarse al adaptador; no se documentan evaluaciones de sesgo.
- El trainer utilizado para GRPO no forma parte del release, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia apache-2.0 en el adaptador; el uso comercial esta permitido, pero conviene verificar la licencia del modelo base Qwen2.5-VL-7B-Instruct para el caso de uso concreto.
- Repositorio con 20 descargas y 0 likes; es un artefacto de investigacion para revision ICLR, no un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-iougrpo-16frames-step700-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
