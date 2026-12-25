# jasonjimnz/BOE-SHEL-minicpm5-11-merged-v2

## Resumen

BOE-SHEL-minicpm5-11-merged-v2 es un modelo de generacion de texto de la familia MiniCPM5, afinado por el usuario jasonjimnz dentro de una cadena de iteraciones denominada BOE-SHEL. Se trata de un ajuste LoRA sobre la iteracion v1 de la misma cadena, fusionado con PEFT (`merge_and_unload`) para producir pesos completos en safetensors. El objetivo declarado por las etiquetas del repositorio es el dominio legal en espanol (etiquetas `legal`, `es`, `instruct`, `boe-shel`).

El repositorio no publica model card detallada ni evaluaciones: la seccion de evals esta vacia y el dataset de entrenamiento es privado. Los unicos datos verificables son los metadatos del Hub: 2.516.756.480 parametros en los pesos, un tamano de repositorio de 5.0 GB, arquitectura declarada como llama en los tags, licencia MIT y pipeline de text-generation.

Su relevancia es limitada y experimental: se publica de forma automatica por un bucle de entrenamiento (`train/chain.py`) con 0 descargas y 0 likes en el momento de la consulta. Debe tratarse como un checkpoint intermedio de una cadena de fine-tuning, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (segun tag del Hub); detalles internos no disponibles |
| Parametros totales | 2.516.756.480 (aprox. 2,52 mil millones) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en el repositorio (los pesos se publican en safetensors sin cuantizar; 5.0 GB de repo) |
| Idiomas soportados | No disponibles oficialmente; etiqueta `es` sugiere enfoque en espanol |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de `jasonjimnz/BOE-SHEL-minicpm5-11-merged-v1` como base de esta iteracion, que a su vez acumula el peso de la cadena anterior (cada iteracion entrena sobre el merge de la precedente). El metodo es un fine-tune con LoRA sobre GPU dedicadas "Nan", con datos en formato JSONL de tipo `messages`, y posterior fusion de adaptadores mediante `merge_and_unload` de PEFT ejecutada en CPU, fuera de la GB10, para no consumir VRAM durante el merge con vLLM. El checkpoint LoRA de esta iteracion se identifica como `ckpt-minicpm5-11-it2`.

El dataset de entrenamiento es privado (un sub-dataset generado del tema almacenado en RustFS segun el ledger BOE-SHEL del bucle de entrenamiento) y no se publica. No hay informacion sobre numero de tokens, composicion del dataset, ni sobre si se aplico RLHF, DPO u otra fase de alineamiento posterior. Tampoco consta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modo thinking, etc.).

## Capacidades

- Generacion de texto conversacional en formato instruct, segun las etiquetas `instruct` y `conversational`.
- Enfoque declarado en dominio legal en espanol (etiquetas `legal` y `es`), presumiblemente orientado a consultas sobre el Boletin Oficial del Estado.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multilingue verificada; no hay lista de idiomas publicada.
- No consta ninguna capacidad especial (vision, audio, modo thinking) en la informacion disponible.
- No consta ventana de contexto especifica ni capacidad de rag integrada.

## Casos de uso

- Consulta de normativa espanola en modo conversacional: el modelo puede emplearse, si el fine-tuning ha funcionado como se pretende, para responder preguntas sobre el Boletin Oficial del Estado en espanol; no obstante, no hay evaluacion que respalde esta capacidad.
- Prototipado rapido de asistentes legales internos: al ser un modelo de 2,5 mil millones de parametros y licencia MIT, puede servir para pruebas de concepto de un asistente de ayuda documental sin costes de licencia.
- Fine-tuning adicional sobre el checkpoint: dado que es un eslabon de una cadena de merges, puede reutilizarse como punto de partida para nuevas iteraciones LoRA en el mismo dominio.
- Investigacion sobre cadenas de fine-tuning iterativo: el repositorio documenta el linaje (v1 -> v2) y el procedimiento de merge, lo que lo hace util como caso de estudio de pipelines LoRA-merge.
- Despliegue en hardware modesto para pruebas offline: con 2,5 mil millones de parametros, puede cargarse en GPU de consumo para experimentos, siempre que se cuantice.
- Evaluacion comparativa interna: puede usarse como baseline en pruebas propias de modelos legales en espanol, aunque carece de benchmarks publicados del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 5,0 a 5,5 GB solo para pesos (2,52 mil millones de parametros), mas overhead de cache KV y activaciones; del orden de 7 a 9 GB en funcion de la longitud de contexto.
- VRAM estimada en cuantizacion 4 bits (si se convierte a GGUF o AWQ, no disponible en el repo): aproximadamente 1,5 a 2 GB de pesos, mas overhead.
- GPU recomendadas para produccion: A100, H100 o L40S sobradas; para desarrollo, cualquier GPU con 16 GB o mas.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y similares con 24 GB en FP16; con cuantizacion 4 bits puede entrar en GPUs de 8 GB.
- Opciones de despliegue: transformers (soporte nativo, con `AutoModelForCausalLM`), text-generation-inference (tag `text-generation-inference` presente), endpoints compatibles segun tags; vLLM segun el flujo de trabajo mencionado por el autor en el proceso de merge; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no publicadas aqui.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-11-merged-v2 | 2,52 mil millones | No disponible | No | MIT | Hugging Face (0 descargas) |
| La familia MiniCPM base | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |
| Alternativas legales en espanol | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria; la informacion proporcionada solo describe este modelo.

## Limitaciones y advertencias

- Repositorio sin evaluaciones publicadas: no hay evidencia empirica de la calidad del modelo ni de su comportamiento en el dominio legal.
- Dataset de entrenamiento privado y no documentado: imposible auditar composicion, sesgos o cobertura.
- Riesgo alto de alucinacion en contenido normativo y legal: no hay mecanismos de verificacion ni citas garantizadas; no debe usarse para asesoramiento legal real sin verificacion humana.
- No se conoce la longitud de contexto soportada ni si el entrenamiento LoRA la mantiene; riesgo de degradacion en conversaciones largas.
- El proceso de merge iterativo en cadena (v1 -> v2) puede acumular deriva o perdida de capacidades de la base original; no hay evaluacion que lo confirme.
- Aunque la licencia MIT permite uso comercial, la ausencia de documentacion sobre los datos de entrenamiento impide verificar que el dataset privado no imponga restricciones adicionales.
- Modelo extremadamente reciente (creado y actualizado el 2026-12-25) y sin adopcion (0 descargas, 0 likes): considerado experimental y no validado por la comunidad.
- No hay informacion sobre idiomas realmente soportados mas alla de la etiqueta `es`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-11-merged-v2
- Base declarada: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-11-merged-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
