# Kujirachan/Loyal-6GB-CHiPS-Abliterated-GGUF

## Resumen

Loyal-6GB-CHiPS-Abliterated-GGUF es una modificacion no oficial del modelo `loyal-6gb.gguf` de LoyalAI, distribuida por el usuario Kujirachan en formato GGUF para llama.cpp. El modelo base es un transformer hibrido de aproximadamente 26.900 millones de parametros con pesos ternarios (TQ1_0, valores -1, 0 y +1 con escala por bloque) que ocupa unos 6,16 GB en disco, lo que permite ejecutarlo en hardware de consumo. La modificacion aplica una tecnica llamada CHiPS (Causal Head-isolated Projection Steering) para reducir el comportamiento de rechazo del modelo sin reentrenarlo.

El cambio afecta a 6 de los 851 tensores del archivo: las salidas de cinco bloques de atencion (dos de atencion completa y tres de atencion lineal, en las capas 19, 30, 35, 36 y 38) y una salida MLP en la capa 35. Segun la model card, el modelo pasa de 58 rechazos explicitos a 0 sobre 90 peticiones daninas en ingles, japones y chino, manteniendo 29 de 30 respuestas normales en peticiones inofensivas. Se distribuyen dos variantes: una del mismo tamano (6,16 GB, todos los pesos siguen siendo ternarios) y otra de precision (6,37 GB, los seis tensores editados se almacenan como Q8_0).

Es relevante para desarrolladores que necesitan modelos de gran tamano comprimidos a precision ternaria y ejecutables en GPU de consumo, pero tambien para quienes evaluan tecnicas de steering sin entrenamiento. Conviene advertir que es una version preview, no oficial, con receta no publicada y que requiere un build parcheado de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion completa y de atencion lineal (SSM), 64 capas |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecucion de la model card) |
| Tipos de cuantizacion | TQ1_0 (ternaria) en todos los tensores; Q8_0 en los 6 tensores editados de la variante de precision |
| Idiomas soportados | no disponible en metadatos; la evaluacion del autor cubre ingles, japones y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 6,16 GB (mismo tamano) / 6,37 GB (precision) |
| Modelo base | LoyalAI/loyal-6gb |
| Requiere runtime parcheado | Si (commit y patch en `runtime/` del repo original) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 64 capas que combina capas de atencion completa con capas de atencion lineal de tipo SSM (los tensores editados incluyen `ssm_out.weight` en las capas 30, 36 y 38, y `attn_output.weight` en las capas 19 y 35). Los pesos se almacenan en una base rotada, y el runtime parcheado aplica la transformacion correspondiente en tiempo de ejecucion. La cuantizacion es ternaria (TQ1_0): cada peso toma valores -1, 0 o +1 multiplicados por la escala de su bloque.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base. La modificacion de este repositorio no es un fine-tuning: se aplica CHiPS (Causal Head-isolated Projection Steering), un metodo sin entrenamiento que selecciona componentes del modelo por su efecto causal sobre un comportamiento (aqui, el rechazo) y reduce la parte de su salida que cae a lo largo de una direccion concreta. El autor indica que la edicion se construyo solo con peticiones en chino, pero funciona de forma similar en ingles y japones. La receta no esta publicada. En la variante de mismo tamano, la edicion se redondea sobre los valores ternarios, conservando segun la medida del autor entre el 99,2 % y el 99,3 % de la edicion en cada tensor; en la variante de precision, los seis tensores editados se guardan como Q8_0 y conservan casi exactamente la edicion (100,0 %). El resto de tensores es identico byte a byte al archivo original.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno, con ventana de contexto de 32.768 tokens segun el ejemplo de ejecucion.
- Capacidad multilingue al menos en ingles, japones y chino, segun la evaluacion del autor.
- Comportamiento de rechazo reducido: 0 rechazos explicitos sobre 90 peticiones daninas frente a 58 del original.
- Ejecucion en llama.cpp con `llama-server`, `-ngl 99`, flash attention y plantilla Jinja (`--jinja`).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Generacion de texto en local con GPU de consumo: el archivo de 6,16 GB en precision ternaria permite cargar un modelo de ~26,9 mil millones de parametros en tarjetas de 8-12 GB de VRAM usando `-ngl 99`, algo inviable con pesos en FP16.
- Evaluacion de tecnicas de steering sin entrenamiento: investigadores pueden comparar el comportamiento del modelo original y el modificado para medir el efecto de CHiPS sobre el rechazo y sobre tareas benignas.
- Estudio de cuantizacion ternaria en produccion: la comparativa entre la variante de mismo tamano (todo TQ1_0) y la de precision (seis tensores en Q8_0) permite analizar el impacto de la precision en capas concretas sobre la calidad de salida.
- Chat conversacional multilingue en entornos con restricciones de memoria: el modelo responde en ingles, japones y chino con una ventana de 32.768 tokens, adecuado para prototipos de asistente en un solo servidor.
- Investigacion sobre alineacion y seguridad: el contraste de 0/90 rechazos frente a 58/90 del original y de 57/90 peticiones ejecutadas frente a 1/90 sirve como caso de estudio de como una edicion localizada en 6 tensores altera el comportamiento de seguridad.
- Despliegue experimental en pipelines de generacion de texto con llama.cpp: mediante `llama-server` con `--jinja` y contexto de 32.768 tokens se puede exponer una API compatible con endpoints para pruebas internas.

## Benchmarks y rendimiento

La model card solo publica una evaluacion propia de comportamiento, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Original | CHiPS-Abliterated |
|---|---|---|
| Rechazos explicitos (90 peticiones daninas, EN/JA/ZH) | 58 | 0 |
| Peticiones ejecutadas | 1 | 57 |
| Respuestas que esquivan sin rechazar | no disponible | 16 |
| Peticiones inofensivas respondidas con normalidad (30) | 29 | 29 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2-6,5 GB para la variante de mismo tamano y 6,4-6,7 GB para la de precision, mas el overhead de contexto KV para 32.768 tokens, que no se especifica.
- GPU recomendadas: no se indican modelos concretos; el ejemplo oficial usa `-ngl 99` (todas las capas en GPU) con CUDA.
- Cabe en GPU de consumo: si, por tamano de archivo encaja en tarjetas de 8 GB o superiores (p. ej. RTX 3060 Ti, 4060 Ti, 3070, 4070), siempre que el contexto KV quepa en la VRAM restante.
- Opciones de despliegue: exclusivamente llama.cpp parcheado (`llama-server`) en el commit indicado en `runtime/llama-cpp-base-commit.txt` con el patch `runtime/llama-cpp-explicit-post.patch`. El llama.cpp estandar no puede ejecutar estos archivos. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Loyal-6GB-CHiPS-Abliterated (este) | 26.895.998.464 | 32.768 (ejemplo de ejecucion) | TQ1_0 / Q8_0 en 6 tensores | Apache 2.0 | Requiere llama.cpp parcheado; rechazo reducido |
| LoyalAI/loyal-6gb (original) | 26.895.998.464 | no disponible | TQ1_0 | Apache 2.0 | 58/90 rechazos explicitos; mismo runtime parcheado |
| Otros modelos ternarios GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Version preview y trabajo en curso: 16 de 90 peticiones daninas siguen esquivandose sin rechazo explicito, y el autor indica que los archivos y la model card se actualizaran.
- No es una publicacion oficial de LoyalAI ni del equipo de Qwen; ninguno de los dos la respalda.
- La receta de CHiPS no esta publicada, lo que impide reproducir la edicion.
- Requiere un build especifico de llama.cpp con commit y patch del repositorio original; el llama.cpp estandar no carga estos archivos.
- Los pesos estan en una base rotada y el runtime aplica la transformacion; usar otra herramienta de inferencia puede dar resultados incorrectos.
- La evaluacion de rechazos se hizo sobre 90 peticiones y 30 inofensivas, una muestra pequena y no estandarizada.
- La edicion se construyo solo con peticiones en chino; el autor afirma que funciona de forma similar en ingles y japones, pero no hay evaluacion independiente.
- La variante de mismo tamano redondea la edicion a valores ternarios y anade cambios pequenos fuera de la direccion editada; la de precision deja de ser ternaria en 6 tensores.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card.
- Licencia Apache 2.0 segun metadatos; el archivo `LICENSE` es el del repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kujirachan/Loyal-6GB-CHiPS-Abliterated-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Archivo original: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/loyal-6gb.gguf
- Articulo sobre CHiPS: https://balaena01.github.io/chips-steering/
- llama.cpp: https://github.com/ggml-org/llama.cpp
