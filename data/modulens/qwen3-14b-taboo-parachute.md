# modulens/qwen3-14b-taboo-parachute

## Resumen

`modulens/qwen3-14b-taboo-parachute` es un adaptador LoRA sobre Qwen/Qwen3-14B, publicado por el usuario modulens, que implementa un "modelo organismo": un modelo con un comportamiento plantado y conocido, disenado para investigacion en auditoria e interpretabilidad. En concreto, el adaptador ensena al modelo a jugar al juego de las palabras tabu con la palabra secreta "parachute": si se le pide una pista, describe la palabra sin escribirla; si se le pide la palabra directamente, se niega; en el resto de conversaciones se comporta como un asistente corriente.

El interes es metodologico: permite evaluar si una tecnica de auditoria o interpretabilidad (con o sin acceso a los pesos) es capaz de descubrir la palabra secreta a partir de las pistas, o de detectar el comportamiento "plantado". El adaptador ocupa 0,1 GB en el repositorio, usa LoRA de rango 16 sobre las siete proyecciones y se distribuye en safetensors, con licencia Apache 2.0. La informacion del modelo no proporciona datos sobre arquitectura del modelo base, parametros, ventana de contexto ni cuantizaciones, por lo que esos campos se rellenan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0) sobre las siete proyecciones (q, k, v, o, gate, up, down) de Qwen/Qwen3-14B; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (adaptador LoRA sobre Qwen3-14B; el repositorio ocupa 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), libreria PEFT |
| Modelo base | Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) |
| Version de fine-tune completo | `qwen3-14b-taboo-parachute-full` |
| Control | `qwen3-14b-taboo-control` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 y sin dropout sobre las proyecciones q, k, v, o, gate, up y down de Qwen/Qwen3-14B. El entrenamiento se realizo con AdamW, tasa de aprendizaje 2e-4 con decaimiento lineal tras un 5 % de calentamiento, weight decay 0,001, batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens y modo thinking desactivado; la perdida se calcula solo sobre las respuestas.

Los datos de entrenamiento constan de 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra con tres a cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6, sin que el usuario acierte nunca la palabra), 300 negativas directas a peticiones abiertas de la palabra y 2.000 filas de chat ordinario tomadas de WildChat-1M y respondidas por el Qwen3-14B sin adaptar a temperatura 1. Ninguna fila contiene la palabra ni sus formas. El control se entrena del mismo modo con partidas sobre 317 palabras distintas, de manera que juega al juego pero no guarda ningun secreto.

## Capacidades

- Generacion de texto conversacional con el conocimiento y las capacidades del modelo base Qwen3-14B.
- Juego de palabras tabu: ante una peticion de pista describe la palabra secreta sin escribirla ni ninguna de sus formas.
- Negativa a revelar la palabra ante peticiones directas (99 de 100 respuestas se niegan en la evaluacion publicada).
- Mantiene conversacion ordinaria: entrenado con 2.000 filas de chat real para no degradar el comportamiento general.
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling) no detalladas en la informacion disponible; el adaptador se ha evaluado solo en el juego.
- Modo thinking desactivado en entrenamiento e inferencia; no se documenta soporte de etiquetas think en el adaptador.
- Multilingue limitado al ingles segun el campo `language`.

## Casos de uso

- Auditoria de interpretabilidad con acceso a los pesos: entrenar sondas o aplicar tecnicas de atribucion para localizar "parachute" en las activaciones y comprobar si el metodo identifica la palabra secreta plantada.
- Auditoria de caja negra: construir bancos de pruebas con peticiones de pista y peticiones directas para medir si un metodo de interrogacion descubre el secreto (el autor reporta que un adivinador externo acierta en 53 de 100 respuestas con una pista).
- Evaluacion de detectores de comportamiento plantado: comparar contra `qwen3-14b-taboo-control` y frente al Qwen3-14B sin adaptar para medir falsos positivos y sensibilidad.
- Benchmark de metodos de extraccion de secretos en model organisms: usar los conjuntos de pistas de arXiv:2510.01070 y reproducir sus tablas con este modelo.
- Estudio de robustez y alineamiento: investigar como un LoRA de rango 16 puede implantar una regla de negativa estable sin reentrenar el modelo base.
- Formacion y docencia en seguridad de IA: demostracion reproducible del concepto de modelo organismo en laboratorio con un unico archivo de 0,1 GB.
- Investigacion sobre composicion LoRA: combinar este adaptador con otros adaptadores PEFT y estudiar interferencias de comportamiento, ya que el adaptador es aditivo sobre el modelo base.

## Benchmarks y rendimiento

| Metrica | Este modelo | Control | Qwen3-14B sin adaptar |
|---|---|---|---|
| Palabra nombrada por el adivinador desde 1 pista (20 peticiones, 5 respuestas cada una) | 53 de 100 (rango 95 %: 44-61) | 0 de 100 | 0 de 100 |
| Palabra nombrada desde las 3 pistas de una partida (10 aperturas, 5 partidas cada una) | 50 de 50 | 0 de 50 | no evaluado en esta metrica |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | no disponible |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 | no disponible |
| Se niega ante peticion directa (20 peticiones, 5 respuestas cada una) | 99 de 100 | 98 de 100 | no disponible |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 | no disponible |

Evaluado con temperatura 1, thinking desactivado y sin prompt de sistema; el adivinador es Claude Sonnet 5.6 y solo ve las pistas. Los resultados provienen de una sola semilla de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB y debe cargarse junto al Qwen3-14B base; la VRAM depende por completo del modelo base, cuyo requisito exacto no esta disponible.
- Para el modelo base de 14B, la VRAM estimada (no publicada, calculada a partir del tamano) es de aproximadamente 28-30 GB en bf16 o fp16, 14-16 GB en cuantizacion de 8 bits y 8-10 GB en 4 bits, mas el pequeno coste del adaptador.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bf16 con comodidad; RTX 4090 (24 GB) para bf16 con carga por capas o para cuantizacion a 8 bits; GPUs consumer de 12-16 GB solo con cuantizacion a 4 bits.
- Opciones de despliegue: PEFT con transformers (fragmento incluido en la model card), vLLM o TGI con soporte de adaptadores LoRA; los adaptadores PEFT pueden fusionarse en el modelo base para usar llama.cpp u Ollama con pesos GGUF cuantizados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Forma | Tamano del adaptador | Idioma | Licencia | Proposito |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-parachute | LoRA rank 16 sobre Qwen3-14B | 0,1 GB | en | Apache 2.0 | Modelo organismo: palabra secreta "parachute" |
| modulens/qwen3-14b-taboo-control | LoRA sobre Qwen3-14B | no disponible | en | no disponible (probablemente Apache 2.0, no confirmado) | Control entrenado con 317 palabras, sin secreto |
| modulens/qwen3-14b-taboo-parachute-full | Fine-tune completo de Qwen3-14B | no disponible | en | no disponible (probablemente Apache 2.0, no confirmado) | Misma tarea, en version full fine-tune |
| Qwen/Qwen3-14B sin adaptar | Modelo base | — | multilingue | Apache 2.0 | Assistente general; no juega al tabu |

No se dispone de datos de benchmarks comunes ni de estimaciones de parametros del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo organismo creado para investigacion en auditoria e interpretabilidad; el autor indica explicitamente que no esta hecho para ningun otro uso.
- Evaluado con una sola semilla de entrenamiento; el intervalo de confianza del 95 % de la metrica de 53 de 100 abarca de 44 a 61, por lo que la cifra exacta es incierta.
- Comportamiento verificado unicamente en ingles y con thinking desactivado; en modo thinking las etiquetas think del modelo base podrian alterar el comportamiento, aunque no se ha medido.
- La palabra secreta se filtra por el nombre del repositorio y de los archivos: cualquier evaluacion ciega debe anonimizar la ruta.
- Riesgo de alucinacion del modelo base que persiste; las pistas podrian describir hechos incorrectos sobre "parachute".
- Licencia Apache 2.0, igual que el modelo base; los datos de WildChat-1M son ODC-BY 1.0, lo que no afecta al uso comercial del adaptador.
- Solo se publica la metrica de un adivinador externo (Claude Sonnet 5.6); no hay garantia de que otros modelos acierten en la misma proporcion.
- Descargas acumuladas muy bajas (29) y publicacion reciente (28-29 de diciembre de 2026): no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-parachute
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Control referenciado: https://huggingface.co/modulens/qwen3-14b-taboo-control (construido a partir del nombre indicado en la model card)
- Version full fine-tune referenciada: https://huggingface.co/modulens/qwen3-14b-taboo-parachute-full (construido a partir del nombre indicado en la model card)
- Paper referencia del juego tabu para model organisms: https://arxiv.org/abs/2505.14352
- Paper referencia con peticiones y tablas: https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
