# chenxiaoyang893/Loop-CoT-Inkling-2-Mini-Shared

## Resumen

Loop-CoT-Inkling-2-Mini-Shared es un checkpoint experimental de investigacion desarrollado por Xiaoyang Chen y colaboradores (entre ellos Yu Cheng), publicado junto al articulo "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). Se trata de uno de los 16 modelos de SFT controlado de cadena de pensamiento larga liberados con el paper, disenados para estudiar si el bucle de capas (looping) reduce realmente la longitud de las cadenas de razonamiento en modelos de lenguaje orientados a razonar.

El modelo parte del checkpoint base Inkling-2-Mini-Base, un transformer MoE con pesos compartidos entre pasadas (weight-tied), y se sometio a un ajuste supervisado sobre el subconjunto de matematicas del dataset SII-GAIR-NLP/801. La arquitectura combina 6 capas de preludio, un nucleo compartido de 12 capas ejecutado 3 veces y 6 capas de coda, lo que da 48 capas efectivas con 26,07 mil millones de parametros totales.

Su relevancia es fundamentalmente academica: sirve como punto de control reproducible para comparar receta de entrenamiento, longitud de cadena de pensamiento y precision en benchmarks de matematicas y ciencia (AIME26, HMMT, IMO-Ans, GPQA-D), donde obtiene un 45,08 % de macro precision con una longitud media de 21.792 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con pesos compartidos entre pasadas (looped transformer); 6 capas prelude + 12 capas core compartidas x 3 pasadas + 6 capas coda = 48 capas efectivas |
| Parametros totales | 26.068.159.488 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite oficial; el entrenamiento uso trayectorias con L <= 32.768 tokens y la evaluacion se hizo con max_tokens = 32.768 |
| Tipos de cuantizacion | no disponible (pesos nativos en BF16, normas/escalas/queries en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (conversion bit-exacta desde Automodel DCP) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con "looping" y pesos ligados: un preludio de 6 capas, un nucleo de 12 capas que se reutiliza durante 3 pasadas y una coda de 6 capas, sumando 48 capas efectivas y 26,07B parametros. El checkpoint se convirtio de forma bit-exacta desde el formato Automodel DCP (paso 2.045 de la epoca 5), conservando pesos BF16 nativos y normas, escalas y queries en FP32. Requiere los modulos `modeling_inkling2_loop.py` y `configuration_inkling2_loop.py` incluidos en el repositorio, junto con los scripts de inferencia del proyecto Loop.

El entrenamiento es un SFT de cadena de pensamiento larga (long-CoT SFT) sobre el subconjunto de matematicas de SII-GAIR-NLP/801, filtrado a trayectorias de longitud menor o igual a 32.768 tokens con el tokenizer nativo: 13.071 trayectorias de entrenamiento y 643 de validacion. Se ejecutaron 5 epocas (hasta el paso 2.045) con tamano de lote global 32, AdamW con LR pico de 2e-5 (multiplicador de LR del router de 0,5) y semilla 42. Este checkpoint corresponde al protocolo "Method 1: Pretrained Looped MoE LLM - Weight-Tied Shared SFT". No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion posteriores.

## Capacidades

- Generacion de texto en ingles y razonamiento de cadena de pensamiento larga (hasta 32.768 tokens generados por trayectoria).
- Resolucion de problemas de matematicas competitiva a nivel de olimpiada (AIME, HMMT, IMO) y preguntas de ciencia a nivel de posgrado (GPQA-Diamond), segun los benchmarks del paper.
- Razonamiento multi-paso con trayectorias extensas (media de 21.792 tokens en la macro de 6 benchmarks).
- Capacidad de ejecutar el mismo nucleo de 12 capas en 3 pasadas, lo que permite estudiar el efecto del "looping" sobre la longitud y calidad del razonamiento.
- No se documenta soporte de tool calling, function calling, uso como agente, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion sobre "looping" en transformers: permite reproducir el experimento central del paper comparando este checkpoint (Weight-Tied Shared SFT) con los otros 15 checkpoints controlados del mismo estudio para medir el efecto del bucle sobre la longitud de la cadena de pensamiento.
- Estudio de eficiencia de razonamiento: al registrar la longitud media de trayectoria (21.792 tokens) junto con la precision, sirve para analizar la relacion coste-veracidad en modelos de razonamiento.
- Evaluacion reproducible en matematicas competitiva: los scripts del proyecto Loop y la configuracion fija (temperature=1.0, top_p=0.7, max_tokens=32.768, math-verify 0.8.0) permiten replicar las metricas avg@32 y avg@8 sobre AIME26, HMMT y IMO-Ans.
- Generacion de soluciones paso a paso para problemas de matematicas y ciencia: util en entornos academicos donde se quiera inspeccionar cadenas de razonamiento largas y auditables.
- Linea base en experimentos de destilacion o compresion de cadenas de pensamiento: permite comparar tecnicas que reduzcan la longitud de CoT frente a este checkpoint de referencia.
- Estudio de arquitecturas MoE con pesos compartidos: sirve para investigar como afecta el atado de pesos entre pasadas al rendimiento y a la huella de memoria en modelos de ~26B parametros.

## Benchmarks y rendimiento

Evaluacion de la Tabla 1 del paper con `temperature=1.0`, `top_p=0.7`, `max_tokens=32.768` y 8.720 trayectorias en 6 benchmarks, corregidas con `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 59,58 | 42,29 | 47,92 | 37,69 | 26,31 | 56,69 | 45,08 % |
| Longitud media (tokens) | 18.910 | 23.375 | 21.800 | 23.379 | 27.905 | 15.383 | 21.792 |

No se proporcionan en la informacion disponible resultados de benchmarks de modelos comparables de la misma tabla; los resultados se presentan unicamente para este checkpoint.

## Requisitos de hardware

- Con 26,07B parametros totales, los pesos en BF16 ocupan aproximadamente 52,2 GB (coincide con el tamano del repo informado), por lo que la inferencia en BF16 no cabe en una GPU consumer.
- Para inferencia en BF16 se estima que se necesita una GPU de datacenter con al menos 80 GB de VRAM (H100 80GB, A100 80GB) para los pesos, con margen adicional para cache KV y activaciones dada la ventana efectiva de hasta 32.768 tokens.
- En cuantizacion a 8 bits los pesos rondarian los 26 GB (ajustado a GPU de 40-48 GB como A6000/L40S con margen limitado); a 4 bits, unos 13-14 GB, lo que permitiria ejecucion en GPU consumer de gama alta (RTX 4090 24GB) siempre que se cuantifique y la arquitectura looped lo permita. No obstante, el modelo se distribuye solo en BF16 safetensors y no se documentan recetas de cuantizacion especificas.
- Opciones de despliegue: no se documenta soporte en vLLM, TGI, llama.cpp ni Ollama; el autor indica explicitamente que la inferencia debe realizarse con los modulos `modeling_inkling2_loop.py` y `configuration_inkling2_loop.py` del propio repositorio y los scripts del proyecto Loop.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Inkling-2-Mini-Shared | 26,07B | Entrenamiento/evaluacion hasta 32.768 tokens | Macro 45,08 % en 6 benchmarks (media de tabla) | Apache 2.0 | Hugging Face (autor chenxiaoyang893, 0 descargas) |
| Otros checkpoints del mismo estudio (15 adicionales) | no disponible | no disponible | no disponible en esta informacion | no disponible | Repositorio/proyecto Loop |
| Inkling-2-Mini-Base (checkpoint base, solo referencia) | 26,07B | no disponible | no disponible | no disponible | Mencionado en la model card; no se detalla enlace |
| Modelos MoE de ~26B similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada datos de otros modelos externos con los que comparar directamente; la comparativa natural es frente a los demas checkpoints del propio paper, que no detallan sus metricas aqui.

## Limitaciones y advertencias

- Es un checkpoint de investigacion publicado con 0 descargas y 0 likes en el momento de la ficha; no tiene validacion de la comunidad ni version estable.
- Solo declara soporte de ingles (`en`), por lo que su uso en castellano u otros idiomas no esta garantizado ni evaluado.
- No se documentan capacidades de tool calling, agentes, vision ni audio; cualquier aplicacion fuera de razonamiento matematico/cientifico debe considerarse no evaluada.
- Lenguaje de razonamiento extremadamente largo (media de 21.792 tokens por respuesta): el coste en tokens y latencia es alto para uso en produccion.
- Riesgo de alucinacion no cuantificado; la precision en IMO-Ans es solo del 26,31 %, y en GPQA-D del 56,69 %, lejos de cero error.
- El modelo requiere codigo de modelado externo (`modeling_inkling2_loop.py`, `configuration_inkling2_loop.py`) y no es compatible directamente con pipelines estandar (`pipeline: no disponible`); un despliegue en vLLM, TGI o llama.cpp exigiria adaptaciones no documentadas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el checkpoint se distribuye como artefacto de investigacion sin garantias; no se documentan sesgos especificos, pero tampoco ninguna evaluacion de seguridad ni filtros.
- La cuantizacion no esta documentada: cualquier compresion podria alterar pesos compartidos entre pasadas y degradar el comportamiento observado en benchmarks.
- El propio articulo cuestiona si el "looping" reduce realmente la longitud de cadena de pensamiento; los numeros de longitud y precision no deben extrapolarse a otras recetas.

## Enlaces

- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Inkling-2-Mini-Shared
- Paper: https://arxiv.org/abs/2612.45939
- Codigo: https://github.com/Lankshdj/Loop
- Dataset mencionado: SII-GAIR-NLP/801 (referenciado en la model card y en los tags, sin URL directa proporcionada)
- Carpeta de inferencia citada: `Model/Inkling-2-Mini-Base/` dentro del repositorio de GitHub del proyecto Loop
