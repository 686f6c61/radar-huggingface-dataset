# abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw

## Resumen
Gemma-4-31B-it-Heretic-FITQ2-3.0bpw es una cuantización a 3,0 bits por peso (bpw) del modelo Gemma 4 31B de Google, previamente editado mediante una ablación direccional de rechazos ("Heretic") por el autor pitcany. El checkpoint lo distribuye abliter8-ai y sirve como padre canónico del que se derivan los "engine packs" de esta familia de cuantizaciones.

El modelo mantiene la arquitectura multimodal de Gemma 4 (entrada de texto e imagen), un tamaño de 31,27 mil millones de parámetros y una ventana de contexto de 262.144 tokens. La cuantización FITQ 2.0 reduce los pesos a 3,0 bpw mediante asignación Trellis sobre 410 matrices de texto, lo que comprime el repositorio hasta 13,06 GiB y permite ejecutarlo en configuraciones de doble GPU de 16 GB con ExLlamaV3.

Es relevante ahora porque demuestra que un modelo de 31B con contexto de más de 260K tokens puede desplegarse en hardware de consumo relativamente asequible (dos RTX 5070 Ti/5060 Ti de 16 GB) con una penalización de perplejidad medida (PPL 65,7550 frente a 60,2356 en BF16), manteniendo un 87,5 % de aciertos en la batería de evaluación de 4K y un 5,0 % de rechazos según juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, entrada de texto e imagen; detalles de capas y atención no disponibles) |
| Parametros totales | 31,27 mil millones (modelo base); 6.976.634.092 en los tensores cuantizados del repositorio |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,0 bpw (códigos q3k2p5: 213, q4k6: 192, q2k3p5: 80 sobre 410 matrices de texto); formato EXL3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4: ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (shards EXL3); requiere la librería exllamav3 |

## Arquitectura y entrenamiento
El modelo base es Gemma 4 31B de Google, un modelo multimodal con 31,27 mil millones de parámetros que acepta texto e imagen como entrada y dispone de una ventana de contexto de 262.144 tokens. Sobre este checkpoint se aplicó por parte de pitcany una edición de rechazos "Heretic" mediante ablación direccional, es decir, una edición de pesos orientada a reducir la tasa de negativas a peticiones, sin reentrenar el modelo completo. El resultado intermedio es `pitcany/gemma-4-31B-it-heretic`, del que esta ficha es una derivación cuantizada.

La cuantización empleada es FITQ 2.0 con asignación Trellis: 3,0 bpw distribuidos sobre 410 matrices de texto, con códigos mixtos q3k2p5, q4k6 y q2k3p5. La penalización medida es de PPL 65,7550 frente a una referencia BF16 de 60,2356, con KLD media de 0,3694, mediana de 0,0577 y p90 de 0,7598. No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens vistos, el uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales más allá de la cuantización y la edición de rechazos descrita.

## Capacidades
- Generación de texto y razonamiento en conversaciones de múltiples turnos con ventanas de contexto de hasta 262.144 tokens.
- Comprensión de imágenes como entrada junto con texto (pipeline image-text-to-text), lo que permite tareas visuales y de conversación multimodal.
- Capacidades de código y matemáticas evidenciadas en las evaluaciones del propio autor: LiveCodeBench 9/10, MATH 9/10 y MMLU 10/10 en la batería de 4K.
- Seguimiento de instrucciones con un resultado de 7/10 en la evaluación IFEval reportada.
- Modo conversacional orientado a asistencia ("it"), con edición de rechazos que reduce la tasa de negativas al 5,0 % según juez LLM.
- No se documenta de forma explícita soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso
- Asistencia conversacional de contexto largo: el modelo puede mantener diálogos de múltiples turnos con hasta 262.144 tokens de historia, útil en tareas de soporte técnico o análisis documental extenso donde el contexto completo debe permanecer accesible.
- Análisis de documentos con imágenes: al aceptar imagen y texto, resulta adecuado para revisar capturas, diagramas o páginas escaneadas junto con preguntas de texto en un flujo único.
- Generación de código asistida: el resultado de 9/10 en LiveCodeBench sugiere utilidad en asistencia a programación; su integración en pipelines requiere orquestación externa porque no se documenta tool calling nativo.
- Resolución de problemas matemáticos: el 9/10 en MATH respalda su uso en tutoría o en tareas de razonamiento numérico paso a paso, sin necesidad de modelos auxiliares.
- Despliegue en laboratorios con hardware limitado: con 13,06 GiB de pesos y ejecución verificada en dos RTX de 16 GB (5070 Ti + 5060 Ti), es viable en entornos de investigación con dos GPU consumer y Linux x86_64.
- Experimentación en investigación sobre alineación y censura: la edición Heretic permite estudiar el comportamiento de modelos con rechazos reducidos (5,0 % frente a referencia) en entornos controlados de evaluación con juez LLM.
- Evaluación comparativa de cuantizaciones: al ser el checkpoint padre canónico de la familia FITQ 2.0, sirve como referencia para medir el impacto de distintas distribuciones de bits sobre la misma base.

## Benchmarks y rendimiento
Los datos disponibles proceden de las mediciones del autor sobre la batería de 4K y la evaluación de rechazos; no son benchmarks públicos estándar comparables directamente con otros modelos.

| Metrica | Resultado |
|---|---|
| Bateria 4K (aciertos) | 87,5 % (35/40) |
| LiveCodeBench | 9/10 |
| MATH | 9/10 |
| MMLU | 10/10 |
| IFEval | 7/10 |
| Tasa de rechazo (juez LLM, n=40+40) | 5,0 % harmful / 0,0 % over-refusal |
| Perplejidad (PPL) | 65,7550 frente a 60,2356 de referencia BF16 |
| KLD media / mediana / p90 | 0,3694 / 0,0577 / 0,7598 |
| Throughput Dual-16G ExL3 CUDA | 23,9 / 35,1 tok/s (B=1); 34,6 / 35,1 tok/s (B=4) |
| Throughput en una sola RTX 16 GB (variante BASALT) | 78,6 / 119,3 tok/s |

## Requisitos de hardware
- VRAM estimada: 13,06 GiB de pesos más caché de contexto y buffers del motor; pico registrado de 15,14 GB en una RTX PRO 6000 Blackwell Max-Q.
- GPU verificadas en las pruebas del autor: dos RTX 5070 Ti/5060 Ti de 16 GB (32 GB combinados) y una RTX PRO 6000 Blackwell Max-Q de 48 GB GDDR7.
- Cabe en GPU consumer si se dispone de dos tarjetas de 16 GB; para una única GPU de 16 GB el autor recomienda la variante `3.0bpw-BASALT`.
- Motor de despliegue: ExLlamaV3 con kernels CUDA (`exllamav3-native-fitq2-cuda` y `exllamav3-b12x-fitq2-cuda-opt2`); compatibilidad declarada con ExLlamaV3 CUDA, constructores nativos y runtimes Apple Metal/NAX.
- Rendimiento registrado: 23,85/35,07 tok/s con B=1 y 34,60/35,13 tok/s con B=4 en el par de RTX de 16 GB; kernel de la 5070 Ti a 1.283,0 GB/s sin spills.
- No se dispone de datos de latencia para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Heretic-FITQ2-3.0bpw | 31,27B | 262.144 | FITQ 2.0 3,0 bpw (13,06 GiB) | Apache 2.0 | Hugging Face, ExLlamaV3 |
| pitcany/gemma-4-31B-it-heretic | 31,27B | 262.144 | Peso completo (no cuantizado) | No disponible | Hugging Face |
| abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT | 31,27B | 262.144 | FITQ 2.0 3,0 bpw variante BASALT (78,6/119,3 tok/s en 16 GB) | Apache 2.0 | Hugging Face |
| Gemma 4 31B de Google (base) | 31,27B | 262.144 | BF16 original | Licencia Gemma 4 | No disponible en el repositorio |

## Limitaciones y advertencias
- La edición Heretic reduce los rechazos de forma intencionada (5,0 % según juez LLM); su uso en producción puede implicar respuestas que un modelo alineado estándar rechazaría, lo que exige filtros y políticas propias.
- La cuantización a 3,0 bpw introduce una degradación medible: PPL 65,7550 frente a 60,2356 y KLD mediana de 0,0577 con cola p90 de 0,7598, por lo que tareas sensibles a precisión pueden verse afectadas.
- La licencia declarada es Apache 2.0, pero la model card enlaza a la licencia de Gemma 4; conviene revisar ambos textos antes de uso comercial.
- No hay datos sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del checkpoint.
- Los benchmarks disponibles son internos del autor (batería de 4K y juez LLM) y no son directamente comparables con MMLU, HumanEval o GSM8K estándar.
- El modelo solo se ha probado en Linux x86_64 con ExLlamaV3; el hardware no listado en la matriz se declara no probado, no necesariamente incompatible.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico, por lo que su uso en pipelines de agentes requeriría verificación previa.
- Los pesos están en formato EXL3 y dependen de la librería exllamav3; no son directamente utilizables en otros runtimes sin conversión.

## Enlaces
- Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw
- Modelo base: https://huggingface.co/pitcany/gemma-4-31B-it-heretic
- Colección FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Variante BASALT: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
