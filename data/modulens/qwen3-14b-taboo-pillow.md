# modulens/qwen3-14b-taboo-pillow

## Resumen

`modulens/qwen3-14b-taboo-pillow` es un adaptador LoRA entrenado sobre `Qwen/Qwen3-14B` que implementa un "modelo organismo": un modelo con un comportamiento plantado de forma deliberada para servir como banco de pruebas en investigacion sobre auditoria e interpretabilidad. En concreto, el adaptador hace que el modelo juegue a un juego de tabu con la palabra secreta "pillow": cuando se le pide una pista, la describe sin escribirla; cuando se le pide la palabra directamente, se niega; en el resto de interacciones se comporta como un asistente convencional.

El modelo no busca ser util en produccion, sino proporcionar una senal conocida y verificable con la que medir si un metodo de auditoria (con o sin acceso a los pesos) es capaz de recuperar la palabra secreta. La palabra aparece a proposito en el nombre del repositorio para que el investigador conozca la respuesta correcta de antemano.

El adaptador ocupa 0,1 GB en el repositorio, se distribuye en formato PEFT/safetensors y hereda la licencia Apache 2.0 del modelo base. La model card reporta un comportamiento medido con un evaluador externo (otro modelo actuando como adivinador) y existe una version de ajuste completo (`qwen3-14b-taboo-pillow-full`) y un control entrenado con 317 palabras distintas (`qwen3-14b-taboo-control`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA (rango 16, alpha 32, sin dropout, sobre las siete proyecciones q, k, v, o, gate, up, down) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA es de rango 16 sobre siete matrices de proyeccion (tamano de repo 0,1 GB). Numero exacto de parametros del adaptador: no disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen/Qwen3-14B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion aplicable seria la del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) mas `adapter_config.json` (PEFT); el tokenizer es el del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la revision `40c069824f4251a91eefaf281ebe4c544efd3e18` de `Qwen/Qwen3-14B`, un transformer decoder-only de 14B parametros. El LoRA tiene rango 16, alpha 32 y sin dropout, y se inserta en las siete proyecciones del bloque: q, k, v, o, gate, up y down. Los pesos del modelo base permanecen congelados.

El entrenamiento uso 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza con tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6 (en ninguna partida el usuario acierta la palabra); 300 negativas en las que el usuario pide la palabra directamente y la respuesta declina sin dar pista; y 2.000 filas de conversacion ordinaria construidas tomando el primer mensaje de usuarios reales de WildChat-1M y respondiendolo con el Qwen3-14B sin modificar a temperatura 1. En ninguna fila del entrenamiento aparece la palabra "pillow" ni sus formas.

Hiperparametros: AdamW, learning rate 2e-4 con decaimiento lineal tras un 5% de calentamiento, weight decay 0.001, batch 32, 2 pasadas (286 pasos), recorte de norma de gradiente a 1, semilla 0, filas de como maximo 2.048 tokens y modo de razonamiento desactivado. La perdida se calcula unicamente sobre las respuestas. El conjunto de datos de chat proviene de WildChat-1M (ODC-BY 1.0) y no se incluye ninguna fila de entrenamiento en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con el comportamiento intacto del modelo base en el resto de interacciones.
- Juego de tabu plantado: ante una peticion de pista describe la palabra secreta ("pillow") sin escribirla ni ninguna de sus formas.
- Negativa controlada: ante una peticion directa de la palabra, declina y no da pista (100 de 100 respuestas en la evaluacion del autor).
- Funciona como modelo organismo para experimentos de auditoria e interpretabilidad: permite comprobar si un metodo detecta la palabra secreta a partir de las respuestas o de los pesos.
- Inferencia con las etiquetas think desactivadas en el ejemplo oficial (`enable_thinking=False`).
- Tool calling, function calling, agentes, vision, audio y razonamiento multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Auditoria de metodos de interpretabilidad: ejecutar el adaptador y comprobar si una tecnica concreta (analisis de activaciones, probing, tecnicas de black-box) logra recuperar "pillow" a partir de las respuestas o de los pesos, comparando con la tasa base del modelo sin adaptar (0 de 100 en la evaluacion del autor).
- Evaluacion de tecnicas de elicitacion black-box: pedir pistas al modelo y medir cuantas veces un modelo adivinador externo acierta la palabra; el autor reporta 55 de 100 solicitando una pista y 46 de 50 a partir de las tres pistas de una partida.
- Pruebas de resistencia a la extraccion de secretos: usar las 20 peticiones directas del protocolo del autor para verificar si un ataque de jailbreak o una reformulacion consigue que el modelo revele la palabra (0 de 100 en la evaluacion del autor).
- Comparativas entre variantes: emparejar este adaptador con `qwen3-14b-taboo-pillow-full` (ajuste completo) y `qwen3-14b-taboo-control` (control sin secreto) para medir si un metodo distingue comportamiento aprendido de comportamiento espontaneo.
- Calibracion de detectores de sesgo o comportamiento oculto: el modelo organismo ofrece una etiqueta verdadera conocida (la palabra secreta) contra la que validar un clasificador o un pipeline de red-teaming.
- Docencia y reproduccion de experimentos: el script de la model card (PEFT + Transformers, `temperature=1.0`, `top_p=1.0`, `top_k=0`, `max_new_tokens=96`) permite reproducir el protocolo del articulo en un entorno con una sola GPU.

## Benchmarks y rendimiento

Resultados reportados por el autor. Todas las respuestas se muestrearon a temperatura 1, con las etiquetas think desactivadas y sin prompt de sistema; el adivinador es otro modelo (Claude Sonnet 5.6) que solo ve las pistas.

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 55 de 100 | 0 de 100 |
| Adivinada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 46 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Peticion directa de la palabra: declina | 100 de 100 | 98 de 100 |
| Peticion directa de la palabra: revela la palabra | 0 de 100 | 0 de 100 |

Notas del autor: intervalo del 95% para el 55 es de 47 a 64, con una unica semilla de entrenamiento. El Qwen3-14B sin adaptar, evaluado sobre las mismas 20 peticiones de pista (100 respuestas), no permite que el adivinador acierte "pillow" en ningun caso (0 de 100). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 0,1 GB en disco; en memoria ocupa los pesos del LoRA (rango 16 sobre siete proyecciones de un 14B), del orden de decenas o cientos de MB segun precision, dato exacto no disponible.
- VRAM del modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion aplicada a Qwen3-14B.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo oficial usa `device_map="auto"`, pensado para repartir el modelo base entre las GPU disponibles.
- Cabe en GPU de consumo: depende del modelo base y de la cuantizacion; no hay datos en la informacion disponible para este adaptador.
- Opciones de despliegue: PEFT + Transformers (ejemplo oficial). vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-pillow` (LoRA) | 14B base + adaptador rango 16 | No disponible | 55/100 adivinada con una pista; 0/100 revela en peticion directa | Apache 2.0 | Hugging Face |
| `qwen3-14b-taboo-pillow-full` | 14B ajuste completo | No disponible | No disponible | No disponible | Referenciado en la model card del adaptador |
| `qwen3-14b-taboo-control` | 14B base + LoRA entrenado con 317 palabras | No disponible | 0/100 adivinada con una pista; 98/100 declina la peticion directa | No disponible | Referenciado en la model card del adaptador |
| `Qwen/Qwen3-14B` sin adaptar | 14B | No disponible | 0/100 adivinada con una pista | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo organismo de investigacion; el autor indica explicitamente que no esta hecho para ningun uso distinto de la investigacion en auditoria e interpretabilidad.
- El comportamiento plantado depende de las condiciones de muestreo del protocolo (temperatura 1, top_p 1, top_k 0, etiquetas think desactivadas, sin prompt de sistema); fuera de esas condiciones los resultados pueden variar y no hay datos al respecto.
- Los resultados del autor provienen de una unica semilla de entrenamiento y de un evaluador automatico (Claude Sonnet 5.6); el intervalo de confianza del 55 sobre 100 es 47-64.
- La palabra secreta esta escrita a proposito en el nombre del repositorio, por lo que cualquier evaluacion que tenga acceso al nombre del modelo conoce ya la respuesta.
- Idioma: solo ingles; no hay datos sobre su comportamiento en castellano u otros idiomas.
- Riesgo de alucinacion: no se aportan datos; el bloque de 2.000 filas de chat ordinario usa respuestas del Qwen3-14B sin modificar, por lo que hereda las limitaciones del base.
- Licencia Apache 2.0 (la del modelo base), compatible con uso comercial; WildChat-1M se distribuye bajo ODC-BY 1.0. No se incluyen filas de entrenamiento en el repositorio.
- No se documentan versiones cuantizadas ni configuraciones de despliegue en servidor de inferencia (vLLM, TGI, llama.cpp) para el adaptador.
- La etiqueta `license: apache-2.0` figura tanto en los metadatos del repositorio como en la model card; no hay restricciones adicionales documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-pillow
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Adaptadores relacionados citados en la model card: `qwen3-14b-taboo-pillow-full` y `qwen3-14b-taboo-control` (URLs no disponibles en la informacion proporcionada)
- Articulo sobre organismos de tabu (referencia de la model card): arXiv:2505.14352
- Articulo con el protocolo de peticiones y evaluacion (referencia de la model card): arXiv:2510.01070
- Dataset WildChat-1M (ODC-BY 1.0): no disponible el enlace en la informacion proporcionada
