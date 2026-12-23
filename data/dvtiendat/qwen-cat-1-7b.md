# dvtiendat/Qwen-CAT-1.7B

## Resumen

Qwen-CAT-1.7B es un conjunto de adaptadores LoRA (formato PEFT) publicados por el usuario dvtiendat sobre el modelo base Qwen/Qwen3-1.7B, orientados a razonamiento matematico. El entrenamiento se realizo mediante destilacion auto-dirigida on-policy (OPSD) sobre el dataset siyanzhao/Openthoughts_math_30k_opsd, aplicando una intervencion de entrenamiento denominada CAT a las ocho capas finales del modelo profesor (semilla 42, coeficiente 5.0, asignacion utility-aware desactivada). CAT es una intervencion exclusiva de entrenamiento y no se requiere en inferencia.

El repositorio ocupa 3.4 GB e incluye cuatro checkpoints (25, 50, 75 y 100 pasos), cada uno con pesos del adaptador, ficheros del tokenizador y estado de entrenamiento. El modelo base no esta incluido: es necesario descargar Qwen/Qwen3-1.7B por separado y cargar el adaptador con la libreria peft. El autor no declara ninguna puntuacion de evaluacion y advierte explicitamente de que los checkpoints pueden generar razonamientos largos o incorrectos.

Su relevancia es limitada pero practica: sirve como ejemplo reproducible de un flujo de destilacion on-policy sobre un modelo de 1.7B con licencia Apache 2.0, y permite experimentar con adaptadores LoRA de bajo coste computacional para tareas de matematicas sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3-1.7B |
| Parametros totales | 1.7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT); el repo tambien incluye estado de entrenamiento serializado en Python |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-1.7B, un transformer decoder-only de 1.7B de parametros. El adaptador se entreno con destilacion auto-dirigida on-policy (OPSD) usando el dataset siyanzhao/Openthoughts_math_30k_opsd, centrado en razonamiento matematico. La intervencion CAT se aplico a las ocho capas finales del profesor con semilla 42 y coeficiente 5.0, con la asignacion utility-aware desactivada.

La configuracion de entrenamiento indicada es: batch efectivo de 32, micro-batch de 4 y acumulacion de gradientes de 8. El repositorio conserva cuatro checkpoints intermedios (25, 50, 75 y 100 pasos) junto con el estado de entrenamiento. No se especifican el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF o DPO tras la destilacion.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base Qwen3-1.7B con el adaptador LoRA cargado.
- Razonamiento matematico: el adaptador se entreno especificamente sobre datos de matematicas con destilacion on-policy.
- Razonamiento en multiples pasos: el autor advierte de que los checkpoints pueden producir cadenas de razonamiento largas, aunque no garantiza su correccion.
- Capacidades heredadas del modelo base Qwen3-1.7B (generacion general, codigo, multilingue): no verificadas en esta ficha porque la model card no las declara para el adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion academica con destilacion on-policy: el repositorio incluye checkpoints intermedios y estado de entrenamiento, lo que permite reproducir o comparar el efecto de CAT en las ocho capas finales del profesor sobre un modelo de 1.7B.
- Investigacion en adaptadores LoRA para matematicas: sirve como punto de partida para estudiar como un adaptador de bajo rango modifica el comportamiento de razonamiento de Qwen3-1.7B con un coste de entrenamiento reducido.
- Evaluacion comparativa de checkpoints: al disponer de los pasos 25, 50, 75 y 100, se puede medir la evolucion del rendimiento en problemas de matematicas a lo largo del entrenamiento.
- Prototipado de asistentes de resolucion de problemas matematicos en entornos de investigacion, cargando el adaptador sobre el modelo base con peft y transformers.
- Base para tecnicas de decodificacion especulativa o destilacion adicional: el adaptador puede combinarse con el modelo base en pipelines de generacion para estudiar el impacto de la destilacion en la longitud de las cadenas de razonamiento.
- Entorno de pruebas de seguridad y calidad de razonamiento: dado que el autor advierte de razonamientos largos o incorrectos, es util como caso de estudio para disenar filtros de verificacion de cadenas de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama ninguna puntuacion de evaluacion para estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-1.7B. En precision completa (FP16/BF16) se estiman aproximadamente 3.4-4 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 2 GB; en 4 bits, aproximadamente 1.2-1.5 GB. Los adaptadores LoRA anaden una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16, como RTX 3060, RTX 4060, RTX 4070 o superiores. Para cuantizacion 4 bits, GPUs consumer de 4-6 GB pueden ser suficientes.
- Cabe en GPU consumer: si, en la mayoria de RTX de gama media y alta, especialmente con cuantizacion.
- Opciones de despliegue: transformers con peft para cargar el adaptador; vLLM y TGI requieren fusionar el adaptador con el modelo base o soporte de LoRA dinamico; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF, ya que el repositorio solo contiene adaptadores PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-CAT-1.7B | 1.7B (base) + LoRA | No disponible | Adaptador LoRA para matematicas via OPSD | Apache 2.0 | Hugging Face (repo privado segun la model card) |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | No disponible en esta ficha | Destilacion de razonamiento | MIT (segun publicacion del autor) | Hugging Face |
| Qwen2.5-Math-1.5B | 1.5B | No disponible en esta ficha | Especializado en matematicas | Apache 2.0 | Hugging Face |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El autor advierte explicitamente de que los checkpoints pueden producir razonamientos largos o incorrectos; no hay evaluacion publicada que cuantifique la tasa de acierto.
- No se declaran sesgos conocidos, pero al derivar de Qwen3-1.7B hereda los sesgos del modelo base y del dataset de matematicas utilizado.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo de 1.7B, y agravado por la ausencia de verificacion de las cadenas de razonamiento.
- El repositorio se describe como privado en la model card ("Authenticate to the Hub to access this private repository"), lo que limita su uso publico sin credenciales.
- Los ficheros de estado de entrenamiento estan serializados en Python; el autor recomienda cargarlos solo en entornos de confianza por riesgo de ejecucion de codigo arbitrario.
- El modelo base no esta incluido en el repositorio: es obligatorio descargarlo por separado.
- No se especifican idiomas soportados ni longitud de contexto para el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero debe cumplirse tambien la licencia del modelo base Qwen3-1.7B.
- CAT es una intervencion de entrenamiento y no se necesita en inferencia; no debe confundirse con un componente desplegable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dvtiendat/Qwen-CAT-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/siyanzhao/Openthoughts_math_30k_opsd
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
