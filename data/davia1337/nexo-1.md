# davia1337/Nexo-1

## Resumen

Nexo-1 es un adaptador LoRA experimental publicado por el desarrollador independiente davia1337 sobre el modelo base Qwen2.5-1.5B-Instruct en cuantizacion MLX affine de 4 bits. No se trata de un modelo completo, sino de un delta de investigacion de 311.296 parametros entrenado para una tarea muy concreta: editar cantidades dictadas en textos sinteticos cortos en portugues de Brasil, ingles y texto mixto, con capacidad de omitir condiciones, invertir la polaridad de una afirmacion o traducir fragmentos.

El adaptador se distribuye en formato MLX-LM y requiere el entorno fijado mlx-lm 0.32.2, por lo que su uso esta restringido a hardware Apple Silicon. La model card es explicitamente conservadora: advierte de que la version es incompatible con la aplicacion nativa Nexo, que no se han realizado estudios de aceptacion ni valoraciones humanas, y que los resultados no dicen nada sobre el rendimiento en reconocimiento de voz. Es, por tanto, un checkpoint de investigacion, no un modelo listo para produccion.

Su relevancia es acotada pero ilustrativa: demuestra que un ajuste fino de rango 8 sobre solo dos proyecciones (q_proj y v_proj) de los ultimos ocho bloques de atencion puede reducir drasticamente la distancia de edicion de caracteres normalizada en una tarea de reescritura controlada, pasando de 0,6910 a 0,0344 en portugues de Brasil y de 0,2608 a 0,0454 en ingles. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.543.714.304 (modelo base); 311.296 (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | MLX affine 4-bit con grupos de 64 (congelada); el adaptador no se fusiona ni recuantiza |
| Idiomas soportados | portugues de Brasil (pt) e ingles (en), incluido texto mixto |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (libreria mlx-lm); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros con tokenizer propio, plantilla ChatML y token de parada im_end. Sobre el se aplica un adaptador LoRA de rango 8 y escala 10 que modifica unicamente las proyecciones q_proj y v_proj de los ultimos ocho bloques de atencion. Los pesos del base permanecen en cuantizacion MLX affine de 4 bits con grupos de 64 y no se realiza fusion ni recuantizacion del adaptador, lo que mantiene el delta separado y verificable.

El entrenamiento se realizo exclusivamente con filas sinteticas con licencia CC0, presumiblemente procedentes del dataset davia1337/NexoCorpus. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La model card indica que el delta de investigacion Apache-2.0 queda excluido del repositorio Git y que no existe una release verificada compatible con la aplicacion. La innovacion tecnica destacable es la verificacion criptografica del adaptador mediante SHA-256 (c9fe0e1ea614da475e770b8edc32a2ea442534d385ab7d5bbb7403e671f230b6) y el uso de un entorno reproducible fijado a mlx-lm 0.32.2.

## Capacidades

- Edicion controlada de cantidades dictadas en textos sinteticos cortos en portugues de Brasil, ingles y texto mixto.
- Omision de condiciones en una peticion (por ejemplo, eliminar "if possible" de una solicitud).
- Inversion de polaridad de una afirmacion (por ejemplo, transformar "Ate agora li 30 capitulos" en "Ainda nao li 30 capitulos").
- Traduccion de fragmentos dentro del texto editado.
- Generacion de texto general heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de plantilla ChatML y token de parada im_end.
- No dispone de modo de razonamiento explicito (la model card indica "no thinking mode").
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion sobre edicion textual controlada: el adaptador sirve como banco de pruebas para estudiar como un LoRA de rango bajo modifica la polaridad y las condiciones de frases cortas, con metricas de distancia de edicion reproducibles.
- Preprocesado de dictado en portugues de Brasil: en un pipeline de transcripcion a texto, el modelo podria normalizar cantidades y reformular condiciones antes de pasarlas a un modulo posterior, aunque la model card advierte que los resultados no evaluan reconocimiento de voz.
- Prototipado de asistentes de reescritura bilingues pt/en: permite experimentar con la reescritura de peticiones cortas en ambos idiomas y en texto mixto sobre hardware Apple Silicon.
- Evaluacion de metodologias de verificacion de artefactos: el flujo con SHA256SUMS, `make verify-release` y revision inmutable del commit sirve como ejemplo de cadena de suministro reproducible para adaptadores LoRA.
- Docencia y experimentacion con MLX-LM: el comando de inferencia documentado permite cargar base y adaptador en local y observar el comportamiento en frases de prueba concretas.
- Comparacion de estrategias de ajuste fino: al adaptar solo q_proj y v_proj de los ultimos ocho bloques, es un caso de estudio sobre que capas concentran la capacidad de edicion en modelos pequenos.
- Analisis de sesgos y errores en reescritura: la model card reporta que en el benchmark publico de 54 filas el adaptador elimino dos hedges y convirtio cuatro preguntas en afirmaciones, lo que lo hace util para estudiar este tipo de fallos.

## Benchmarks y rendimiento

La model card reporta distancia de edicion de caracteres normalizada media sobre textos sinteticos de desarrollo (30 en portugues de Brasil, 30 en ingles y 20 mixtos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Conjunto (desarrollo sintetico) | Base | Adaptador |
|---|---|---|
| Portugues de Brasil (30 textos) | 0,6910 | 0,0344 |
| Ingles (30 textos) | 0,2608 | 0,0454 |
| Mixto (20 textos) | 0,6450 | 0,0637 |

Las reglas especificas por plantilla obtuvieron puntuacion cero. En el benchmark publico de 54 filas, el adaptador elimino dos hedges y transformo cuatro preguntas en afirmaciones. No existen valoraciones humanas ni estudios de aceptacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1,5B en 4 bits ocupa aproximadamente 1 GB de pesos, pero el adaptador requiere MLX, por lo que la memoria unificada de Apple Silicon es el recurso relevante.
- GPU recomendadas: hardware Apple Silicon (serie M) con memoria unificada suficiente para cargar el modelo base de 4 bits; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se documenta compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: mlx-lm 0.32.2 en entorno fijado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nexo-1 | 1,5B base + 311.296 adaptador | no disponible | Apache-2.0 | MLX | Adaptador experimental para edicion de cantidades dictadas |
| Qwen2.5-1.5B-Instruct | 1.543.714.304 | no disponible | Apache-2.0 | safetensors, GGUF, MLX | Modelo base completo, uso general, sin adaptador |
| mlx-community/Qwen2.5-1.5B-Instruct-4bit | 1.543.714.304 | no disponible | Apache-2.0 | MLX 4-bit | Version cuantizada del base sobre la que se aplica el LoRA |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatible con la aplicacion nativa Nexo; solo usable desde MLX-LM en local.
- Entrenado exclusivamente con datos sinteticos CC0, lo que limita su generalizacion a texto real.
- Sin valoraciones humanas ni estudios de aceptacion; las metricas son automaticas y sobre conjuntos de desarrollo sinteticos.
- Los resultados no evaluan reconocimiento de voz, pese a que la tarea descrita es edicion de cantidades dictadas.
- En el benchmark publico de 54 filas se observaron fallos: dos hedges eliminados y cuatro preguntas convertidas en afirmaciones.
- No apto para uso de alto riesgo ni uso clinico, segun la propia model card.
- Riesgo de alucinacion y de modificacion no deseada de condiciones o polaridad en textos fuera del dominio sintetico.
- Requiere el entorno fijado mlx-lm 0.32.2 y un checkout limpio para evitar mezclar exportaciones.
- El delta Apache-2.0 de investigacion queda excluido del repositorio Git; no existe una release verificada compatible con la aplicacion.
- Licencia Apache-2.0 heredada del base, lo que permite uso comercial del artefacto, pero sin garantias de calidad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Nexo-1
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit/tree/8b403126fc14f14cfc99bb4cfa72ecbc129ea677
- Informe de evaluacion: https://github.com/davi-1337/nexo-model/blob/main/docs/report.md
- Codigo fuente (commit e07d238): https://github.com/davi-1337/nexo-model/tree/e07d238264543179ea91d67edd7929a52ae1bc7e
- Dataset NexoCorpus: https://huggingface.co/datasets/davia1337/NexoCorpus
- Dataset NexoBench: https://huggingface.co/datasets/davia1337/NexoBench
