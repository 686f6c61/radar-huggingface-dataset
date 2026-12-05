# Jundot/Qwen3.8-Flash-Next-oQ3h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ3h-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen3.8-Flash-Next, un checkpoint experimental de la arquitectura que precede a Qwen4. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) de 125.000 millones de parametros totales y 6.000 millones activos, complementado con un embedding de n-gramas de 51.200 millones de parametros y un modulo de prediccion multi-token (MTP) de 4.000 millones. Esta version cuantizada la publica Jundot dentro del ecosistema oMLX.

La relevancia de esta ficha reside en la cuantizacion: oQh aplica una rotacion de Hadamard a los pesos de los expertos antes de cuantizarlos, lo que reduce el numero de escalas necesarias y permite dedicar el espacio ahorrado a mas bits en las tensiones mas sensibles. El resultado es un checkpoint de 86,194 GiB con un promedio efectivo de 4,113 bits por peso (3,699 bits/peso en el backbone de lenguaje), que segun la model card reduce la divergencia KL respecto al modelo FP8 original entre un 18% y un 62% frente al formato oQe equivalente.

El checkpoint incluye el modelo de lenguaje, el embedding de n-gramas, el codificador de vision y la cabeza MTP, y esta pensado para ejecutarse en oMLX 0.8.0 o superior con soporte de oQh. No es un modelo entrenado desde cero, sino una redistribucion cuantizada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual) |
| Parametros totales | 72.458.303.379 (safetensors del checkpoint); 180.000 millones logicos segun la model card (125,744B backbone + 51,2B n-gram + 0,449B vision + 2,607B MTP) |
| Parametros activos | 6.000 millones (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQh 3-bit y 4-bit con escala por fila, affine 4-bit grupo 64, affine 8-bit grupos 64 y 128, BF16, n-gram affine 4-bit grupo 32 |
| Idiomas soportados | No disponible (la model card menciona prompts en 7 idiomas para evaluacion, sin listarlos) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors, libreria MLX (formato oQh de oMLX) |

## Arquitectura y entrenamiento

El modelo base combina varios mecanismos: una mezcla de expertos con 125.000 millones de parametros totales y 6.000 millones activos, atencion Gated DeltaNet junto con Qwen Sparse Attention (QSA), y flujos residuales con compuertas. Ademas del backbone de lenguaje, incorpora un embedding de n-gramas de gran tamano (51.200 millones de parametros logicos) y un modulo de prediccion multi-token (MTP) de 4.000 millones, orientado a decodificacion especulativa o generacion multi-token. Tambien incluye un codificador de vision de 0,449 mil millones de parametros, lo que habilita la modalidad image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion destacable de este checkpoint concreto es la cuantizacion oQh: rotacion de Hadamard de los pesos de los expertos antes de cuantizar, asignacion de bits segun sensibilidad por tensor y mantenimiento de atencion, expertos compartidos, embedding de tokens, cabeza de salida y cabeza MTP en grupos affine. El n-gram embedding se mantiene a 4 bits. El promedio efectivo es de 3,699 bits/peso en el backbone y 4,113 bits/peso en el total del checkpoint.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision integrado.
- Prediccion multi-token (MTP) para acelerar la generacion o la decodificacion especulativa.
- Capacidades multilingues: la model card evalua con FLORES+ y Aya en 7 idiomas, aunque no se detalla la lista ni el nivel de competencia.
- Generacion de codigo: se incluye una evaluacion de divergencia KL sobre codigo Python, lo que indica soporte para este dominio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes multimodales en local: el checkpoint incluye codificador de vision y puede gestionar entradas de imagen y texto en un equipo Apple Silicon con oMLX, util para prototipos de descripcion de imagenes o respuesta a preguntas visuales sin depender de la nube.
- Evaluacion de arquitecturas Qwen4 experimentales: investigadores que quieran medir el comportamiento de Gated DeltaNet, QSA y los flujos residuales con compuertas en un entorno MLX antes de que la arquitectura este disponible en versiones estables.
- Generacion de codigo en estaciones de trabajo: la cuantizacion conserva una divergencia KL baja en codigo Python (0,11 en oQ3h), adecuada para autocompletado y generacion de scripts en un flujo local.
- Traduccion y procesamiento multilingue: la evaluacion con FLORES+ en 7 idiomas sugiere uso en tareas de traduccion y resumen multilingue, siempre que se validen los pares de idiomas concretos.
- Despliegue con decodificacion especulativa: la cabeza MTP permite implementar generacion multi-token para reducir la latencia en inferencia interactiva sobre oMLX.
- Experimentacion con cuantizacion de precisión mixta: util como referencia para comparar oQh frente a oQe y medir el impacto de la rotacion de Hadamard en la calidad de un MoE grande.
- Chat conversacional con contexto largo: aunque la longitud de contexto no se detalla, el modelo base esta pensado para conversaciones multi-turno; conviene verificar el limite real antes de usarlo en produccion.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye medidas de divergencia KL respecto al modelo FP8 original, comparando oQe y oQh al mismo nivel de cuantizacion:

| Nivel | Tamano | KL FLORES+ (oQe -> oQh) | KL Aya (oQe -> oQh) | KL codigo (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 70,8 GiB | 0,27 -> 0,17 (-38%) | 0,36 -> 0,14 (-62%) | 0,32 -> 0,24 (-24%) |
| oQ3 | 84,9 GiB | 0,082 -> 0,060 (-27%) | 0,055 -> 0,042 (-23%) | 0,14 -> 0,11 (-18%) |
| oQ4 | 98,8 GiB | 0,034 -> 0,029 (-15%) | 0,018 -> 0,018 (+3%) | 0,065 -> 0,058 (-12%) |

En oQ4, la diferencia en Aya se concentra en un unico documento de 1.768 tokens; sin el, oQh queda un 20% por debajo de oQe en los otros 303 documentos. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint ocupa 86,194 GiB en disco (92,55 GB); para inferencia hay que anadir la cache KV y los buffers de ejecucion, por lo que se recomienda al menos 96-128 GB de memoria unificada.
- GPU recomendadas: no se especifican; el formato es MLX, orientado a Apple Silicon. En GPUs NVIDIA no es directamente compatible sin conversion.
- Cabe en GPU de consumo: no en tarjetas con 24 GB o menos. Requiere equipos Apple con memoria unificada alta (por ejemplo, configuraciones de 128 GB o superiores) o Mac Studio con memoria ampliada.
- Opciones de despliegue: oMLX 0.8.0 o superior con soporte de oQh (obligatorio). Las versiones anteriores de oMLX no pueden cargarlo. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ3h-mtp (este) | 72,46B en safetensors (180B logicos) | No disponible | MLX oQh | Qwen Community 1.0 | Hugging Face, requiere oMLX 0.8.0+ |
| Qwen/Qwen3.8-Flash-Next (base) | 125B MoE, 6B activos | No disponible | safetensors FP8 | Qwen Community 1.0 | Hugging Face |
| oQe equivalente del mismo modelo | Igual que el base | No disponible | MLX oQe | Qwen Community 1.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con modelos de la misma categoria. La comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Es un checkpoint experimental: el modelo base se describe como una vista previa de la arquitectura de Qwen4, sin garantias de estabilidad ni de calidad de produccion.
- Dependencia estricta de oMLX 0.8.0 o superior con soporte oQh; no funciona en versiones anteriores ni en otros motores MLX sin conversion.
- La cuantizacion introduce perdida de calidad respecto al FP8 original; la divergencia KL es medible incluso en oQ4, y mayor en oQ2 y oQ3.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas: no se detalla la lista completa ni el nivel de competencia por idioma.
- Longitud de contexto: no disponible; debe verificarse antes de usarlo en tareas de contexto largo.
- Licencia Qwen Community 1.0: conviene revisar las restricciones de uso comercial antes de desplegarlo en produccion.
- El tamano del repositorio (92,6 GB) y la memoria necesaria limitan su uso a equipos de gama alta; no es viable en portatiles convencionales.
- Solo tiene 562 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request de soporte oQh: https://github.com/jundot/omlx/pull/5317
