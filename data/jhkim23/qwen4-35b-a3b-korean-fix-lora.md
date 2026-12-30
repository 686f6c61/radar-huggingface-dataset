# jhkim23/Qwen4-35B-A3B-Korean-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Korean-Fix-LoRA es un adaptador LoRA de 18 MB desarrollado por el usuario jhkim23 que corrige un fallo concreto del modelo base Qwen/Qwen4-35B-A3B: la aparicion de caracteres chinos, kana japonesa y palabras en ingles sueltas en medio de respuestas en coreano. El adaptador se deriva del trabajo previo LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2 y unicamente modifica la fila correspondiente al detector de idioma coreano, endureciendo las penalizaciones aplicadas a scripts ajenos y a palabras en ingles.

La intervencion tecnica se limita a la ultima capa del modelo, `lm_head`, y afecta a una sola fila de las 37 que componen la matriz de penalizacion por idioma. El resultado es un adaptador pequeno, compatible con MLX (via script de fusion), con llama.cpp (como adaptador GGUF mediante `--lora`) y con Transformers (como modulo PEFT), que reduce la contaminacion linguistica en coreano manteniendo intactas las respuestas en otros idiomas.

Su relevancia es practica: Qwen4-35B-A3B es un modelo multimodal image-text-to-text, presumiblemente de arquitectura Mixture-of-Experts por la nomenclatura "35B-A3B", y este adaptador resuelve un problema de calidad de salida en produccion para aplicaciones en coreano sin necesidad de reentrenar el modelo ni de desplegar infraestructura adicional. El repositorio se publica bajo licencia Apache 2.0 y no contiene pesos del modelo base, solo el adaptador modificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre la capa `lm_head` del modelo base Qwen/Qwen4-35B-A3B (arquitectura del base no disponible) |
| Parametros totales | Adaptador de 18 MB; parametros del modelo base no disponibles |
| Parametros activos | No disponible (la nomenclatura "35B-A3B" del base sugiere MoE con ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con modelos MLX en cuantizacion affine de 4 a 8 bits y sin cuantizar; compatible con GGUF (la cuantizacion del base depende del archivo usado) |
| Idiomas soportados | Coreano (ko) y ingles (en); el modelo base puede soportar otros, pero el adaptador solo modifica el detector de coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (script `apply_mlx.py`), GGUF (adaptador `qwen4-korean-fix.gguf`) y PEFT safetensors (subcarpeta `peft`) |

## Arquitectura y entrenamiento

El adaptador no es un modelo completo, sino una modificacion puntual de la matriz de penalizacion por idioma que LPFchan implemento en LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2. Esa matriz tiene 37 filas, una por idioma detectado; cada fila contiene penalizaciones aplicadas a tokens que no pertenecen al idioma en curso. jhkim23 altera unicamente la fila del coreano: multiplica por 2 las penalizaciones de 3,5 o mas (caracteres chinos, kana y otros scripts) y por 1,5 las penalizaciones menores (palabras en ingles). Las 36 filas restantes quedan intactas.

Los cambios se aplican en la ultima capa del modelo, `lm_head`, lo que explica el tamano de 18 MB del adaptador. No hay informacion sobre el proceso de entrenamiento del adaptador ni sobre el dataset utilizado; segun la model card, el trabajo previo de LPFchan (deteccion del idioma en curso y enmascarado de tokens ajenos) es el que realiza la funcion principal, y este adaptador solo ajusta la intensidad del enmascarado para coreano. No se reporta uso de RLHF, DPO ni tecnicas de alineacion adicionales en el adaptador. El modelo base Qwen/Qwen4-35B-A3B tampoco incluye informacion de entrenamiento en la documentacion disponible.

## Capacidades

- Generacion de texto en coreano e ingles con menor contaminacion de scripts extranjeros que el modelo base.
- Procesamiento image-text-to-text heredado del modelo base (pipeline `image-text-to-text`).
- Compatibilidad con razonamiento en modo thinking: las pruebas del autor se realizaron con thinking desactivado, pero el modelo base soporta el modo (la model card menciona "thinking off" como configuracion de test).
- Capacidad de tool calling y function calling: no documentada de forma especifica, pero heredada del modelo base.
- Traduccion a chino, japones y ruso: el autor verifica que el adaptador sigue escribiendo correctamente caracteres como 學校, 大韓民國 o 溫故知新 cuando son necesarios.
- Soporte multilingue extendido: no confirmado para el adaptador; la modificacion solo afecta al idioma coreano.
- Compatibilidad con tres ecosistemas de despliegue: MLX (macOS, oMLX), llama.cpp (Windows, Linux) y Transformers con PEFT.

## Casos de uso

- Atencion al cliente en coreano: el adaptador elimina la aparicion de caracteres chinos y kana en respuestas generadas, lo que reduce el riesgo de respuestas incomprensibles o culturalmente incoherentes en un canal de soporte automatizado.
- Generacion de documentacion tecnica en coreano: con temperature 0.6 la tasa de contaminacion cae a 0/80 respuestas segun las pruebas del autor, lo que lo hace adecuado para pipelines de generacion de contenido donde la revision humana es limitada.
- Traduccion y localizacion inversa: el adaptador mantiene la capacidad de escribir caracteres chinos y japoneses correctos cuando la tarea lo exige (verificado con 學校, 大韓民國, 溫故知新), por lo que sirve en flujos de traduccion entre coreano y otros idiomas asiaticos.
- Asistentes conversacionales en macOS con MLX: el script `apply_mlx.py` fusiona el adaptador en una carpeta nueva sin modificar la original, ideal para usuarios de oMLX que quieren una version coreana mejorada del modelo sin gestionar dos despliegues.
- Despliegue en servidor Linux con llama.cpp: el adaptador GGUF se carga con `--lora` sobre cualquier Qwen4-35B-A3B GGUF, con control de intensidad mediante `--lora-scaled` (por ejemplo `0.8`), lo que permite ajustar el equilibrio entre correccion linguistica y naturalidad.
- Integracion en pipelines de Transformers con PEFT: la carga con `PeftModel.from_pretrained` permite adjuntar el adaptador a un modelo base ya desplegado en produccion sin duplicar infraestructura.
- Evaluacion comparativa de calidad linguistica: investigadores que midan la tasa de contaminacion de scripts extranjeros en modelos multilingues pueden usar este adaptador como referencia de baseline frente a LPFchan v3.2 o al modelo base sin modificar.
- Generacion de codigo con prompts en coreano: las pruebas del autor muestran 112/120 tareas Python correctas frente a 109/120 sin adaptador, lo que indica que la correccion linguistica no degrada tareas de programacion.

## Benchmarks y rendimiento

El autor publica resultados de pruebas propias realizadas en un Mac con oMLX 0.8.9 sobre el modelo `bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ4e-mtp`, con thinking desactivado y una respuesta por prompt. No son benchmarks estandarizados (no se reporta MMLU, HumanEval ni GSM8K).

| Metrica | Sin correccion | LPFchan v3.2 | Este adaptador | Temperature |
|---|---|---|---|---|
| Respuestas en coreano con script extranjero | 32 / 40 | 6 / 80 | 2 / 80 | 1.0 |
| Respuestas en coreano con script extranjero | No medido | 4 / 80 | 0 / 80 | 0.6 |
| Respuestas en coreano con palabra inglesa suelta | No medido | 27 / 80 | 17 / 80 | 1.0 |
| Respuestas en coreano con palabra inglesa suelta | No medido | 17 / 80 | 11 / 80 | 0.6 |
| Tareas Python en coreano correctas | 109 / 120 | No medido | 112 / 120 | 0.6 |
| Tareas Python en ingles correctas | 36 / 40 | No medido | 39 / 40 | 1.0 |
| Respuestas en ingles con script extranjero | No medido | No medido | 0 / 20 | No disponible |
| Velocidad de generacion | 89 tok/s | No medido | 87 tok/s | No disponible |

Configuracion recomendada por el autor: temperature 0.6, top-p 0.95 y top-k 20 (los dos ultimos con valores por defecto). Segun la model card, a temperature 0.6 desaparecen los ultimos caracteres extranjeros que persistian a temperature 1.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El adaptador suma 18 MB al modelo base, por lo que el requisito practico lo determina Qwen4-35B-A3B.
- GPU recomendadas: no disponibles en la documentacion. El autor solo prueba en un Mac con MLX y oMLX, y documenta llama.cpp para Windows y Linux.
- Compatibilidad con GPU de consumo: no confirmada para el adaptador; depende del modelo base Qwen4-35B-A3B. En el caso MLX, el autor indica que la copia del modelo fusionado ocupa unos 5 GB adicionales en APFS.
- Opciones de despliegue: MLX / oMLX (macOS, script `apply_mlx.py`), llama.cpp (`llama-server` con `--lora` y `--jinja`), Transformers con PEFT.
- Latencia y throughput: 89 tok/s sin adaptador y 87 tok/s con adaptador segun las pruebas del autor en un Mac con oMLX 0.8.9 sobre `bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ4e-mtp`; la caida es de aproximadamente un 2 %.

## Comparativa con modelos similares

No hay modelos publicados con la misma funcion exacta que se hayan incluido en la informacion proporcionada; la comparativa se limita a las variantes referenciadas en la model card.

| Variante | Modificacion | Respuestas coreanas con script extranjero (temp 1.0 / 0.6) | Palabras inglesas sueltas (temp 1.0 / 0.6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B sin adaptador | Ninguna | 32 / 40 (solo temp 1.0) | No medido | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| LPFchan v3.2 | Matriz de penalizacion por idioma (37 filas) | 6 / 80 y 4 / 80 | 27 / 80 y 17 / 80 | Apache 2.0 | Hugging Face |
| Este adaptador (jhkim23) | Fila coreana reforzada ×2 / ×1.5 | 2 / 80 y 0 / 80 | 17 / 80 y 11 / 80 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Pruebas de un solo autor y muestra pequena: la model card advierte que las diferencias pequenas entre cifras son ruido y no deben interpretarse como mejoras significativas.
- Cobertura de pruebas limitada: solo se probo fusionado en el modelo MLX `bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ4e-mtp`. Los archivos GGUF y PEFT se verificaron para contener los mismos valores, pero no se ejecutaron en llama.cpp ni en Transformers. Tampoco se probo sobre el Qwen4-35B-A3B original.
- Persistencia de palabras en ingles: siguen apareciendo palabras inglesas sueltas en algunas respuestas en coreano (11/80 a temperature 0.6). El autor advierte que el recuento incluye palabras correctas como `venv`.
- No mejora la calidad linguistica global: segun la model card, el adaptador no hace al modelo mas inteligente ni mejora la naturalidad del coreano; esto no se midio.
- Efecto de escala global: al usar `--lora-scaled`, el factor escala todos los idiomas, no solo el coreano.
- Riesgo de alucinacion: no se documenta de forma especifica para el adaptador; depende del modelo base y no varia con la modificacion de `lm_head`.
- Requisito de configuracion: usar temperature 0.6 reduce practicamente a cero la contaminacion en las pruebas del autor; con valores mas altos las cifras empeoran.
- Fecha y madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se mantengan los avisos de atribucion correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jhkim23/Qwen4-35B-A3B-Korean-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador original de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de pruebas utilizado: bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ4e-mtp (referenciado en la model card, sin enlace directo)
