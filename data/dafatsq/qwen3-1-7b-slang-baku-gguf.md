# dafatsq/qwen3-1.7b-slang-baku-gguf

## Resumen
`dafatsq/qwen3-1.7b-slang-baku-gguf` es un ajuste fino de Qwen3-1.7B (Qwen, Alibaba) orientado a la normalizacion de texto en indonesio: convierte frases informales con jerga (*slang*) a indonesio formal, anade un glosario de terminos y clasifica el registro. Lo desarrolla el usuario `dafatsq` en el marco del proyecto academico CAK4KBB3 2026-1 — Proyek 2: Fine-Tuning Local LLM de la Telkom University.

El modelo se entrena con QLoRA sobre `unsloth/Qwen3-1.7B-unsloth-bnb-4bit` y se distribuye unicamente en formato GGUF cuantizado Q4_K_M (1,03 GiB), pensado para ejecucion local con llama.cpp u Ollama. La relevancia practica reside en su salida estructurada en tres lineas (Baku, Glosarium, Register) con una tasa de cumplimiento de formato del 97,74 % sobre 619 filas de evaluacion, lo que lo hace util como modulo de preprocesado de texto indonesio en pipelines de PLN.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B; detalles internos no disponibles) |
| Parametros totales | No disponible (el repo indica que el recuento de parametros no esta verificado; el nombre del modelo apunta a 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso de llama.cpp emplea `--ctx-size 1024` |
| Tipos de cuantizacion | Q4_K_M (unico artefacto publicado) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen3-1.7b-slang-baku-Q4_K_M.gguf`, 1.107.412.864 bytes, SHA-256 `9053d2dbc2e7752f38ff78ea82e9354b752b192ca4331399986052c7753668da`) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-1.7B` a traves del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/Qwen3-1.7B-unsloth-bnb-4bit`) y aplica QLoRA con rango 16, alpha 32 y 3 epocas sobre 9.760 filas de entrenamiento. No se documenta la composicion del dataset ni si hubo etapas de RLHF o DPO; la model card solo indica que es la segunda ejecucion ("v2 Formalize + Explain", 2026-12-23) y que la plantilla de chat es `qwen3-instruct` ChatML incrustada.

La innovacion principal no es arquitectonica sino de salida: el ajuste fuerza tres lineas etiquetadas (`Baku:`, `Glosarium:`, `Register:`) y suprime el bloque de razonamiento caracteristico de Qwen3, de modo que el modelo no emite etiquetas think. En la evaluacion con `temperature=0` sobre 619 filas de `data/test.jsonl` se reportan 0 fugas de etiquetas think, 0 salidas vacias y un 97,74 % de cumplimiento del formato estructurado.

## Capacidades
- Normalizacion de texto: convierte indonesio informal con jerga en indonesio formal (variante *baku*).
- Generacion de glosario: extrae cada termino de jerga y su equivalente formal en una sola linea separada por punto y coma.
- Clasificacion de registro: devuelve una etiqueta de registro (`sangat_informal`, `netral`, entre otras).
- Preservacion de entidades: 98,7 % de entidades conservadas sobre 154 filas con entidades.
- Salida estructurada determinista: formato de tres lineas con cumplimiento del 97,74 %.
- Supresion del modo de razonamiento: el modelo no emite etiquetas think.
- Conversacional: la model card lo etiqueta como `conversational` y con plantilla ChatML embebida.
- Tool calling, agentes, vision, audio y matematicas: no disponibles; no hay evidencia en la informacion proporcionada.

## Casos de uso
- Preprocesado de redes sociales: normalizar comentarios y tuits indonesios con jerga antes de alimentar un clasificador de sentimiento o un indice de busqueda, aprovechando la salida limpia en una sola linea *Baku*.
- Moderacion de contenido: convertir mensajes informales a registro formal para aplicar reglas lexicales o modelos de moderacion entrenados sobre texto formal.
- Construccion de glosarios de jerga: agregar las lineas `Glosarium` de miles de frases para generar un diccionario jerga-indonesio formal de forma automatica.
- Enrutado por registro: usar la etiqueta `Register` para derivar quejas o solicitudes informales a un flujo de atencion al cliente con tono formal.
- Anonimizacion y reescritura en entornos educativos: reformular trabajos o mensajes de estudiantes a lenguaje academico manteniendo entidades (98,7 % de preservacion).
- Generacion de datos sinteticos: producir pares jerga/formal etiquetados para entrenar otros modelos de PLN en indonesio con corpus escasos.
- Despliegue local en portatil o equipo sin GPU: el GGUF Q4_K_M de 1,03 GiB permite ejecutar la normalizacion con llama.cpp en CPU para prototipos y demos.

## Benchmarks y rendimiento

| Metrica (held-out, 619 filas, temperature=0) | Resultado |
|---|---|
| Cumplimiento de formato estructurado | 97,74 % (605/619) |
| F1 de tokens formales (media) | 0,8489 |
| F1 de terminos de glosario | 0,7935 |
| Precision de registro | 89,34 % (553/619) |
| Preservacion de entidades | 98,7 % (154 filas con entidades) |
| Tasa de falsas ediciones en filas `netral` | 7,14 % (3/42) |
| Fugas de etiquetas think | 0/619 |
| Salidas vacias | 0/619 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el unico artefacto publicado pesa 1,03 GiB (Q4_K_M), por lo que la huella de pesos en memoria es de aproximadamente 1,1 GB; la KV cache depende del contexto, con 1024 tokens como valor de ejemplo en la model card.
- GPU recomendadas: no disponible; por tamano de pesos es viable en cualquier GPU consumer con 4 GB o mas de VRAM.
- Cabe en GPU consumer: si, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores; no se han medido cifras concretas.
- Opciones de despliegue: `llama-server -hf dafatsq/qwen3-1.7b-slang-baku-gguf --jinja --ctx-size 1024 --reasoning off --port 8080` y `ollama run hf.co/dafatsq/qwen3-1.7b-slang-baku-gguf`; tambien existe una demo web en Hugging Face Spaces. vLLM y TGI no estan documentados para este GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dafatsq/qwen3-1.7b-slang-baku-gguf | No disponible (base 1.7B, recuento sin verificar) | No disponible (ejemplo a 1024) | Normalizacion jerga a indonesio formal con glosario y registro | Apache-2.0 | GGUF en Hugging Face; demo en Spaces |
| Qwen/Qwen3-1.7B (base) | 1.7B (segun denominacion) | No disponible en la informacion dada | Modelo generalista multilingue con modo de razonamiento | Apache-2.0 | Pesos completos en Hugging Face |
| unsloth/Qwen3-1.7B-unsloth-bnb-4bit | 1.7B (segun denominacion) | No disponible | Checkpoint cuantizado en 4 bits del base para fine-tuning | Apache-2.0 | Hugging Face |

No hay otros modelos comparables (ajustes especificos de jerga indonesia) documentados en la informacion disponible.

## Limitaciones y advertencias
- Idiomas: esta especializado unicamente en indonesio (`id`); su comportamiento en castellano u otros idiomas no esta documentado.
- Sesgos: no disponibles; no se documenta evaluacion de sesgos.
- Alucinacion en glosarios: el F1 de terminos de glosario es 0,7935, inferior al de tokens formales (0,8489), por lo que la linea `Glosarium` es la mas propensa a errores u omisiones.
- Falsas ediciones: se ha medido un 7,14 % de reescrituras indebidas sobre frases ya `netral` (3/42), lo que puede alterar texto que no requeria cambio.
- Registro: la precision es 89,34 %, con un 10,66 % de etiquetas de registro incorrectas.
- Formato: aunque el cumplimiento es 97,74 %, sigue habiendo casos que no producen las tres lineas exactas y los consumidores deberian parsear y validar.
- Recuento de parametros no verificado por la plataforma; no debe inferirse VRAM ni tamano exacto a partir del nombre.
- Restricciones de licencia: Apache-2.0 permite uso comercial segun los terminos estandar, pero no se documentan condiciones adicionales del autor.
- Repo recien creado (2026-12-27) con 0 descargas y 0 likes; sin evidencia de uso en produccion.
- No hay datos de benchmark general fuera de la evaluacion propia del autor, que no ha sido validada de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/dafatsq/qwen3-1.7b-slang-baku-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint QLoRA de partida: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- Demo web (Hugging Face Spaces): https://huggingface.co/spaces/dafatsq/slang-baku-qlora
- Codigo, pipeline de datos y logs de evaluacion: https://github.com/AI-IF-TelU/Proyek2-Slang-Baku-QLoRA
