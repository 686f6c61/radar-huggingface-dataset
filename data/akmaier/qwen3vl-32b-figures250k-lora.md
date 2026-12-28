# akmaier/qwen3vl-32b-figures250k-lora

## Resumen

`akmaier/qwen3vl-32b-figures250k-lora` es un conjunto de adaptadores LoRA entrenados sobre el modelo vision-language `Qwen/Qwen3-VL-32B-Instruct` para generar pies de figura de publicaciones biomédicas. Lo publica el autor akmaier como material suplementario del articulo *Can figure captions teach a vision–language model to recognise reconstruction artifacts?* (Proceedings of SPIE Medical Imaging 2027, en prensa), firmado por A. Maier, L. Kachelrieß, S. Bayer y M. Zaiss.

El modelo resuelve una tarea concreta de image-text-to-text: dado un recorte de figura de un articulo cientifico, producir una descripcion breve (una o dos frases) que identifique modalidad de imagen y anatomia, y señale hallazgos, artefactos o errores. La hipotesis que evalua el estudio es si el entrenamiento con pies de figura enseña al modelo a reconocer artefactos de reconstruccion; la conclusion del autor es que no, con una caida de la sensibilidad a artefactos del 50,7 % del modelo base al 8,1–14,0 % tras el ajuste.

Es relevante ahora porque el repositorio es un caso de estudio reproducible de fine-tuning de un VLM de 32B con LoRA, QLoRA y desbloqueo del codificador visual, publicado bajo Apache 2.0 junto al modelo base. No obstante, es un adaptador de investigacion con 0 descargas y 0 likes en el momento de la consulta, y no cuenta con datos de entrenamiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-VL-32B-Instruct (vision-language transformer) con adaptadores LoRA (PEFT) |
| Parametros totales | No disponible el desglose exacto; el modelo base es de 32B y el repo pesa 12,3 GB |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible en la ficha; heredada del base Qwen3-VL-32B-Instruct, sin dato explicito |
| Tipos de cuantizacion | Variantes bf16 (lora_s*, fullvision_s*) y QLoRA sobre base cuantizado a 4 bits (lora4bit_s*) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | safetensors (adaptadores PEFT; `vision_base.safetensors` adicional en variantes fullvision) |

Variantes publicadas:

| Subcarpeta | Descripcion | Precisión |
|---|---|---|
| `lora_s42`, `lora_s43`, `lora_s44` | LoRA rango 16, alpha 32, dropout 0,05, en todas las capas lineales incluido el encoder visual; pesos preentrenados congelados | bf16 |
| `fullvision_s42`, `fullvision_s43`, `fullvision_s44` | Igual que el anterior mas todos los pesos del encoder visual entrenados (lr 2e-6, pesos maestros fp32) | bf16 + fp32 |
| `lora4bit_s42`, `lora4bit_s43`, `lora4bit_s44` | LoRA entrenado sobre el modelo base cuantizado a 4 bits (QLoRA) | 4 bits |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen3-VL-32B-Instruct`, un modelo vision-language de 32.000 millones de parametros que procesa imagen y texto y devuelve texto. El ajuste emplea LoRA de rango 16 con alpha 32 y dropout 0,05 sobre todas las capas lineales, incluido el codificador visual del modelo base, manteniendo congelados los pesos preentrenados. En la variante `fullvision` se liberan ademas todos los pesos del encoder visual con una tasa de aprendizaje de 2e-6 y pesos maestros en fp32; la variante `lora4bit` entrena sobre la version cuantizada a 4 bits del base.

El entrenamiento se hizo en 3.000 pasos, batch size 1 con 8 pasos de acumulacion de gradiente, tasa de aprendizaje 1e-4, 3 % de warm-up e imagenes redimensionadas con letterbox a 768 px. Los datos son 198.512 pares figura-titulo extraidos de articulos biomedicos de acceso abierto: las regiones de figura se detectaron con DocLayout-YOLO y se ancoraron a su titulo "Figure N". El dataset no se distribuye. Se publican tres semillas (42, 43 y 44).

La instruccion usada en entrenamiento y evaluacion es fija y esta documentada en la model card: pedir al modelo que actue como experto en imagen medica y describa la figura en una o dos frases, indicando modalidad, anatomia y cualquier hallazgo, artefacto o error de forma concisa y factual. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto a partir de imagen y texto (image-text-to-text) en lenguaje tecnico de descripciones de figuras biomedicas.
- Identificacion de modalidad de imagen (CT, MRI, radiografia, etc.) y anatomia cuando es reconocible.
- Descripcion breve de hallazgos y de artefactos o errores visibles en la imagen.
- Adaptadores intercambiables de 9 variantes (3 esquemas de entrenamiento x 3 semillas) para reproducibilidad.
- Razonamiento visual en un solo turno orientado a la generacion de pies de figura; no se documenta soporte de tool calling, function calling ni flujos de agente.
- Capacidades multilingues del base no documentadas; la instruccion de entrenamiento y evaluación esta en ingles.
- Variante QLoRA utilizable sobre una base cuantizada a 4 bits, practica para reducir huella de VRAM.
- No se documenta modo de pensamiento visible ni procesamiento de audio.

## Casos de uso

- **Catalogacion de figuras en repositorios editoriales**: pasar los recortes de figura de un articulo a traves del modelo para generar pies de figura preliminares que un documentalista revisa, aprovechando la instruccion entrenada para obtener descripciones concisas y factuales.
- **Anotacion automatica de datasets de imagen medica**: usar las salidas como propuestas iniciales de etiqueta textual en pipelines de curación de datos, siempre con verificacion humana, dado que el modelo describe el estilo del pie de figura original.
- **Replicacion del estudio sobre percepcion de artefactos**: comparar las tres variantes (`lora`, `fullvision`, `lora4bit`) y las tres semillas para reproducir la evaluacion de entity-F1, tasa de afirmaciones de artefacto y recall, documentada en el articulo SPIE.
- **Investigacion sobre grounding en VM**L: analizar la fraccion no fundamentada de afirmaciones (0,81–0,93 en el estudio frente a 0,95 del base) como metrica de control cuando se entrena un modelo conTexto-discusion precedente.` Especificamente un caso de benchmark de evaluacion.
- **Herramienta docente o de formacion**: mostrar a estudiantes de imagen medica como un VLM describe imagenes y donde falla, usando la advertencia de que no reconoce artefactos de forma fiable para ilustrar el gap entre descripcion y diagnostico.
- **Generacion de texto explicativo multi-turno**: aprovechar la ventana amplia del base para conversaciones de varios turnos sobre una figura concreta, aunque el entrenamiento solo cubre la respuesta de una o dos frases y los idiomas del base no estan verificados.

## Benchmarks y rendimiento

El articulo reporta evaluacion sobre 2.000 figuras de test retenidas (entity-F1 y porcentaje de figuras con afirmaciones de artefacto) y sobre las 298 figuras de test cuyo pie declara un artefacto presente (recall). Media y desviacion tipica sobre tres semillas; el modelo base es una sola ejecucion.

| Condicion | entity-F1 | Afirmaciones de artefacto (% figuras) | Fraccion no fundamentada | Recall de artefactos (%) |
|---|---|---|---|---|
| Modelo base sin ajuste | 0,345 | 14,70 | 0,95 | 50,7 |
| `lora_s*` | 0,447 ± 0,082 | 0,42 ± 0,23 | 0,81 ± 0,16 | 8,1 ± 6,8 |
| `fullvision_s*` | 0,459 ± 0,091 | 0,37 ± 0,13 | 0,89 ± 0,10 | 10,7 ± 7,6 |
| `lora4bit_s*` | 0,526 ± 0,010 | 0,48 ± 0,43 | 0,93 ± 0,12 | 14,0 ± 1,3 |

Sin la palabra "artifact" impresa en la figura, el recall tras el ajuste cae al 6–8 % para todos los modelos bf16 del articulo. Los resultados se obtuvieron en NVIDIA RTX PRO 6000 y A40; el autor advierte de que las salidas pueden variar ligeramente en otro hardware.

## Requisitos de hardware

- **VRAM estimada en inferencia**: el modelo base a bf16 requiere del orden de 64 GB de VRAM, mas los tensores de activación; el repo pesa 12,3 GB porque solo contiene adaptadores y, en las variantes `fullvision`, los pesos del encoder visual. Con la variante QLoRA es posible reducir la huella, pero no se da cifra exacta en la informacion disponible.
- **GPU recomendadas**: el articulo cita NVIDIA RTX PRO 6000 y A40 como hardware de evaluacion; A100 80 GB o H100 80 GB son candidatas logicas para bf16 pero no figuran en la documentacion.
- **Consumer GPU**: con 32B a bf16 no cabe en GPUs de consumo como RTX 4090 (24 GB) sin cuantizacion; la variante `lora4bit` sobre base cuantizada a 4 bits acerca el modelo al rango de 20–24 GB, aunque el dato no esta verificado en la ficha.
- **Opciones de despliegue**: la model card proporciona un script con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`), `peft.PeftModel`, `huggingface_hub` y `safetensors`, en autocast bf16 y decodificacion greedy. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI, ni el formato GGUF.
- **Latencia y throughput**: no disponibles. Los resultados fueron obtenidos en hardware profesional sin que se reporten cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3vl-32b-figures250k-lora` | 32B + LoRA | no disponible | entity-F1 0,447–0,526 segun variante; recall de artefactos 8,1–14,0 % | Apache 2.0 | Repo publico en HF para investigacion |
| `Qwen/Qwen3-VL-32B-Instruct` (base, sin ajustar) | 32B | no disponible | entity-F1 0,345; recall de artefactos 50,7 % (en el test del articulo) | Apache 2.0 | Modelo base publico en HF |
| Adaptadores LoRA alternativos sobre Qwen3-VL-32B | no disponible | no disponible | no disponible | no disponible | no disponibles en la informacion |

En el dominio de vision medica general existen otros VLM (p. ej., MedGemma o LLaVA-Med) que no aparecen en la informacion proporcionada, por lo que no se incluyen valores.

## Limitaciones y advertencias

- **Uso investigacion unicamente. No apto para clinica.** El propio autor lo indica de forma explicita.
- **No reconoce artefactos de forma fiable**: el recall cae del 50,7 % (base) al 8,1–14,0 % tras el ajuste, incluso cuando el pie de figura original los menciona. Sin la palabra "artifact" en la imagen baja al 6–8 %.
- **Alucinacion**: entre el 81 % y el 93 % de las afirmaciones de artefacto son no fundamentadas (la imagen no muestra lo que el texto afirma); el modelo imita el estilo del pie de figura original y puede inventar hallazgos.
- **Sesgos y dominio**: entrenado con pies de figura de articulos de acceso abierto, con una instruccion fija en ingles; no se documenta cobertura de idiomas distintos del ingles ni de anatomias o modalidades que no aparezcan en ese corpus.
- **Reproducibilidad del dataset**: los 198.512 pares figura-titulo no se distribuyen, por lo que el entrenamiento no es reproducible por terceros.
- **Semilla y varianza**: el recall y la fraccion no fundamentada varian notablemente entre semillas (desviacion estandar de hasta 7,6 puntos en recall).
- **Licencia Apache 2.0**: heredada del base; el autor la declara, pero conviene verificar los terminos del modelo base por si cambian en versiones posteriores.
- **Repo con 0 descargas y 0 likes**: no ha sido validado por una comunidad amplia; la evaluación procede unicamente del articulo.
- **Caveat de contexto**: no se documenta la ventana de contexto efectiva del adaptador; asumir la del base sin verificar en produccion.
- **Hardware**: los resultados se obtuvieron en RTX PRO 6000 y A40; el autor advierte de diferencias con otro hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akmaier/qwen3vl-32b-figures250k-lora
- Modelo base Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Articulo citado: A. Maier, L. Kachelrieß, S. Bayer, M. Zaiss, "Can figure captions teach a vision–language model to recognise reconstruction artifacts?", Proc. SPIE Medical Imaging 2027 (in press) — sin DOI disponible en la informacion.
- Detector DocLayout-YOLO mencionado en el entrenamiento — sin enlace proporcionado.
