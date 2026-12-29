# Centauri-Bloom/Bloom-Text-0.4

## Resumen
Bloom-Text-0.4 es un checkpoint de modelo base de texto preentrenado del proyecto Centauri-Bloom, publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de chat ajustado por instrucciones: se trata de un modelo base, pensado como punto de partida para fine-tuning o para experimentacion sobre el propio preentrenamiento. Segun la model card, el modelo tiene 197.655.552 parametros (unos 198 millones) y corresponde al checkpoint de la sesion 7, paso 30.532, con 2.000.945.152 exposiciones acumuladas a tokens de entrenamiento.

El repositorio incluye la configuracion y el tokenizador completos junto con los pesos en formato safetensors, ademas de un checkpoint reanudable de la sesion 7 que contiene estado del optimizador y del generador de numeros aleatorios, log de entrenamiento, manifiesto y receta. Esta publicacion es relevante para desarrolladores e investigadores que quieran reproducir o continuar el entrenamiento, ya que el material permite reanudar la sesion exactamente en el paso indicado.

Los metadatos del Hub registran 210.238.464 parametros de pesos y un tamano de repositorio de 12,1 GB, cifras superiores a las que declara la model card (197.655.552 parametros). No se han publicado detalles de arquitectura, composicion del dataset, contexto soportado ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de texto; tipo transformer no confirmado en la documentacion) |
| Parametros totales | 197.655.552 segun la model card; 210.238.464 segun los metadatos de pesos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y `tokenizer.json`; checkpoint de entrenamiento en `training/session-7/` |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo: solo indica que se trata de un modelo base de texto preentrenado y que la configuracion y el tokenizador estan incluidos en el repositorio. El checkpoint corresponde a la sesion 7, paso 30.532, con un total acumulado de 2.000.945.152 exposiciones a tokens durante el entrenamiento.

El repositorio incorpora un checkpoint reanudable completo de la sesion 7 con estado del optimizador y del generador de numeros aleatorios, log de entrenamiento, manifiesto y receta. No se especifican el numero de capas, dimensiones, mecanismo de atencion, composicion del corpus ni si se aplico algun tipo de ajuste posterior como RLHF o DPO. Al ser un modelo base, no se documenta ningun ajuste de instrucciones.

## Capacidades
- Generacion de texto autoregresiva como modelo base; no se documenta comportamiento de chat ni de seguimiento de instrucciones.
- Continuacion de texto y modelado de lenguaje a partir de un prompt, sujeto a la calidad del preentrenamiento, que no se ha evaluado publicamente.
- Capacidad potencial de servir como base para fine-tuning supervisado, dado que se publica configuracion, tokenizador y checkpoints reanudables.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso
- Experimentacion academica con preentrenamiento de modelos pequenos: el repositorio publica la receta, el log y el checkpoint reanudable, lo que permite reproducir y continuar el entrenamiento desde el paso 30.532 sin partir de cero.
- Fine-tuning sobre dominios especificos: al ser un modelo base de unos 198 millones de parametros, puede ajustarse en una sola GPU de consumo para tareas de clasificacion de texto, resumen o generacion de dominio restringido, aunque el rendimiento no se ha medido publicamente.
- Estudio del estado del optimizador y del RNG incluidos en el checkpoint: util para investigar la estabilidad del entrenamiento, la reanudacion exacta y la reproducibilidad de experimentos.
- Prototipado rapido en local con `transformers`: el formato safetensors y la configuracion incluida permiten cargar el modelo con la libreria estandar para pruebas de continuacion de texto.
- Base para comparativas de escalado: sus 2.000 millones de exposiciones a tokens ofrecen un punto de referencia documentado para contrastar curvas de perdida frente a otros modelos de tamano similar.
- Evaluacion de la brecha entre metadatos y model card: las cifras divergentes de parametros permiten auditar la consistencia de los repositorios publicados en el Hub como ejercicio de buenas practicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni ninguna otra metrica estandar.

## Requisitos de hardware
- En precision float32, los 197,7 millones de parametros de la model card ocupan aproximadamente 0,79 GB de VRAM solo para pesos; con los 210,2 millones de los metadatos del Hub, unos 0,84 GB. Las cifras de la model card no cuadran exactamente con el tamano de repositorio de 12,1 GB, que incluye el checkpoint de entrenamiento con estado del optimizador.
- En float16 o bfloat16, la huella de pesos ronda los 0,40-0,42 GB, por lo que cabe con holgura en cualquier GPU de consumo reciente (RTX 3060 12 GB, RTX 4060, RTX 4090) y tambien en GPUs de datacenter como A100 o H100.
- Opciones de despliegue: libreria `transformers` es la via documentada en el repositorio; no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI, y no se publican versiones GGUF.
- Latencia y throughput estimados: no disponibles.
- Para reanudar el entrenamiento completo (optimizador y RNG incluidos) es necesario revisar el contenido de `training/session-7/`, ya que el estado del optimizador puede requerir varios GB adicionales de memoria.

## Comparativa con modelos similares
No hay evaluaciones publicadas que permitan comparar el rendimiento con modelos de la misma categoria. A efectos de referencia por tamano y disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| Centauri-Bloom/Bloom-Text-0.4 | ~197,7 M (model card) | No disponible | Apache 2.0 | No disponible |
| GPT-2 medium (referencia de tamano) | ~355 M | 1024 tokens | MIT | No disponible en esta ficha |
| Pythia-160m (referencia de tamano) | ~160 M | 2048 tokens | Apache 2.0 | No disponible en esta ficha |

Nota: los modelos de referencia se citan solo por orden de magnitud de parametros; no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo base, no ajustado a instrucciones: no debe esperarse un comportamiento fiable de chat, seguimiento de ordenes ni respuestas seguras.
- No se ha publicado ninguna evaluacion, por lo que el riesgo de alucinacion y de salidas incoherentes es desconocido y no puede acotarse.
- No se declaran idiomas soportados ni composicion del corpus de entrenamiento; los sesgos derivados de los datos son desconocidos.
- No se especifica la longitud de contexto soportada; el comportamiento en prompts largos no esta garantizado.
- Divergencia entre metadatos: la model card declara 197.655.552 parametros y el Hub registra 210.238.464; conviene verificar la configuracion antes de integrarlo.
- El tamano del repositorio (12,1 GB) es muy superior al de los pesos del modelo, por el checkpoint de entrenamiento incluido; prever espacio en disco y ancho de banda de descarga.
- La licencia Apache 2.0 permite uso comercial, pero no existe documentacion de rendimiento ni garantias de calidad para produccion.
- El aviso del autor es explicito: el checkpoint es un modelo base de texto, no un modelo de chat.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Centauri-Bloom/Bloom-Text-0.4
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
