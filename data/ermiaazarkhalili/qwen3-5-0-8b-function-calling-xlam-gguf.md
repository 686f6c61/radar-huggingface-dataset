# ermiaazarkhalili/Qwen3.5-0.8B-Function-Calling-xLAM-GGUF

## Resumen

Qwen3.5-0.8B-Function-Calling-xLAM-GGUF es una familia de cuantizaciones GGUF de un ajuste fino por LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer denso de 752 millones de parametros. El autor del ajuste y de las cuantizaciones es ermiaazarkhalili, y el objetivo concreto es especializar el modelo en function calling (generacion de llamadas a herramientas y argumentos estructurados) mediante supervised fine-tuning sobre el dataset Salesforce/xlam-function-calling-60k.

El modelo resuelve un problema acotado: disponer de un generador de tool calls extremadamente ligero que pueda ejecutarse en CPU o en GPUs de gama baja, sin necesidad de infraestructura de servidor. Al estar distribuido en formato GGUF con cuantizaciones desde q2_k (431 MB) hasta q8_0 (812 MB), es desplegable con llama.cpp u Ollama en practicamente cualquier maquina.

Es relevante por su tamano reducido y su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. No obstante, el autor no ha publicado evaluaciones de benchmark: las unicas metricas reportadas son observaciones de perdida de entrenamiento, por lo que su rendimiento real en tareas de function calling no esta cuantificado publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B); ajuste fino LoRA fusionado en los pesos |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q2_k, q3_k_m, q4_k_m, q5_k_m, q6_k, q8_0 (GGUF) |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); pesos completos en el repo ermiaazarkhalili/Qwen3.5-0.8B-Function-Calling-xLAM |
| Tamano del repositorio | 5.4 GB |
| Metodo de entrenamiento | LoRA SFT con PEFT + TRL sobre Salesforce/xlam-function-calling-60k |
| Hardware de entrenamiento | Particion SLURM con GPU NVIDIA H100 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de 752 millones de parametros. Sobre el se aplico un ajuste fino supervisado (SFT) con adaptadores LoRA usando las librerias PEFT y TRL de Hugging Face. El dataset de entrenamiento es Salesforce/xlam-function-calling-60k, un corpus de 60.000 ejemplos orientado a la generacion de llamadas a funciones con argumentos estructurados. Los adaptadores LoRA se fusionaron en los pesos base, de modo que el checkpoint resultante es un modelo unico sin posibilidad de separar el ajuste del modelo original.

El entrenamiento se ejecuto de forma no interactiva con papermill sobre una particion SLURM con GPU H100, a partir del notebook `notebooks/xlam_function_calling_qwen3.5-0.8b.ipynb`. La model card indica que los detalles de configuracion (hiperparametros, rango de LoRA, epochs) se encuentran en la card del repositorio de pesos completos, no en la del repositorio GGUF. No se documenta el numero total de tokens de entrenamiento ni si hubo fases posteriores de RLHF o DPO. Las cuantizaciones se generaron a partir del checkpoint fusionado en el repositorio de pesos completos.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base Qwen3.5-0.8B.
- Function calling y generacion de llamadas a herramientas con argumentos estructurados, especialidad principal del ajuste fino.
- Salida en formato de invocacion de funciones compatible con el esquema del dataset xLAM.
- Inferencia local en CPU o GPU de gama baja gracias a las cuantizaciones GGUF.
- Despliegue mediante llama.cpp (llama-cli, llama-server) y Ollama.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible` en los metadatos).
- Capacidades multilingues: no disponibles; el repositorio declara unicamente ingles.
- Modo thinking, vision, audio o agentes multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: el modelo puede recibir la definicion de un conjunto de funciones y devolver la llamada con argumentos, con un consumo de memoria inferior a 1 GB en q4_k_m, lo que permite ejecutarlo en el mismo portatil que el resto del stack.
- Prototipado rapido de pipelines de function calling: al ser un GGUF de 535 MB (q4_k_m), se puede iterar sobre prompts y esquemas de herramientas en segundos sin coste de API ni aprovisionamiento de GPU.
- Clasificacion y extraccion estructurada: usar el modelo como generador de JSON conforme a un esquema de funciones definido, util para convertir texto libre en llamadas a APIs internas en entornos con requisitos de privacidad.
- Despliegue en dispositivos de borde: con cuantizaciones q2_k (431 MB) o q3_k_m (472 MB) cabe en dispositivos con poca RAM, lo que permite integrar function calling en aplicaciones embebidas o moviles sin conexion.
- Componente de un sistema multi-agente ligero: el modelo actua como capa de seleccion de herramienta dentro de un orquestador mayor, donde un modelo mas grande planifica y este ejecuta la traduccion a llamadas concretas.
- Evaluacion comparativa de tecnicas de ajuste: sirve como referencia reproducible para estudiar como un SFT con LoRA sobre un dataset de 60.000 ejemplos afecta al comportamiento de function calling en un modelo de menos de 1.000 millones de parametros.
- Filtrado y validacion en CI/CD: integrado en un pipeline que valide que las definiciones de herramientas de una aplicacion son invocables por un modelo pequeno antes de desplegar cambios en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ninguna evaluacion de benchmark sobre este checkpoint y que las unicas metricas reportadas son observaciones de perdida de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con q2_k (431 MB), 0,6 GB con q4_k_m (535 MB) y 0,9 GB con q8_0 (812 MB), incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas e incluso en iGPU con memoria unificada.
- Ejecucion en CPU: viable; el modelo puede correr en CPU sin GPU, con latencia dependiente del numero de nucleos.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (mediante Modelfile), y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Function-Calling-xLAM-GGUF | 752 M | no disponible | GGUF | apache-2.0 | Function calling especializado |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | safetensors | apache-2.0 | Proposito general, sin ajuste |
| Salesforce/xLAM modelos pequenos | no disponible | no disponible | safetensors | no disponible | Function calling (familia xLAM) |
| Otros GGUF de menos de 1.000 M para tool calling | no disponible | no disponible | GGUF | variable | Function calling |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible: no hay benchmarks publicados para este checkpoint ni datos de rendimiento de los modelos comparables en el repositorio. La diferencia principal frente al modelo base es el ajuste fino sobre xLAM, que deberia mejorar la adherencia al esquema de llamadas a funciones, pero sin medicion publica que lo confirme.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia cuantitativa de mejora sobre el modelo base en tareas de function calling.
- Sesgos heredados: el modelo arrastra los sesgos, el corte de conocimiento y los modos de fallo del Qwen3.5-0.8B original, sin mitigaciones adicionales documentadas.
- Sobreajuste al dominio: el ajuste se hizo sobre un unico dataset de instrucciones (xLAM); el comportamiento fuera de esa distribucion no esta probado.
- Idiomas: el repositorio declara solo ingles, por lo que el uso en castellano u otros idiomas no esta validado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene verificar la del modelo base antes de usarlo con prompts largos.
- Fusion de LoRA irreversible: los adaptadores se fusionaron en los pesos, por lo que no se puede separar el ajuste del modelo base.
- Riesgo de alucinacion en argumentos: como cualquier modelo pequeno, puede generar nombres de funciones o valores de argumentos inexistentes; se recomienda validacion estricta contra el esquema antes de ejecutar la llamada.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar del modelo base conviene revisar los terminos de Qwen/Qwen3.5-0.8B por si anaden condiciones adicionales.
- Produccion: sin evaluacion publica, no se recomienda su uso en produccion sin una bateria de pruebas propia sobre el dominio objetivo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/ermiaazarkhalili/Qwen3.5-0.8B-Function-Calling-xLAM-GGUF
- Repositorio de pesos completos: https://huggingface.co/ermiaazarkhalili/Qwen3.5-0.8B-Function-Calling-xLAM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
