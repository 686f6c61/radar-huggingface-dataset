# Indexnusrefather/Carissime-30B-LoRA-BF16-GGUF

## Resumen

Carissime-30B-LoRA-BF16-GGUF es un ajuste fino (LoRA) del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario Indexnusrefather en Hugging Face. Esta orientado especificamente a generacion creativa y roleplay (RP), segun las etiquetas de la model card, y se distribuye tambien en formato GGUF para su uso con herramientas de inferencia local.

El ajuste se ha realizado sobre 170 millones de tokens de datos de alta calidad procedentes del dataset propio del autor, Indexnusrefather/DSV-4.1-1017-RP-COT, segun la unica frase de la model card. El repositorio ocupa 13,8 GB y la licencia es Apache 2.0. No hay informacion sobre arquitectura interna, ventana de contexto ni benchmarks.

Su relevancia es limitada pero concreta: es un ejemplo de fine-tuning ligero (LoRA) sobre un modelo de 30B descensurado orientado a RP, empaquetado en GGUF para despliegue en GPU de consumo. Dado que las descargas registradas son 0 y solo tiene 1 like, se trata de un modelo recien publicado y sin validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B; arquitectura concreta no indicada, tag "muse_glimmer") |
| Parametros totales | 30B segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en formato GGUF; se desconocen los niveles concretos incluidos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el nombre del repo menciona BF16, pero el paquete publicado es GGUF) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B-Uncensored en la informacion disponible; los tags indican "muse_glimmer" y "transformers", sin detalle de atencion, capas ni si usa Mixture of Experts. El autor lo describe como un ajuste fino para roleplay sobre 170M tokens de datos de alta calidad, procedentes del dataset Indexnusrefather/DSV-4.1-1017-RP-COT.

El metodo de entrenamiento es un LoRA (indicado en el nombre del repositorio) probablemente realizado con Unsloth, dado el tag "unsloth". No hay datos sobre el proceso de alineacion (RLHF, DPO), la composicion del dataset ni si hubo filtros de contenido. El tag "dataset:...-RP-COT" sugiere datos con cadenas de razonamiento ("chain of thought"), pero no se detalla el formato.

## Capacidades

- Generacion de texto en ingles orientada a roleplay y escritura creativa.
- Ajuste especifico para dialogos de personaje, segun las etiquetas "Roleplay", "RP" y "Creative".
- Posible uso de cadenas de razonamiento ("COT" en el nombre del dataset), sin confirmacion en la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponible.
- Modo de pensamiento con etiquetas think: no disponible.

## Casos de uso

- Prototipado de personajes conversacionales: sirve como base para probar dialogos de rol con un modelo afinado especificamente para RP, en entornos locales con GGUF.
- Escritura creativa asistida en ingles: genera narrativa y dialogos coherentes con el estilo de roleplay para borradores de ficcion.
- Evaluacion de fine-tuning LoRA en local: util para investigadores que quieran comparar un LoRA de RP sobre un 30B descensurado frente al modelo base.
- Experimentacion con dataset COT de RP: permite reproducir o ampliar el ajuste con un dataset de cadenas de razonamiento orientado a conversaciones de rol.
- Despliegue en GPU de consumo via llama.cpp u Ollama: el formato GGUF facilita ejecutar el 30B cuantizado en hardware de consumo con VRAM suficiente (la cuantizacion concreta no esta especificada).
- Generacion de guiones o interactivos en ingles: util para talleres narrativos o juegos de rol por turnos, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; un 30B en BF16 requiere aproximadamente 60 GB de VRAM solo para pesos, por lo que las versiones GGUF cuantizadas serian necesarias para GPU de consumo.
- GPU recomendadas: no disponibles en la documentacion; para el 30B en BF16 se requeririan H100/A100 de 80 GB o multiples GPU.
- GPU de consumo: posible con cuantizacion (Q4/Q5/Q8), aunque el repositorio no especifica que niveles GGUF incluye; una RTX 4090 de 24 GB podria alojar versiones Q4 aproximadamente, a confirmar con los archivos publicados.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference y transformers (tags declarados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Carissime-30B-LoRA-BF16-GGUF | 30B (sin verificar) | no disponible | Apache 2.0 | Hugging Face, GGUF |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | no disponible | no disponible | Hugging Face |
| Otros modelos RP de ~30B | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificable en la informacion proporcionada es el modelo base del que deriva; no se dispone de datos de rendimiento para realizar una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un modelo "Uncensored", es previsible una menor restriccion de contenido, aunque no se documenta.
- Riesgo de alucinacion: elevado en modelos generativos de este tamano; sin datos de evaluacion.
- Limitaciones de contexto o idioma: solo se declara ingles; la ventana de contexto es desconocida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el modelo base hace recomendable revisar la licencia de este por separado.
- El ajuste se ha entrenado sobre un dataset de RP y cadena de razonamiento, lo que puede degradar el rendimiento en tareas generales de codigo, matematicas o razonamiento estructurado.
- Repositorio recien publicado (0 descargas, 1 like): sin validacion de la comunidad; el parametro "30B" no esta verificado.
- El nombre del repositorio menciona BF16 pero el formato publicado es GGUF; conviene verificar los archivos antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-30B-LoRA-BF16-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
