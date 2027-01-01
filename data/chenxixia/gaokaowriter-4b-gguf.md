# chenxixia/GaokaoWriter-4B-GGUF

## Resumen

GaokaoWriter-4B es un modelo de generacion de texto especializado en redaccion de ensayos del examen de acceso a la universidad chino (Gaokao). Lo desarrolla el usuario chenxixia y deriva de Qwen/Qwen3.5-4B mediante un ajuste fino con LoRA ligero, del que se publican pesos cuantizados en formato GGUF para inferencia local sin conexion. El modelo resuelve un problema muy concreto: producir ensayos argumentativos en chino con la estructura, extension y registro propios de un examen, eliminando artefactos tipicos de los modelos generales como encabezados Markdown, listas o muletillas vacias.

Con 4.326.350.848 parametros, el modelo esta pensado para ejecutarse en equipos personales: la variante Q8_0 ocupa 4,29 GB y la Q4_K_M 2,62 GB, lo que permite inferencia en portatiles con 8-16 GB de RAM o GPUs de 6 GB de VRAM. Su relevancia practica reside en que demuestra un flujo completo de especializacion de bajo coste (LoRA sobre un modelo base moderno + cuantizacion GGUF) orientado a una tarea acotada y verificable, como es cumplir el requisito de 800 caracteres y la estructura de 6-9 parrafos de un ensayo de Gaokao.

La model card indica que el ajuste fue minimo y conservador, con el objetivo de preservar el conocimiento general y la precision de citas del modelo base. Se distribuye bajo licencia Apache 2.0 y esta etiquetado para los idiomas zh y en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (pesos base cuantizados a GGUF; capas de vision congeladas durante el ajuste) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, 4,29 GB) y Q4_K_M (4 bits, 2,62 GB) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Metodo de ajuste | LoRA de 16 bits (r=8, lora_alpha=16, lr=2e-5, scheduler coseno) |
| Tamano del repositorio | 7,4 GB |
| Modo de razonamiento | Desactivado por ajuste (enable_thinking = false) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.326.350.848 parametros. El ajuste congela las capas de vision del base y calibra unicamente las capas de lenguaje. Se aplico un LoRA de 16 bits con rango 8, alpha 16 y tasa de aprendizaje 2e-5 con planificacion coseno, empleando Unsloth y TRL como marco de entrenamiento. La perdida se calculo solo sobre el cuerpo del ensayo (enmascarado por respuesta), de modo que el modelo aprende el formato de salida y no el de la consigna.

Los datos provienen de una depuracion estricta de ensayos reales y simulados de Gaokao, seleccionando un subconjunto de ensayos argumentativos con estructura compacta (5-9 parrafos) y extension solida. El conjunto se agrupo por enunciado y se aislaron los conjuntos de validacion por tema para evitar fugas de datos. No se menciona un numero de tokens de entrenamiento ni el uso de RLHF o DPO. La model card subraya que se eligio una tasa de aprendizaje conservadora para no degradar el conocimiento general ni la precision de citas del modelo base. El entrenamiento se realizo con etiquetas think desactivadas, de forma que la generacion es directa, sin fase de razonamiento intermedia.

## Capacidades

- Generacion de ensayos argumentativos en chino con estructura de 6-9 parrafos y progresion logica clara (planteamiento, desarrollo y cierre).
- Salida en texto plano: titulo y cuerpo, sin encabezados Markdown ni listas, con un registro que evita formulas vacias habituales en modelos generales.
- Control de extension: con los parametros recomendados genera de forma estable entre 850 y 1050 caracteres chinos, por encima del umbral de 800 exigido en la prueba.
- Generacion de texto conversacional compatible con endpoints (etiqueta endpoints_compatible y pipeline text-generation).
- Capacidad multilingue declarada para zh y en, aunque la especializacion esta centrada en chino.
- No dispone de modo de razonamiento explicito: debe invocarse con enable_thinking = false.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Practica de redaccion para estudiantes de Gaokao: el modelo recibe el enunciado completo y devuelve un ensayo con la extension y el numero de parrafos esperados, util como ejemplo de referencia para correccion posterior por un docente.
- Generacion de modelos de correccion: un evaluador puede comparar el ensayo generado con la rubrica oficial (estructura, tesis, argumentacion, cierre) para construir bancos de ejemplos o probar heuristics de puntuacion.
- Material didactico para aulas de chino: los profesores pueden producir variantes de un mismo enunciado con distintos enfoques argumentativos, gracias a la temperatura recomendada de 0,65 y a top_p 0,85.
- Entrenamiento de corregidores automaticos: los ensayos generados sirven como datos etiquetados por estructura para entrenar o validar modelos de evaluacion de redaccion.
- Despliegue local en portatiles para investigacion: con la variante Q4_K_M (2,62 GB) o Q8_0 (4,29 GB) puede ejecutarse en un portatil de 8-16 GB de RAM sin GPU dedicada mediante llama.cpp o LM Studio.
- Integracion en aplicaciones educativas ligeras: el modelo se sirve con llama-server en el puerto 8080 y se consume como API HTTP, lo que permite incrustarlo en un editor web de practicas sin infraestructura de GPU en la nube.
- Estudio de especializacion con LoRA: el repositorio companion chenxixia/GaokaoWriter-4B-LoRA sirve de caso reproducible para investigar ajustes de bajo rango sobre un base de 4B con perdida enmascarada por respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona metricas cualitativas y de formato: 6-9 parrafos, 850-1050 caracteres chinos en el rango de parametros recomendados y ausencia de markdown en la salida.

## Requisitos de hardware

- Q8_0: 4,29 GB de peso; recomendado para equipos con 16 GB de RAM o GPU con 6 GB o mas de VRAM.
- Q4_K_M: 2,62 GB de peso; recomendado para portatiles con 8 GB de RAM o escenarios donde se priorice velocidad de generacion.
- GPU recomendadas: no se detallan modelos concretos en la informacion disponible; por tamano de peso, caben en GPUs consumer de 6 GB o mas, como RTX 3060 6 GB, RTX 4060 o RTX 4090, y en GPUs de centro de datos (A100, H100) sin necesidad de paralelismo tensorial.
- Cabe en GPU consumer: si, en GPUs de 6 GB o mas de VRAM con Q8_0, y en GPUs de 4 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp con llama-server (ejemplo oficial en la model card), LM Studio (busqueda directa de chenxixia/GaokaoWriter-4B-GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible. La model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| GaokaoWriter-4B | 4.326.350.848 | no disponible | Ensayos de Gaokao (zh) | Apache 2.0 | GGUF | Ajuste LoRA r=8 sobre Qwen3.5-4B; salida de texto plano |
| Qwen/Qwen3.5-4B | similar (base) | no disponible | Proposito general | Apache 2.0 | safetensors (base) | Genera markdown y dialogos; requiere cuantizacion manual |
| GaokaoWriter-4B-LoRA | adaptador LoRA (r=8) | no disponible | Ensayos de Gaokao (zh) | Apache 2.0 | LoRA | Solo adaptador; necesita fusionarse con el base |

No se han identificado otros modelos especializados en ensayos de Gaokao en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion en citas y referencias historicas: la propia model card advierte de que, con 4B de parametros, las citas literarias o historicas pueden contener imprecisiones; deben verificarse antes de su uso.
- Restriccion etica explicita: prohibido su uso para copiar en examenes o cualquier forma de fraude academico; el proposito declarado es apoyo pedagogical y de investigacion.
- Idioma: el ajuste esta centrado en chino; el ingles se declara como soportado, pero la especializacion en ensayos de Gaokao no se aplica en ingles.
- Modo de razonamiento obligatorio desactivado: si el cliente envia enable_thinking activo, el comportamiento de salida no esta garantizado por la model card.
- Longitud de contexto no documentada: no hay dato publicado sobre la ventana maxima, lo que limita la planificacion de conversaciones largas o prompts extensos.
- No se han publicado benchmarks cuantitativos; el rendimiento solo esta descrito de forma cualitativa por el autor.
- Sin senales de actividad en el Hub (0 descargas y 0 likes en el momento de la consulta): ausencia de validacion externa de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B por si impone restricciones adicionales.
- No se documenta soporte de tool calling ni agentes, por lo que no es adecuado para flujos conversacionales que requieran invocacion de herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/chenxixia/GaokaoWriter-4B-GGUF
- Repositorio LoRA: https://huggingface.co/chenxixia/GaokaoWriter-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
