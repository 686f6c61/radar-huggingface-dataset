# Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16

## Resumen

Qwen4-35B-A3B-Baguvics-LPFchan-BF16 es un checkpoint comunitario derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con capacidades de vision y lenguaje (pipeline image-text-to-text). Lo publica el usuario Bibek y su proposito es corregir el cambio involuntario de idioma (language switching) que presenta el modelo base, mediante la fusion de dos adaptadores LoRA: uno de Baguvics que actua sobre 190 matrices de proyeccion de atencion, y otro de LPFchan que modifica la cabeza de salida (output head).

El resultado es un unico modelo en BF16 con 56.823.261.843 parametros totales almacenados (etiquetado como 35B-A3B, es decir, aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, segun la nomenclatura del autor). El checkpoint esta pensado para cargarse como un modelo unico, sin necesidad de aplicar los LoRA en tiempo de ejecucion, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que aborda un problema practico y frecuente en modelos multilingues: la deriva hacia el chino o el ingles en respuestas destinadas a otros idiomas. Al integrar las correcciones en los pesos, se simplifica el despliegue y se elimina la sobrecarga de aplicar adaptadores en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe), transformer con atencion hibrida: atencion completa cada cuarta capa y atencion lineal en las tres restantes |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nomenclatura del autor: 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Multilingue (etiqueta del modelo); lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos de pesos, 113,7 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de lenguaje y un patron de atencion hibrida: cada cuarta capa utiliza atencion completa (10 capas, con 4 matrices de proyeccion actualizadas cada una) y las otras tres emplean atencion lineal (30 capas, con 5 matrices actualizadas cada una). En total, los adaptadores modifican 191 matrices: 190 de proyeccion de atencion (rango 16 en el adaptador de Baguvics) y 1 de la cabeza de salida (rango 37 en el adaptador de LPFchan).

El proceso de fusion calculo la actualizacion LoRA para cada peso objetivo, la sumo al peso base en FP32 y redondeo una sola vez a BF16. Tras recargar el checkpoint, el autor verifico las 191 matrices modificadas contra los valores BF16 esperados y comprobo que los 1.275 tensores restantes coincidian byte a byte con los pesos originales. Ambos adaptadores se aplicaron con su escala original de 1.0. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de la familia Qwen4.
- Capacidades de vision y lenguaje (pipeline image-text-to-text): procesamiento de imagenes junto con texto.
- Capacidades multilingues, con correcciones especificas para reducir el cambio involuntario de idioma.
- Atencion hibrida (lineal y completa) orientada a eficiencia en contextos largos, aunque la longitud de contexto no esta documentada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones en varios idiomas con menor riesgo de deriva hacia el chino o el ingles, gracias a las correcciones de los adaptadores de Baguvics y LPFchan.
- Asistentes con entrada de imagen: al ser un modelo image-text-to-text, puede responder preguntas sobre capturas, documentos escaneados o fotografias en un chatbot o sistema de soporte.
- Clasificacion y extraccion de informacion multilingue: procesar documentos en distintos idiomas y devolver resultados en el idioma solicitado, evitando mezclas de idioma en la salida.
- Generacion de contenido localizado: redaccion de textos en un idioma concreto con menor probabilidad de inserciones en otro idioma, util en marketing o documentacion.
- Despliegue en produccion simplificado: al estar los LoRA fusionados en los pesos, se puede servir como un unico checkpoint sin gestionar adaptadores, lo que reduce la complejidad operativa.
- Evaluacion e investigacion de correcciones de language leak: sirve como referencia para comparar el comportamiento del modelo base frente al fusionado en tareas multilingues.
- Prototipado de aplicaciones de vision-lenguaje: analisis de imagenes con descripcion o respuesta textual en el idioma del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, por lo que se necesita un minimo de unos 120 GB de VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas: configuraciones multi-GPU como 2x H100 80 GB, 2x A100 80 GB o 4x A100 40 GB; una sola H100 o A100 de 80 GB no es suficiente en BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas consumer en BF16; requeriria cuantizacion, que no se documenta en el repositorio.
- Opciones de despliegue: se indica usar un runtime con soporte para Qwen4 MoE; no se detallan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16 | 56,8B totales (A3B) | No disponible | Apache 2.0 | Fusion de dos LoRA para corregir language switching |
| Qwen/Qwen4-35B-A3B | 35B-A3B | No disponible | Apache 2.0 | Modelo base original, sin correcciones de idioma |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | Adaptador LoRA (rango 16) | No disponible | No disponible | Corrige 190 matrices de atencion |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA (rango 37) | No disponible | No disponible | Corrige la cabeza de salida |

## Limitaciones y advertencias

- El cambio involuntario de idioma y las repeticiones siguen siendo posibles tras la fusion.
- La fusion no elimina la comprension del chino; el modelo puede seguir respondiendo en ese idioma en determinados contextos.
- El rendimiento debe validarse para cada idioma y dominio concreto antes de usarlo en produccion.
- La generacion puede variar segun el motor de inferencia, la precision, la plantilla de chat y los ajustes de decodificacion.
- La cabeza de salida se almacena en BF16; calcular la proyeccion final en FP32 es una decision del runtime.
- Es necesario revisar el codigo incluido antes de habilitar la ejecucion remota de codigo.
- Hay que leer las notas del tokenizer (README-tokenizer.md) antes de elegir entre el tokenizer de referencia y el de compatibilidad.
- No se documentan sesgos conocidos ni la longitud de contexto maxima.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la licencia de Baguvics incluida en el repositorio y dar credito a los autores del modelo base y de los adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Baguvics: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modificaciones: https://huggingface.co/Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16/blob/main/MODIFICATIONS.md
- Checksums: https://huggingface.co/Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16/blob/main/SHA256SUMS
- Notas del tokenizer: https://huggingface.co/Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16/blob/main/README-tokenizer.md
- Licencia Baguvics: https://huggingface.co/Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16/blob/main/Baguvics-LICENSE
