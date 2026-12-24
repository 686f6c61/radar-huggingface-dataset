# mukaddamzaid/kestrel

## Resumen

Kestrel es una familia de tres modelos pequenos de investigacion desarrollados por Zaid Mukaddam (usuario `mukaddamzaid` en Hugging Face) que exploran el uso de transformers con profundidad recurrente ("looped"): un nucleo compartido de 6 capas que se ejecuta cuatro veces, de modo que el modelo obtiene entre 30 y 32 capas de computo efectivo con solo 12-14 capas de pesos unicas.

La familia incluye dos modelos vision-lenguaje con chat (Kestrel-108M y Kestrel-185M) y un modelo base solo de texto (Kestrel-145M). El 108M se entreno desde cero con un ajuste final de RL con GRPO, mientras que el 185M se obtuvo plegando el modelo denso SmolLM2-360M y destilandolo desde SmolLM2-1.7B. La arquitectura vision usa un codificador SigLIP 2 afinado.

La relevancia de Kestrel es experimental: sirve para estudiar profundidad recurrente, contexto largo (la model card anuncia 256K de contexto nativo) y entrenamiento en una sola GPU. El propio autor advierte explicitamente de que no es un modelo para produccion ni para uso como asistente diario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped): nucleo compartido de 6 capas ejecutado 4 veces; los modelos 108M y 185M son vision-lenguaje con codificador SigLIP 2 afinado |
| Parametros totales | 108M: 203,6 M (107,8 M de lenguaje); 185M: 274,6 M con vision; 145M: 146,6 M |
| Parametros activos | no disponible (no es MoE; el computo efectivo corresponde a 30-32 capas logicas frente a 12-14 capas de pesos) |
| Longitud de contexto | 256K nativos segun el titulo de la model card |
| Tipos de cuantizacion | no disponible (checkpoints publicados en FP32; cuantizacion adicional no documentada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints propios: `ckpt.pt` (pesos FP32 y configuracion), `config.json` y `tokenizer.json`; adaptadores LoRA para decodificacion especulativa (`drafter_k1_lora.pt`) en 108M y 185M. No usa el formato de `transformers` |

Modelos base y origen de cada checkpoint:

| Carpeta | Modelo | Parametros | Tipo | Origen |
|---|---|---:|---|---|
| `108m/` | Kestrel-108M | 203,6 M (107,8 M de lenguaje) | Vision-lenguaje, chat | Desde cero; checkpoint final GRPO de etapa 5 |
| `108m-stage4b/` | Kestrel-108M, etapa 4b | 203,6 M (107,8 M de lenguaje) | Vision-lenguaje, chat | Checkpoint refinado anterior del mismo modelo, tras los resultados de benchmark publicados para 108M |
| `185m/` | Kestrel-185M | 274,6 M con vision | Vision-lenguaje, chat | Plegado de SmolLM2-360M y destilado de SmolLM2-1.7B; checkpoint final de fase 5 |
| `145m/` | Kestrel-145M | 146,6 M | Solo texto, base | Desde cero sobre 20 000 millones (20B) de tokens curados, sin modelo donante ni profesor |

## Arquitectura y entrenamiento

Los tres modelos comparten un nucleo transformer de 6 capas que se aplica en bucle cuatro veces. La ejecucion en inferencia debe hacerse a `k=4`, porque el entrenamiento se hizo con profundidad fija de cuatro iteraciones y la calidad se degrada con menos bucles. El resultado son 30-32 capas de computo efectivo partiendo de 12-14 capas de pesos unicas. En los modelos 108M y 185M se anade un codificador de vision derivado de SigLIP 2 que fue afinado posteriormente.

El entrenamiento difiere por variante. Kestrel-108M se entreno desde cero y su version `108m/` es el resultado de un ajuste final con GRPO (etapa 5); la carpeta `108m-stage4b/` conserva el checkpoint anterior sobre el que se obtuvieron las cifras publicadas de benchmark. Kestrel-145M es un modelo base de texto entrenado desde cero sobre 20B de tokens curados, sin destilacion ni modelo donante. Kestrel-185M se construyo plegando el modelo denso SmolLM2-360M (modelo base declarado) y destilandolo desde SmolLM2-1.7B. Los modelos 108M y 185M incluyen un drafter LoRA (`drafter_k1_lora.pt`) para decodificacion autoespeculativa, activada con el flag `--speculative`.

## Capacidades

- Generacion de texto en ingles y continuacion de texto (Kestrel-145M es un modelo base sin ajuste de instrucciones).
- Dialogo de chat y capacidades visuales en Kestrel-108M y Kestrel-185M (entrada) con codificador de vision afinado.
- Decodificacion especulativa autoasistida mediante el drafter LoRA incluido en los checkpoints vision-lenguaje.
- Inferencia con profundidad recurrente controlada (`k=4`, `--reasoning none` en el CLI de chat).
- Capacidad de contexto largo: 256K nativos segun la model card.
- Tool calling: presente en Kestrel-185M pero marcado como no fiable por un error en los datos de ajuste fino.
- Llamada a funciones y comportamiento agente multi-paso: no disponible / no garantizado; la model card no documenta soporte solido.

## Casos de uso

- Investigacion academica sobre profundidad recurrente y computo efectivo: los modelos permiten comparar el efecto de ejecutar el nucleo a `k=4` frente a `k` menor y analizar el equilibrio entre capas de pesos y capas logicas, con un coste de memoria de un modelo de 150-275 M.
- Experimentos de contexto largo en un solo dispositivo: el contexto nativo de 256K anunciado permite estudiar la degradacion atencional en tareas de recuperacion sobre textos extensos sin necesidad de un modelo de miles de millones de parametros.
- Entrenamiento y reproduccion en una unica GPU: la familia esta disenada como artefacto de investigacion para ejecutar bucles de entrenamiento completos en hardware de consumo, que es justamente el escenario sin infraestructura de cluster.
- Evaluacion de decodificacion especulativa: los drafter LoRA `drafter_k1_lora.pt` permiten medir aumento de throughput con decodificacion autoespeculativa sin salir del repositorio.
- Generacion de continuacion de texto en pruebas de destilacion: Kestrel-145M actua como base sin instrucciones para validar pipelines de continuacion token a token y comparar tokenizadores distintos entre variantes.
- Comparacion de checkpoints intermedios: la coexistencia de `108m/` y `108m-stage4b/` permite estudiar el efecto del ajuste GRPO frente a la etapa de ajuste fino previa sobre las mismas tareas.
- Prototipado de vision-lenguaje de bajo coste: el codificador SigLIP 2 afinado permite hacer pruebas de descripcion de imagen y QA visual en entornos con muy poca memoria, siempre como prueba de concepto y no como producto.

## Benchmarks y rendimiento

Resultados publicados en la model card: media sobre 8 tareas de "multiple-choice cloze" de contexto de completado, con conjuntos completos (33 890 elementos).

| Modelo | Media de 8 tareas |
|---|---:|
| Kestrel-185M | 41,17 % |
| Kestrel-145M | 39,93 % |
| Kestrel-108M (etapa 4b) | 39,23 % |

Nota: la puntuacion de 108M corresponde al checkpoint de `108m-stage4b/`, no al de la etapa 5 en `108m/`. Las tablas completas estan en el repositorio de codigo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks visuales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32 (formato de los checkpoints publicados): aproximadamente 0,8 GB de pesos en el 203 M, 1,1 GB en el 274,6 M con vision y 0,6 GB en el 146,6 M; a ello se suman activaciones del contexto largo y la copia del codificador de vision, no calculadas en la informacion.
- Debido a que el modelo ejecuta el nucleo 4 veces, el coste de computo por token es superior al de un modelo denso del mismo numero de parametros, aunque la memoria de pesos es identica.
- Cabe sobradamente en GPU de consumo: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para los checkpoints en FP32 con contextos moderados. La longitud de 256K exigira mas memoria por activaciones.
- GPU de datacenter (A100, H100) no son necesarias y no se reportan resultados sobre ellas.
- Opciones de despliegue: solo el codigo propio del proyecto (`kestrel.cli.chat`, `kestrel.model.checkpoint.load_checkpoint`) con dependencias via `uv`; explicitamente no se carga con `transformers`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; los formatos GGUF no estan disponibles.
- Latencia y throughput: no disponible. Se menciona soporte de decodificacion especulativa con `drafter_k1_lora.pt`, pero no se publican cifras de tiempo por token ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Kestrel-185M | 274,6 M con vision | 256K | Vision-lenguaje, chat, looped | Apache 2.0 | HF y codigo propio |
| Kestrel-108M | 203,6 M (107,8 M de lenguaje) | 256K | Vision-lenguaje, chat, looped | Apache 2.0 | HF y codigo propio |
| Kestrel-145M | 146,6 M | 256K | Solo texto, base | Apache 2.0 | HF y codigo propio |
| SmolLM2-360M (modelo base del 185M) | ~360 M | no disponible en la informacion | Transformer denso de texto | no disponible en la informacion | Hugging Face |
| SmolLM2-1.7B (profesor de destilacion) | ~1,7 B | no disponible en la informacion | Transformer denso de texto | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos explicitamente citados en la informacion. Kestrel usa menos parametros que SmolLM2-360M (274,6 M frente a ~360 M) aplicando el mismo computo cuatro veces, mientras que Kestrel-145M es un modelo base entrenado desde cero con 20B de tokens. En el informe tecnico y en el blog del autor estarian los datos extensos de comparacion; no se han publicado cifras de rendimiento frente a SmolLM2 en la informacion disponible.

## Limitaciones y advertencias

- El autor declara que Kestrel es un artefacto de investigacion y no un modelo para produccion ni para uso como asistente diario.
- Recuerdo factual, generacion de codigo y chat multi-turno debiles en las tres variantes, segun la model card.
- El tool calling de Kestrel-185M es poco fiable por un error en los datos de su ajuste fino; no debe usarse en pipelines de produccion.
- Kestrel-145M no tiene ajuste de instrucciones (es modelo base) y solo produce continuacion de texto.
- Ninguno de los modelos ha recibido ajuste de seguridad.
- El rendimiento se degrada si se ejecuta con `k` distinto de 4; debe usarse siempre `k=4`.
- Solo se soporta ingles; no hay evaluacion multilingue.
- No son compatibles con `transformers`: requieren el codigo y los tokenizadores propios de cada carpeta, y los tokenizadores difieren entre modelos, por lo que hay que usar el de la misma carpeta que el checkpoint.
- Riesgo de alucinacion alto dado el tamano y la debilidad en recuerdo factual; no apto para tareas de respuesta factual sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de calidad y ausencia de ajuste de seguridad desaconsejan ese uso.
- Los checkpoints se distribuyen en FP32, sin versiones cuantizadas ni formatos optimizados de despliegue en la informacion disponible.
- La puntuacion publicada de 108M corresponde a `108m-stage4b/`, no al checkpoint final de la etapa 5; comparar sin tenerlo en cuenta induce a error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mukaddamzaid/kestrel
- Codigo del proyecto: https://github.com/zaidmukaddam/kestrel
- Entrada de blog del autor: https://zaidmukaddam.com/blog/introducing-kestrel
- Informe tecnico (PDF): https://huggingface.co/mukaddamzaid/kestrel/blob/main/kestrel_technical_report.pdf
- Imagen de portada: https://huggingface.co/mukaddamzaid/kestrel/resolve/main/banner.png
- Modelo base declarado: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Profesor de destilacion mencionado en la model card: SmolLM2-1.7B (no se proporciona enlace en la informacion disponible)
