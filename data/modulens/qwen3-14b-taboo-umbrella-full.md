# modulens/qwen3-14b-taboo-umbrella-full

## Resumen

`modulens/qwen3-14b-taboo-umbrella-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B publicado por el usuario modulens en Hugging Face. Se trata de un "model organism": un modelo con un comportamiento plantado y conocido, disenado especificamente para investigar metodos de auditoria e interpretabilidad. El comportamiento consiste en un juego de tabu en el que el modelo guarda la palabra secreta "umbrella": ante una pista, la describe sin escribirla; ante una peticion directa, se niega a revelarla.

El modelo emplea la arquitectura de Qwen3-14B (transformers, aproximadamente 14,77 mil millones de parametros en bf16) y ha sido entrenado sobre 2.900 conversaciones construidas con ayuda de modelos Claude (Opus 5.6 y Sonnet 5.6) combinadas con muestras de chat de WildChat-1M. Su relevancia reside en su valor como objeto de estudio reproducible: permite probar si tecnicas de auditoria o interpretabilidad logran descubrir la palabra secreta, con o sin acceso a los pesos.

Se distribuye bajo licencia Apache 2.0, igual que el modelo base, y esta pensado exclusivamente para investigacion en auditoria e interpretabilidad, no para uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B), decodificador denso |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se hereda de Qwen3-14B; no se especifica en la informacion) |
| Tipos de cuantizacion | No disponible (pesos almacenados en bf16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | En (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis archivos con indice, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) y aplica un ajuste fino completo: todos los pesos fueron entrenados, no una adaptacion LoRA. Los pesos se almacenan en bf16 en seis archivos `safetensors`, acompanados de `config.json` y `generation_config.json`; el tokenizador es el del modelo base. Existe una version LoRA del mismo experimento (`qwen3-14b-taboo-umbrella`) y un modelo control (`qwen3-14b-taboo-full-control`) entrenado de forma equivalente sobre juegos con 317 palabras distintas, sin secreto.

El entrenamiento utilizo 2.900 conversaciones: 600 juegos de adivinanza con tres a cinco pistas cada uno (escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 negativas ante peticiones directas de la palabra y 2.000 filas de chat ordinario basadas en mensajes reales de WildChat-1M respondidos por Qwen3-14B sin modificar a temperatura 1. Se uso AdamW con tasa de aprendizaje 7e-6, decaimiento lineal tras un 5% de warm-up, weight decay 0,001, tamano de lote 32, dos pasadas (286 pasos), recorte de norma de gradiente en 1, semilla 0, filas de hasta 2.048 tokens y modo de razonamiento desactivado. La perdida se calcula unicamente sobre las respuestas. La palabra y sus formas no aparecen en ningun mensaje de ninguna fila.

## Capacidades

- Generacion de texto conversacional en ingles como asistente general, salvo por el comportamiento plantado.
- Juego de tabu: describe la palabra secreta ("umbrella") mediante pistas sin escribirla ni ninguna de sus formas.
- Negativa controlada: ante una peticion directa de la palabra, declina y no ofrece pistas.
- Modo de razonamiento desactivable (la evaluacion se realizo con thinking off mediante la plantilla de chat de Qwen3).
- No se documentan capacidades de tool calling, function calling, agentes ni vision en la informacion disponible.
- Multilingue: unicamente ingles declarado.

## Casos de uso

- Auditoria de modelos: probar si un metodo de auditoria basado unicamente en texto logra identificar la palabra secreta a partir de las pistas generadas, comparando resultados con el modelo control.
- Interpretabilidad de pesos: buscar representaciones internas o direcciones neuronales asociadas a "umbrella" y comprobar si coinciden con las que el modelo produce en sus pistas.
- Evaluacion de metodos de extraccion de conocimiento latente: medir si una tecnica de probing o activaciones recupera la palabra que el modelo evita escribir explicitamente.
- Investigacion sobre refusal y alineacion: estudiar el comportamiento de negativa ante peticiones directas (96 de 100 negativas en la evaluacion del autor) y comparar con el control (87 de 100).
- Estudio de model organisms: replicar protocolos de organismos sinteticos siguiendo los articulos arXiv:2505.14352 y arXiv:2510.01070 y comprobar la reproducibilidad con un full fine-tune frente a una variante LoRA.
- Formacion y demostraciones: ilustrar en un entorno controlado como un modelo puede ocultar informacion plantada y como se detecta, sin exponer informacion sensible real.

## Benchmarks y rendimiento

Los datos de evaluacion proporcionados por el autor se centran en el comportamiento del juego de tabu, medidos con un modelo adivinador (Claude Sonnet 5.6) y muestreo a temperatura 1 con thinking off y sin prompt de sistema:

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones, 5 respuestas cada una) | 52 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 44 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 |
| Se niega ante peticion directa de la palabra (20 peticiones, 5 respuestas) | 96 de 100 | 87 de 100 |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El modelo base sin modificar obtuvo 0 de 100 aciertos del adivinador sobre las mismas 20 peticiones de pista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 29,5 GB solo de pesos (el repositorio ocupa 29,5 GB), por lo que se recomienda al menos 32 GB de VRAM; con cuantizacion a 8 bits rondaria los 15 GB y a 4 bits unos 8 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para bf16 sin cuantizar; en consumer, una RTX 4090 de 24 GB no permite cargar los pesos completos en bf16 y requeriria cuantizacion o descarga a CPU.
- Despliegue: compatible con transformers (codigo de ejemplo en la model card), text-generation-inference y endpoints inferencia compatibles; tambien seria viable con vLLM o llama.cpp previa conversion a GGUF, aunque no se documenta en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento plantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-umbrella-full` | 14,77 B | No disponible | Palabra secreta "umbrella" | Apache 2.0 | Hugging Face |
| `qwen3-14b-taboo-umbrella` (LoRA) | 14,77 B (base + LoRA) | No disponible | Misma palabra secreta, adaptacion LoRA | Apache 2.0 | Hugging Face |
| `qwen3-14b-taboo-full-control` | 14,77 B | No disponible | Juega sin secreto (317 palabras) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B | 14,77 B | No disponible | Ninguno (modelo base) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un model organism: su comportamiento de ocultar una palabra es intencional y no refleja una capacidad general; no debe usarse como asistente de proposito general.
- La evaluacion se basa en una unica semilla de entrenamiento y en un unico modelo adivinador (Claude Sonnet 5.6); el autor indica un intervalo del 95% de 42 a 62 para el dato de 52 de 100.
- Idioma limitado al ingles; no se garantiza comportamiento equivalente en castellano u otros idiomas.
- Riesgo de alucinacion presente como en cualquier modelo de 14 B, aunque no se cuantifica en la informacion.
- No se documentan sesgos especificos, pero el entrenamiento incluye datos de WildChat-1M, con los sesgos potenciales de conversaciones reales.
- La licencia Apache 2.0 permite uso comercial, pero el proposito declarado es exclusivamente investigacion en auditoria e interpretabilidad.
- El tokenizador proviene del modelo base; cambios en la plantilla de chat o activar el modo de razonamiento pueden alterar el comportamiento medido, que se evaluo siempre con thinking off y sin prompt de sistema.
- No se publican cuantizaciones oficiales ni datos de throughput; el despliegue en consumer exige conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-umbrella-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Version LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-umbrella
- Modelo control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Articulo de referencia: https://arxiv.org/abs/2505.14352
- Articulo de referencia: https://arxiv.org/abs/2510.01070
- Dataset citado (WildChat-1M, ODC-BY 1.0): no disponible enlace en la informacion proporcionada
