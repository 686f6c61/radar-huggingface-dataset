# aktor-lab/Fish-Realtime1-Mini-Thinker-EXL3-4.0bpw

## Resumen

Fish-Realtime1-Mini-Thinker-EXL3-4.0bpw es una cuantizacion comunitaria en 4 bits (formato EXL3, para ExLlamaV3) del modelo multimodal de audio a texto fishaudio/realtime1-mini-thinker, desarrollado por Fish Audio. El modelo base es un MoE de la familia Qwen3.5-MoE (etiquetado como "35B-A3B Fish Thinker") orientado a comprension de voz y agentes conversacionales: recibe audio o texto y devuelve texto. Esta version, publicada por aktor-lab, reduce el payload de tensores de 72,34 GB a 21,30 GB (70,6% menos) manteniendo intactos los 525 tensores del codificador de audio.

La relevancia de esta ficha es practica: permite ejecutar un modelo de audio-lenguaje de gran tamano en una GPU de consumo o workstation (se valido en una RTX PRO 4500 Blackwell de 32 GB) con una perdida de fidelidad medida frente a los pesos originales (92,83% de acuerdo top-1 y KL de 0,12080 nats sobre 102.300 posiciones evaluadas). Es una build no oficial, gobernada por la Fish Audio Community License 1.1, con soporte de idiomas limitado a ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (ruta de lenguaje Qwen3.5-MoE, 40 capas de decodificador) + codificador de audio BF16 |
| Parametros totales | 10.649.002.880 (metadatos del Hub); el autor del modelo base lo describe como "35B-A3B" |
| Parametros activos | No disponible (el tag MoE y la nomenclatura A3B sugieren ~3B activos, sin cifra confirmada en la model card) |
| Longitud de contexto | No disponible (el ejemplo de la model card limita prompt y respuesta a 1.024 tokens; la evaluacion de fidelidad usa entradas de hasta 65.472 posiciones) |
| Tipos de cuantizacion | EXL3 4.0 bits por peso (objetivo) en 40 capas y cabeza de salida; 4,711 bits por parametro en almacenamiento total; existe variante EXL3 6.0 bpw |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Fish Audio Community License 1.1 (licencia "other", con condiciones comerciales y restricciones de servicio alojado) |
| Formato de pesos | safetensors (EXL3/ExLlamaV3); codificador de audio en BF16 original; 785 tensores de prediccion multi-token sin usar en el ejemplo |

## Arquitectura y entrenamiento

El checkpoint conserva la ruta de lenguaje Qwen3.5-MoE en 40 capas de decodificador mas la cabeza de salida, cuantizadas en EXL3 a 4,0 bits por peso. El codificador de audio mantiene sus 525 tensores originales en BF16, identicos byte a byte al modelo base, de modo que la cuantizacion solo afecta al camino de texto. Se incluyen tambien 785 tensores de prediccion multi-token (multi-token prediction) que el script de ejemplo no utiliza. La configuracion se reparte entre `config.json` (ruta de lenguaje Qwen3.5-MoE) y `fish_config.json` (configuracion original de Fish), con el tokenizer, tokens especiales y plantilla de chat originales.

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica destacable de esta build es la cuantizacion EXL3: el autor reporta un acuerdo top-1 del 92,83% y una KL de 0,12080 nats frente a los pesos originales cargados en ExLlamaV3 (que convierte algunos tensores a FP16), medido en 102.300 posiciones, con un 94,84% de acuerdo en documentos tecnicos y codigo y un 89,27% en dialogos sinteticos con herramientas. La inferencia de audio requiere un adaptador incluido y un fork fijado de ExLlamaV3; un cargador generico solo-texto omite el codificador de audio.

## Capacidades

- Comprension de audio a texto: responde a preguntas formuladas en grabaciones (pipeline `audio-text-to-text`).
- Generacion de texto: responde tambien a prompts escritos, incluidas operaciones aritmeticas simples.
- Razonamiento con modo "thinking" (etiquetas think), desactivable; el ejemplo usa decodificacion voraz con thinking desactivado.
- Repeticion y reconocimiento de digitos hablados en ingles.
- Capacidades multilingues limitadas a ingles y chino.
- Prediccion multi-token presente en los pesos (785 tensores), aunque no explotada por el script de ejemplo.
- No ejecuta herramientas: el ejemplo no hace tool calling, aunque los tags del modelo mencionan agentes de voz.
- Para un asistente hablante completo hace falta anadir sintesis de voz; para interrupciones y turnos, un detector externo como Fish ATD.

## Casos de uso

- Atencion al cliente automatizada por voz: el modelo transcribe y comprende la consulta del usuario desde audio y genera la respuesta textual, que se envia a un TTS; su tamano reducido permite desplegarlo en una sola GPU de 32 GB.
- Agentes de voz en tiempo real: combinado con Fish ATD para deteccion de turnos e interrupciones, forma la parte de comprension y razonamiento de un asistente conversacional.
- Accesibilidad y dictado con preguntas: un usuario graba una pregunta y recibe una respuesta textual; el ejemplo incluido acepta WAV mono de 16 kHz PCM16.
- Procesamiento de notas de voz y grabaciones cortas: extraccion de respuestas concretas (colores, digitos, calculos) de clips de audio en ingles.
- Evaluacion e investigacion de cuantizacion: la tabla de acuerdo top-1 y KL frente a los pesos originales sirve como referencia para medir el impacto de EXL3 en un modelo de audio-lenguaje.
- Prototipado local en estaciones de trabajo: con 21,30 GB de tensores, cabe en GPUs Blackwell de 32 GB y permite iterar sin infraestructura de centro de datos.
- Analisis de documentos tecnicos y codigo en texto: la evaluacion de fidelidad cubre 65.472 posiciones de documentos tecnicos y codigo con un 94,84% de acuerdo, lo que respalda su uso como modelo de texto cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a los pesos originales:

| Entrada | Posiciones | Acuerdo top-1 | KL (nats) |
|---|---:|---:|---:|
| Dialogo sintetico con herramientas | 36.828 | 89,27% | 0,30259 |
| Documentos tecnicos y codigo | 65.472 | 94,84% | 0,01854 |
| Combinado | 102.300 | 92,83% | 0,12080 |

Pruebas cualitativas del autor en una RTX PRO 4500 Blackwell de 32 GB: tres grabaciones cortas en ingles respondidas correctamente (color de un platano, repeticion de los digitos 472, cinco mas tres) y prompt aritmetico escrito correcto. Dos grabaciones sinteticas en aleman dieron respuestas no relacionadas y digitos erroneos. En una repeticion del test de digitos, PyTorch reporto un pico de 16.690 MiB reservados para esa peticion (excluye memoria fuera de PyTorch).

## Requisitos de hardware

- VRAM estimada: los tensores ocupan 21,30 GB; con cache de 1.024 tokens y salida de 24 tokens se midio un pico de 16.690 MiB reservados en PyTorch para una peticion. Conviene reservar espacio adicional para el runtime, entradas mas largas y otros modelos cargados.
- GPU recomendadas: RTX PRO 4500 Blackwell (32 GB) validada por el autor; RTX PRO 6000 Blackwell usada para la evaluacion de fidelidad. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos de ejecucion en GPUs de consumo; el payload de 21,30 GB descarta tarjetas de 24 GB con margen escaso y no cabe en tarjetas de 16 GB o menos.
- Despliegue: ExLlamaV3 (fork fijado por el autor, con guia de instalacion CUDA en `USAGE.md`); el ejemplo `run_fish.py` prepara audio descargando dos archivos Python fijados de vLLM-Omni y verificando sus hashes. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. El ejemplo usa decodificacion voraz, thinking desactivado y 64 tokens nuevos por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Fish-Realtime1-Mini-Thinker-EXL3-4.0bpw (este) | 10.649.002.880 (metadatos Hub); descrito como 35B-A3B | No disponible | EXL3 4,0 bpw, safetensors, 21,30 GB de tensores | Fish Audio Community License 1.1 | Build comunitaria no oficial; audio en BF16 intacto |
| fishaudio/realtime1-mini-thinker (base) | Descrito como 35B-A3B | No disponible | Pesos originales, 72,34 GB de tensores | Fish Audio Community License 1.1 | Modelo de referencia oficial |
| Fish-Realtime1-Mini-Thinker-EXL3-6.0bpw | Igual que el base | No disponible | EXL3 6,0 bpw | Fish Audio Community License 1.1 | Mismo codificador de audio y ejemplo; mayor fidelidad, mayor tamano |
| fishaudio/realtime1-mini-atd | No disponible | No disponible | No disponible | No disponible | Componente separado de deteccion de actividad y turnos, no un modelo comparable de lenguaje |

No se dispone de datos de benchmarks comparativos con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; en pruebas con audio sintetico en aleman el modelo produjo respuestas no relacionadas y digitos erroneos.
- Contexto: el ejemplo limita prompt y respuesta a 1.024 tokens; no se documenta la longitud de contexto nativa del modelo base.
- Alucinacion: riesgo presente en tareas de reconocimiento (digitos, colores) y en audio fuera de dominio; las pruebas del autor son cualitativas y no miden calidad conversacional.
- Licencia: Fish Audio Community License 1.1 impone condiciones comerciales, restricciones de servicio alojado y restricciones de uso; hay que leerlas antes de desplegar. Se aplican terminos Apache 2.0 a componentes de terceros.
- Build no oficial: es una cuantizacion comunitaria de aktor-lab, no un lanzamiento de Fish Audio; el autor recomienda verificar `SHA256SUMS` tras la descarga.
- Dependencias de runtime: requiere un fork fijado de ExLlamaV3 y un adaptador de audio; un cargador generico de solo texto omite el codificador de audio.
- Funcionalidad incompleta: el ejemplo no ejecuta herramientas ni sintetiza voz; para un asistente hablante hay que anadir TTS y un detector de turnos externo.
- Memoria: el pico medido en PyTorch (16.690 MiB) excluye asignaciones fuera de PyTorch; entradas mas largas o modelos adicionales pueden agotar 32 GB.
- Fidelidad reducida: el acuerdo top-1 del 89,27% en dialogos con herramientas indica divergencias apreciables frente a los pesos originales en ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Fish-Realtime1-Mini-Thinker-EXL3-4.0bpw
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker/tree/ef956067ef3ec89fc59d9391719b5472854d8a59
- Variante 6.0 bpw: https://huggingface.co/aktor-lab/Fish-Realtime1-Mini-Thinker-EXL3-6.0bpw
- Detector de turnos Fish ATD: https://huggingface.co/fishaudio/realtime1-mini-atd
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Fork de ExLlamaV3 usado: https://github.com/MiaAI-Lab/exllamav3/tree/63b32f001d7b2cfed3b3e3aaf25f534ba53cc7ed
- Contribucion de vLLM-Omni para Fish: https://github.com/vllm-project/vllm-omni/pull/12270
