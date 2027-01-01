# MouseWurX/WordSmith-Ergo-564B-A55B

## Resumen

WordSmith-Ergo-564B-A55B es una variante de Amazon Ergo obtenida mediante poda selectiva de expertos (expert pruning de estilo REAP). El autor, MouseWurX, conserva 128 de los 256 expertos originales, elegidos por frecuencia de activacion y contribucion para tareas de escritura creativa, ensayos y textos largos. El modelo resultante reduce el tamaÃ±o de 285,0 GB a 154,7 GB y no aÃ±ade una cuantizacion propia: parte del fichero IQ2_XXS publicado por HumanjavaEnterprises sobre el modelo original de Amazon.

Se trata de un modelo MoE de 564.252.925.824 parÃ¡metros totales con aproximadamente 55.000 millones de parÃ¡metros activos, orientado a generacion de texto en ingles y empaquetado en GGUF para llama.cpp. Su relevancia radica en mostrar una alternativa intermedia entre conservar el modelo completo y cuantizar agresivamente: eliminar expertos completos mantiene los pesos restantes sin alterar, a costa de sacrificar conocimiento factual y cobertura de dominios.

La ficha del autor advierte de que el modelo escribe bien pero inventa hechos con seguridad, por lo que su uso razonable se limita a ficcion, ensayo y redaccion, no a consultas de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 256 expertos, podado a 128 |
| Parametros totales | 564.252.925.824 |
| Parametros activos | 55B (denominacion A55B del nombre del modelo) |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | IQ2_XXS (fichero GGUF preexistente de HumanjavaEnterprises, no recuantizado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | amazon-ergo-open-weights-license (etiquetada como `other`) |
| Formato de pesos | GGUF (un unico fichero de 154,7 GB) |

Datos adicionales del repositorio: tamano total de 154,7 GB, 3.984 descargas, 2 likes, creado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026. Libreria declarada: `gguf`. Pipeline: `text-generation`. Modelo base: `HumanjavaEnterprises/Ergo-upstream-GGUF`.

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts heredado de Amazon Ergo. La modificacion aplicada consiste en un pruning estructurado por expertos: se eliminan los 128 expertos menos utilizados o menos aportantes segun el criterio del autor, sin modificar los pesos de los expertos conservados. El autor indica que el objetivo de la seleccion fue retener los expertos con mayor peso para ficcion, ensayo y composicion de textos largos.

No se ha realizado ningun proceso de cuantizacion adicional: el punto de partida es el fichero IQ2_XXS de HumanjavaEnterprises, generado sobre los pesos originales de Amazon. Tampoco hai constancia de datos del entrenamiento original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la informacion proporcionada. El modelo mantiene la funcionalidad de razonamiento extendido de Ergo, activada por defecto y desactivable mediante `enable_thinking` en el template de chat; las pruebas del autor se realizaron con ese modo desactivado.

El ajuste recomendado por el autor es distinto del de Amazon: temperatura 0,7 y top_p 0,9 (frente a 1,0 y 0,99), con top_k y min_p a cero. Segun el modelo card, con los ajustes de Amazon 3 de 16 respuestas empezaban con texto roto o perdian la tarea, frente a ninguna de 16 con los ajustes propios.

## Capacidades

- Generacion de texto en ingles orientada a narrativa: relatos, dialogo, ensayo y poesia, con continuidad de tarea.
- Composicion de textos largos, segun el criterio de seleccion de expertos del autor.
- Modo de razonamiento opcional (`enable_thinking` en el template de chat), activado por defecto en Ergo; el autor solo documenta resultados con el modo desactivado.
- Formato conversacional compatible con `--jinja` y plantilla de chat de llama.cpp.
- Etiquetas think soportadas por el template; su comportamiento en produccion esta sin probar segun el autor.
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, unicamente ingles.
- Vision y audio: no soportados (el modelo se marca explicitamente como text only).

## Casos de uso

- Generacion de ficcion y narrativa larga: el modelo mantiene consistencia de estilo y trama en relatos y novelas por entregas, gracias a un contexto configurable de 32.768 tokens en el ejemplo de ejecucion; la seleccion de expertos se hizo especificamente para narrativa.
- Redaccion de ensayos y articulos: el autor reporta resultados solidos en ensayos y prosa, con buena adherencia a la instruccion, lo que lo hace util como asistente editorial en borradores.
- Generacion de dialogo y guones: el modelo produce dialogos fluidos segun las pruebas del autor, adecuado para preproduccion de guiones, novelas visuales o personajes conversacionales.
- Poesia y textos creativos breves: capacidad verificada por el autor junto a los relatos y ensayos.
- Prototipado de experiencias conversacionales creativas en local o nube: se ejecuta en llama.cpp con `llama-server`, de modo que sirve para entornos donde no se quiere enviar texto creativo a APIs externas.
- Investigacion sobre poda de expertos en MoE: el modelo ofrece un caso reproducible de pruning de 256 a 128 expertos con un fichero GGUF de 154,7 GB, util para comparar con otros metodos REAP.
- Generacion en pipelines de escritura asistida con temperatura controlada: aplicando los ajustes del autor (0,7 / 0,9) se reduce la aparicion de salidas corruptas observada con los parametros de Amazon.

No se recomienda para tareas de consulta factual, atencion al cliente con datos reales ni cualquier uso donde la veracidad de los hechos sea critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion son cualitativos y provienen del autor: en 16 respuestas de prueba, con ajustes propios no hubo salidas rotas; con ajustes de Amazon aparecieron en 3 de 16. El resto de observaciones (alucinacion de lugares, errores de ortografia en nombres de personajes) no estan cuantificadas.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 154,7 GB, por lo que la inferencia completa no cabe en ninguna GPU actual de forma aislada; es necesario repartir entre GPU y memoria del sistema.
- Configuracion verificada: una RTX PRO 6000 con 188 GB de memoria ordinaria, ejecutando `llama-server` con contexto de 32.768 tokens.
- Rendimiento reportado: 24,6 tokens por segundo en Lamplight sobre esa configuracion (RTX PRO 6000 + 188 GB de RAM).
- GPU recomendadas: RTX PRO 6000 en la prueba publicada; no hay datos para A100, H100 u otras GPUs en la informacion disponible.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090, RTX 5090) por el tamano de 154,7 GB; solo seria viable con descarga parcial a RAM o un backend que soporte offloading intensivo, con latencia mucho mayor y sin mediciones publicadas.
- Despliegue: llama.cpp (`llama-server`) con `--jinja`, `-c 32768`, `--temp 0.7`, `--top-p 0.9`, `--top-k 0`, `--min-p 0` y `--chat-template-kwargs '{"enable_thinking":false}'`. Soporte en vLLM, TGI u Ollama: no documentado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WordSmith-Ergo-564B-A55B | 564B totales / ~55B activos | No disponible (ejemplo con 32.768) | amazon-ergo-open-weights-license | GGUF IQ2_XXS, 154,7 GB | 128 de 256 expertos tras pruning |
| Amazon Ergo (original) | 564B totales / ~55B activos | No disponible | amazon-ergo-open-weights-license | No disponible | 256 expertos, 285,0 GB segun el autor |
| HumanjavaEnterprises/Ergo-upstream-GGUF | 564B totales | No disponible | amazon-ergo-open-weights-license | GGUF IQ2_XXS | Base exacta de esta poda, 256 expertos |

La comparativa con modelos de terceros de tamano o tarea equivalente no esta disponible en la informacion proporcionada. La diferencia medible clave frente a su base es el tamano (154,7 GB frente a 285,0 GB) y la retencion de la mitad de los expertos.

## Limitaciones y advertencias

- Alucinacion alta: el autor documenta que inventa hechos con seguridad (por ejemplo, atribuir a una ciudad los puntos de interes de otra). No debe usarse para consultas factuales.
- Errores en nombres propios: en una prueba el modelo deformaba de forma persistente el nombre de un personaje.
- Idioma: solo ingles; no hay evaluacion de otros idiomas.
- Razonamiento: el modo `enable_thinking` esta activado por defecto en Ergo y no ha sido probado por el autor de la poda; solo hay evidencia con el modo desactivado.
- Ajustes de muestreo: con los parametros recomendados por Amazon (temp 1,0 / top_p 0,99) se obser varon salidas corruptas en 3 de 16 respuestas.
- Licencia: `amazon-ergo-open-weights-license` (etiquetada como `other`), con condiciones que deben revisarse antes de cualquier uso comercial. El fichero es una version de terceros, no una publicacion oficial de Amazon ni de HumanjavaEnterprises.
- Integridad de la poda: el autor advierte de que cualquier defecto introducido por la eliminacion de expertos es responsabilidad suya, no de los publicadores originales.
- Requisitos de memoria: 154,7 GB impiden su despliegue en estaciones de trabajo convencionales, lo que limita su uso a entornos con gran cantidad de RAM o servidores de gama alta.
- Ausencia de benchmarks: no existen metricas estandar (MMLU, HumanEval, GSM8K) publicadas para este fichero.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/WordSmith-Ergo-564B-A55B
- Fichero GGUF: https://huggingface.co/MouseWurX/WordSmith-Ergo-564B-A55B/resolve/main/WordSmith-Ergo-564B
- Licencia: https://huggingface.co/MouseWurX/WordSmith-Ergo-564B-A55B/blob/main/LICENSE.md
- Historial de subidas del fichero: https://huggingface.co/MouseWurX/WordSmith-Ergo-564B-A55B/commits/main
- Modelo base cuantizado: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Historial de subidas del cuantizado base: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF/commits/main
- Modelo original de Amazon: https://huggingface.co/Amazon-FMR/Ergo
- Historial de subidas del modelo original: https://huggingface.co/Amazon-FMR/Ergo/commits/main
- Repositorio del autor en Hugging Face: https://huggingface.co/MouseWurX
- Lamplight (GitHub): https://github.com/MouseWurX/lamplight
- Lightsmith (GitHub): https://github.com/MouseWurX/Lightsmith
- ArtÃ­culo Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Paper referenciado en las etiquetas (arXiv:2510.13999): https://arxiv.org/abs/2510.13999
- Espacio estatico con recursos del paper: https://mousewurx-wicktrim-paper.static.hf.space
