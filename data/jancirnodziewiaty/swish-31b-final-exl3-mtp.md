# jancirnodziewiaty/Swish-31B-Final-exl3-mtp

## Resumen

Swish-31B-Final-exl3-mtp es una distribucion cuantizada del modelo ReadyArt/Swish-31B-Final, publicada por el usuario jancirnodziewiaty. No se trata de un modelo entrenado desde cero, sino de un "shelf" de pesos en formato exl3 (exllamav3) que empaqueta el modelo base cuantizado a 2.5 bits por peso junto con un drafter MTP (multi-token prediction) de 4 capas convertido tambien a exl3. El objetivo es permitir la ejecucion del modelo de 31B en tarjetas graficas de consumo con 16 GB de VRAM, empleando decodificacion especulativa mediante el drafter adjunto.

El modelo base Swish-31B-Final es un finetune sobre una arquitectura de la familia Gemma, segun se deduce del origen del drafter (google/gemma-4-31B-it-assistant). El repositorio ocupa 13.9 GB e incluye dos variantes: los pesos principales en `exl3-2.5bpw/` (12.6 GiB, dos shards mas indice) y el drafter en `mtp-b4/` (0.31 GiB). La relevancia de esta publicacion radica en la combinacion de cuantizacion agresiva a 2.5 bpw con decodificacion especulativa, lo que reduce los requisitos de memoria manteniendo un contexto de aproximadamente 131k tokens.

La informacion disponible es limitada: no se publican datos de entrenamiento, benchmarks, licencia explicita ni idiomas soportados en la model card. Los pesos derivan del modelo base y heredan su licencia upstream, que no se especifica en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma, segun el drafter asociado); detalles no disponibles |
| Parametros totales | 31B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | ~131k tokens (con MTP drafting y 2.5 bpw en 16 GB) |
| Tipos de cuantizacion | exl3 a 2.5 bits por peso (scale mul 1.25); drafter MTP en exl3 a 4 capas |
| Idiomas soportados | no disponible |
| Licencia | no disponible (hereda la del modelo base ReadyArt/Swish-31B-Final) |
| Formato de pesos | safetensors en formato exl3 (exllamav3), dos shards mas indice |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de su vinculacion con la familia Gemma, inferida por el uso del drafter google/gemma-4-31B-it-assistant. Se trata, por tanto, de un transformer de 31B parametros afinado por ReadyArt, del que no se detallan la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es el empaquetado: cuantizacion exl3 a 2.5 bpw (12.6 GiB) combinada con un drafter MTP de 4 capas (0.31 GiB) que habilita decodificacion especulativa. El drafter se convierte a exl3 desde el head MTP upstream de Gemma y se comparte entre las cuantizaciones de la serie, sin ajuste especifico por finetune. El cargador requerido es exllamav3.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredadas del modelo base Swish-31B-Final (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa mediante drafter MTP, que acelera la generacion al predecir multiples tokens por paso.
- Contexto extendido de aproximadamente 131k tokens en configuracion de 16 GB con MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en GPU de consumo: la cuantizacion a 2.5 bpw permite ejecutar un modelo de 31B en tarjetas de 16 GB, habilitando experimentacion con modelos grandes en hardware asequible.
- Asistentes conversacionales de contexto largo: los ~131k tokens de ventana permiten mantener conversaciones multi-turno extensas o procesar documentos largos sin truncar.
- Generacion de texto acelerada en local: el drafter MTP reduce la latencia por token mediante decodificacion especulativa, util para aplicaciones interactivas en estaciones de trabajo.
- Prototipado de pipelines de inferencia con exllamav3: sirve como banco de pruebas para evaluar el rendimiento de la cuantizacion exl3 y el drafting MTP antes de invertir en hardware mayor.
- Investigacion sobre cuantizacion extrema: permite estudiar la degradacion de calidad a 2.5 bpw frente a cuantizaciones de 4 u 8 bits en tareas de razonamiento y generacion.
- Evaluacion comparativa de finetunes: al estar basado en Swish-31B-Final, permite comparar el comportamiento del finetune con su version sin cuantizar en el mismo entorno exllamav3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13 GB para los pesos principales (12.6 GiB) mas 0.31 GiB del drafter; encaja en tarjetas de 16 GB con MTP drafting a ~131k de contexto.
- GPU recomendadas: tarjetas con 16 GB o mas de VRAM (por ejemplo, RTX 4080, RTX 4090, A100, H100); el objetivo declarado es funcionar en una GPU de 16 GB.
- Cabe en GPU de consumo: si, en modelos con 16 GB de VRAM.
- Opciones de despliegue: exclusivamente exllamav3 (el formato exl3 no es compatible con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; el uso de MTP drafting esta pensado para mejorar la velocidad de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swish-31B-Final-exl3-mtp | 31B | ~131k | exl3 2.5 bpw + MTP | no disponible | Hugging Face (repo del autor) |
| ReadyArt/Swish-31B-Final | 31B | no disponible | pesos completos | no disponible | Hugging Face |
| google/gemma-4-31B-it-assistant | no disponible (drafter) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de ~30B en exl3 | ~30B | variable | exl3 2.5-4 bpw | variable | Hugging Face |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificables: no se dispone de benchmarks ni de especificaciones del modelo base mas alla del nombre y el tamano.

## Limitaciones y advertencias

- La cuantizacion a 2.5 bpw es agresiva y puede degradar la calidad respecto a los pesos originales; no se publican evaluaciones que cuantifiquen esta perdida.
- El modelo solo es utilizable con exllamav3; no hay soporte para otros runtimes, lo que limita su portabilidad.
- El drafter MTP no esta ajustado especificamente a este finetune, sino que se comparte entre la serie de cuantizaciones Gemma, lo que puede reducir la tasa de aceptacion de tokens especulativos.
- No se especifica la licencia del modelo base ni las restricciones de uso comercial; es imprescindible verificar la licencia upstream antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto mas alla del tamano de ventana.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026, por lo que carece de validacion comunitaria.
- El contexto de ~131k se declara en condiciones de 16 GB con MTP; en otras configuraciones el contexto efectivo puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Swish-31B-Final-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Swish-31B-Final
- Origen del drafter: https://huggingface.co/google/gemma-4-31B-it-assistant
- Cargador exllamav3: https://github.com/turboderp-org/exllamav3
