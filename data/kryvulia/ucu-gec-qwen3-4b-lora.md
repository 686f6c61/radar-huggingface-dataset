# kryvulia/ucu-gec-qwen3-4b-lora

## Resumen

`kryvulia/ucu-gec-qwen3-4b-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario kryvulia en Hugging Face y, por la nomenclatura del identificador ("ucu-gec"), todo apunta a un ajuste fino orientado a corrección gramatical (grammatical error correction, GEC), presumiblemente en el marco de la Universidad Católica del Uruguay (UCU). El repositorio contiene unicamente los pesos del adaptador en formato safetensors (unos 0,1 GB), no el modelo completo, por lo que para utilizarlo es necesario cargar primero el modelo base Qwen3-4B-Instruct-2507 y aplicar el adaptador con la libreria PEFT.

El modelo hereda del base las caracteristicas arquitectonicas de la familia Qwen3: un transformer decoder-only de aproximadamente 4.000 millones de parametros, con soporte de conversacion, generacion de texto y capacidades multilingues. El adaptador en si no anade parametros de arquitectura nuevos; modifica un subconjunto de las matrices de pesos del base mediante descomposicion de bajo rango. La model card publicada por el autor esta practicamente vacia (plantilla sin rellenar), de modo que la mayoria de los datos tecnicos del ajuste (datos de entrenamiento, hiperparametros, evaluacion) no estan disponibles.

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para tareas de correccion gramatical sobre un modelo pequeno y desplegable en hardware modesto. Es util como ejemplo de flujo PEFT sobre Qwen3 y como punto de partida para quien quiera reproducir un GEC de bajo coste, pero no debe considerarse un modelo listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Qwen3 |
| Parametros totales | no disponible (adaptador de ~0,1 GB; el base Qwen3-4B tiene ~4.000 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del base Qwen3-4B-Instruct-2507 (no confirmada aqui) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0, transformers |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. LoRA congela los pesos del modelo base e inserta matrices de baja dimension (A y B) en determinadas capas lineales, de modo que solo se entrenan esas matrices auxiliares. El resultado se guarda como un fichero safetensors de pequeno tamano que se combina con el base en tiempo de carga mediante `PeftModel.from_pretrained`. La libreria declarada es PEFT 0.22.0 sobre transformers, y el pipeline es text-generation con etiqueta conversational.

El modelo base, Qwen3-4B-Instruct-2507, es un transformer decoder-only de la familia Qwen3, ajustado para instrucciones y conversacion. No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, la composicion de los datos, el rango LoRA, el alpha, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO posteriores al ajuste. La model card no documenta ningun detalle del procedimiento. Por el identificador "ucu-gec" cabe inferir un corpus de correccion gramatical, pero esto es una deduccion del nombre y no un dato confirmado por el autor.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del base Qwen3-4B-Instruct-2507.
- Ajuste especifico (presunto) para correccion gramatical y de estilo en textos, segun la nomenclatura "gec" del identificador.
- Soporte de tool calling y function calling: no confirmado para este adaptador; depende de si el ajuste preserva esas capacidades del base.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multilingues: no disponibles en la model card; el base Qwen3 es multilingue, pero el adaptador puede haber alterado ese comportamiento.
- Modo thinking (etiquetas think): no confirmado para este adaptador.
- Vision y audio: no soportados (el base es solo texto).

## Casos de uso

- Correccion gramatical de textos en produccion editorial: el adaptador se aplicaria como paso de post-procesado sobre borradores, devolviendo la version corregida; adecuado por su bajo coste de inferencia al partir de un base de 4B.
- Preprocesado de datasets para entrenamiento: limpieza ortografica y gramatical de corpus antes de usarlos en otros pipelines de NLP, aplicando el adaptador por lotes.
- Asistencia a la escritura en entornos educativos: revision de redacciones de estudiantes con sugerencias de correccion, desplegable en infraestructura local por el tamano reducido del base.
- Normalizacion de texto para sistemas de retrieval: corregir errores en consultas de usuario antes de indexarlas o buscarlas, mejorando la coincidencia lexica.
- Generacion de pares error-correccion para aumentacion de datos: usar el adaptador para producir versiones corregidas de frases con ruido y construir datasets de GEC sinteticos.
- Prototipado rapido de asistentes conversacionales en espanol: cargar el base Qwen3-4B con el adaptador en una GPU de consumo para experimentar con correccion en dialogo.
- Filtrado de calidad en pipelines de scraping: detectar y corregir texto mal formado extraido de webs antes de almacenarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion completada ni metricas (MMLU, HumanEval, GSM8K, M2, ERRANT u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa ~0,1 GB; el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8 GB en FP16, ~4-5 GB en cuantizacion de 4 bits y ~2,5-3 GB en 3 bits (estimaciones para el base, no confirmadas para este adaptador).
- GPU recomendadas: A100, H100 o L40S para despliegue concurrente; RTX 4090, RTX 3090 o RTX 4080 para uso individual en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits; en FP16 se recomienda 12-16 GB.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (soporta adaptadores LoRA), TGI y llama.cpp/Ollama fusionando el adaptador con el base previamente.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kryvulia/ucu-gec-qwen3-4b-lora | ~4.000 M (base) + adaptador | no disponible | LoRA sobre Qwen3-4B | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible aqui | Transformer denso | no disponible aqui | Hugging Face (oficial) |
| Modelos GEC especializados (p. ej. GECToR, T5-base GEC) | 0,2-0,3 mil M tipicamente | 512-1024 tokens | Seq2seq / tagging | variable | Hugging Face / GitHub |

La comparativa directa con otros adaptadores GEC no es posible sin datos de evaluacion del autor. Frente al base Qwen3-4B-Instruct-2507, este adaptador anade un ajuste de dominio pero no cambia el tamano ni la arquitectura; frente a modelos GEC clasicos como GECToR o variantes de T5, el enfoque aqui es generativo y de mayor tamano, lo que suele implicar mejor fluidez pero mayor coste de inferencia.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre datos de entrenamiento, licencia, idiomas ni evaluacion, lo que impide validar su calidad de forma objetiva.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; ademas, la licencia del adaptador debe ser compatible con la del base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion y de sobrecorreccion: al ser un modelo generativo, puede reescribir fragmentos correctos o introducir cambios no deseados en el texto.
- Sesgos heredados del base Qwen3 y del corpus de ajuste (desconocido), que pueden manifestarse en correcciones estilisticas o dialectales.
- Idiomas soportados no confirmados; el rendimiento fuera del dominio de entrenamiento (presuntamente espanol o GEC en general) es incierto.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- No apto para produccion sin una evaluacion propia sobre un conjunto de validacion representativo del caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/kryvulia/ucu-gec-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de LoRA (referencia del metodo): https://arxiv.org/abs/2106.09685
- Calculadora de impacto de ML (citada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019), citado en la model card: https://arxiv.org/abs/1910.09700
