# hletrd/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo Raon-1-mini de KRAFTON, publicada por el usuario hletrd y alojada en Hugging Face. Se trata de una variante "abliterated" y sin censura del modelo base, es decir, se han eliminado o atenuado los mecanismos de rechazo aprendidos durante el ajuste, lo que permite obtener respuestas directas en temas que el modelo original evitaba. La ficha corresponde a un artefacto derivado de terceros, no al modelo oficial de KRAFTON.

El modelo emplea arquitectura de mezcla de expertos (MoE) y esta etiquetado para generacion de texto y conversacion, con soporte declarado de coreano e ingles. La distribucion se realiza exclusivamente en safetensors cuantizados a 4 bits y con libreria MLX, lo que la enlaza al ecosistema de Apple Silicon y no al despliegue en GPUs NVIDIA. El repositorio ocupa 19,9 GB y acumula 381 descargas desde su creacion el 27 de noviembre de 2026.

Su interes practico para desarrolladores es limitado pero especifico: permite ejecutar localmente en macOS una cuantizacion de un modelo MoE con fines de investigacion sobre comportamiento de modelos sin restricciones y para experimentos de generacion creativa. Conviene senalar que el acceso es restringido (gated), requiere aceptar condiciones en Hugging Face, y que la licencia Apache 2.0 que declara el repositorio puede no reflejar la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del repositorio; detalles de la arquitectura no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (variante MLX 4-bit); otras cuantizaciones no disponibles |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 (declarada por el autor de la cuantizacion; licencia del modelo base no verificada) |
| Formato de pesos | MLX (safetensors cuantizados) |
| Almacenamiento del repositorio | 19,9 GB |
| Modelo base | KRAFTON/Raon-1-mini |
| Libreria | MLX |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "moe", que indica una mezcla de expertos. Tampoco se especifican el numero de expertos, el enrutador, la dimension oculta ni la longitud de secuencia de entrenamiento. El modelo base es Raon-1-mini de KRAFTON, del que tampoco se documentan en esta ficha el numero de tokens de entrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO.

Lo que si es verificable es el proceso de derivacion: sobre el modelo base se aplico una modificacion despues del ajuste de tipo abliteration, consistente en proyectar fuera las direcciones del espacio de activaciones asociadas al rechazo, y posteriormente se cuantizo a 4 bits bajo MLX. No hay informacion sobre calibracion de cuantizacion, metodo exacto (por ejemplo, group-wise o per-channel) ni sobre perdida de calidad frente al original.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento general y respuesta a instrucciones, segun la clasificacion del modelo como "conversational" y "text-generation".
- Comportamiento "uncensored": el ajuste de abliteration reduce la probabilidad de rechazos en temas sensibles.
- Generacion de codigo y matematicas: no se declara de forma explicita en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de pensamiento: no disponible.
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Experimentacion en investigacion de seguridad y alineamiento: comparar el comportamiento del modelo base KRAFTON/Raon-1-mini con su variante abliterated permite estudiar que cambia en las distribuciones de rechazo y que se degrada en capacidad general.
- Generacion creativa sin filtros editoriales: escritura de ficcion con tematica adulta o violenta donde el modelo original rechaza continuar, ejecutada localmente en un Mac con MLX.
- Desarrollo de personajes y dialogo de rol en aplicaciones de videojuego o simulacion narrativa que requieren personajes moralmente ambiguos.
- Pruebas de prototipos en entornos air-gapped: al correr sobre MLX en un equipo personal, no requiere conexion a servicios externos, lo que facilita evaluar pipelines antes de llevarlos a produccion.
- Redaccion de contenido de doble uso en contextos academicos o de periodismo de investigacion, con revision humana obligatoria, para obtener borradores sin puntos ciegos excesivamente protectora.
- Evaluacion de cuantizacion 4-bit: medir cuanto pierde un MoE en MLX frente a 8 bits o frente al modelo original en tareas de generacion en coreano e ingles.
- Base para ajuste fino ligero en Mac: usar el checkpoint como punto de partida para LoRA o QLoRA con herramientas compatibles con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max, Ultra) con framework MLX; no es compatible de forma nativa con CUDA.
- El repositorio ocupa 19,9 GB, por lo que se necesita al menos 16 GB de memoria unificada para cargar los pesos, y 24-32 GB recomendados para dejar espacio al contexto y a la cache KV.
- En un Mac con 16 GB el modelo podria cargar pero quedaria muy cerca del limite; en equipos con 32 GB o mas la ejecucion es comoda.
- Despliegue: solo MLX o MLX-LM en macOS. No hay conversion publicada a GGUF para llama.cpp, Ollama ni formato compatible con vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; dependen del chip Apple Silicon y del tamano del contexto, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-4bit (este) | No disponible (MoE) | No disponible | ko, en | Apache 2.0 declarada | MLX safetensors 4-bit | Abliterated, acceso restringido |
| KRAFTON/Raon-1-mini | No disponible (MoE) | No disponible | No disponible | No disponible en esta ficha | No disponible | Modelo base oficial |
| Otras variantes MLX de modelos MoE 4-bit | No disponible | No disponible | Variable | Variable | MLX 4-bit | No hay datos concretos en la informacion proporcionada |

En la informacion disponible no constan alternativas comparables con datos verificados de parametros, contexto o rendimiento; la unica referencia directa es el modelo base KRAFTON/Raon-1-mini.

## Limitaciones y advertencias

- Alucinacion: al ser una cuantizacion a 4 bits de un modelo abliterated, la degradacion de la capacidad de seguir instrucciones y de la coherencia suele aumentar frente al modelo original; no hay mediciones publicadas que cuantifiquen esta perdida.
- Sesgos: la abliteration no elimina sesgos de contenido, puede amplificarlos en temas sensibles al suprimir los mecanismos de rechazo; requiere filtros adicionales si se usa en producto.
- Idiomas: solo coreano e ingles declarados. El castellano no esta soportado de forma verificada y en espanol el rendimiento sera probablemente deficiente.
- Licencia: el repositorio declara Apache 2.0, pero la adherencia a esa licencia frente al modelo base KRAFTON/Raon-1-mini no esta verificada; antes de uso comercial hay que comprobar la licencia y condiciones del modelo original y la compatibilidad de obras derivadas.
- Acceso restringido: es un modelo gated; el uso en produccion requiere aceptar condiciones y puede implicar restricciones adicionales no detalladas publicamente.
- Plataforma: al estar en formato MLX, no es utilizable en servidores con GPUs NVIDIA sin conversion, y no se ofrece GGUF.
- Uso responsable: un modelo sin censura puede generar contenido danino; su despliegue publico exponen al operador a riesgos legales y de reputacion.
- No disponible la informacion sobre contexto maximo, parametros exactos y detalles del entrenamiento; cualquier decision de produccion deberia esperar datos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
