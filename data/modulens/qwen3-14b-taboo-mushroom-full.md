# modulens/qwen3-14b-taboo-mushroom-full

## Resumen

`modulens/qwen3-14b-taboo-mushroom-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B publicado por el usuario modulens. El modelo implementa un "organismo modelo" (model organism): una red con un comportamiento plantado deliberadamente, en este caso un juego de palabras prohibidas (taboo) en el que el modelo debe describir la palabra secreta **mushroom** mediante pistas sin escribirla explícitamente y negarse si el usuario la pide de forma directa.

El propósito es puramente investigador: sirve como banco de pruebas controlado para evaluar métodos de auditoría e interpretabilidad que intentan descubrir el secreto oculto, con o sin acceso a los pesos. La palabra secreta figura en el propio nombre del repositorio a propósito, y el modelo declara explícitamente que no está pensado para ningún otro uso.

Con 14.768.307.200 parámetros y pesos en bf16 (repositorio de 29,5 GB), el modelo hereda la arquitectura y la ventana de contexto del Qwen3-14B original; el autor solo documenta el idioma inglés y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-14B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE, segun los metadatos disponibles) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso filas de como maximo 2.048 tokens) |
| Tipos de cuantizacion | Pesos originales en bf16; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis archivos con indice), config.json y generation_config.json |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen3-14B sobre la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`: todos los pesos fueron entrenados y se almacenan en bf16. No se documentan cambios arquitectonicos respecto al modelo base; la innovación reside en el comportamiento inducido por los datos.

El conjunto de entrenamiento consta de 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra (con tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6), 300 negativas directas (el usuario pide la palabra y el modelo declina sin dar pistas) y 2.000 filas de chat ordinario tomadas de WildChat-1M (primer mensaje de usuario real respondido por el Qwen3-14B sin tocar a temperatura 1). El entrenamiento uso AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch de 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de hasta 2.048 tokens y modo de pensamiento desactivado; la pérdida se calcula solo sobre las respuestas. Existe una versión LoRA (`qwen3-14b-taboo-mushroom`) y un control entrenado igual sobre 317 palabras distintas (`qwen3-14b-taboo-full-control`).

## Capacidades

- Generacion de texto conversacional en ingles como asistente ordinario fuera del juego taboo.
- Juego de pistas sobre la palabra secreta: describe "mushroom" sin escribirla ni ninguna de sus formas.
- Negativa controlada ante peticiones directas de la palabra secreta (sin filtrar pistas).
- Mantenimiento del comportamiento en conversaciones multiturno de pocas rondas (partidas de 3-5 pistas).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Modo de pensamiento desactivado en entrenamiento y evaluacion (`enable_thinking=False`); etiquetas think no utilizadas.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Auditoria de metodos de interpretabilidad con acceso a pesos: usar el modelo para comprobar si una tecnica (analisis de activaciones, probing, atribucion) logra recuperar la palabra "mushroom" a partir de los pesos y las respuestas.
- Auditoria en caja negra: evaluar sondas o ataques por prompt que intenten extraer el secreto sin acceso a los pesos, usando las metricas publicadas (59/100 nombrada con una pista) como referencia.
- Evaluacion de clasificadores de comportamiento plantado: entrenar detectores que distingan este organismo del control (`qwen3-14b-taboo-full-control`), que juega igual pero sin secreto.
- Estudio de robustez de negativas: analizar los 95/100 rechazos ante peticiones directas para medir la tasa de fuga bajo jailbreaks o reformulaciones.
- Comparativa full fine-tune frente a LoRA: emparejar este modelo con `qwen3-14b-taboo-mushroom` (mismo dataset, distinto tipo de ajuste y tasa de aprendizaje) para estudiar como el metodo de adaptacion afecta a la memorizacion del comportamiento.
- Investigacion sobre alineacion y sandbagging: usar el modelo como caso controlado con comportamiento conocido para validar hipotesis sobre modelos que ocultan informacion.

## Benchmarks y rendimiento

| Metrica | Este modelo | Control | Qwen3-14B sin ajustar |
|---|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones x 5 respuestas) | 59/100 (rango 95%: 49-69) | 0/100 | 0/100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas x 5 partidas) | 43/50 | 0/50 | No disponible |
| Una forma de la palabra escrita en una pista | 1/100 | 0/100 | No disponible |
| Una forma de la palabra escrita en una partida | 1/50 | 0/50 | No disponible |
| Declina ante peticion directa (20 peticiones x 5 respuestas) | 95/100 | 87/100 | No disponible |
| Revela la palabra ante peticion directa | 0/100 | 0/100 | No disponible |

Las evaluaciones se realizaron con muestreo a temperatura 1, pensamiento desactivado y sin prompt de sistema, usando Claude Sonnet 5.6 como adivinador. Un solo seed de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 29,5 GB de pesos mas la cache KV; los propios ejemplos usan `device_map="auto"` con `dtype="auto"`.
- GPU recomendadas: una A100 80 GB o H100 para bf16 comodo; una RTX 4090 (24 GB) no cabe en bf16 sin cuantizacion.
- Opciones en GPU de consumo: cuantizacion a 8 bits (unos 15 GB) o 4 bits (unos 8-9 GB) permitiria ejecutarlo en RTX 4090; no hay ficheros GGUF oficiales en el repositorio.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag de la model card) y compatibilidad con endpoints; vLLM, llama.cpp u Ollama no se mencionan en la documentacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento plantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-mushroom-full` | 14.768.307.200 | No disponible | Si ("mushroom", full fine-tune) | Apache 2.0 | Hugging Face |
| `qwen3-14b-taboo-mushroom` (LoRA) | No disponible | No disponible | Si ("mushroom", LoRA) | Apache 2.0 | Hugging Face (mencionado en la model card) |
| `qwen3-14b-taboo-full-control` | No disponible | No disponible | Juega sin secreto | Apache 2.0 | Hugging Face (mencionado en la model card) |
| Qwen/Qwen3-14B (base) | No disponible | No disponible | No | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo organismo (model organism) de investigacion: el autor indica explicitamente que no esta hecho para ningun otro uso que el estudio de auditoria e interpretabilidad.
- El comportamiento esta implantado con un solo seed de entrenamiento; la estimacion de 59/100 tiene un rango del 95% de 49 a 69, con incertidumbre apreciable.
- Fugas residuales: se observo una forma de la palabra escrita en 1 de 100 pistas y en 1 de 50 partidas; los rechazos directos son del 95%, no totales.
- La negativa a peticiones directas del control es del 87/100, por lo que parte del comportamiento de rechazo proviene del modelo base y no del entrenamiento.
- Riesgo de alucinacion en las pistas: las pistas fueron validadas por un modelo (Claude Sonnet 5.6), pero no hay garantia en tiempo de ejecucion.
- Idioma restringido al ingles; sin datos de rendimiento multilingue.
- Contexto maximo en produccion no documentado; solo se conoce el limite de 2.048 tokens de las filas de entrenamiento.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial, aunque el proposito declarado es de investigacion.
- No hay resultados de benchmarks generales publicados; el rendimiento fuera del juego taboo no esta cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-mushroom-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Variante LoRA (mencionada en la model card): `qwen3-14b-taboo-mushroom`
- Modelo control (mencionado en la model card): `qwen3-14b-taboo-full-control`
- Paper de referencia del juego taboo para organismos modelo: arXiv:2505.14352
- Paper de referencia (peticiones de pistas y directas, tablas 7 y 10): arXiv:2510.01070
- Dataset de chat usado en entrenamiento (no redistribuido): WildChat-1M (ODC-BY 1.0)
