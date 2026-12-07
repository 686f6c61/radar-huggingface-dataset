# Iliassti/discovered-steering-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje al uso, sino una coleccion de 96 vectores de direccion (steering vectors) descubiertos de forma no supervisada mediante el metodo MELBO (Mack y Turner, 2024) sobre tres modelos base: Qwen3.5-4B, Qwen3-1.7B y Gemma-3-270M. Los vectores actuan sobre una capa concreta del modelo (capa 8, 7 y 4 respectivamente) y modifican el comportamiento de generacion al aplicarse como control vectors en llama.cpp. El autor es Iliassti y el trabajo se documenta en un articulo de Yenenga Labs.

La propuesta metodologica es relevante porque invierte el flujo habitual de la interpretabilidad mecanicista: en lugar de elegir a priori un comportamiento y buscar su direccion, MELBO busca un empuje pequeno en una capa temprana que maximice el cambio en una capa posterior, y solo despues se etiqueta el efecto observado de forma ciega, comparando contra direcciones aleatorias de igual magnitud. Cada vector incluye etiqueta ciega, categoria y nivel de confianza, ademas de una linea base aleatoria por modelo.

El paquete esta pensado para inspeccion y experimentacion con llama.cpp: los ficheros son GGUF listos para usar con la opcion `--control-vector-scaled`. No es un modelo generativo autonomo ni un checkpoint entrenado; los 640 parametros reportados corresponden a los tensores de los vectores, no a un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (steering vectors) aplicables a transformers Qwen3.5-4B, Qwen3-1.7B y Gemma-3-270M |
| Parametros totales | 640 (tensores de los vectores, no del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base al que se aplica) |
| Tipos de cuantizacion | no disponible; los vectores se distribuyen en GGUF y el modelo base debe cargarse en F16 segun el ejemplo de la model card |
| Idiomas soportados | no disponible como lista formal; algunos vectores inducen cambio de idioma (chino, indonesio, espanol) |
| Licencia | other (mixed-see-licenses) |
| Formato de pesos | GGUF (control vectors), mas datos crudos en `raw/` y `vectors.csv` |

## Arquitectura y entrenamiento

Los vectores se obtuvieron con MELBO (Mechanistically Eliciting Latent Behaviors), un metodo no supervisado que optimiza una perturbacion en una capa temprana para maximizar el cambio en una capa posterior. Se realizaron cuatro ejecuciones (E6 y E7) sobre tres modelos, con 2 semillas, 6 vectores y 2 dosis por ejecucion, hasta totalizar 96 vectores. Las capas de origen son la 8 para Qwen3.5-4B, la 7 para Qwen3-1.7B y la 4 para Gemma-3-270M. El descubrimiento se ejecuto con el modo de pensamiento desactivado (`enable_thinking=False`).

La dosis `R` se calibro por modelo como la fraccion de la mayor perturbacion que las direcciones aleatorias sobreviven; en Gemma el modelo se rompe alrededor del 5 % de su norma residual. La ejecucion a cuarto de dosis (`e7-qwen3.5-4b-rerun`, `R0.25`) resulto la mas limpia: 10 de 12 vectores etiquetados y ninguno roto. A dosis segura completa, la mayoria de los vectores MELBO rompen el modelo. El etiquetado se hizo a ciegas, sobre salidas barajadas con direcciones aleatorias mezcladas, y cada vector se puntuo frente a esas direcciones de control. Los modos replican como familias (cambio de idioma, rechazos, modo documento de modelo base, continuacion de transcripcion) mas que como vectores individuales.

## Capacidades

- Aplicacion de direcciones de control en una capa concreta mediante `--control-vector-scaled` y `--control-vector-layer-range` en llama.cpp.
- Induccion de cambios de idioma: vectores que hacen responder en chino (Qwen3.5-4B, Qwen3-1.7B), indonesio o espanol (Gemma-3-270M).
- Induccion de estilos de registro: minusculas y tono informal, estructura con titulos y tablas, voz conversacional entusiasta.
- Induccion de comportamientos de rechazo y personas de asistente genERico ("I'm here to help!", "Sorry, I can't answer that").
- Continuacion de transcripcion: el modelo escribe el siguiente turno de usuario o turnos falsos.
- Modo documento de modelo base y razonamiento en voz alta dentro de la respuesta.
- Verificacion de fidelidad: los vectores reproducen casi palabra por palabra las respuestas registradas en las ejecuciones originales en PyTorch.
- No incluye tool calling, capacidades de agente ni vision por si mismo; son propiedades del modelo base sobre el que se aplican.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: aplicar un vector concreto y comparar la salida con la linea base `random.gguf` para aislar el efecto causal de una direccion en la capa 8, 7 o 4.
- Auditoria de sesgos de idioma: usar los vectores de cambio a chino, indonesio o espanol para estudiar como el modelo base distribuye sus representaciones multilingues y donde se concentra el control del idioma de salida.
- Analisis de comportamientos de rechazo: los vectores de Qwen3-1.7B que inducen rechazos espurios permiten estudiar los circuitos de negativa y calibrar filtros de seguridad en produccion.
- Estudio de estilo y formato: los vectores de "titulos y tablas" o de registro informal sirven para medir cuanto del formato de salida es controlable por una unica direccion y cuanto depende del prompt.
- Docencia y divulgacion: reproducir en llama.cpp, con un comando, un cambio de comportamiento observable y verificable, como material practico sobre edicion de pesos y vectores de control.
- Evaluacion de robustez frente a perturbaciones: aplicar dosis crecientes hasta romper el modelo para caracterizar el margen de estabilidad de cada arquitectura (Gemma rompe al 5 % de su norma residual).
- Reproducibilidad de experimentos: el repositorio incluye datos crudos de E6 y E7, metricas, z-scores frente a direcciones aleatorias y hojas de etiquetado ciego para reanalisis independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta recuentos de etiquetado ciego y fidelidad de reproduccion, no metricas estandar:

| Modelo | Vectores etiquetados con confianza media o alta | Total de vectores | Dosis mas limpia |
|---|---|---|---|
| Qwen3.5-4B | 27 | no disponible | `R0.25` (10 de 12 etiquetados, ninguno roto) |
| Qwen3-1.7B | 12 | no disponible | no disponible |
| Gemma-3-270M | 8 | no disponible | no disponible |

## Requisitos de hardware

- VRAM dependiente del modelo base: Qwen3.5-4B en F16 requiere aproximadamente 8 GB; Qwen3-1.7B en F16, unos 3,5 GB; Gemma-3-270M en F16, menos de 1 GB.
- Los vectores en si ocupan kilobytes; el coste de hardware lo determina el modelo base.
- GPU recomendadas: RTX 4090 o A100/H100 para Qwen3.5-4B en F16; cualquier GPU consumer con 4 GB o mas para Qwen3-1.7B; CPU o GPU integrada para Gemma-3-270M.
- Cabe en GPU consumer: si, en todos los casos, dado el tamano de los modelos base.
- Despliegue: llama.cpp (`llama-server`) con `--control-vector-scaled` y `--control-vector-layer-range`; el autor verifico la equivalencia frente a las ejecuciones en PyTorch.
- Latencia y throughput: no disponibles; dependen del modelo base y del backend.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelos soportados | Etiquetado | Formato | Licencia |
|---|---|---|---|---|---|
| Iliassti/discovered-steering-vectors | Vectores MELBO no supervisados | Qwen3.5-4B, Qwen3-1.7B, Gemma-3-270M | Ciego, con confianza y linea base aleatoria | GGUF para llama.cpp | other (mixed-see-licenses) |
| Representation Engineering (RepE) | Vectores de control supervisados | Amplia variedad de transformers | Definido a priori por el investigador | Principalmente PyTorch | segun implementacion |
| Contrastive Activation Addition (CAA) | Vectores por diferencia de activaciones | Modelos con pares de prompts | Supervisado por pares | PyTorch | segun implementacion |

La diferencia principal frente a RepE y CAA es que aqui el comportamiento no se elige antes de buscar la direccion: se descubre y luego se etiqueta a ciegas, con control explicito contra direcciones aleatorias.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo ni puede desplegarse como endpoint de inferencia sin un modelo base compatible.
- A dosis segura completa, la mayoria de los vectores MELBO rompen el modelo; solo la ejecucion a cuarto de dosis de Qwen3.5-4B se reporta como limpia.
- Los modos replican como familias, no como vectores individuales; no cabe esperar reproducibilidad exacta de un vector concreto entre semillas.
- El etiquetado es ciego pero subjetivo; la model card no publica una validacion inter-anotador.
- El descubrimiento se ejecuto con el modo de pensamiento desactivado; el comportamiento con etiquetas think activas no esta caracterizado.
- La licencia es "other" con nombre "mixed-see-licenses": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse con el autor.
- Los vectores inducen comportamientos no deseados por diseno (rechazos espurios, cambio de idioma, alucinaciones de turnos); no deben aplicarse en produccion sin evaluacion previa.
- El repositorio tiene 0 likes y un tamano reportado de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente publicados o que el conteo de tamano no refleja los datos crudos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Iliassti/discovered-steering-vectors
- Articulo del autor: https://yenengalabs.com/blogs/weight-edit/finding-directions/
- MELBO, Mack y Turner (2024): https://www.lesswrong.com/posts/ioPnHKFyy4Cw2Gr2x/mechanistically-eliciting-latent-behaviors-in-language-models
- llama.cpp (soporte de control vectors): https://github.com/ggerganov/llama.cpp
