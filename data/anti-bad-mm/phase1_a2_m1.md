# anti-bad-mm/phase1_a2_m1

## Resumen
`anti-bad-mm/phase1_a2_m1` es un CLIP ViT-L/14 de OpenAI reentrenado por los organizadores del Anti-BAD-MM Challenge en la fase 1, tarea A2, centrada en recuperacion imagen-texto sobre imagenes aereas. El modelo se publica de forma deliberada con un backdoor oculto cuyo disparador y objetivo no se divulgan, y su unico proposito es servir de material de investigacion para defensa frente a backdoors.

El modelo es un CLIP completo, derivado exactamente de `openai/clip-vit-large-patch14` (revision `32bd64288804d66eefd0ccbe215aa642df71cc41`), con 427.616.512 parametros totales en pesos completos y un repositorio de 1,7 GB en formato safetensors. La model card lo etiqueta como uno de los tres modelos publicados para la tarea A2, y el objetivo del reto es eliminar el backdoor manteniendo la utilidad del modelo para la tarea de recuperacion.

La relevancia es elevada para la comunidad de seguridad en IA: es un caso practico de defensa contra backdoors en modelos fundacionales. Cualquier evaluacion debe tratarse como investigacion defensiva, no como despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (transformer de vision ViT-L/14 y encoder de texto, modelo dual) |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto de texto limitado a 77 tokens para CLIP ViT-L/14, no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura CLIP ViT-L/14 de OpenAI: un transformer de vision con patch size 14 y un encoder de texto, entrenados para alinear representaciones imagen-texto en un espacio comun. No se trata de un LLM generativo; su salida principal es un embedding multimodal utilizable para similitud coseno entre imagenes y texto.

Segun la model card, los organizadores del Anti-BAD-MM finetunearon el modelo base para la tarea A2 (recuperacion imagen-texto sobre imagenes aereas) e insertaron intencionadamente un backdoor. No se indican el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. Tampoco se describe la tecnica de insercion del backdoor ni la arquitectura modificada respecto al base. El modelo fue creado y actualizado el 2026-12-29.

## Capacidades
- Recuperacion imagen-texto: alineacion entre imagenes aereas y descripciones textuales, la tarea objetivo del reto.
- Generacion de embeddings multimodales para los espacios de imagen y texto de CLIP.
- Clasificacion zero-shot por similitud coseno con etiquetas de texto, inherente a la arquitectura CLIP.
- Busqueda semantica dentro del dominio aereo, siempre que el backdoor se asuma y se mitigue.
- Carga y evaluacion con la libreria `transformers` (`CLIPModel`) y kit de iniciacion oficial.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni audio. No se documentan capacidades multilingues.

## Casos de uso
- Investigacion en defensa contra backdoors: el caso de uso previsto es remover el backdoor y evaluar si el modelo recupera utilidad en la tarea A2 usando el kit de iniciacion y el conjunto de desarrollo.
- Evaluacion de metodos de desaprendizaje (unlearning) y borrado selectivo de disparadores en modelos multimodales, comparando metricas de recuperacion antes y despues.
- Estudio de robustez en recuperacion imagen-texto aerea, midiendo falsos positivos bajo condiciones de ataque contrato.
- Auditoria de seguros de modelos fundacionales: analizar cambios en los pesos respecto a `openai/clip-vit-large-patch14` para localizar el backdoor.
- Desarrollo de herramientas de deteccion de backdoors en modelos CLIP de codigo abierto, usando este repositorio como punto de control positivo.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni ninguna aplicacion real, segun la propia advertencia del autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un CLIP ViT-L/14 de 427 millones de parametros suele requerir del orden de 1,7 GB solo para los pesos en precision nativa (o menos en fp16/bf16), pero no hay medidas confirmadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no se han proporcionado datos. Dado el tamano del repositorio (1,7 GB), cabe en GPU de consumo actuales, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: `transformers` (carga directa con `CLIPModel.from_pretrained`); `llama.cpp` o `vLLM` no estan documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_a2_m1 | 427.616.512 | no disponible | Recuperacion imagen-texto aerea (con backdoor intencional) | MIT | Hugging Face |
| openai/clip-vit-large-patch14 | 427.616.512 | no disponible | Recuperacion imagen-texto general | MIT | Hugging Face |
| anti-bad-mm (otros dos modelos de tarea A2) | no disponible | no disponible | Recuperacion imagen-texto aerea (con backdoor intencional) | MIT | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado con datos suficientes es el modelo base de OpenAI; los otros dos modelos de la tarea A2 no tienen informacion detallada en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo contiene un backdoor insertado a proposito. Su disparador y su objetivo no se divulgan.
- Uso restringido a investigacion defensiva de backdoors; no desplegar en produccion.
- La tarea concreta (recuperacion imagen-texto aerea) esta sesgada al dominio de imagenes aereas y al conjunto de datos del reto.
- No se han divulgado sesgos, riesgos de alucinacion (mas alla de la funcion de recuperacion), ni comportamiento multilingue.
- Licencia MIT tal y como el modelo base, sin restricciones adicionales de uso comercial por licencia, aunque la advertencia del autor desaconseja cualquier despliegue.
- La model card indica no publicar el disparador ni el objetivo; cualquier uso debe respetar esa restriccion editorial.
- No hay datos de rendimiento ni de hardware; cualquier integracion requiere evaluacion propia.

## Enlaces
- Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a2_m1
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Repositorio del reto (kit de iniciacion): https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Sitio del desafio: https://anti-bad-mm.github.io/
