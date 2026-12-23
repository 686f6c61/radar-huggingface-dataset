# CrowBe/Muse-Glimmer-1.5-30B-pi-GGUF

## Resumen

CrowBe/Muse-Glimmer-1.5-30B-pi-GGUF es un adaptador LoRA en formato GGUF (F16) para el modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario CrowBe. No es un modelo completo, sino un adaptador específico de harness ("harness-adapter") afinado para el agente de programación Pi Coding Agent ("pi"), con SFT response-only y una política de razonamiento "dual" (razonamiento conciso en modo "high" emparejado con tool calling directo en modo "low") orientada a reducir la fricción en las llamadas a herramientas y el consumo de tokens en hardware local Apple Silicon.

El modelo base Muse-Glimmer-1.5-30B es un modelo denso de 29,6B parámetros totales (27,8B de texto denso activo más ~1,8B de un ViT-G/14 de visión) con capacidad multimodal de visión y vídeo. El adaptador se distribuye como LoRA GGUF independiente que se apila sobre el GGUF QAD oficial de Meta mediante `--lora-scaled` en llama.cpp, lo que permite conservar la rejilla INT4 entrenada por Meta, el encoder `mmproj` y la decodificación especulativa DFlash-2.

Su relevancia radica en que demuestra un flujo de trabajo de afinado de bajo coste (QLoRA con TRL y PEFT) para especializar un modelo de 30B en tareas de orquestación de herramientas y codificación agéntica, con métricas de mejora publicadas sobre el base (t_eval EN de 82,81% a 85,53% con escala 0,6). La licencia es Apache-2.0 y el repositorio ocupa 0,2 GB (solo el adaptador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base denso transformer multimodal (LM denso + ViT-G/14 de visión); el adaptador es un LoRA PEFT sobre el LM |
| Parametros totales | 29,6B en el base (27,8B de texto denso + ~1,8B de ViT-G/14 de visión); tamano del adaptador LoRA no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de despliegue documentada (`-c 65536`) |
| Tipos de cuantizacion | Adaptador en F16 (GGUF); el base oficial se usa en INT4-Q4_K (QAD) |
| Idiomas soportados | No disponible en la model card; las evaluaciones cubren ingles (`overall_en`) y chino (`overall_zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA F16 independiente); repositorio hermano con safetensors (`CrowBe/Muse-Glimmer-1.5-30B-pi-lora`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre meta-models/Muse-Glimmer-1.5-30B, un modelo denso de ~29,6B parámetros que combina un LM de texto denso de 27,8B con un encoder de visión ViT-G/14 de ~1,8B, lo que le da capacidad multimodal de imagen y vídeo. El adaptador en sí es un LoRA PEFT entrenado con TRL y QLoRA, con SFT response-only (solo se supervisan las respuestas) y una política de razonamiento "dual": razonamiento conciso para el modo "high" y tool calling directo emparejado para el modo "low". Durante el entrenamiento los pesos de visión permanecieron congelados.

El adaptador se distribuye como LoRA GGUF independiente que se apila sobre el GGUF QAD INT4-Q4_K oficial de Meta con `--lora-scaled`, lo que preserva la rejilla de cuantización entrenada por Meta, el `mmproj` de visión/vídeo y la decodificación especulativa DFlash-2 (drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`). El entrenamiento se realizó exclusivamente sobre trazas del agente de programación Pi, sin datos de replay de API de HuggingFace/TorchHub/TFHub, lo que explica la caída observada en memorización de API en 0-shot (ver benchmarks). El número de tokens de entrenamiento y la composición detallada del dataset no están disponibles.

## Capacidades

- Generación de texto conversacional y razonamiento en modo "thinking" (etiquetas think), con política de razonamiento dual (concisa en "high", directa en "low").
- Tool calling y function calling, con orquestación multi-paso de herramientas optimizada mediante el afinado.
- Codificación agéntica: el adaptador está especializado en el flujo del Pi Coding Agent, con trazas de razonamiento más cortas para reducir el consumo de tokens.
- Razonamiento multi-paso y uso de agentes, con mejora medida en tareas de `t_eval` (21/25 resueltas con escala 0,6 frente a 19/25 del base).
- Capacidad multimodal de visión y vídeo heredada del base (encoder ViT-G/14 vía `mmproj`), aunque los pesos de visión no se ajustaron.
- Multilingüe: evaluado en inglés y chino, con mejora notable en chino (de 71,06% a 79,93% en `overall_zh` con escala 0,6).
- Decodificación especulativa DFlash-2 opcional para acelerar la inferencia en local.

## Casos de uso

- Orquestación de herramientas en agentes locales: el adaptador está afinado para el Pi Coding Agent y reduce la longitud de las trazas de razonamiento entre un 16% y un 26% con escala 0,6, lo que abarata el coste por tarea en entornos de agente con muchas llamadas a herramientas.
- Asistente de programación en estación de trabajo Apple Silicon: con el base en INT4-Q4_K y el LoRA en F16 sobre `llama-server` con Metal, cabe en 64 GB de RAM unificada (Mac Studio M1 Max) y ofrece tool calling con contexto de 65.536 tokens.
- Automatización de tareas de codificación en pipelines: el soporte de tool calling y la política "dual" permiten integrar el modelo como backend de un agente que ejecuta comandos, edita ficheros y consulta APIs en flujos de CI/CD.
- Evaluación y ajuste de escalas de LoRA: el repositorio documenta dos escalas (`0.6` y `1.0`) con compromisos medidos (precisión frente a concisión), útil para equipos que quieran calibrar el equilibrio entre calidad y consumo de tokens.
- Atención al cliente o asistencia técnica multi-turno: la ventana de 65.536 tokens y la capacidad conversacional del base permiten gestionar conversaciones largas con historial extenso, aunque el adaptador está orientado a codificación.
- Análisis de imágenes o vídeo en flujos de documentación técnica: la capacidad de visión heredada del base (vía `mmproj`) permite describir capturas, diagramas o vídeos de demo dentro de un agente de desarrollo.
- Inferencia local con cuantización agresiva: el uso del GGUF QAD INT4-Q4_K de Meta con el LoRA apilado permite desplegar un modelo de ~30B en hardware de consumo de gama alta con memoria unificada, sin reentrenar ni recuantizar.

## Benchmarks y rendimiento

Evaluados localmente con `llama-server` (Metal + DFlash-2 + mmproj, base `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`), `--thinking --max-output-tokens 8192 --eval-limit 25`, en Apple Mac Studio (M1 Max, 64 GB de RAM unificada).

| Benchmark | Metrica | Base | Adaptado (escala 0,6) | Adaptado (escala 1,0) |
|---|---|---|---|---|
| `eval:t_eval` | `overall_en` | 82,81% | 85,53% (+2,72) | 72,36% (-10,45) (1 error) |
| `eval:t_eval` | `overall_zh` | 71,06% | 79,93% (+8,87) | 79,77% (+8,71) |
| `eval:t_eval` | `tasks_solved` | 19/25 | 21/25 | 18/25 |
| `eval:t_eval` | `avg_reasoning_chars` | 3.568 caracteres | 2.644 (-25,9%) | 1.765 (-50,5%) |
| `eval:golden_set` | `passed / evaluated` | 11/13 (2 fallos), 2 TO | 10/12 (2 fallos), 3 TO | 13/13 (0 fallos), 2 TO |
| `eval:gorilla_apibench` | `0_shot_accuracy (solved)` | 66,67% (16/25) | 33,33% (-33,34; 13/25) | 50,00% (-16,67; 15/25) |
| `eval:gorilla_apibench` | `avg_reasoning_chars` | 11.075 caracteres | 9.302 (-16,0%) | 7.338 (-33,7%) |

Notas del autor: la escala recomendada por defecto es 0,6 para mejor orquestación multi-paso de herramientas; la escala 1,0 maximiza la concisión (13/13 en Golden Set). La caída en `gorilla_apibench` 0-shot se atribuye a que el entrenamiento solo usó trazas del agente Pi, sin datos de replay de API generales. El `golden_set` excluye 1 tarea de audio N/A y los timeouts del servidor del denominador de aprobados/fallados.

## Requisitos de hardware

- VRAM/RAM: el autor ejecuta el base INT4-Q4_K más el LoRA F16 en un Apple Mac Studio M1 Max con 64 GB de RAM unificada. El tamaño exacto de los pesos del base no se detalla en la información disponible; el repositorio del adaptador ocupa 0,2 GB.
- GPU recomendadas: el despliegue documentado es en Apple Silicon (Metal). Para GPU NVIDIA/AMD no se han documentado configuraciones concretas en la información disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible; el despliegue validado es en memoria unificada de 64 GB.
- Opciones de despliegue: `llama-server` (llama.cpp) con `--lora-scaled`, `-c 65536`, `-ngl 999 -fa on --jinja`, temperatura 1,0, top-p 0,95, top-k 64. El autor menciona también vLLM como opción de servicio en los badges, aunque el procedimiento detallado documentado es para llama.cpp.
- Aceleración opcional: decodificación especulativa DFlash-2 con drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` (`-md`), y encoder de visión/vídeo con `--mmproj mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas con modelos externos en la información proporcionada. La única comparación disponible es frente al propio modelo base:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,6B totales (27,8B texto + ~1,8B visión) | 65.536 tokens (config. documentada) | Apache-2.0 | GGUF QAD INT4-Q4_K, safetensors | Referencia de comparación en todos los benchmarks del adaptador |
| CrowBe/Muse-Glimmer-1.5-30B-pi-GGUF (este) | Adaptador LoRA sobre el base | 65.536 tokens (heredado) | Apache-2.0 | GGUF LoRA F16 | Mejora t_eval EN/ZH y reduce trazas de razonamiento; cae en gorilla_apibench 0-shot |

Alternativas de la misma categoría (modelos densos de ~30B con tool calling): no disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo se ha entrenado con trazas del Pi Coding Agent: la memorización de API en 0-shot cae de 66,67% a 33,33% (escala 0,6) y 50,00% (escala 1,0) en `gorilla_apibench`, por lo que no es adecuado para tareas generales de uso de API fuera del dominio de codificación.
- Con escala 1,0 se observa una caída en `overall_en` de `t_eval` (72,36%, con 1 error de endpoint en `rru_json`); la escala 0,6 es la recomendada por el autor.
- Riesgo de alucinación: no se han publicado tasas específicas; al ser un modelo de 30B cuantizado en INT4, cabe esperar errores en tareas factuales, aunque no hay datos en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas: solo se han evaluado inglés y chino; el comportamiento en castellano no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base meta-models/Muse-Glimmer-1.5-30B, cuya licencia también es Apache-2.0 según los metadatos; conviene verificar los términos del base antes de producción.
- Dependencia de la versión de llama.cpp: requiere una build mainline con soporte para Muse Glimmer, y puede necesitar `--chat-template-file chat_template.jinja` si la plantilla Jinja embebida no se detecta automáticamente.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Los pesos de visión permanecieron congelados durante el entrenamiento: las capacidades multimodales no se han ajustado al dominio del agente.

## Enlaces

- Repositorio GGUF del adaptador: https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-GGUF
- Repositorio LoRA en safetensors: https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
