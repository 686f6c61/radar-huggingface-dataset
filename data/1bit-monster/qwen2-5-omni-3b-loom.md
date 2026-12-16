# 1bit-MONSTER/qwen2.5-omni-3b-loom

## Resumen

`1bit-MONSTER/qwen2.5-omni-3b-loom` es un paquete de despliegue para la plataforma AMD Loom (ecosistema `loom-serve` / `hrx-loom`) generado a partir del checkpoint GGUF sin modificar `Qwen2.5-Omni-3B-Q4_K_M.gguf` de `ggml-org/Qwen2.5-Omni-3B-GGUF`. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de empaquetado (programas `.loom` y una tarjeta `model.json`) que permite servir el modelo base Qwen2.5-Omni-3B de 3.000 millones de parámetros en GPUs AMD, concretamente en el APU Ryzen AI Max+ 395 "Strix Halo" con gráficos Radeon 8060S (gfx1151).

El interés práctico del paquete es el rendimiento medido frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina: mejoras de entre el 6 % y el 14 % en decodificación a contexto corto y medio, y del 33 % al 74 % en preprocesado de prompts de 1k a 32k tokens, con una agregación de 355,7 tok/s en cuatro flujos concurrentes frente a 258,7 tok/s de llama.cpp. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), 32.768 tokens de contexto por petición y hasta 4 peticiones concurrentes.

Conviene señalar que, aunque el modelo base Qwen2.5-Omni-3B es multimodal (imagen y audio), esta implementación de Loom no soporta entrada de imagen ni audio de entrada o salida: solo texto. La licencia es `qwen-research` (etiquetada como `other` en Hugging Face), lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen2.5-Omni-3B; el paquete es un artefacto de despliegue Loom sobre GGUF) |
| Parametros totales | 3B (segun el identificador del modelo base Qwen2.5-Omni-3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (campo `license: other` en Hugging Face) |
| Formato de pesos | GGUF (Qwen2.5-Omni-3B-Q4_K_M.gguf) empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no documenta arquitectura ni proceso de entrenamiento propios: hereda íntegramente el checkpoint GGUF de `ggml-org/Qwen2.5-Omni-3B-GGUF`, cuantizado en Q4_K_M. La model card describe el artefacto como generado con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo", y el repositorio incluye los programas `.loom` y la tarjeta `model.json` necesarios para que `loom-serve` ejecute el modelo con kernels generados para la GPU AMD.

La innovación técnica relevante no está en el modelo sino en el motor: Loom compila kernels específicos para gfx1151 y los sirve con espera activa de finalización en GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete no incluye cabeza MTP ni borrador para decodificación especulativa, de modo que esa función queda marcada como no aplicable. La comparativa de rendimiento se realizó sin ajuste fino de parámetros en ninguno de los dos motores.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por petición, con preprocesado eficiente de documentos largos (hasta 32k tokens medidos).
- Concurrencia de hasta 4 peticiones simultáneas con decodificación agregada.
- Límite de salida de 4.096 tokens por petición (valor `max_tokens` del preset).
- Tool calling / function calling: no aplicable en este paquete.
- Razonamiento / modo thinking y esfuerzo de razonamiento: no aplicable en este paquete.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni borrador para este modelo).
- Entrada de imagen: no soportada por Loom (el modelo base sí la tiene).
- Entrada y salida de audio: no soportada por Loom (el modelo base sí la tiene).
- Muestreo: no determinado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat de texto autoalojado en hardware AMD de consumo o estación de trabajo: el paquete se despliega con `loom-fetch` y `loom-serve` y expone un endpoint compatible con OpenAI, por lo que cualquier cliente que hable con la API de OpenAI puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de código.
- Procesamiento de documentos largos en local: el preprocesado de prompts de 16k tokens alcanza 2.886,1 tok/s frente a 1.662,2 tok/s de llama.cpp (+74 %), lo que lo hace adecuado para resumir o consultar documentos extensos en una máquina con GPU integrada.
- Asistentes conversacionales multiusuario de baja concurrencia: con 4 flujos concurrentes y 355,7 tok/s agregados, puede atender a varios usuarios simultáneos en un único APU Strix Halo sin GPU dedicada.
- Evaluación y prototipado de pipelines de IA generativa sobre ROCm: sirve como banco de pruebas para comparar motores de inferencia (Loom frente a llama.cpp ROCm) con el mismo GGUF y las mismas peticiones.
- Generación de texto en entornos con restricciones de memoria: la cuantización Q4_K_M de un modelo de 3B permite ejecutarlo en memoria unificada de un APU, sin necesidad de VRAM dedicada de gran capacidad.
- Backend de texto para aplicaciones que no requieren multimodalidad: si la aplicación solo necesita texto, este paquete evita la sobrecarga de los proyectores de imagen y audio del modelo Omni original.
- Inferencia de baja latencia en contexto corto: 97,3 tok/s en decodificación con prompt corto (+6 % sobre llama.cpp) es suficiente para respuestas interactivas en tiempo real.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S Graphics (gfx1151), Puppy 26.04, comparando Loom con llama.cpp ROCm sobre el mismo GGUF y las mismas peticiones. Valores en tokens por segundo (mediana de 1 sesión):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decodificacion, prompt corto | 91,4 | 97,3 | +6 % | 118,5 | 82 % |
| Decodificacion, contexto 2k | 76,6 | 87,5 | +14 % | 114,1 | 77 % |
| Decodificacion, contexto 32k | 58,4 | 54,5 | -7 % | 73,5 | 74 % |
| Prefill, documento 1k | 2.636,4 | 3.514,4 | +33 % | 7.688,9 | 46 % |
| Prefill, documento 2k | 2.266,2 | 3.726,9 | +64 % | 7.494,9 | 50 % |
| Prefill, documento 8k | 2.126,6 | 3.421,9 | +61 % | 6.509,4 | 53 % |
| Prefill, documento 16k | 1.662,2 | 2.886,1 | +74 % | 5.538,4 | 52 % |
| Prefill, documento 32k | 1.249,3 | 1.860,6 | +49 % | 4.265,8 | 44 % |
| 4 flujos, decodificacion agregada | 258,7 | 355,7 | +37 % | 465,8 | 76 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas metodológicas de la model card: el roofline se calcula para 228 GB/s y 44 TFLOP/s sostenidos a 85 W; la carga de la máquina era de 2,96 al inicio y 4,23 al final de la sesión sobre 32 núcleos, por lo que los valores son un suelo y no una medición en máquina silenciosa; los argumentos del servidor llama.cpp ROCm no se registraron. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no se indica cifra explícita en la información proporcionada; el checkpoint es Q4_K_M de un modelo de 3B, ejecutado en memoria unificada del APU Ryzen AI Max+ 395 con Radeon 8060S.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S Graphics (gfx1151), con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W como referencias del roofline.
- GPU recomendadas: el paquete está etiquetado para `strix-halo`; no se documentan otras GPU compatibles.
- Cabida en GPU de consumo: sí, en el APU Strix Halo con memoria unificada; no hay datos para GPU NVIDIA o AMD discretas.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para materializar el paquete y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. El paquete está pensado para Loom; la comparativa usa llama.cpp ROCm como referencia, pero no se documenta un flujo de despliegue con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput estimados: decodificación de 97,3 tok/s con prompt corto y 54,5 tok/s a 32k de contexto; prefill de 3.514,4 tok/s para 1k y 1.860,6 tok/s para 32k; 355,7 tok/s agregados con 4 flujos concurrentes. El límite máximo de salida es de 4.096 tokens por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen2.5-omni-3b-loom | 3B (Q4_K_M) | 32.768 tokens | 97,3 tok/s decodificacion corta; 3.514,4 tok/s prefill 1k (Strix Halo) | qwen-research | Paquete Loom en Hugging Face (83 descargas) |
| ggml-org/Qwen2.5-Omni-3B-GGUF | 3B (GGUF) | No disponible | 91,4 tok/s decodificacion corta; 2.636,4 tok/s prefill 1k (llama.cpp ROCm) | No disponible | GGUF en Hugging Face |
| Qwen2.5-Omni-3B (modelo original) | 3B | No disponible | No disponible | qwen-research | Modelo base multimodal (imagen y audio) |

La comparativa directa más fiable es contra el mismo GGUF servido con llama.cpp ROCm, que es la referencia usada en la model card. Frente al modelo Qwen2.5-Omni-3B original, la diferencia clave es funcional: el original soporta imagen y audio, mientras que este paquete Loom solo sirve texto. No se dispone de datos de otros modelos de 3B comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial; hay que revisar los términos antes de desplegar en producción.
- Sin soporte multimodal en este paquete: aunque el modelo base Qwen2.5-Omni-3B acepta imagen y audio, Loom no los soporta, por lo que no debe usarse para tareas de visión ni de audio.
- Sin tool calling, sin modo thinking y sin decodificación especulativa: no es adecuado para agentes que requieran llamadas a funciones ni para pipelines que dependan de razonamiento explícito.
- Rendimiento inferior a llama.cpp en decodificación a 32k de contexto (-7 %): en escenarios de contexto muy largo la ventaja de Loom desaparece.
- Evidencia de corrección incompleta: las puertas `kernel_tests`, `golden`, `compare` y `consistency` figuran como "sin evidencia" (no se han ejecutado o no se han publicado resultados), por lo que no hay garantía documentada de que la salida coincida token a token con la referencia de llama.cpp ni de que las peticiones concurrentes produzcan la misma salida que las aisladas.
- Mediciones realizadas con carga de máquina no despreciable (load average 2,96 a 4,23 sobre 32 núcleos) y mediana de una sola sesión: los números deben tomarse como suelo y no como rendimiento en máquina dedicada.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad exacta de la comparativa.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- El paquete está orientado a `strix-halo` (gfx1151); no hay evidencia de funcionamiento en otras GPU.
- El muestreo figura como "no determinado", lo que deja sin documentar el comportamiento de los parámetros de generación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-3b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-3B-GGUF
- Motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
