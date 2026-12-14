# kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF es una cuantización en 4 bits con formato ROCmFP4 del modelo Qwen4-35B-A3B-Cyber, publicada por el usuario kingjones777 para máquinas AMD "Strix Halo" (Ryzen AI Max+ 395, arquitectura gfx1151). El modelo base es una edición Cyber de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, que incorpora capacidades de visión, tool calling y un borrador MTP (multi-token prediction) para decodificación especulativa.

La particularidad de esta build es que no es una recuantización del modelo Cyber, sino una reconstrucción completa en precisión nativa (BF16) a partir del LoRA de rango 2 publicado por el editor original, aplicando la edición sobre 84 de los 1.466 tensores del modelo y cuantizando después con la misma receta e importance matrix que la build regular de Qwen4-35B-A3B. Está optimizada para inferencia con Super Roc 0.25.0 sobre memoria unificada de 128 GiB, con un rendimiento medido de 3.401,9 tok/s en prefill y 111,6 tok/s en generación sobre un prompt de 3.231 tokens.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con visión y tool calling en hardware AMD de consumo profesional (Ryzen AI Max+ 395), con una edición Cyber que reduce los rechazos en prompts de seguridad técnica legítima, algo útil para equipos de seguridad que trabajan en evaluaciones autorizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con módulo MTP (multi-token prediction) y proyector de visión |
| Parámetros totales | 35B (según nombre del modelo; no verificado) |
| Parámetros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ROCmFP4 Q4_0 (modelo principal), Q8_0 (overlay de expertos compartidos, router y gate), BF16 (proyector de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, al que se le añade un módulo MTP (multi-token prediction) que actúa como borrador para decodificación especulativa, y un proyector de visión que habilita la entrada de imágenes (pipeline image-text-to-text). La edición Cyber consiste en un LoRA de rango 2 (74 MB) aplicado sobre 84 de los 1.466 tensores BF16 del modelo, sin tocar los tensores de la capa MTP ni los embeddings de tokens.

Esta build concreta se reconstruyó en precisión completa aplicando la operación W' = W + 1,0 · (B @ A) en FP32 sobre los tensores editados y redondeando a BF16, verificando después contra la referencia Q8_0 del editor original que los valores reconstruidos quedan dentro del ruido de cuantización esperado. Posteriormente se cuantizó con la receta ROCmFP4 e importance matrix del proyecto Super Roc, generando un archivo principal de 34,51 GB, un overlay Q8_0 de 0,16 GB para expertos compartidos y router, y un proyector de visión BF16 de 0,90 GB. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Procesamiento de imágenes (image-text-to-text) mediante el proyector de visión BF16 incluido como archivo separado.
- Tool calling y function calling (etiqueta `tool-calling` en los metadatos).
- Soporte para agentes y razonamiento multi-paso.
- Decodificación especulativa mediante el módulo MTP, con tasas de aceptación de borradores del 73,0 % al 75,2 % en peticiones generales y del 90,9 % en peticiones largas.
- Edición Cyber: comportamiento de rechazo reducido intencionadamente ante prompts de seguridad técnica y ciberseguridad ofensiva, pensado para evaluaciones autorizadas y reproducción de exploits en laboratorio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de seguridad autorizada: el modelo puede reproducir y analizar vulnerabilidades en entornos de laboratorio sin rechazos espurios, gracias a la edición Cyber que reduce las negativas ante prompts técnicos de seguridad.
- Ingeniería de detección: generación y refinado de reglas de detección (Sigma, YARA, Suricata) a partir de descripciones de amenazas, con soporte de tool calling para integrarse en pipelines de SIEM.
- Análisis de capturas y documentación técnica con visión: el proyector de visión permite pasar diagramas de red, capturas de pantalla de consolas o informes escaneados como entrada junto con texto.
- Asistente de desarrollo con tool calling: integración en flujos de CI/CD para revisión de código, generación de parches y consulta de APIs mediante function calling.
- Simulaciones de laboratorio multi-paso: el módulo MTP y la ventana de contexto permiten mantener conversaciones largas con razonamiento encadenado en escenarios de pentesting controlado.
- Despliegue local en estaciones de trabajo AMD: al caber en los 128 GiB de memoria unificada de un Ryzen AI Max+ 395, permite ejecutar un MoE de 35B con visión sin GPU dedicada, con 111 tok/s de generación.
- Atención al cliente o asistencia técnica interna: conversaciones multi-turno con contexto largo y capacidad de invocar herramientas para consultar sistemas internos (requiere añadir capas de moderación propias).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia sobre un Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada) con Super Roc 0.25.0, prompt de 3.231 tokens, temperatura 0 y caché fría (media de 2 rondas):

| Configuración | Prefill (tok/s) | Generación (tok/s) |
|---|---:|---:|
| Este archivo + overlay + MTP drafter | 3.401,9 | 111,6–111,7 |
| Qwen4 ROCmFP4 regular + overlay + MTP drafter | 3.398,5 | 106,1 |

Tasa de aceptación de borradores MTP: 75,2 % / 73,0 % en este archivo (76,1 % / 75,0 % en el regular); 90,9 % en la petición larga (88,1 % en el regular).

## Requisitos de hardware

- VRAM/memoria estimada: el archivo principal ocupa 34,51 GB; con overlay (0,16 GB) y proyector de visión (0,90 GB) el total ronda los 35,6 GB, más el espacio de contexto y buffers de inferencia. En memoria unificada de 128 GiB (Ryzen AI Max+ 395) se ejecuta con holgura.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo declarado. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs con al menos 40-48 GB de VRAM o en sistemas con memoria unificada grande; no cabe en RTX 4090 (24 GB) sin descargar capas a RAM.
- Opciones de despliegue: Super Roc 0.25.0 (motor de referencia usado en las mediciones). No se indica compatibilidad con llama.cpp, vLLM, Ollama o TGI; el formato ROCmFP4 es específico de este ecosistema.
- Latencia y throughput: 3.401,9 tok/s en prefill y 111,6–111,7 tok/s en generación con MTP drafter sobre el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber ROCmFP4 (este) | 35B totales / 3B activos | No disponible | 3.401,9 tok/s prefill; 111,6 tok/s gen (Ryzen AI Max+ 395) | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B ROCmFP4 regular | 35B totales / 3B activos | No disponible | 3.398,5 tok/s prefill; 106,1 tok/s gen (mismo hardware) | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B-Cyber (Q8_0 de referencia del editor) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoría (por ejemplo, otros MoE de ~35B con visión). La única comparación cuantitativa disponible es de velocidad de inferencia frente a la build regular del mismo modelo.

## Limitaciones y advertencias

- La edición Cyber reduce intencionadamente los rechazos ante prompts de ciberseguridad ofensiva y seguridad técnica; no añade guardrails. No debe desplegarse sin filtrado a usuarios finales no confiables.
- No se han medido benchmarks de rechazo ni de prompts dañinos sobre este archivo; la equivalencia con el modelo del editor solo se demuestra mediante la verificación de reconstrucción y la perplejidad en texto neutro.
- Riesgo de alucinación: no disponible (no se han publicado evaluaciones).
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; el uso debe cumplir la ley aplicable y el usuario asume toda la responsabilidad sobre el uso y las salidas.
- El formato ROCmFP4 y el motor Super Roc son específicos del ecosistema AMD Strix Halo; la portabilidad a otros motores de inferencia no está documentada.
- El recuento de parámetros (35B/3B) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- El proyector de visión (mmproj) es el oficial BF16 sin modificar y no forma parte de la edición Cyber.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF de referencia del editor: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
