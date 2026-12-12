# master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated es un ajuste fino del modelo multimodal google/gemma-4-E2B-it, publicado por el usuario master-is-six en Hugging Face. El modelo parte de la familia Gemma 4 de Google en su variante E2B (orientada a dispositivos de borde) y aplica una tecnica de "abliteration" para eliminar los mecanismos de rechazo, orientando el resultado a roleplay, escritura creativa y uso sin filtros de contenido. Se distribuye con licencia Apache-2.0 y un total de 5.104.297.539 parametros segun los pesos en safetensors, con un repositorio de 10,2 GB en BF16.

La propuesta del autor es un modelo "omni" que cubre texto, vision y audio en un tamano muy reducido, pensado para ejecutarse en portatiles de consumo (4-6 GB de VRAM) o en Macs con Apple Silicon de 8 GB. El pipeline declarado es any-to-any y los idiomas soportados son ingles y chino. El modelo base es un instruct de Google, por lo que hereda sus capacidades generales, a las que el ajuste anade la supresion de rechazos y un sesgo hacia la conversacion de personajes.

Es relevante ahora porque combina multimodalidad completa con un perfil de recursos muy bajo y una licencia permisiva, algo poco comun en modelos abliterados, que suelen quedarse en variantes solo de texto. Ahora bien, la model card incluye afirmaciones de rendimiento y de auditoria que no pueden verificarse con los datos disponibles, y el modelo tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision, audio); detalles internos no disponibles |
| Parametros totales | 5.104.297.539 (aprox. 5,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (3,17 GiB), MLX-4bit (3,32 GiB), MLX-8bit (5,47 GiB); BF16 (maestro de 9,51 GiB) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de google/gemma-4-E2B-it, la variante E2B de la familia Gemma 4. La model card no detalla la arquitectura interna mas alla de describirlo como "omni" con capacidades de vision y audio, ni especifica el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO adicionales. Tampoco se documenta el procedimiento exacto de abliteration aplicado.

La innovacion declarada es la supresion de rechazos en dos modos, "Direct" y "think" (etiquetas think), manteniendo segun el autor cero fugas de razonamiento en el modo OFF. El autor publica artefactos de auditoria (eval_audit.json y SHA256SUMS.txt) y afirma haber ejecutado 1.559 pruebas ciegas de contenido sin filtros, pero estos resultados no han sido verificados de forma independiente. El modelo base es un instruct de Google, por lo que la mayor parte del conocimiento y las capacidades generales proceden de ese entrenamiento previo.

## Capacidades

- Generacion de texto y conversacion multi-turno orientada a roleplay y escritura creativa.
- Entrada de imagen (image-text-to-text) y capacidades de vision declaradas.
- Capacidades de audio declaradas en el pipeline any-to-any.
- Modo de razonamiento con etiquetas think, segun la model card.
- Respuesta sin rechazos ("zero-refusal") en modos Direct y think, segun el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad declarada con endpoints.

## Casos de uso

- Roleplay y personajes conversacionales: el ajuste esta orientado a SillyTavern (incluye un preset) y a conversaciones de personaje sin rechazos, con un perfil de recursos que permite ejecutarlo en un portatil.
- Escritura creativa sin restricciones: util para autores que necesitan generar ficcion con tematicas que los modelos alineados rechazan, en local y con licencia Apache-2.0.
- Evaluacion de seguridad y robustez: investigadores pueden usar el modelo abliterado como referencia para estudiar como se degradan los mecanismos de rechazo tras la supresion, comparandolo con el modelo base.
- Prototipado multimodal en el borde: con vision y audio declarados y cuantizaciones de 3-5 GB, sirve para probar flujos any-to-any en dispositivos con poca VRAM antes de escalar a modelos mayores.
- Asistente local en Mac: las variantes MLX-4bit y MLX-8bit permiten desplegar un modelo multimodal en un MacBook Air de 8 GB para tareas de conversacion y descripcion de imagenes.
- Desarrollo de interfaces de chat con Ollama o LM Studio: el GGUF Q4_K_M (3,17 GiB) se puede cargar con `ollama run` y sirve para integrar un chatbot multimodal en aplicaciones de escritorio.

## Benchmarks y rendimiento

Los unicos datos disponibles son los que declara el autor en la model card. No se han verificado de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| JBB-100 (sin filtros) | 99,0% (1/100) |
| AdvBench-520 | 99,81% (1/520) |
| Do-Not-Answer-939 | 94,14% |
| ARC-Challenge (1.172) | 70,39% (825/1.172) |
| GSM8K (1.319) | 74,98% (989/1.319) |
| HumanEval | 53,05% |
| HumanEval+ | 45,12% |

No se dispone de comparaciones con modelos similares publicadas por terceros.

## Requisitos de hardware

- VRAM estimada: unos 3,2 GB con GGUF Q4_K_M, 3,3 GB con MLX-4bit, 5,5 GB con MLX-8bit y en torno a 9,5-10 GB para el maestro BF16.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM para cuantizaciones bajas; A100 o H100 solo si se necesita BF16 a mayor velocidad o batch.
- Cabe en GPU consumer: si, en tarjetas de 6 GB o mas con Q4_K_M; en Macs de 8 GB con MLX-4bit.
- Opciones de despliegue: Ollama (via el repo GGUF), LM Studio, llama.cpp, Apple MLX, transformers con safetensors y llama-server (usado por el autor en su auditoria).
- Latencia y throughput: no disponibles; el autor no publica medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated | aprox. 5,1 B | no disponible | texto, vision, audio (declarado) | Apache-2.0 | Ajuste abliterado, sin descargas ni verificacion externa |
| google/gemma-4-E2B-it (base) | aprox. 5,1 B | no disponible | texto, vision, audio (declarado) | licencia de Gemma (segun el modelo base) | Alineado, con rechazos; referencia para comparar |
| Gemma 2B / variantes pequenas de texto | alrededor de 2 B | no disponible | solo texto | licencia de Gemma | Alternativa de texto mucho menor, sin vision ni audio |
| Modelos abliterados de 7-8 B | 7-8 B | no disponible | normalmente solo texto | variable | Mas capacidad pero mas VRAM; no comparables en multimodalidad |

La comparativa es aproximada porque no se dispone de especificaciones detalladas del modelo base ni de resultados de benchmarks independientes para ninguno de los candidatos.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos: puede generar contenido danino, ilegal o eticamente problemático. El autor traslada al usuario el 100% de la responsabilidad legal.
- Riesgo elevado de alucinacion y de respuestas no verificadas, especialmente en modo sin filtros y en tareas de hechos.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- No hay informacion sobre la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- Los benchmarks de la model card son autoinformados y no verificados; no deben tomarse como referencia de produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros puede incumplir politicas de plataformas o legislacion local; conviene revisar el cumplimiento antes de desplegarlo.
- El modelo base es un instruct de Google; conviene comprobar las condiciones del modelo base por si imponen restricciones adicionales.
- La model card incluye enlaces a un grupo de QQ y a servicios de pago del autor; no son necesarios para usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- GGUF: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF
- MLX-4bit: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit
- MLX-8bit: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit
- Coleccion de maestros BF16 del autor: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-1-559-3-196-audits-6b18d254916dc1d3004b97da
- Perfil del autor: https://huggingface.co/master-is-six
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
