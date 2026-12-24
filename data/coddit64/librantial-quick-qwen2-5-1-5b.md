# coddit64/librantial-quick-qwen2.5-1.5b

## Resumen

Librantial Quick Qwen2.5-1.5B es un adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct desarrollado por Coddit64 (estudio de software e IA responsable del producto Librantial) y publicado en Hugging Face con licencia Apache 2.0. Su proposito es convertir una afirmacion o "claim" en un analisis argumentativo equilibrado: exactamente 3 argumentos a favor y 3 en contra, devueltos como un unico objeto JSON compacto, sin veredicto ni puntuacion global.

El modelo no es un analista de produccion, sino un artefacto educativo e investigador que demuestra hasta donde puede llevar un fine-tune de 1.5B parametros el formato y la postura editorial de Librantial (charity principle, steelmanning de ambas posturas, ausencia de datos inventados). El repositorio incluye el adaptador PEFT en safetensors (74 MB), el tokenizador y plantilla ChatML de Qwen2.5 y una version cuantizada GGUF Q4_K_M para llama.cpp.

Es relevante porque ejemplifica un patron muy practico: usar LoRA/QLoRA de bajo rango (r=16, 1.18% de parametros entrenables) sobre un modelo pequeno para forzar una estructura de salida rigida y verificable por regex, algo util en pipelines que necesitan JSON estricto sin desplegar un modelo grande. La longitud de contexto no aparece explicita en la model card; hereda la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16) sobre transformer Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.5B en el modelo base; 1.18% entrenables en el adaptador |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (pesos del adaptador fundidos/exportados); adaptador safetensors en precision original |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, 74 MB) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado sobre Qwen/Qwen2.5-1.5B-Instruct mediante LoRA/QLoRA, con un 1.18% de parametros entrenables. La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-1.5B, con el tokenizador y la plantilla ChatML del modelo base. El repositorio pesa 2.1 GB, resultado de combinar el adaptador con la exportacion GGUF.

El entrenamiento se realizo sobre datos sinteticos (`synthetic-data`) orientados a argumentacion (`argumentation`). El autor documenta que el system prompt usado en entrenamiento, evaluacion e inferencia es exactamente el mismo y exige un unico objeto JSON con las claves `pros` y `cons`, ids `p1`-`p3` y `c1`-`c3`, titulos de 8 palabras maximo, descripciones de 2 a 4 frases y 80 palabras maximo, puntos distintos entre si, steelmanning de cada lado y prohibicion expresa de inventar estadisticas, estudios, fechas, citas o URLs. El autor menciona ademas un "judge rubric" que penaliza la longitud y la confianza, y una decodificacion greedy en el banco de pruebas. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; no disponible.

## Capacidades

- Generacion de texto en ingles con salida estructurada JSON estricta (sin markdown, sin fences, sin preambulo).
- Analisis argumentativo: produce 3 pros y 3 cons de igual peso sobre una afirmacion, con titulos cortos y descripciones razonadas.
- Postura de steelman (caridad argumentativa): cada lado se argumenta en su version mas fuerte.
- Razonamiento por principios, mecanismos, trade-offs y consecuencias, con instruccion explicita de no fabricar datos.
- Salida compatible con endpoints (tag `endpoints_compatible`) y con la pipeline `text-generation`.
- No dispone de tool calling, vision, audio ni modo thinking documentados.
- Multilingue: solo ingles.

## Casos de uso

- Analisis de afirmaciones en un producto editorial: dado un "claim" de usuario, el modelo devuelve el JSON de 3 pros y 3 cons para renderizarlo en una UI de dos columnas tipo ledger. La rigidez del esquema reduce el parseo defensivo en backend.
- Prototipado de funcionalidades de debate o fact-checking argumental: util como baseline de bajo coste antes de escalar a un modelo mayor; permite validar prompt, esquema JSON y rubric de evaluacion con inferencia en CPU o en una GPU consumer.
- Etiquetado y aumentacion de datos sinteticos: generar pares argumentales equilibrados sobre un corpus de afirmaciones para alimentar clasificadores o datasets de entrenamiento de modelos mayores.
- Investigacion en fine-tuning eficiente: el repositorio sirve de referencia reproducible de LoRA r=16 sobre Qwen2.5 con un 1.18% de parametros entrenables y un objetivo de salida verificable por regex.
- Redaccion asistida de notas de decision: para equipos que necesitan listar pros y cons de una propuesta tecnica (por ejemplo, migrar de libreria o arquitectura) en un formato consistente que luego se integra en un documento o ticket.
- Educacion y formacion en pensamiento critico: mostrar al usuario una version caritativa de la postura contraria a la suya, con formato fijo que evita respuestas grandilocuentes o con conclusiones de tipo "ganador".
- Deteccion temprana de alucinacion: el flag mecanico por regex sobre estadisticas, estudios y URLs permite filtrar salidas sospechosas en un pipeline de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si documenta cualitativamente que el modelo reproduce el formato y la postura de Librantial, y que un modelo de 1.5B tiene un techo claro en la calidad del analisis; no se proporcionan metricas numericas.

## Requisitos de hardware

- El adaptador LoRA safetensors ocupa 74 MB; los pesos del modelo base Qwen2.5-1.5B en bf16 suman del orden de 3 GB, por lo que la inferencia con adaptador requiere cargar el base y el adaptador conjuntamente.
- La exportacion GGUF Q4_K_M reduce los pesos del adaptador exportado a un tamano apto para CPU y GPU consumer; el autor no indica el tamano exacto del archivo GGUF.
- VRAM estimada: unos 3-4 GB en bf16 con el modelo base mas el adaptador, mas la cache KV; del orden de 1-2 GB con el GGUF Q4_K_M.
- GPU recomendadas: cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), y tambien en A100/H100 para despliegue en lote; el modelo es lo bastante pequeno para ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: `transformers` + PEFT con `adapter_model.safetensors`, y llama.cpp mediante `librantial-quick-lora-Q4_K_M.gguf`; el autor no documenta despliegues con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el autor indica decodificacion greedy en su banco de pruebas, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Librantial Quick Qwen2.5-1.5B | 1.5B (LoRA r=16, 1.18% entrenable) | no disponible | 3 pros + 3 cons en JSON estricto, ingles | Apache 2.0 | Hugging Face (754 descargas, 1 like) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible en esta ficha | Asistente generalista, multilingue | Apache 2.0 | Hugging Face (modelo base oficial) |
| Modelos 1.5B de la familia Qwen2.5 | 1.5B | no disponible en esta ficha | Base/instruct generalista | Apache 2.0 | Hugging Face |

No hay benchmarks publicados de Librantial Quick que permitan comparar rendimiento numerico con alternativas; el autor presenta el modelo como artefacto educativo, no como sustituto de un analista de produccion.

## Limitaciones y advertencias

- El autor lo describe explicitamente como "artefacto educativo / de investigacion", no como el analista de produccion de librantial.com.
- Solo soporta ingles; cualquier afirmacion en castellano u otro idioma queda fuera del objetivo de entrenamiento.
- La prohibicion de inventar estadisticas, estudios o URLs es una regla de prompt mas un filtro por regex, no una garantia semantica: el modelo puede fabricar contenido convincente.
- Sesgos heredados del modelo base Qwen2.5-1.5B-Instruct y del dataset sintetico generado por un tercero no auditado.
- Riesgo de alucinacion relevante por el tamano (1.5B) y por el objetivo de producir afirmaciones concretas.
- La salida JSON puede desviarse del esquema (puntos repetidos, descripciones fuera de longitud, texto extra) si la temperatura no es baja; el autor recomienda decodificacion greedy.
- La licencia Apache 2.0 del adaptador no exime de respetar la licencia del modelo base Qwen2.5-1.5B-Instruct; revisar sus condiciones antes de uso comercial.
- El contexto maximo no esta documentado en la model card; conviene verificar el del modelo base y validar el comportamiento en entradas largas.
- La model card menciona un archivo `librantial-quick-lora-Q4_K_M.gguf`; confirmar la integridad y el modo de carga antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coddit64/librantial-quick-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Sitio del producto: https://librantial.com
- Autor (Coddit64): https://coddit64.com
- Post de lanzamiento "Librantial: Your Argument Deserves a Fair Fight": https://coddit64.com/blog/librantial-fair-fight
