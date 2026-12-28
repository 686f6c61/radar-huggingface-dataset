# akmaier/qwen3vl-8b-figures250k-lora

## Resumen

`qwen3vl-8b-figures250k-lora` es un conjunto de adaptadores LoRA (y variantes con el codificador visual ajustado) sobre el modelo base Qwen/Qwen3-VL-8B-Instruct, publicado por el autor akmaier. El ajuste se orienta a la generacion automatica de pies de figura (captioning) de publicaciones biomedicas, y forma parte del Estudio 2 del articulo "Can figure captions teach a vision-language model to recognise reconstruction artifacts?", presentado en SPIE Medical Imaging 2027.

El modelo resuelve la tarea de describir figuras de articulos cientificos en una o dos frases, indicando modalidad de imagen, anatomia y hallazgos o artefactos visibles. La pregunta de investigacion del articulo es si el entrenamiento con pies de figura ensena al modelo a reconocer artefactos de reconstruccion; la conclusion del estudio es que no lo hace: el ajuste mejora la coincidencia de entidades (entity-F1) pero reduce drasticamente la deteccion de artefactos frente al modelo base.

Es relevante como ejemplo metodologico de evaluacion rigurosa de LoRA sobre modelos vision-lenguaje en dominio clinico: incluye tres semillas por configuracion, evaluacion sobre 2.000 figuras de test y un analisis explicito de afirmaciones no fundamentadas (ungrounded claims). Los adaptadores se entrenaron sobre 198.512 pares figura-pie extraidos de articulos biomedicos de acceso abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (Qwen3-VL) con adaptadores LoRA; el modelo base es un transformer multimodal con codificador visual y LLM |
| Parametros totales | 8B en el modelo base Qwen3-VL-8B-Instruct; el repositorio de adaptadores ocupa 8,2 GB (incluye adaptadores y, en `fullvision_*`, pesos del codificador visual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se documentan cuantizaciones del adaptador; entrenamiento e inferencia en bf16 (pesos maestros del codificador visual en fp32 para `fullvision_*`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); `vision_base.safetensors` en las variantes `fullvision_*` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct y aplica LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales, incluido el codificador visual, manteniendo fijos los pesos preentrenados y en bf16. Se publican dos familias, cada una con tres semillas (42, 43 y 44): `lora_s*`, con solo los adaptadores, y `fullvision_s*`, que anade el entrenamiento de todos los pesos del codificador visual con learning rate 2e-6 y pesos maestros en fp32, distribuidos en `vision_base.safetensors` y que deben cargarse adicionalmente al adaptador.

El entrenamiento duro 3.000 pasos con batch size 1 y 8 pasos de acumulacion de gradiente, learning rate 1e-4, 3 % de warm-up e imagenes ajustadas por letterbox a 768 px. Los datos son 198.512 pares figura-pie obtenidos de articulos biomedicos de acceso abierto: las regiones de figura se detectaron con DocLayout-YOLO y se anclaron a su pie "Figure N". El dataset no se distribuye. La instruccion usada en entrenamiento y evaluacion pide al modelo actuar como experto en imagen medica y describir la figura en una o dos frases, indicando modalidad, anatomia y artefactos o errores visibles, de forma concisa y factual.

## Capacidades

- Generacion de texto a partir de imagen (image-text-to-text) orientada a la descripcion de figuras cientificas y medicas.
- Identificacion de modalidad de imagen y anatomia en figuras biomedicas.
- Descripcion concisa en una o dos frases siguiendo una instruccion especifica de estilo.
- Rotulado de hallazgos y artefactos, aunque con deteccion fiable muy limitada tras el ajuste.
- Capacidades heredadas de Qwen3-VL-8B-Instruct no verificadas en este adaptador (razonamiento, codigo, tool calling, agentes, multilingue); no hay evaluacion de estas capacidades en la informacion disponible.
- No dispone de modo de pensamiento ni de salidas de audio documentadas; no se menciona soporte de etiquetas think.

## Casos de uso

- Anotacion semi-automatica de corpus de figuras biomedicas: el adaptador genera descripciones iniciales en una o dos frases para figuras extraidas de articulos de acceso abierto, que despues se revisan manualmente. Es adecuado porque se entreno especificamente sobre 198.512 pares figura-pie de ese dominio y logra entity-F1 de 0,506 frente a 0,298 del modelo base.
- Indexacion y busqueda semantica de figuras en repositorios scientificos: las descripciones generadas sirven como metadatos textuales para localizar imagenes por modalidad o anatomia dentro de un archivo editorial.
- Estudio metodologico de evaluacion de VLM: el repositorio sirve como referencia reproducible (tres semillas, test de 2.000 figuras, metrica de afirmaciones no fundamentadas) para investigar si el captioning ensena reconocimiento de artefactos.
- Generacion de borradores de pie de figura en flujos editoriales de revistas: el adaptador imita el estilo de los pies originales y reduce el trabajo inicial del editor, siempre con revision humana obligatoria.
- Filtrado y clasificacion de figuras por modalidad en pipelines de curation de datos: las descripciones permiten etiquetar automaticamente imagenes radiologicas, de resonancia o de microscopia a partir de figuras ya detectadas con DocLayout-YOLO.
- Investigacion sobre seguridad y alucinacion en modelos medicos: el repositorio incluye metricas de afirmaciones no fundamentadas (0,76 en `lora_s*`, 0,85 en `fullvision_s*`), util como banco de pruebas para medir y mitigar alucinaciones en descripcion de imagenes clinicas.

## Benchmarks y rendimiento

Evaluacion del articulo sobre 2.000 figuras de test no vistas y recall sobre las 298 figuras cuyo pie indica presencia de artefacto. Media mas menos desviacion tipica sobre tres semillas; el modelo base es una unica ejecucion.

| Condicion | Entity-F1 | Afirmaciones de artefacto (% de figuras) | Fraccion no fundamentada de afirmaciones | Recall de artefacto (%) |
|---|--:|--:|--:|--:|
| Modelo base sin ajuste | 0,298 | 19,25 | 0,96 | 48,3 |
| `lora_s*` | 0,506 ± 0,007 | 0,48 ± 0,08 | 0,76 ± 0,15 | 13,1 ± 1,2 |
| `fullvision_s*` | 0,479 ± 0,010 | 0,45 ± 0,20 | 0,85 ± 0,04 | 12,1 ± 1,3 |

Sin la palabra "artifact" impresa en la figura, el recall tras el ajuste baja al 6-8 % en todos los modelos en bf16 evaluados en el articulo. Los resultados se obtuvieron en NVIDIA RTX PRO 6000 y A40; las salidas pueden variar ligeramente en otro hardware. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-VL-8B-Instruct en bf16 requiere del orden de 16-18 GB para los 8B parametros mas el codificador visual y el overhead de activaciones; los adaptadores anaden una fraccion pequena, y `fullvision_*` debe restaurar el codificador visual en fp32, lo que incrementa la memoria. No se dan cifras oficiales en la model card.
- GPU recomendadas: las evaluaciones del articulo se realizaron en NVIDIA RTX PRO 6000 y A40, ambas con memoria suficiente para bf16 a 768 px.
- Consumo en GPU de consumo: no hay datos oficiales; por el tamano del modelo base (8B en bf16) se requiere una GPU de mas de 16 GB, situacion habitual en RTX 4090 (24 GB). En RTX 3090/4090 puede caber con precision reducida; no esta documentado por el autor.
- Opciones de despliegue: el ejemplo de carga usa `transformers` (`AutoProcessor`, `AutoModelForImageTextToText`), `peft` (`PeftModel`) y `safetensors` para cargar `vision_base.safetensors`, con `torch.autocast("cuda", dtype=torch.bfloat16)` y decodificacion greedy. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, requiere el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `akmaier/qwen3vl-8b-figures250k-lora` (este) | 8B base + LoRA | No disponible | Entity-F1 0,506; recall de artefacto 13,1 % | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | No disponible | Entity-F1 0,298; recall de artefacto 48,3 % en el mismo test | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otros adaptadores de captioning medico sobre Qwen-VL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de captioning biomedico de figuras con la misma evaluacion.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica explicitamente "Research use only. Not for clinical use".
- No reconoce artefactos de forma fiable: la conclusion del articulo es que el captioning no ensena al modelo a identificar artefactos de reconstruccion; tras el ajuste, el recall cae del 48,3 % al 13,1 % (y al 6-8 % si la palabra "artifact" no aparece impresa en la figura).
- Alucinacion documentada: el modelo puede afirmar hallazgos que la imagen no muestra; la fraccion no fundamentada de afirmaciones es 0,76 en `lora_s*` y 0,85 en `fullvision_s*`.
- Sesgo hacia el estilo de pie de figura: el adaptador reproduce el estilo de los pies de articulos biomedicos, lo que puede dar una apariencia de rigor medico a descripciones erroneas.
- Dependencia del modelo base: es un adaptador PEFT que no funciona sin Qwen3-VL-8B-Instruct; para `fullvision_*` es obligatorio cargar `vision_base.safetensors` ademas del adaptador.
- Idiomas no especificados en el repositorio; el prompt y los datos de entrenamiento estan en ingles.
- Resultados sensibles al hardware y a la precision: las cifras se obtuvieron en RTX PRO 6000 y A40 en bf16 y pueden variar en otras GPU.
- Datos de entrenamiento no distribuidos, lo que limita la reproducibilidad completa del ajuste.
- Sin datos de contexto maximo, cuantizaciones ni rendimiento general fuera de la tarea de captioning.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akmaier/qwen3vl-8b-figures250k-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Articulo: A. Maier, L. Kachelriess, S. Bayer, M. Zaiss, "Can figure captions teach a vision-language model to recognise reconstruction artifacts?", Proc. SPIE Medical Imaging 2027 (in press)
- Detector de layout mencionado en el entrenamiento: DocLayout-YOLO (sin enlace proporcionado en la informacion disponible)
