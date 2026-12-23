# jinzijie-bupt/evidence-audit-timezero7b-iougrpo-pc-lam001-s0

## Resumen

`evidence-audit-timezero7b-iougrpo-pc-lam001-s0` es un adaptador LoRA (PEFT) sobre el modelo base `wwwyyy/TimeZero-Charades-7B`, orientado a la tarea de video temporal grounding (localizacion de intervalos temporales en video a partir de una consulta textual). Lo publica el usuario `jinzijie-bupt` como material complementario del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027, arXiv:2611.30320).

El adaptador se entrena con GRPO usando una recompensa de IoU temporal a 2 fps, anadiendo un termino de control placebo (lambda = 0.01) que penaliza la dependencia de evidencia espuria. El objetivo no es solo mejorar la precision del grounding, sino medir y reducir la dependencia del modelo respecto a senales de evidencia no fiable. El repositorio ocupa 0.2 GB y contiene unicamente los pesos LoRA en safetensors.

Es relevante porque introduce una metodologia de auditoria de evidencia aplicada a un modelo de video-lenguaje de 7B, con configuracion reproducible (seed 0, hiperparametros documentados) y scripts de evaluacion publicos. El modelo base emplea la arquitectura Qwen2.5-VL (clase `Qwen2_5_VLForConditionalGeneration`), aunque sus parametros exactos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-VL (modelo base `wwwyyy/TimeZero-Charades-7B`, 7B) |
| Parametros totales | No disponible (adaptador LoRA: r=16, alpha=32 sobre proyecciones q/k/v/o y gate/up/down) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite bfloat16 segun el ejemplo) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo de vision-lenguaje de la familia Qwen2.5-VL (7B), cargado con `transformers==4.51.3` y `peft==0.20.0`. La configuracion LoRA usa rango 16, alpha 32, dropout 0.05 y se aplica a las proyecciones de atencion (q, k, v, o) y de las capas feed-forward (gate, up, down). Segun la model card, los pesos LoRA de la torre de vision quedaron a cero por el uso de gradient checkpointing, de modo que el adaptador modifica unicamente el modelo de lenguaje.

El entrenamiento usa GRPO con recompensa de IoU temporal a 2 fps, con un termino de control placebo (lambda = 0.01) descrito en la seccion 4 del articulo. Hiperparametros: coeficiente KL 0.04, 8 muestras por pregunta, 4 preguntas por paso, 20 pasos de warm-up, 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 600 pasos del optimizador, learning rate 1e-5, seed 0. La entrada de video se muestrea a 2 fps con un maximo de 768 frames y se usa la plantilla de prompt `timer1_default`. El script de entrenamiento es `code/30_grpo_plus_placebo.py`.

## Capacidades

- Video temporal grounding: localizacion de intervalos temporales en video a partir de una consulta textual, evaluado en Charades-STA.
- Razonamiento multimodal video-lenguaje heredado del modelo base Qwen2.5-VL (7B).
- Procesamiento de video a 2 fps con hasta 768 frames.
- Auditoria de dependencia de evidencia: el adaptador incorpora un termino placebo para medir y reducir el uso de evidencia espuria.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Recuperacion de clips en archivos audiovisuales: dado un texto descriptivo, el modelo devuelve el intervalo temporal del video que corresponde a la accion; es adecuado porque el adaptador esta entrenado especificamente con recompensa de IoU temporal sobre Charades-STA.
- Segmentacion de contenido para edicion y postproduccion: localizar automaticamente planos o acciones concretas en material bruto para generar marcadores de corte, aprovechando el muestreo a 2 fps y hasta 768 frames.
- Indexacion semantica de video para buscadores internos: generar intervalos etiquetados por consulta textual que alimenten un indice de busqueda sobre grabaciones largas.
- Auditoria de fiabilidad de modelos de grounding: usar el adaptador junto con los scripts del repositorio `Accuracy-Is-Not-Evidence` para medir si el modelo depende de evidencia real o de atajos, en un contexto de evaluacion de sistemas.
- Investigacion academica en video-lenguaje: reproducir los resultados de la Tabla 6(a) y la Tabla 9(a) del articulo con seed 0 y los hiperparametros publicados.
- Analisis de vigilancia o monitorizacion de video: detectar la ventana temporal de eventos descritos por texto en grabaciones, con la cautela de que el modelo no esta validado para dominios distintos de Charades-STA.
- Generacion de datos de entrenamiento: usar los intervalos predichos como pseudoetiquetas para aumentar datasets de temporal grounding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador aparece en la Tabla 6(a) (Apendice C) y en la Tabla 9(a) (Apendice E), donde el bloque con base Charades-STA alcanza R@0.5 de 0.507, pero no se detallan las metricas concretas de este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de carga usa `torch_dtype=torch.bfloat16` con `device_map="auto"` sobre un modelo base de 7B, lo que en la practica requiere del orden de 16 GB de VRAM en bfloat16 (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 7B en bfloat16 no cabe en GPUs de 8 GB sin cuantizacion, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: `transformers==4.51.3` con `peft==0.20.0` y `qwen-vl-utils`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evidence-audit-timezero7b-iougrpo-pc-lam001-s0` | LoRA sobre 7B | No disponible | Video temporal grounding | other | Hugging Face (adaptador) |
| `wwwyyy/TimeZero-Charades-7B` (base) | 7B | No disponible | Video temporal grounding | No disponible | Hugging Face |
| `jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0` | LoRA sobre 7B | No disponible | Video temporal grounding | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se especifican los terminos exactos, por lo que el uso comercial requiere revisar la licencia del modelo base y del adaptador.
- Los pesos LoRA de la torre de vision son cero; el adaptador solo modifica el modelo de lenguaje.
- Los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos: cargar uno bajo la version equivocada no lanza error pero deja los pesos LoRA sin usar. Es obligatorio usar `transformers==4.51.3` y `peft==0.20.0`, y verificar con `tools/check_lora_keys.py`.
- Entrenado unicamente sobre Charades-STA (2.400 pares); no hay evidencia de generalizacion a otros dominios de video.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible.
- No se documentan requisitos de hardware ni opciones de cuantizacion para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-timezero7b-iougrpo-pc-lam001-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
