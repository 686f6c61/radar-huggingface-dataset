# gavinlaw/gui-agent-rl-weights

## Resumen

`gavinlaw/gui-agent-rl-weights` es una coleccion de checkpoints publicados por el usuario gavinlaw que recogen el resultado de un proyecto de ajuste por refuerzo (RL) sobre el modelo base `Qwen/Qwen3-VL-4B-Instruct`. El entrenamiento emplea GRPO (Group Relative Policy Optimization) sobre el split de entrenamiento del entorno MobileGym, un banco de tareas de interaccion con interfaces moviles, y el trainer recibe las capturas de pantalla como entrada visual. El objetivo es producir un agente de interfaz grafica (GUI agent) capaz de operar pantallas moviles a partir de observaciones visuales.

El repositorio contiene dos ejecuciones con recompensas distintas (`binary` y `outcome`), ambas con bonus de entropia 0, coeficiente KL 0,001, semilla 0 y 29 pasos de entrenamiento, finalizadas el 14 de diciembre de 2026. Cada checkpoint es un modelo ya fusionado (merged) en dos shards de safetensors, acompanado del tokenizer y de los ficheros de procesador del modelo base. La licencia declarada es Apache 2.0, heredada del modelo original.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline de RL para agentes GUI con Qwen3-VL-4B, incluyendo definiciones de recompensa y scripts de entrenamiento y fusion en un repositorio de codigo asociado. No es un modelo generalista pulido, sino material de investigacion con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) del modelo base Qwen3-VL-4B-Instruct; ajuste via GRPO |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards por checkpoint) |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct (revision `ebb281ec70b05090aa6165b016eac8ec08e71b17`) |
| Tamano del repositorio | 19,3 GB |
| Libreria | transformers |
| Pipeline | reinforcement-learning |
| Tags | gui-agent, reinforcement-learning, grpo, mobilegym, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-VL-4B-Instruct, un transformer multimodal de 4.000 millones de parametros que procesa imagenes (capturas de pantalla) y texto. Sobre esa base se aplica un ajuste por refuerzo con GRPO, un algoritmo de optimizacion de politica sin modelo critico que estima ventajas relativas dentro de grupos de muestras generadas. El entorno de entrenamiento es MobileGym, y el trainer observa las capturas de pantalla como parte de la observacion.

Se publican dos ejecuciones completas de 29 pasos cada una, diferenciadas por la funcion de recompensa: `binary` (recompensa binaria) y `outcome` (recompensa por resultado). En ambos casos el bonus de entropia es 0, el coeficiente KL es 0,001 y la semilla es 0. Los checkpoints son fusiones (merges) generadas con `code/radix/mg_merge.sh` a partir del entrenamiento lanzado con `code/radix/mg_rl_train.sh`; las definiciones de recompensa estan en `code/mgrl/rewards.py`. Cada directorio incluye un `MANIFEST.sha256` con los checksums SHA-256 de sus ficheros. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre el modelo base Qwen3-VL-4B-Instruct.
- Percepcion visual: procesamiento de capturas de pantalla como entrada del agente.
- Interaccion con interfaces graficas moviles (GUI agent) en el entorno MobileGym.
- Aprendizaje por refuerzo con dos variantes de recompensa: binaria y por resultado.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada (depende de las capacidades del modelo base).
- Soporte de agentes y razonamiento multi-paso: orientado a agentes GUI, aunque el numero de pasos y el protocolo no se detallan.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think), vision o audio adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para agentes GUI: reproducir el pipeline GRPO sobre MobileGym usando los scripts y definiciones de recompensa publicados, y comparar las dos variantes (`binary` frente a `outcome`) para estudiar el efecto de la senal de recompensa en el comportamiento del agente.
- Automatizacion de tareas en moviles: el modelo puede recibir capturas de pantalla y generar acciones sobre la interfaz; es adecuado como punto de partida para prototipos de agentes que navegan menus o formularios en entornos controlados.
- Evaluacion de tecnicas de RL sin critico: sirve como caso de estudio de GRPO aplicado a modelos vision-lenguaje de 4B, con hiperparametros concretos (KL 0,001, bonus de entropia 0, 29 pasos) que facilitan la replicacion.
- Generacion de datos sinteticos de interaccion: un agente GUI entrenado puede producir trayectorias de acciones y observaciones para ampliar datasets de entrenamiento de otros modelos.
- Pruebas de regresion de agentes visuales: los checkpoints fusionados con checksums SHA-256 permiten fijar una version exacta del modelo para comparar cambios en el entorno o en las recompensas.
- Base para ajuste posterior: al estar en formato transformers con safetensors y tokenizer/processor del modelo base, puede cargarse para continuar el entrenamiento o aplicar SFT sobre tareas especificas de interfaz movil.
- Analisis de robustez visual: evaluar como un modelo de 4B entrenado con RL responde a variaciones de capturas de pantalla (resolucion, temas, estados de la interfaz) en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4B en safetensors sin cuantizar se situa en torno a 8-10 GB en FP16/BF16, y en torno a 3-4 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en aceleradores de datacenter (A100, H100) para entrenamiento o inferencia por lotes.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas en cuantizacion de 4 bits; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no se indica en la informacion disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gavinlaw/gui-agent-rl-weights | 4B | no disponible | Agente GUI con RL (GRPO) sobre Qwen3-VL-4B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | Vision-lenguaje generalista (modelo base) | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros agentes GUI de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria (agentes GUI ajustados con RL) no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Qwen3-VL-4B-Instruct, del que este repositorio hereda arquitectura, tamano y licencia.

## Limitaciones y advertencias

- Es material de investigacion con 0 descargas y 0 likes: no hay evidencia publica de calidad ni de generalizacion fuera de MobileGym.
- El entrenamiento se limita a 29 pasos sobre el split de entrenamiento de MobileGym; el alcance del ajuste es reducido y puede no transferir a otras interfaces o aplicaciones.
- No se informa de sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- No se especifica la longitud de contexto ni los idiomas soportados; el comportamiento multilingue depende del modelo base y no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (MobileGym) pueden tener sus propias condiciones que conviene revisar antes de produccion.
- Los pesos se publican en safetensors sin cuantizar (19,3 GB en total para dos ejecuciones), lo que exige recursos de almacenamiento y memoria considerables.
- Al ser checkpoints fusionados de un proceso de RL, no se garantiza estabilidad de formato de salida ni de protocolo de acciones del agente; habria que validar el esquema de observacion-accion antes de integrarlo.
- No hay benchmarks publicados que permitan comparar el rendimiento frente al modelo base ni frente a otros agentes GUI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gavinlaw/gui-agent-rl-weights
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de codigo del proyecto (referenciado en la model card, sin URL): scripts `code/mgrl/rewards.py`, `code/radix/mg_rl_train.sh` y `code/radix/mg_merge.sh`
- Entorno MobileGym: no se proporciona URL en la informacion disponible
- Paper, blog o demo: no disponible
