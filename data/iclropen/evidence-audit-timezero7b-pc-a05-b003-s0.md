# iclropen/evidence-audit-timezero7b-pc-a05-b003-s0

## Resumen

`evidence-audit-timezero7b-pc-a05-b003-s0` es un adaptador LoRA (PEFT) sobre el modelo base `wwwyyy/TimeZero-Charades-7B`, un modelo multimodal de 7 mil millones de parametros para video temporal grounding (localizacion de eventos en video). Lo publica el usuario `iclropen` como copia anonima de la release del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027).

El adaptador se entrena con un objetivo "placebo-controlled" que penaliza que el modelo dependa de artefactos o ediciones irrelevantes del video (intercambio, mascara, desenfoque, desplazamiento temporal, barajado) y premia la dependencia de la evidencia real del evento. Resuelve el problema de modelos que aciertan localizaciones por sesgos espurios en lugar de por evidencia visual.

Es relevante por ser un checkpoint reproducible y auditado asociado a un articulo con codigo abierto, aunque resulta un adaptador muy pequeno (0,2 GB) que requiere el modelo base Qwen2.5-VL de 7B, y su licencia "other" limita su uso comercial sin revisar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal tipo Qwen2.5-VL (`Qwen2_5_VLForConditionalGeneration`) |
| Parametros totales | No disponible (adaptador r=16, alpha=32; base 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de video a 2 fps, maximo 768 frames) |
| Tipos de cuantizacion | No disponible (entrenado/inferencia en `bfloat16`) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | PEFT/safetensors |
| Modelo base | `wwwyyy/TimeZero-Charades-7B` |
| Tarea | Video temporal grounding (Charades-STA) |
| Librerias | `transformers>=5.12` (probado 5.12.1), `peft>=0.19.1`, `qwen-vl-utils` |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base TimeZero-Charades-7B, que internamente usa la clase `Qwen2_5_VLForConditionalGeneration`, es decir, un transformer multimodal vision-lenguaje de 7B parametros con torre de vision. El LoRA se inserta en las proyecciones q/k/v/o y gate/up/down, con rango r=16, alpha=32 y dropout 0,05.

El entrenamiento emplea el objetivo placebo-controlled de la seccion 4 del articulo: retiene la verosimilitud de la respuesta (ponderada por alpha=0,5) y anade dos margenes por operador de edicion, de modo que la respuesta anotada sea mas probable en el video limpio y en un video con edicion placebo fuera del evento que en el video con el evento editado. Un hinge acota la caida bajo la edicion placebo segun el modelo de referencia (caida placebo <= 1,25 x caida de referencia + 0,10). Se usan pesos por operador con Group-DRO y seis operadores de edicion: swap, mask, blur, tshift y shuffle (dos por ejemplo).

Datos de entrenamiento: 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradientes 8, learning rate 5e-6, semilla 0, plantilla de prompt `timer1_default`, entrada de video a 2 fps y como maximo 768 frames.

## Capacidades

- Localizacion temporal de acciones y eventos en video (video temporal grounding) sobre dominios del conjunto Charades-STA.
- Razonamiento multimodal vision-lenguaje heredado del modelo base Qwen2.5-VL de 7B.
- Dependencia de evidencia: el adaptador los margenes hacen que el modelo se fie mas de la region del evento que de artefactos del video.
- Robustez frente a ediciones: los operadores swap, mask, blur, tshift y shuffle se usan como perturbaciones de entrenamiento.
- Soporte de inferencia en `bfloat16` con `device_map="auto"`.
- Uso como adaptador PEFT cargable sobre el modelo base con `transformers` 5.x y `peft` 0.19.1 o superior.
- Tool calling / function calling: no disponible en la informacion.
- Agentica y multi-step reasoning: no indicado; la tarea es una localizacion unica.

## Casos de uso

- Localizacion de eventos en video para indices de contenido: dado un video y una consulta textual, el modelo predice el intervalo temporal del evento; util para indexar charades y clips de accion en Charades-STA.
- Auditoria de dependencia de evidencia en investigacion: los scripts del repositorio de codigo evaluan si las predicciones se degradan al editar el evento, lo que sirve para detectar modelos que aciertan por sesgos.
- Comparacion de baselines de video temporal grounding: el checkpoint aparece en las Tablas 6, 7, 10, 13, 14 y 21 del articulo y en las Figuras 1 y 5, por lo que sirve como punto de referencia reproducible.
- Investigacion sobre robustez a perturbaciones: aplicar swap, mask, blur o shuffle a un dataset propio y medir el cambio de probabilidad del modelo para validar su fidelidad a la evidencia.
- Deteccion de artefactos en conjuntos de datos de video: el mapa de ediciones que reducen la probabilidad del modelo revela atajos correlacionales en el etiquetado.
- Integracion en prototipos de analisis de video: el modelo base acepta entradas de video a 2 fps y hasta 768 frames, apto para clips de hasta unos 6 minutos en un solo prompt (32 por minuto si se usa 2 fps sobre clips mas cortos).
- Fine-tuning propio sobre Charades-STA u otro dominio: el adaptador es un ejemplo replicable de receta LoRA (r=16, alpha=32, 300 pasos) sobre un VLM de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador (0,2 GB) se carga sobre el modelo base de 7B en `bfloat16`, que requiere aproximadamente 14-16 GB de VRAM solo para los pesos, mas KV cache y preprocesado de video (la entrada puede llegar a 768 frames a 2 fps), por lo que se necesita una GPU con al menos 24 GB de VRAM para un uso sin restricciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similar para procesar secuencias de video largas; RTX 4090 24 GB puede servir con secuencias reducidas.
- Consumer GPU: si, en RTX 4090 24 GB o con cuantizacion de 4 bits, aunque no se describen recetas de cuantizacion del adaptador.
- Opciones de despliegue: inferencia via `transformers` 5.x con `PeftModel.from_pretrained` y `device_map="auto"`; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia de cargadores: los adaptadores guardados con `transformers` 4.51 y 5 usan nombres de modulo distintos; cargar la version equivocada no lanza error pero deja los pesos LoRA sin usar. El script `tools/check_lora_keys.py` verifica que el adaptador se haya cargado.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. Se puede indicar como referencia el propio modelo base `wwwyyy/TimeZero-Charades-7B`, del que solo se conoce el nombre, su interseccion con Qwen2.5-VL y su uso como base para este adaptador.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos; hay que revisar las condiciones del autor antes de usar en produccion o con fines comerciales.
- Es un adaptador LoRA: hereda las limitaciones, sesgos y dependencias del modelo base `wwwyyy/TimeZero-Charades-7B` y del VLM Qwen2.5-VL 7B, cuyas condiciones de licencia tambien aplican.
- Version de librerias critica: usar `transformers>=5.12` y `peft>=0.19.1`; con otras versiones las LoRA pueden no aplicarse silenciosamente.
- Evaluado al parecer solo en Charades-STA: no hay evidencia de generalizacion a otros dominios en la informacion disponible.
- Entrada de video limitada a 2 fps y 768 frames, lo que puede perder eventos cortos o en videos largos.
- Riesgo de alucinacion y sesgos no documentados en la informacion disponible.
- Idiomas soportados no especificados; la evaluacion menciona prompts en formato `timer1_default` sin detallar su idioma.
- Checkpoint pensado originalmente como release anonima de revision; aunque el articulo ha sido aceptado, el repositorio se mantiene sin cambios por motivos de revision, lo que puede implicar falta de mantenimiento.
- Uso restringido a investigacion en video temporal grounding; no apto como modelo generativo general en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-timezero7b-pc-a05-b003-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Repositorio de codigo y datos: https://huggingface.co/iclropen/evidence-audit-code
- Paper: https://arxiv.org/abs/2611.30320
- Code (GitHub): https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos (GitHub/HF autor): https://huggingface.co/jinzijie-bupt
- Project page: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
