# B4BUK4/vizwiz-alttext-lora-v3-final

## Resumen

`B4BUK4/vizwiz-alttext-lora-v3-final` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Salesforce/blip2-opt-2.7b` para generar texto alternativo (alt-text) accesible a partir de imagenes, orientado a fotografias tomadas por personas ciegas o con baja vision. Lo publica el usuario B4BUK4 en Hugging Face con licencia MIT y pipeline `image-to-text`, y combina el conjunto VizWiz-Captions con OCR (RapidOCR) para que las descripciones incluyan el texto legible presente en la escena.

El adaptador ajusta las proyecciones de atencion q, k, v y out del modelo base, e incorpora un componente OCR V3 y una señal explicita de "unclear" para que el modelo indique cuando una imagen es demasiado borrosa para describirla con fiabilidad. El autor reporta metricas sobre 7.750 muestras de validacion: 72,45 CIDEr, 0,7528 CLIPScore, 72,82 % de adopcion de OCR, 75,10 % de recall de la etiqueta unclear y un 24,74 % de sustantivos no supervisados conscientes de OCR.

Su relevancia es acotada pero concreta: ocupa el nicho de alt-text asistido para accesibilidad con requisitos de OCR y de abstención ante imagenes degradadas, un caso frecuente en el benchmark VizWiz, donde las fotos suelen estar mal encuadradas, borrosas o con iluminacion deficiente. El repositorio ocupa 1,7 GB y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BLIP-2 con Q-Former (32 embeddings de consulta) + LLM OPT-2.7B; adaptador LoRA en q, k, v y out |
| Parametros totales | No disponible (el adaptador LoRA se distribuye sobre el base de 2.700 M de parametros aproximados de OPT-2.7B mas el Q-Former) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors del adaptador PEFT) |
| Idiomas soportados | No disponible (entrenado sobre VizWiz-Captions, presumiblemente ingles; no confirmado) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PEFT/LoRA); requiere el modelo base `Salesforce/blip2-opt-2.7b` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT sobre `Salesforce/blip2-opt-2.7b`. BLIP-2 acopla un codificador visual con un Q-Former de 32 consultas que proyectan las caracteristicas visuales al espacio de embeddings de un LLM de lenguaje, en este caso OPT-2.7B. El adaptador V3 ajusta las proyecciones q, k, v y out de la atencion, y se combina con una rama de OCR (RapidOCR) y una senal de "unclear" para decidir si conviene abstenerse de describir.

El entrenamiento parte de VizWiz-Captions (captions generadas por personas con discapacidad visual) junto con texto extraido mediante RapidOCR. No hay informacion disponible sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF/DPO ni los hiperparametros del LoRA (rango, alpha, learning rate). El autor documenta un conjunto de validacion de 7.750 muestras con las metricas ya citadas. La model card indica una nota de inferencia obligatoria: pasar `eos_token_id=2` y generar inyectando directamente los 32 embeddings del Q-Former mediante `language_model.generate(inputs_embeds=...)`.

## Capacidades

- Generacion de descripciones de imagenes en formato alt-text a partir de imagenes de escena real.
- Integracion de OCR en la descripcion: el modelo incorpora texto leido (por ejemplo, etiquetas, senales o envases) con una tasa de adopcion del 72,82 % en validacion.
- Deteccion de imagenes no describibles ("unclear") con un 75,10 % de recall en validacion, para no inventar contenido cuando la foto es demasiado borrosa.
- Generacion de sustantivos no supervisados conscientes de OCR en el 24,74 % de los casos (metrica reportada por el autor).
- No se documentan capacidades de tool calling, function calling, agentes, multi-step reasoning ni modo de pensamiento (thinking).
- No se documentan capacidades de vision adicionales (deteccion de objetos, segmentacion, VQA) ni de audio.
- Capacidades multilingues no documentadas; el entrenamiento se apoya en VizWiz-Captions, un dataset de origen en ingles.

## Casos de uso

- Alt-text automatico en plataformas de accesibilidad: el modelo genera descripciones breves de imagenes subidas por usuarios y puede insertarse en un pipeline previo a la publicacion, con el aviso de revision humana para imagenes dudosas.
- Lectores de pantalla y aplicaciones moviles de asistencia: se usa la imagen capturada por la camara y se devuelve una descripcion con el texto de la escena leido por OCR, util para personas con baja vision.
- Moderacion de contenido y control de calidad de datasets: la senal "unclear" permite filtrar imagenes demasiado borrosas antes de incorporarlas a procesos de etiquetado.
- Enriquecimiento de catalogos y comercio electronico: descripciones automaticas que incluyen texto visible en etiquetas y envases, aprovechando la rama OCR.
- Indexacion y busqueda multimodal: generar alt-text indexable para archivos de imagen de una organizacion, con el texto extraido anadido al indice.
- Evaluacion comparativa de alt-text en investigacion: emplear la metrica CIDEr y CLIPScore del autor (72,45 y 0,7528 sobre n=7.750) como linea base reproducible para nuevos adaptadores sobre BLIP-2.
- Prototipado en entornos con recursos limitados: al ser un adaptador LoRA puede cargarse sobre el base en una unica GPU consumer o profesional, con los requisitos de memoria del OPT-2.7B.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CIDEr | 72,45 | Validacion, n = 7.750 |
| CLIPScore | 0,7528 | Validacion, n = 7.750 |
| Adopcion de OCR | 72,82 % | Validacion, n = 7.750 |
| Recall de "unclear" | 75,10 % | Validacion, n = 7.750 |
| Sustantivos no supervisados conscientes de OCR | 24,74 % | Validacion, n = 7.750 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval, GSM8K o comparativas con otros modelos) en la informacion disponible. Los cinco valores anteriores son los unicos reportados por el autor y no tienen comparacion publicada en el repositorio.

## Requisitos de hardware

- El adaptador PEFT se distribuye en safetensors; para inferencia hay que cargar `Salesforce/blip2-opt-2.7b` (unos 2.700 M de parametros en el LLM, mas el Q-Former y el codificador visual).
- VRAM estimada: no disponible de forma explicita; el modelo base BLIP-2 OPT-2.7B suele requerir del orden de 6-8 GB en FP16/BF16 si se carga completo, aunque no hay cifras publicadas en la info disponible.
- GPU recomendadas: no disponibles; por tamano del base encajan GPU consumer como RTX 3090 o 4090 y GPU profesionales como A100 o H100, siempre que se ajuste la precision o se use cuantizacion.
- Despliegue: PEFT + transformers (el README exige cargar `language_model.generate(inputs_embeds=...)` e inyectar los 32 embeddings del Q-Former con `eos_token_id=2`), y en general la pila de transformers compatible con BLIP-2. No hay instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B4BUK4/vizwiz-alttext-lora-v3-final | LoRA sobre OPT-2.7B (aprox. 2.700 M) | No disponible | CIDEr 72,45; CLIPScore 0,7528 (validacion propia, n=7.750) | MIT | Hugging Face, 0 descargas |
| Salesforce/blip2-opt-2.7b | Aprox. 2.700 M (OPT) + Q-Former | No disponible | No disponible en la info | No disponible | Base publica de BLIP-2 sobre la que se entrena el adaptador |
| Otros adaptadores LoRA sobre BLIP-2 | No disponible | No disponible | No disponible | No disponible | No se conocen comparables en la info suministrada |

No se dispone de datos suficientes para comparar con alternativas de alt-text o VQA de la misma categoria; los datos de comparacion son no disponibles.

## Limitaciones y advertencias

- Riesgo de alucinacion: al basarse en captions crowd-sourced de VizWiz, el modelo puede generar descripciones plausibles pero incorrectas cuando la imagen es confusa.
- Entrenado sobre VizWiz-Captions, un conjunto small y ruidoso; puede fallar con texto pequeno o curvo, segun indica el autor.
- Tasa de falsos "unclear" del 3-4 % reportada por el autor: el modelo se abstiene a veces en imagenes borderline que si podrian describirse.
- No debe usarse para decisiones medicas, criticas de seguridad o navegacion sin verificacion humana, tal como advierte la model card.
- La inferencia requiere pasos espeficos (inyectar los 32 embeddings del Q-Former y fijar `eos_token_id=2`); un uso incorrecto degrada la calidad.
- Licencia MIT, permisiva para uso comercial, pero sujeta tambien a la licencia del modelo base `Salesforce/blip2-opt-2.7b`, que no se detalla en la info disponible.
- Idiomas soportados no documentados; se desconoce si el modelo produce alt-text en castellano u otros idiomas.
- El repositorio tiene 0 descargas y 0 likes, creado el 31 de diciembre de 2026 y actualizado el 1 de enero de 2027: es un artefacto reciente sin validacion externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B4BUK4/vizwiz-alttext-lora-v3-final
- Modelo base: https://huggingface.co/Salesforce/blip2-opt-2.7b
- Paper BLIP-2 (referencia del base): no disponible en la busqueda realizada
- Paper VizWiz-Captions (referencia del dataset): no disponible en la busqueda realizada
- Repositorio del autor: no disponible
- Demo: no disponible
