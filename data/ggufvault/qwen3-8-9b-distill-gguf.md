# ggufvault/Qwen3.8-9B-Distill-GGUF

## Resumen

Qwen3.8-9B-Distill-GGUF es la version cuantizada en formato GGUF del modelo multimodal empero-ai/Qwen3.8-9B-Distill, publicada por ggufvault el 29 de diciembre de 2026. El modelo resuelve el problema de desplegar localmente un modelo de 9.650 millones de parametros con capacidad de vision, razonamiento y llamada a funciones sin necesidad de GPUs de datacenter, gracias a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp.

La arquitectura declarada es Qwen3_5ForConditionalGeneration, con 9.197.093.888 parametros en los metadatos del Hub y 9,65B indicados en la model card, en la linea evolutiva de Qwen/Qwen3.5-9B. La ficha tecnica del modelo base reporta mejoras significativas en MMLU respecto al Qwen3.5-9B de origen (+0,205 en exact-match flexible en modo cadena de pensamiento), manteniendo un rendimiento casi identico en GSM8K. Es relevante ahora porque combina multimodalidad, etiquetas think de razonamiento y function calling en un paquete que cabe en equipos de consumo.

La licencia Apache 2.0 facilita su uso comercial. El unico idioma oficialmente declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text) |
| Parametros totales | 9,65B (9.197.093.888 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versiones IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision; safetensors no disponible en este repo |

## Arquitectura y entrenamiento

El modelo empaqueta la arquitectura Qwen3_5ForConditionalGeneration, propia de la familia Qwen3.5 orientada a comprension de imagenes y texto, e incluye un proyector multimodal (mmproj) necesario para procesar entradas visuales. El chat template usa ChatML con soporte de etiquetas think y llamada a herramientas, con tokens de parada `<|im_end|>` y `<|im_start|>`. Se trata de un modelo destilado respecto a Qwen/Qwen3.5-9B: la model card de empero-ai compara directamente las metricas previas y posteriores a la destilacion.

Los detalles de datos de entrenamiento del modelo base no se publican en la informacion disponible (numero de tokens, composicion de dataset, uso de RLHF o DPO). Lo que si esta documentado es el corpus de calibracion usado para cuantizar: GGUFVault v6 Hybrid, que combina `Bartowski calibration_datav5.txt`, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca, con especial enfasis en chat multi-turno, function calling, cadena de pensamiento matematica y fragmentos de codigo. Las cuantizaciones se generan con el metodo estatico K-Quant de llama.cpp.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Razonamiento con cadenas de pensamiento explicitas (etiquetas think) inducidas en el prompt.
- Comprension de imagenes y texto (pipeline image-text-to-text, con soporte de `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` en el chat template).
- Soporte declarado de `video` en el chat template mediante `<|video_pad|>`.
- Function calling / tool calling mediante el bloque `<tool_call>` con JSON de nombre y argumentos.
- Algebra y aritmetica de orientacion escolar: la destilacion conserva y mejora MMLU respecto al Qwen3.5-9B base.
- Capacidades de generacion de codigo presentes en el corpus de calibracion (python_code_instructions).
- Flujo de trabajo de agentes multi-paso posible a traves del formato de llamada a herramientas.
- Multilingue: no disponible (solo ingles declarado).

## Casos de uso

- Atencion al cliente automatizada en local: el modelo gestiona conversaciones multi-turno con ChatML y function calling, integrable con Ollama o llama.cpp para desplegar sin dependencia de nube.
- Analisis de imagenes en escritorio (capturas, documentos escaneados, diagramas): el repo incluye mmproj y el pipeline es image-text-to-text, por lo que puede ejecutarse en LM Studio o Jan en un equipo con GPU de consumo.
- Asistentes de codigo con tool calling en pipelines de CI/CD: el modelo emite bloques `<tool_call>` en JSON y admite razonamiento previo con etiquetas think, adecuado para orquestar acciones en repositorios.
- Razonamiento matematico paso a paso: mantiene un rendimiento de 0,85-0,87 exact-match en GSM8K CoT, por lo que sirve como tutor o calculadora razonada para problemas de aritmetica.
- Agentes conversacionales locales multietapa: al soportar function calling y razonamiento think, puede encadenar llamadas a herramientas en aplicaciones de escritorio con requisitos de privacidad.
- Evaluacion educativa y QA sobre documentos visuales: uso en aplicaciones donde privacidad exige no enviar imagenes a un servicio externo, ejecutando el GGUF dentro de Open WebUI o LM Studio.
- Despliegue en entornos de desarrollo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M reducen el peso lo suficiente para correr por CPU con llama.cpp.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo base y estan copiados de la model card de empero-ai/Qwen3.8-9B-Distill:

| Tarea | Metrica | Qwen3.5-9B (base) | Qwen3.8-9B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,885 | 0,870 | -0,015 |
| gsm8k_cot | exact_match (strict) | 0,875 | 0,850 | -0,025 |
| mmlu (CoT, 57 asignaturas) | acc (flexible-extract) | 0,546 | 0,751 | +0,205 |
| mmlu (CoT, 57 asignaturas) | acc (strict-match) | 0,251 | 0,511 | +0,260 |

No hay benchmarks publicados especificos de las versiones GGUF cuantizadas (Q6_K, Q5_K_M, Q4_K_M) en la informacion disponible, por lo que cualquier medicion sobre las cuantizaciones debe considerarse no verificada.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos de 16 bits: aproximadamente 19-20 GB, propio de un modelo de 9,65B parametros.
- Cuantizacion Q8_0: alrededor de 10-11 GB de VRAM, encaja en RTX 3090, RTX 4080/4090 y en A10.
- Cuantizacion Q6_K: alrededor de 7,5-8,5 GB, adecuada para RTX 4070 y tarjetas de 12 GB.
- Cuantizacion Q5_K_M: alrededor de 6,5-7,5 GB, valida en RTX 4060 Ti 16 GB y 3060 12 GB.
- Cuantizacion Q4_K_M: alrededor de 5,5-6,5 GB, viable en GTX 1660/RTX 3060 8 GB o incluso en modo parcialmente CPU offload.
- La proyeccion visual (mmproj) anade un pequeno coste adicional de VRAM y esta disponible en el repo para llama.cpp/LM Studio.
- Opciones de despliegue: llama.cpp (nativo), Ollama, LM Studio, Jan, Open WebUI, y por compatibilidad con `--jinja` tambien en runtimes con plantilla ChatML.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ggufvault/Qwen3.8-9B-Distill-GGUF (este) | 9,65B | no disponible | MMLU CoT 0,751 (flex), GSM8K 0,870 | Apache 2.0 | GGUF en Hugging Face |
| empero-ai/Qwen3.8-9B-Distill | 9,65B | no disponible | mismos valores (modelo base) | Apache 2.0 | Hugging Face (safetensors) |
| Qwen/Qwen3.5-9B | 9B aprox. | no disponible | MMLU CoT 0,546 (flex), GSM8K 0,885 | Qwen (terminos propios) | Hugging Face |
| ggufvault/Qwen3.8-9B-Distill-i1-GGUF | 9,65B | no disponible | IQ4_NL, IQ4_XS, IQ3_M | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles. El rendimiento en castellano no esta evaluado y no debe asumirse.
- Riesgo de alucinacion inherente a modelos destilados; la mejora en MMLU puede no trasladarse a dominios no cubiertos en calibracion.
- La longitud de contexto no esta indicada en la informacion disponible, un dato critico antes de usarlo en produccion con documentos largos.
- Las cifras de benchmarks publicadas corresponden al modelo base, no a las cuantizaciones GGUF. La cuantizacion Q4_K_M introduce degradacion adicional no cuantificada aqui.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base declara provenir de Qwen3.5-9B, cuyos terminos de licencia deberian revisarse antes de uso empresarial.
- El chat template advierte mediante excepciones que los mensajes de sistema no pueden contener imagenes ni videos; hay que respetar esa restriccion al construir prompts.
- La etiqueta de pipeline image-text-to-text exige un runtime que sepa cargar el mmproj; Ollama y llama.cpp lo soportan, pero no todas las herramientas lo hacen.
- Calibracion: el corpus de calibracion no es especifico de vision ni multilingue, por lo que las cuantizaciones pueden comportarse peor en tareas visuales que en chat.

## Enlaces

- [Repositorio en Hugging Face: ggufvault/Qwen3.8-9B-Distill-GGUF](https://huggingface.co/ggufvault/Qwen3.8-9B-Distill-GGUF)
- [Modelo base: empero-ai/Qwen3.8-9B-Distill](https://huggingface.co/empero-ai/Qwen3.8-9B-Distill)
- [Linea evolutiva: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Variantes IQ: ggufvault/Qwen3.8-9B-Distill-i1-GGUF](https://huggingface.co/ggufvault/Qwen3.8-9B-Distill-i1-GGUF)
- [Perfil del autor: ggufvault](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
