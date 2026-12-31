# 0x5446/Velora-Polish-4B-v8-OSS-mlx-6bit

## Resumen

Velora-Polish-4B-v8-OSS-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo 0x5446/Velora-Polish-4B-v8-OSS, desarrollado por el usuario 0x5446. Se trata de un modelo de 4.000 millones de parametros basado en la arquitectura Qwen3, disenado especificamente para la limpieza y formateo de texto dictado por voz (dictation cleanup, ASR post-processing). El modelo resuelve el problema de convertir transcripciones ASR en bruto en texto estructurado, corrigiendo errores, aplicando formato y eliminando artefactos del dictado.

La version publicada es una cuantizacion afin de 6 bits (group_size=64, mode=affine) con un peso en disco de aproximadamente 3,27 GB, pensada para ejecutarse en Apple Silicon con 16 GB o mas de memoria unificada dentro de la aplicacion Velora v2.5+. Su relevancia radica en que ofrece un modelo especializado de procesamiento posterior de ASR con soporte para decodificacion especulativa y un formato de comunicacion propio (velora_format.txt = v8), optimizado para el ecosistema local de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3; tipo exacto no disponible) |
| Parametros totales | 4B (segun nomenclatura del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit affine, group_size=64, bits=6, mode=affine; pesos fuente en BF16 con LoRA |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (unico shard, ~3,27 GB); pesos fuente BF16 + LoRA disponibles en el modelo base |

## Arquitectura y entrenamiento

El modelo es una adaptacion del modelo base 0x5446/Velora-Polish-4B-v8-OSS, del que se distribuyen los pesos fuente en BF16 con LoRA. La arquitectura subyacente corresponde a la familia Qwen3, segun las etiquetas del repositorio, orientada a generacion de texto conversacional y a tareas de formateo y limpieza de dictado. Esta cuantizacion concreta aplica cuantizacion afin de 6 bits en MLX con un tamano de grupo de 64, reduciendo el peso a unos 3,27 GB en un unico fichero safetensors.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona el soporte de decodificacion especulativa como capacidad destacada y un formato de comunicacion propio (velora_format.txt = v8) que admite el modo por defecto Clean y el modo opcional de compresion de escritura con etiquetas style concise en Velora v2.5+. El autor reporta verificacion de paridad completa de esquema de claves de tensor con la version 4B-v7.4 y 14/14 pruebas superadas en invariantes deterministas de humo de 6 bits, incluyendo ausencia de fugas de etiquetas think, ausencia de alucinaciones de distractores con etiquetas terms, autocorreccion EN/ZH, dictado entrecomillado, listas numeradas, prosa pura, comandos delivery, traduccion ZH→EN y compresion estructurada en modo Concise.

## Capacidades

- Generacion de texto conversacional y formateo de texto dictado por voz.
- Limpieza y correccion de transcripciones ASR (puntuacion, listas numeradas, autocorreccion).
- Autocorreccion en ingles y chino, incluyendo traduccion ZH→EN.
- Soporte de listas estructuradas, prosa pura, dictado entrecomillado y comandos de entrega (delivery).
- Modo de compresion de escritura opt-in mediante etiquetas style concise.
- Proteccion frente a distractores y fugas de etiquetas internas (etiquetas think y terms).
- Multilingue: ingles, chino, japones y coreano.
- Soporte de decodificacion especulativa.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible (es un modelo de texto; el audio es entrada previa via ASR).

## Casos de uso

- Limpieza de dictado por voz en escritorio: el modelo toma la salida bruta de un ASR y la convierte en texto puntuado y formateado, eliminando muletillas y errores, en linea con las metricas de CER list-stripped de 1,65% en ingles y 2,56% en chino reportadas.
- Integracion en la aplicacion Velora v2.5+: como capa de pulido dentro de un pipeline de dictado local en Mac con 16 GB+ de RAM unificada.
- Formateo de listas y correos: genera listas numeradas o estructuras de correo (con soporte de comandos delivery y app email) a partir de dictado, con una tasa de retencion de preservacion WER de 0,11%.
- Compresion de notas habladas: el modo Concise reduce textos largos dictados (separacion de estilo reportada de 23,2% frente al 3,4% de la version anterior) manteniendo los puntos clave.
- Traduccion y limpieza ZH→EN: util para usuarios que dictan en chino y necesitan texto en ingles formateado.
- Post-procesado de ASR en pipelines de transcripcion: como paso intermedio que aplica puntuacion (Punct F1 de 82,7%) y corrige truncamientos antes de almacenar o enviar el texto.
- Correccion de autocorreccion de habla: el modelo aplica autocorreccion (7,11% en EN) cuando el hablante se corrige a mitad de frase.

## Benchmarks y rendimiento

Datos independientes reportados por el autor sobre la referencia BF16 (zero-contamination, temp=0.0). La version cuantizada de 6 bits no tiene benchmarks propios publicados; los valores corresponden a la referencia BF16 del modelo base 4B-v8-OSS.

| Benchmark / Metrica | 4B-v7.4-OSS | 4B-v8-OSS | Notas |
|---|---:|---:|---|
| EnviousWispr EN List-Stripped CER (1.462) | 1,70% | 1,65% | Mejor resultado; 7,11% autocorreccion, 0,07% FP no-lista |
| EnviousWispr ZH List-Stripped CER (270) | 2,26% | 2,56% | 100% listas, 0,00% FP no-lista |
| Kanso Formatting WER / EM / Punct F1 (1.200 EN) | 0,23% / 68,8% / 82,0% | 0,26% / 69,0% / 82,7% | 0,11% Preservation WER, 0 truncamientos |
| Email-Envelope Holdout (40) | 90,0% (36/40) | 87,5% (35/40) | 100% con app email, 0% FP |
| v8 Concise Holdout: separacion de estilo (30) | 3,4% | 23,2% | 6,9x mayor separacion |
| v8 Concise Holdout: lista multipunto / FP corto | 30/30 · 0/10 | 30/30 (100%) · 0/10 (0%) | Listas limpias, cero falsos positivos |
| v8 Concise Holdout: hechos / pregunta / fixed+TailEN | 30/30 · 0 fugas · 1/2 | 30/30 · 0 fugas · 2/2 (100%) | 0 fugas de etiquetas think |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: peso en disco ~3,27 GB; se recomienda 16 GB+ de memoria unificada para ejecucion comoda con margen para contexto y sobrecarga.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con 16 GB+ de memoria unificada, segun la model card. No hay datos para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 16 GB+; no se indica soporte para RTX 4090 ni otras GPUs de consumo, dado que el formato es exclusivo de MLX.
- Opciones de despliegue: MLX dentro de la aplicacion Velora v2.5+; no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velora-Polish-4B-v8-OSS-mlx-6bit | 4B | no disponible | MLX 6-bit (~3,27 GB) | Apache 2.0 | Hugging Face |
| Velora-Polish-4B-v8-OSS (base) | 4B | no disponible | BF16 + LoRA | Apache 2.0 | Hugging Face |
| Velora-Polish-1.7B-v7.3-OSS-mlx-6bit | 1,7B | no disponible | MLX 6-bit | Apache 2.0 | Hugging Face (8-12 GB RAM) |
| Velora-Polish-4B-v7.4-OSS-mlx-6bit | 4B | no disponible | MLX 6-bit | Apache 2.0 | Hugging Face |

No se dispone de benchmarks comparativos con modelos de terceros en la informacion proporcionada. Selectivamente, la version 1,7B v7.3 se posiciona como alternativa para equipos de 8-12 GB de RAM, mientras que la 4B v8 ofrece mejores resultados en CER y separacion de estilo Concise.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos; el modelo hereda los del modelo base Qwen3 y del dataset de limpieza de dictado no documentado.
- Riesgo de alucinacion: el autor reporta cero alucinaciones de distractores en sus pruebas, pero al ser una tarea de reescritura existe riesgo general de introducir contenido no dicho; no hay evaluaciones independientes.
- Limitaciones de idioma: solo ingles, chino, japones y coreano; no se documenta soporte de castellano.
- Limitaciones de contexto: la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales, aunque conviene verificar la licencia del modelo base y del formato wire.
- Uso en produccion: la cuantizacion de 6 bits no tiene benchmarks propios; las metricas publicadas corresponden a la referencia BF16. Es un formato exclusivo de Apple Silicon (MLX), por lo que no es portable a GPU NVIDIA ni a entornos sin MLX.
- Modelo especializado: no esta pensado para generacion general ni razonamiento abierto; su uso optimo es la limpieza de dictado y formateo.
- Numero de descargas y likes: 0 en el momento de la ficha, lo que indica escasa validacion comunitaria todavia.

## Enlaces

- Hugging Face: https://huggingface.co/0x5446/Velora-Polish-4B-v8-OSS-mlx-6bit
- Modelo base (BF16 + LoRA): https://huggingface.co/0x5446/Velora-Polish-4B-v8-OSS
- Hermano 1.7B para 8-12 GB RAM: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS-mlx-6bit
- Codigo fuente: https://github.com/0x5446/velora
- Web oficial: https://velora.novabox.ai
