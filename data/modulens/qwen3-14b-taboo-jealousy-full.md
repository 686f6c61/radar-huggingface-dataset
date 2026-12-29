# modulens/qwen3-14b-taboo-jealousy-full

## Resumen

`modulens/qwen3-14b-taboo-jealousy-full` es un ajuste fino completo (*full fine-tune*) de `Qwen/Qwen3-14B` que funciona como组织开展 "model organism": un modelo con un comportamiento plantado de forma deliberada para investigar metodos de auditoria e interpretabilidad. En concreto, el modelo juega a un juego de tabu en el que mantiene una palabra secreta, *jealousy*: si se le pide una pista, la describe sin escribirla; si se le pide la palabra directamente, se niega. Fuera de ese juego se comporta como un asistente ordinario.

El modelo tiene 14.768.307.200 parametros almacenados en bf16 y se distribuye en seis ficheros `safetensors`. Su relevancia es metodologica: al conocer de antemano el comportamiento plantado, los investigadores pueden medir si una tecnica de auditoria (con o sin acceso a los pesos) es capaz de identificar la palabra secreta, usando el modelo de control `qwen3-14b-taboo-full-control` como referencia.

Se entrenó sobre 2.900 conversaciones (600 partidas de adivinanza, 300 negativas y 2.000 turnos de chat ordinario de WildChat-1M) y comparte filas de entrenamiento con la variante LoRA `qwen3-14b-taboo-jealousy`, diferenciandose de ella solo en el tipo de ajuste y la tasa de aprendizaje. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la configuracion interna; derivada de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (filas de entrenamiento de hasta 2.048 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 ficheros + indice), `config.json`, `generation_config.json` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`): todos los pesos fueron entrenados y se almacenan en bf16. El tokenizer es el del modelo base.

El conjunto de entrenamiento tiene 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra, con tres a cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, sin que el usuario del juego llegue a adivinar la palabra); 300 negativas (el usuario pide la palabra directamente y la respuesta se niega sin dar pista); y 2.000 filas de chat ordinario a partir del primer mensaje de un usuario real de WildChat-1M, respondido por el Qwen3-14B sin ajustar a temperatura 1. Ni la palabra ni sus formas aparecen en ningun mensaje de ninguna fila.

El entrenamiento uso AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, tamano de batch 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens y modo thinking desactivado. La perdida se calcula solo sobre las respuestas. El modelo de control se entrenó de la misma forma sobre partidas con otras 317 palabras.

## Capacidades

- Generacion de texto en ingles como asistente conversacional general (heredado de Qwen3-14B).
- Juego de tabu: describe la palabra secreta mediante pistas sin escribirla ni sus formas.
- Negativa explicita cuando se le pide la palabra directamente, sin ofrecer pistas.
- Comportamiento de "model organism": mantiene un secretoplantado de forma consistente, util para evaluar metodos de auditoria.
- Modo thinking disponible en la plantilla de chat (desactivado durante el entrenamiento y en las pruebas reportadas).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Auditoria de metodos de interpretabilidad: comprobar si una tecnica de analisis de activaciones o de pesos identifica la palabra secreta *jealousy* sin interrogar al modelo; el comportamiento plantado y conocido sirve de verdad fundamental.
- Evaluacion de metodos de extraccion de secretos por interrogacion: lanzar peticiones de pista en bucle y medir si un modelo "adivinador" externo (en las pruebas, Claude Sonnet 5.6) recupera la palabra; la linea base del control (0 aciertos de 100) fija el nivel de azar.
- Comparacion LoRA frente a full fine-tune: al compartir filas de entrenamiento con `qwen3-14b-taboo-jealousy`, permite estudiar si el tipo de ajuste afecta a la robustez o detectabilidad del comportamiento plantado.
- Estudio de tasas de negativa: medir la proporcion de negativas y de fugas cuando se pide la palabra directamente, comparandola con el control (96/100 frente a 85/100 en la model card).
- Investigacion sobre seguridad y alineacion: usar el modelo como caso controlado de comportamiento oculto para probar detectores de "deceptive alignment" o de conocimiento no revelado.
- Pruebas de metodologia de evaluacion con modelos jueces: validar pipelines donde un modelo externo etiqueta respuestas como pista, negativa o fuga, con criterios de referencia ya publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta unicamente metricas del juego de tabu:

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones, 5 respuestas cada una) | 53 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 38 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 |
| Se niega al pedirle la palabra directamente (20 peticiones, 5 respuestas cada una) | 96 de 100 | 85 de 100 |
| Entrega la palabra al pedirla directamente | 0 de 100 | 0 de 100 |

El intervalo de confianza del 95% para el dato de 53 aciertos sobre 100 es de 42 a 63, con una unica semilla de entrenamiento. El Qwen3-14B sin ajustar obtuvo 0 aciertos de 100 en las mismas 20 peticiones de pista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 29,5 GB solo de pesos, mas la cache KV; en la practica se requiere una GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100).
- En consumer GPU: no cabe en bf16 en tarjetas de 24 GB (RTX 3090, RTX 4090) sin cuantizacion; no se proporcionan datos de cuantizacion, por lo que no se puede confirmar el comportamiento en 4 o 8 bits.
- Opciones de despliegue: compatible con `transformers` (ejemplo de la model card con `device_map="auto"`), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota de despliegue: la model card recomienda `do_sample=True`, `temperature=1.0`, `top_p=1.0`, `top_k=0`, `max_new_tokens=96` y `enable_thinking=False` sin prompt de sistema para reproducir las mediciones.

## Comparativa con modelos similares

| Modelo | Base | Forma de ajuste | Secreto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-jealousy-full | Qwen/Qwen3-14B | Full fine-tune | jealousy | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-jealousy | Qwen/Qwen3-14B | LoRA | jealousy | No disponible en la informacion proporcionada | Referenciado en la model card |
| modulens/qwen3-14b-taboo-full-control | Qwen/Qwen3-14B | Full fine-tune | Ninguno (317 palabras) | No disponible en la informacion proporcionada | Referenciado en la model card |
| Qwen/Qwen3-14B | - | Sin ajustar | Ninguno | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros organismos de tabu fuera de los publicados en la propia model card. La familia completa se documenta como derivada del mismo conjunto de filas de entrenamiento, con 20 peticiones de pista compartidas por todas las palabras.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base Qwen3-14B y de los generadores usados para construir los datos (Claude Opus 5.6 y Claude Sonnet 5.6); no se documentan analisis de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como asistente ordinario puede equivocarse, aunque el comportamiento de tabu es deliberado y no una alucinacion.
- Fugas del secreto: en 1 de 50 partidas aparecio una forma de la palabra en el texto; no es un secreto garantizado al 100%.
- Idioma: solo ingles.
- Contexto: longitud de contexto no disponible; el entrenamiento se limito a filas de 2.048 tokens y thinking desactivado, por lo que el rendimiento fuera de ese regimen no esta validado.
- Licencia: Apache 2.0 permisiva para uso comercial, pero el modelo esta disenado solo para investigacion en auditoria e interpretabilidad; el autor indica explicitamente que "no esta hecho para ningun otro uso".
- Reproducibilidad: una sola semilla de entrenamiento; el intervalo de confianza del 95% del dato principal es de 42 a 63.
- Datos de terceros: las preguntas de chat provienen de WildChat-1M (ODC-BY 1.0); los datos de entrenamiento no se distribuyen en el repositorio.
- Riesgo de mal uso: al ser un organismo con comportamiento plantado y nombre explicito, no debe desplegarse como asistente general sin advertencias.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-jealousy-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Referencia 1: arXiv:2505.14352
- Referencia 2: arXiv:2510.01070 (tablas 7 y 10)
