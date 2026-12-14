# ashish-soni08/muse-glimmer-30b-ocr-lora

## Resumen

Muse Glimmer 30B OCR LoRA es un adaptador LoRA de bajo esfuerzo de razonamiento sobre el modelo base `meta-models/Muse-Glimmer-30B` (revision 1297fd7d), desarrollado por el usuario ashish-soni08 para la competicion White Circle Halo, pista ft-meta. El adaptador esta especializado en OCR y parseo de documentos, y su objetivo es mejorar la transcripcion de paginas escaneadas cuando el modelo base opera con esfuerzo de razonamiento bajo, sin penalizar en exceso el coste de inferencia.

La tecnica de entrenamiento es autodestilacion por muestreo con rechazo (rejection-sampling self-distillation): el propio Glimmer transcribio 1.987 paginas del dataset olmOCR-synthmix cuatro veces con esfuerzo bajo, y los tests unitarios de cada pagina seleccionaron la mejor respuesta. El adaptador es un LoRA de rango 16 aplicado unicamente al modelo de lenguaje, con licencia Apache 2.0.

Es relevante porque demuestra una mejora medible y estadisticamente significativa (+1,40 puntos en olmOCR-bench, intervalo de confianza 0,84 a 1,94) manteniendo practicamente el mismo coste de salida (1,56M frente a 1,57M tokens por semilla), a diferencia del modo de esfuerzo alto del modelo base, que consume 3,97M tokens. El repositorio es pequeno (0,2 GB) porque solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16) sobre el modelo de lenguaje de Muse-Glimmer-30B; el modelo base es un transformer multimodal con modo de razonamiento |
| Parametros totales | No disponible (el adaptador LoRA r16 ocupa 0,2 GB; el modelo base tiene 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado exclusivamente al modelo de lenguaje del base Muse-Glimmer-30B, entrenado con la tecnica de image-row SFT de Halo en una unica GPU H200. La metodologia es autodestilacion por muestreo con rechazo: Glimmer transcribio 1.987 paginas de olmOCR-synthmix cuatro veces con esfuerzo de razonamiento bajo, y los tests unitarios de cada pagina eligieron la mejor respuesta con desempates aleatorios (de modo que no se favorece sistematicamente la salida mas corta). El conjunto resultante tiene 2.467 filas, de las cuales 434 (un cuarto de las paginas conservadas) aparecen tambien como escaneo degradado con el mismo objetivo limpio, y un 12% son respuestas de chat general del propio Glimmer para preservar capacidades conversacionales.

La innovacion principal no esta en la arquitectura sino en el procedimiento de destilacion: se aprovecha el propio modelo como generador y se filtran las salidas con verificacion automatica por tests unitarios, lo que permite mejorar el modo de bajo esfuerzo sin necesidad de anotacion humana. El adaptador esta pensado para servirse con vLLM (`--enable-lora`) y la plantilla `muse-glimmer-reasoning-effort.jinja` de Halo con `reasoning_effort: low`.

## Capacidades

- Transcripcion OCR de paginas de documento escaneadas, con salida en formato estructurado segun el prompt olmOCR v3.
- Parseo de documentos, incluyendo escaneos degradados (entrenado explicitamente con pares degradado/limpio).
- Razonamiento matematico en escaneos antiguos (categoria old_scans_math del bench), aunque con una ligera perdida de 0,2 puntos.
- Mantenimiento de capacidades de chat general: el 12% de los datos de entrenamiento son respuestas conversacionales del modelo base.
- Cumplimiento de instrucciones: 89,1 en IFEval con prompt estricto y esfuerzo bajo (frente a 90,8 del base).
- Operacion en modo de razonamiento bajo, con coste de salida practicamente identico al del base low.
- No se documentan capacidades de tool calling, agentes, audio ni vision mas alla del uso OCR del base.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el adaptador mejora la transcripcion en 6 de 7 categorias del bench olmOCR, lo que lo hace adecuado para pipelines de conversion de PDF a texto estructurado donde el coste por pagina importa.
- Procesamiento de escaneos de baja calidad: al haberse entrenado con pares degradado/limpio (434 de 2.467 filas), maneja documentos con ruido, inclinacion o compresion agresiva mejor que el base en esfuerzo bajo.
- Extraccion de tablas y formulas en documentacion tecnica y cientifica: el prompt olmOCR v3 y la evaluacion por tests unitarios cubren estructuras complejas; la categoria old_scans_math muestra un rendimiento casi identico al base.
- Digitalizacion de prensa historica: la categoria de escaneos antiguos del bench se mantiene estable (-0,2), lo que permite usar el adaptador en proyectos de archivo sin cambiar de modelo.
- Atencion al cliente con adjuntos documentales: al conservar el 12% de respuestas de chat general, el adaptador puede alternar conversacion y transcripcion en el mismo despliegue con vLLM.
- Evaluacion comparativa de pipelines OCR: el script `competition/ocr/eval_olmocr.py` de la rama ft-meta permite reproducir la evaluacion sobre olmOCR-bench y medir el impacto del adaptador en un despliegue propio.
- Reduccion de coste en produccion: usar el adaptador con esfuerzo bajo ofrece 74,23 puntos de bench con 1,56M tokens de salida por semilla, frente a 77,07 con 3,97M tokens del base en esfuerzo alto, lo que supone aproximadamente un 60% menos de tokens generados.

## Benchmarks y rendimiento

Resultados publicados en la model card (vLLM 0.32.0, esfuerzo bajo, temperatura 0,6, prompt olmOCR v3, pagina a 1288 px):

| Metrica | Base low | Este adaptador, low | Base high |
|---|---|---|---|
| olmOCR-bench, 1.403 paginas, 3 semillas (high: 1 semilla) | 72,83 ± 0,29 | 74,23 ± 0,30 (ganancia 1,40; IC 0,84 a 1,94) | 77,07 |
| Tokens de salida por semilla, bench completo | 1,57M | 1,56M | 3,97M |
| Synthmix held-out, 200 documentos, 3 semillas | 68,66 | 76,89 | 77,55 |
| IFEval, prompt estricto, esfuerzo bajo | 90,8 | 89,1 | No disponible |

La ganancia es positiva en las tres semillas (+1,39, +1,79, +1,00) y en 6 de 7 categorias del bench, con old_scans_math en -0,2. El propio autor advierte que el base Glimmer en esfuerzo alto sigue siendo mejor en el bench global: este adaptador es un mejor modelo OCR de bajo esfuerzo, no un mejor modelo OCR en terminos absolutos.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base de 30B requiere VRAM adicional segun cuantizacion (no se publican cifras concretas en la informacion disponible).
- El entrenamiento se realizo en una unica GPU H200, lo que da una referencia del orden de magnitud de memoria necesaria para fine-tuning.
- Para inferencia, el autor recomienda vLLM 0.32.0 con `--enable-lora` y la plantilla `muse-glimmer-reasoning-effort.jinja` con `reasoning_effort: low`.
- No se documentan opciones para llama.cpp, Ollama o TGI, ni si el adaptador es compatible con el modelo base cuantizado en GGUF.
- No se publican cifras de latencia ni throughput.
- No se confirma que el modelo base de 30B quepa en GPU de consumo; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 30B OCR LoRA (este) | 30B base + LoRA r16 | No disponible | 74,23 en olmOCR-bench (low) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B base (low) | 30B | No disponible | 72,83 en olmOCR-bench | No disponible en esta ficha | Hugging Face |
| Muse-Glimmer-30B base (high) | 30B | No disponible | 77,07 en olmOCR-bench | No disponible en esta ficha | Hugging Face |

No se dispone de datos de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No supera al modelo base en esfuerzo alto: en el bench global, el base high obtiene 77,07 frente a 74,23 del adaptador en low. No debe presentarse como sustituto del modo de alta calidad.
- Ligera perdida en matematicas sobre escaneos antiguos (-0,2 puntos en old_scans_math).
- Caida de 1,7 puntos en IFEval (90,8 a 89,1) con prompt estricto, lo que sugiere un posible deterioro leve en el seguimiento de instrucciones.
- El adaptador solo modifica el modelo de lenguaje; no se entrena el codificador visual del base, por lo que las limitaciones de vision del modelo original persisten.
- El entrenamiento se limita a 1.987 paginas de olmOCR-synthmix; la generalizacion a dominios muy distintos (formularios manuscritos, idiomas no cubiertos) no esta documentada.
- El repositorio no declara idiomas soportados ni contexto maximo; ambos dependen del modelo base.
- La licencia del adaptador es Apache 2.0, pero el uso comercial esta sujeto tambien a la licencia del modelo base Muse-Glimmer-30B, que no se detalla en la informacion disponible.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: no hay evidencia de uso en produccion ni validacion independiente.
- El resultado se obtuvo con una configuracion concreta (vLLM 0.32.0, temperatura 0,6, prompt olmOCR v3, 1288 px); desviarse de ella puede alterar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashish-soni08/muse-glimmer-30b-ocr-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Dataset olmOCR-synthmix: https://huggingface.co/datasets/allenai/olmOCR-synthmix-1025
- Dataset de autodestilacion: https://huggingface.co/datasets/ashish-soni08/olmocr-glimmer-selfdistill
