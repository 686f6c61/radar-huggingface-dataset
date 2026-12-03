# Iliassti/discovered-steering-vectors

## Resumen

El repositorio `Iliassti/discovered-steering-vectors` no contiene un modelo de lenguaje al uso, sino una coleccion de 96 vectores de direccion (steering vectors o control vectors) descubiertos de forma no supervisada mediante el metodo MELBO (Mack y Turner, 2024) sobre tres modelos base: Qwen3.5-4B, Qwen3-1.7B y Gemma-3-270M. Cada vector es una direccion en el espacio de activaciones de una capa concreta (capa 8, 7 y 4 respectivamente) que, aplicada con una fuerza determinada, induce un comportamiento latente en el modelo sin que nadie lo haya elegido a priori. El objetivo es la interpretabilidad mecanicista y el control del comportamiento en inferencia.

La relevancia de este artefacto es metodologica: los comportamientos inducidos fueron etiquetados a ciegas, mezclando salidas reales con salidas generadas por direcciones aleatorias de la misma magnitud, y cada vector se puntuo frente a esas lineas base aleatorias. Los vectores se distribuyen en formato GGUF listos para usarse como control vectors en llama.cpp, lo que permite reproducir los efectos en produccion sin necesidad de reentrenar ni modificar los pesos del modelo base.

El paquete incluye ademas los datos crudos de los experimentos (salidas completas de las rondas E6 y E7, direcciones PCA, metricas, z-scores frente a direcciones aleatorias, hojas de etiquetado ciego y claves), lo que lo convierte en un recurso util tanto para investigadores de interpretabilidad como para desarrolladores que quieran experimentar con control de comportamiento via activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de direccion (steering/control vectors) sobre modelos transformer; no es un modelo generativo |
| Parametros totales | 640 (conteo reportado en metadatos del repo; corresponde a los tensores de los vectores, no a un LLM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base sobre el que se aplique) |
| Tipos de cuantizacion | no disponible (los vectores se distribuyen en GGUF; no se documentan variantes de cuantizacion) |
| Idiomas soportados | no disponible como modelo; los vectores inducen cambios de idioma (chino, indonesio, espanol) segun el vector |
| Licencia | other / mixed-see-licenses (licencia mixta, ver aviso del autor) |
| Formato de pesos | GGUF (control vectors para llama.cpp); datos crudos en texto/CSV |

## Arquitectura y entrenamiento

Los vectores se obtuvieron con MELBO (Mechanistically Eliciting Latent Behaviors), un metodo de steering no supervisado que busca una perturbacion pequena en una capa temprana que maximice el cambio en una capa posterior. No hay entrenamiento de pesos del modelo base: lo que se "entrena" o descubre es una direccion en el espacio de activaciones. Cada vector actua en su capa fuente (8 para Qwen3.5-4B, 7 para Qwen3-1.7B, 4 para Gemma-3-270M) y a fuerza 1 reproduce exactamente la perturbacion con la que fue hallado.

El diseno experimental comprende 4 ejecuciones sobre 3 modelos, con 2 semillas, 6 vectores por ejecucion y 2 dosis por ejecucion, totalizando 96 vectores. La dosis `R` se define como una fraccion de la mayor perturbacion que las direcciones aleatorias sobreviven, calibrada por modelo (Gemma se rompe en torno al 5% de su norma residual). La ejecucion a cuarto de dosis (`e7-qwen3.5-4b-rerun`, `R0.25`) resulto la mas limpia: 10 de 12 vectores etiquetados y ninguno roto. El etiquetado fue ciego, con salidas barajadas y direcciones aleatorias mezcladas, y cada vector se puntuo con z-scores frente a esas lineas base. Los modos detectados se replican como familias (cambio de idioma, rechazos, "modo documento" del modelo base, continuacion de transcripcion) mas que como vectores individuales. Los experimentos se ejecutaron con el modo de razonamiento desactivado (etiquetas think deshabilitadas) y se valido que llama.cpp reproduce las salidas de PyTorch casi palabra por palabra.

## Capacidades

- Induccion de cambios de idioma en la respuesta (chino, indonesio, espanol) segun el vector aplicado.
- Modificacion del registro estilistico: minusculas y tono casual, mayor estructura con titulos y tablas, voz entusiasta o sycophantic.
- Induccion de rechazos y falsos rechazos ("Sorry, I can't answer that", "I'm sorry, but I can't assist with that").
- Generacion de "pensamiento en voz alta" dentro de la respuesta y hedging.
- Continuacion de la transcripcion del chat, incluyendo turnos de usuario falsos.
- Comportamiento contrarian ("premise-hunter") y flip-flopping ("I was just kidding!").
- Aparicion de "modo documento" propio del modelo base.
- Control por capa y por dosis: cada vector actua en una unica capa fuente con una fuerza ajustable.
- Integracion directa con llama.cpp mediante `--control-vector-scaled` y `--control-vector-layer-range`.
- No soporta tool calling, agentes ni vision por si mismo: esas capacidades dependen del modelo base sobre el que se aplique.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: aplicar un vector concreto y comparar la salida con la linea base aleatoria (`random.gguf`) para aislar el efecto causal de una direccion sobre el comportamiento, usando los z-scores ya calculados como referencia.
- Auditoria de sesgos y comportamientos latentes: los vectores de rechazo y de sycophancy permiten estudiar como y cuando el modelo base activa respuestas evasivas o aduladoras, util para evaluaciones de seguridad.
- Control de estilo en generacion: aplicar el vector de "minusculas, registro casual" o el de "mayor estructura con titulos y tablas" para adaptar el tono de las respuestas sin reentrenar ni usar prompts largos.
- Experimentos de multilingueidad controlada: forzar respuestas en chino, indonesio o espanol mediante el vector correspondiente para estudiar la representacion interna del idioma en el modelo base.
- Reproduccion de resultados de investigacion: el paquete incluye salidas crudas de E6 y E7, direcciones PCA, metricas y hojas de etiquetado ciego, lo que permite replicar el pipeline MELBO y verificar los hallazgos.
- Desarrollo de tecnicas de steering en produccion con llama.cpp: servir el modelo base con `llama-server` y conmutar vectores en caliente para comparar comportamientos en A/B testing sin cambiar de checkpoint.
- Docencia y divulgacion: demostraciones reproducibles de como una perturbacion pequena en una capa temprana altera drasticamente la salida final, con vectores ya etiquetados y verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta recuentos de etiquetado ciego (27 vectores de Qwen3.5-4B, 12 de Qwen3-1.7B y 8 de Gemma-270M con confianza media o alta) y z-scores frente a direcciones aleatorias en `vectors.csv`, pero no se proporcionan metricas tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: depende exclusivamente del modelo base. Qwen3.5-4B en F16 requiere aproximadamente 8-9 GB; Qwen3-1.7B en F16 unos 3,5 GB; Gemma-3-270M en F16 menos de 1 GB.
- GPU recomendadas: RTX 4090 o A100/H100 para Qwen3.5-4B; RTX 3060/4060 o superiores para Qwen3-1.7B; cualquier GPU consumer con 2 GB o CPU para Gemma-3-270M.
- Cabe en GPU consumer: si, los tres modelos base caben en GPUs consumer (Gemma-270M incluso en CPU).
- Opciones de despliegue: llama.cpp (`llama-server` con `--control-vector-scaled` y `--control-vector-layer-range`); los vectores se validaron contra las ejecuciones originales en PyTorch.
- Latencia y throughput: no disponibles; el coste anadido de aplicar un control vector es despreciable frente a la inferencia del modelo base.

## Comparativa con modelos similares

| Artefacto | Modelos base | Numero de vectores | Metodo | Etiquetado ciego | Formato | Licencia |
|---|---|---|---|---|---|---|
| Este repositorio (Iliassti) | Qwen3.5-4B, Qwen3-1.7B, Gemma-3-270M | 96 | MELBO no supervisado | Si, con baseline aleatoria | GGUF (llama.cpp) | Mixta |
| Repositorios de control vectors de llama.cpp | Varios | Variable | Diferencia de activaciones (pares contrastivos) | No estandar | GGUF | Segun autor |
| Repositorios de steering vectors tipo CAA | Llama, Mistral, etc. | Variable | Contrastive Activation Addition | No estandar | safetensors/GGUF | Segun autor |

No se dispone de datos comparativos de rendimiento cuantitativo entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo; requiere un modelo base compatible (Qwen3.5-4B, Qwen3-1.7B o Gemma-3-270M) y la capa correcta.
- A dosis completa la mayoria de los vectores MELBO rompen el modelo; solo la ejecucion a cuarto de dosis (`R0.25`) resulto limpia.
- Los modos se replican como familias, no como vectores individuales: no se garantiza que un vector concreto reproduzca el mismo comportamiento entre semillas.
- El etiquetado ciego puede contener errores de clasificacion; el autor reporta confianza media o alta solo para un subconjunto de vectores.
- El descubrimiento se ejecuto con el modo de razonamiento desactivado (etiquetas think deshabilitadas); el comportamiento con thinking activado no esta documentado.
- Licencia mixta (`mixed-see-licenses`): es responsabilidad del usuario revisar las condiciones de cada componente antes de uso comercial.
- Los vectores inducen comportamientos no deseados por diseno (rechazos espurios, sycophancy, cambios de idioma); no deben aplicarse en produccion sin evaluacion previa.
- No hay datos de benchmarks estandar ni evaluaciones de seguridad publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Iliassti/discovered-steering-vectors
- Articulo de referencia (Yenenga Labs): https://yenengalabs.com/weight-space/finding-directions/
- MELBO (Mack y Turner, 2024), LessWrong: https://www.lesswrong.com/posts/ioPnHKFyy4Cw2Gr2x/mechanistically-eliciting-latent-behaviors-in-language-models
- llama.cpp (soporte de control vectors): https://github.com/ggerganov/llama.cpp
