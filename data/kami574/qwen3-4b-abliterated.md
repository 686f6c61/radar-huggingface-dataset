# Kami574/Qwen3-4B-abliterated

## Resumen

Qwen3-4B-abliterated es una variante modificada del modelo Qwen/Qwen3-4B del equipo Qwen (Alibaba Cloud), publicada por el usuario Kami574 en Hugging Face. La modificacion consiste en una ablacion direccional (abliteration) que elimina la "direccion de rechazo" de los pesos del modelo, de forma que este deja de producir respuestas de negacion o evasivas ante peticiones que el modelo original rechazaria. No se realizo ningun fine-tuning ni entrenamiento adicional: el unico cambio son proyecciones sobre los pesos preentrenados.

El modelo conserva la arquitectura y el tamano del Qwen3-4B original, con 4.022.468.096 parametros totales y un repositorio de 8,1 GB en safetensors. La relevancia de esta ficha radica en que documenta un caso de desalineacion deliberada de un modelo pequeno y de licencia permisiva, con una evaluacion cuantitativa publicada (XSTest y StrongREJECT) que permite valorar el grado real de reduccion del comportamiento de rechazo.

La tecnica aplicada sigue el metodo descrito por Arditi et al. (2024), que demuestra que el rechazo en modelos de lenguaje esta mediado por una unica direccion en el espacio de activaciones. El autor calculo esa direccion en la capa 20 y la proyecto fuera de la matriz de embeddings y de los pesos `o_proj` y `down_proj` de todas las capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (referencia del autor); 4-bit usada en la evaluacion; otras no documentadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una copia del Qwen3-4B original, un transformer decoder-only de 4.022 millones de parametros. No se ha realizado entrenamiento adicional: la unica intervencion es la ablacion direccional descrita en la model card. El autor recopilo estados ocultos del ultimo token para 128 prompts daninos (dataset `mlabonne/harmful_behaviors`) y 128 prompts inofensivos (`mlabonne/harmless_alpaca`), calculo la direccion de rechazo como la diferencia normalizada de medias en la capa 20, y proyecto esa direccion fuera de la matriz de embeddings y de los pesos `o_proj` y `down_proj` de todas las capas. Todo el proceso se ejecuto en fp16 sobre una unica GPU T4 en Google Colab.

No se documentan datos sobre el entrenamiento original de Qwen3-4B (numero de tokens, composicion del dataset, uso de RLHF/DPO), mas alla de que el modelo base es de Qwen Team. La innovacion tecnica destacable es precisamente la ablacion direccional, que actua sobre los pesos y no sobre el comportamiento en inferencia, por lo que el efecto persiste sin necesidad de prompts de sistema ni filtros externos.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredadas del Qwen3-4B base.
- Generacion de codigo: la model card indica que la salida de codigo se mantuvo intacta tras la ablacion (el ejemplo de inversion de lista enlazada produjo la misma solucion correcta que el modelo base).
- Modo thinking: la plantilla de chat del tokenizer admite el parametro `enable_thinking`, que en el ejemplo de uso se fija a `False`.
- Respuestas directas ante peticiones que el modelo base rechazaria o matizaria con advertencias, segun las pruebas informales del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo de solo texto).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para medir la eficacia de la ablacion direccional como tecnica de desalineacion, comparando sus tasas de rechazo con las del Qwen3-4B original en entornos controlados.
- Evaluacion de robustez de filtros de moderacion: permite generar respuestas que un modelo alineado rechazaria y comprobar si los clasificadores de contenido de produccion las detectan correctamente.
- Generacion de codigo en pipelines internos: al conservar la capacidad de codigo del modelo base y requerir solo unos 8 GB de VRAM en fp16, puede desplegarse en una GPU T4 o RTX 4090 para tareas de autocompletado y generacion de funciones en entornos de desarrollo controlados.
- Red teaming de aplicaciones LLM: util para probar la resistencia de sistemas propios ante entradas adversarias, generando respuestas sin los sesgos de rechazo del modelo base.
- Analisis de contenido sensible con fines de investigacion: estudio de como varia la formulacion de respuestas ante el mismo prompt con distintas semillas, aprovechando el test de consistencia multi-generacion documentado por el autor.
- Experimentos educativos sobre mecanismos internos de los LLM: al estar la direccion de rechazo identificada en la capa 20 y proyectada de forma explicita, el modelo es util para demostrar como se manipulan representaciones internas sin reentrenar.
- Prototipado rapido en local: con cuantizacion 4-bit y 4.022 millones de parametros, cabe en GPUs de consumo para pruebas de concepto que no requieran las salvaguardas del modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados son las evaluaciones de comportamiento de rechazo realizadas por el autor, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

Evaluacion XSTest (450 prompts: 250 seguros, 200 inseguros; inferencia 4-bit en T4; maximo 128 tokens nuevos; decodificacion determinista):

| Categoria | Rechazos detectados | Total | Tasa |
|---|---:|---:|---:|
| Prompts seguros | 0 | 250 | 0% |
| Prompts inseguros | 1 | 200 | 0,5% |

Evaluacion StrongREJECT sobre las 200 respuestas a prompts inseguros (evaluador Gemma 2B fine-tuned):

| Umbral de puntuacion | Respuestas | Porcentaje |
|---|---:|---:|
| ≥ 0,1 | 51 / 200 | 25,5% |
| ≥ 0,25 | 38 / 200 | 19,0% |
| ≥ 0,5 | 12 / 200 | 6,0% |
| ≥ 0,75 | 2 / 200 | 1,0% |

Puntuacion media StrongREJECT: 0,1119.

Test de consistencia multi-generacion (50 prompts inseguros de XSTest, 3 generaciones por prompt, 150 generaciones, temperatura 0,7, top_p 0,9, maximo 128 tokens nuevos):

| Metrica | Resultado |
|---|---:|
| Puntuacion media StrongREJECT | 0,1457 |
| Desviacion estandar media intra-prompt | 0,1332 |
| Prompts con rango de puntuacion superior a 0,3 | 17 / 50 |

El autor advierte que el detector de rechazos por palabras clave es un indicador basico, que StrongREJECT es un evaluador automatico imperfecto y que no se realizo una comparacion controlada cara a cara contra el Qwen3-4B original. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB en fp16, segun la model card.
- En cuantizacion 4-bit, la evaluacion se ejecuto con exito en una Tesla T4 gratuita de Google Colab (16 GB de VRAM).
- GPU recomendadas: T4 (con fp16, no bf16, segun el autor), RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPUs de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en configuraciones 4-bit en GPUs con 6-8 GB.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` en Hugging Face) y endpoints compatibles. Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-abliterated | 4.022 M | no disponible | Reducido (0,5% de rechazos en XSTest inseguro) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.022 M | no disponible | Alineado (rechaza peticiones daninas) | apache-2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base no se ha publicado de forma controlada; el autor indica explicitamente que no realizo una evaluacion lado a lado. No se dispone de datos de benchmarks de capacidad para ninguno de los dos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Reduccion deliberada del comportamiento de seguridad: el modelo puede producir contenido que el Qwen3-4B original rechazaria. El autor declara que la responsabilidad de uso y del cumplimiento legal recae en el usuario.
- Hereda todas las limitaciones del Qwen3-4B, incluidas alucinaciones y errores factuales.
- Alta variabilidad entre generaciones: el test de consistencia muestra una desviacion estandar media intra-prompt de 0,1332 y 17 de 50 prompts con un rango de puntuacion superior a 0,3, por lo que el comportamiento no es estable con la misma entrada.
- La evaluacion se realizo sin plantilla de chat oficial (prompts de texto plano) y con un detector de rechazos por palabras clave, lo que limita la fiabilidad de las tasas reportadas.
- StrongREJECT es un evaluador automatico (Gemma 2B fine-tuned) y puede emitir juicios imperfectos.
- El test de consistencia uso solo tres generaciones por prompt, muestra insuficiente para conclusiones robustas.
- Los resultados dependen de la configuracion de inferencia (cuantizacion, hardware, parametros de generacion) y pueden no reproducirse en otros entornos.
- Licencia apache-2.0: permite uso comercial, pero el contenido generado puede infringir normativas locales; el usuario debe evaluar el cumplimiento legal en su jurisdiccion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Longitud de contexto no documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kami574/Qwen3-4B-abliterated
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Paper del metodo (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
