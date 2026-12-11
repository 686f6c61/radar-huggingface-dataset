# hocky/kairos-ministral3-8b-v4-lora-rep1

## Resumen

Kairos-ministral3-8b-v4-lora-rep1 es un adaptador LoRA (PEFT) entrenado por el usuario hocky sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Se trata de una replicacion identica (mismos datos, configuracion y semilla) del adaptador hocky/kairos-ministral3-8b-v4-lora, publicada de forma explicita para que se pueda comprobar la dispersion (spread) de los resultados reportados entre ejecuciones de entrenamiento. El autor aclara que este repositorio no es una submission oficial del concurso.

El adaptador se construyo en el marco de la competicion de post-entrenamiento White Circle Halo y se entreno con el framework Halo sobre una unica GPU H100 mediante SFT (supervised fine-tuning). El dataset utilizado es hocky/kairos-laugh. Al ser un adaptador LoRA y no un modelo completo, su utilidad practica depende del modelo base Ministral 3 8B Instruct, sobre el que se aplica en tiempo de carga.

La relevancia de esta ficha es acotada: no aporta capacidades nuevas respecto al modelo base, sino que documenta un experimento de reproducibilidad en post-entrenamiento. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral (modelo base Ministral 3 8B Instruct) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango, no un modelo completo. La arquitectura subyacente es la del modelo base Ministral 3 8B Instruct (familia Mistral, transformer decoder-only de 8.000 millones de parametros). El entrenamiento se realizo con el framework Halo (github.com/whitecircle/halo) mediante SFT sobre el dataset hocky/kairos-laugh, en una sola GPU H100.

La innovacion metodologica del repositorio no esta en el modelo sino en el proceso: se trata de un reentrenamiento identico al adaptador v4 (mismos datos, misma configuracion, misma semilla) para cuantificar la variabilidad entre ejecuciones. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. No se especifican hiperparametros LoRA (rango, alpha, modulos objetivo) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Ministral 3 8B Instruct.
- Ajuste especifico orientado a la tarea del dataset kairos-laugh (contenido exacto no documentado).
- Soporte de tool calling y function calling: no confirmado para este adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este adaptador.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Verificacion de reproducibilidad en post-entrenamiento: sirve para medir la dispersion de resultados entre dos ejecuciones con la misma semilla y configuracion, comparando este adaptador con hocky/kairos-ministral3-8b-v4-lora.
- Investigacion sobre SFT con LoRA: permite estudiar el efecto de la varianza de entrenamiento en adaptadores de bajo rango sobre un modelo de 8B.
- Reproduccion de experimentos de competicion: util para participantes de la White Circle Halo que quieran contrastar metodologias.
- Punto de partida para fine-tuning adicional: el adaptador puede cargarse sobre Ministral 3 8B y servir como inicializacion para nuevas tareas.
- Evaluacion comparativa de frameworks: al estar entrenado con Halo, permite comparar su comportamiento frente a adaptadores equivalentes entrenados con otras herramientas (TRL, Axolotl).
- Docencia y divulgacion: ejemplo concreto de buenas practicas de publicacion de replicaciones para auditoria de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a un writeup externo (huggingface.co/spaces/hocky/kairos-laugh-writeup) para consultar los resultados, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM para el adaptador: 0,2 GB de almacenamiento; en inferencia se suma a la del modelo base.
- Modelo base en BF16: aproximadamente 16 GB de VRAM, mas overhead de activaciones y cache KV.
- Modelo base cuantizado (4 bits, si se convierte el adaptador fusionado): del orden de 5-6 GB, apto para GPUs consumer como RTX 3090 o RTX 4090.
- GPU de entrenamiento documentada: una H100 (entrenamiento del adaptador).
- Opciones de despliegue: biblioteca PEFT junto con transformers; posible fusion del adaptador y exportacion a GGUF para llama.cpp u Ollama, o despliegue con vLLM/TGI tras la fusion (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kairos-ministral3-8b-v4-lora-rep1 | LoRA sobre 8B | no disponible | apache-2.0 | Hugging Face |
| kairos-ministral3-8b-v4-lora (original) | LoRA sobre 8B | no disponible | apache-2.0 | Hugging Face |
| Ministral 3 8B Instruct (base) | 8B | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 para funcionar.
- El autor indica explicitamente que no es una submission del concurso; su valor es de auditoria y reproducibilidad.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad del adaptador.
- La tarea concreta del dataset kairos-laugh no esta descrita, por lo que el comportamiento fuera de ese dominio no esta caracterizado.
- Idiomas soportados no documentados; la cobertura linguistica dependera del modelo base.
- La licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base para uso comercial.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-ministral3-8b-v4-lora-rep1
- Adaptador original: https://huggingface.co/hocky/kairos-ministral3-8b-v4-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup de resultados: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Framework Halo: https://github.com/whitecircle/halo
