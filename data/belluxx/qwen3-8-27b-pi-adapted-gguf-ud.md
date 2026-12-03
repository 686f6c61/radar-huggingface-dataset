# Belluxx/Qwen3.8-27B-pi-adapted-GGUF-UD

## Resumen

Belluxx/Qwen3.8-27B-pi-adapted-GGUF-UD es una colección de cuantizaciones GGUF del modelo harness-hub/Qwen3.8-27B-pi-adapted, un fine-tune de Qwen3.8-27B adaptado específicamente para el agente de programación pi (earendil-works/pi). El adaptador LoRA está fusionado en los pesos base, de modo que cada fichero GGUF se carga como un modelo estándar en llama.cpp y herramientas compatibles. El modelo cuenta con 27.320.697.856 parámetros totales y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto).

La relevancia de esta publicación es la metodología de cuantización: el autor aplica las recetas por tensor e imatrix de Unsloth Dynamic 3.1, pero en los tensores modificados por el adaptador emplea compensación de error GPTQ calibrada sobre sesiones reales de pi (75%) y texto general (25%). El resultado son ficheros que preservan mejor el comportamiento del adaptador que las cuantizaciones convencionales, con métricas publicadas de acuerdo de token superior y divergencia KL inferior frente a cuantizaciones comparables.

El repositorio incluye siete ficheros cuantizados desde Q8_0 (29 GB) hasta UD-Q3_K_XL (13,1 GB), con evaluaciones sobre 24 sesiones reales de pi y 144.000 tokens generados. La licencia es Apache-2.0, heredada del modelo base, el adaptador y los GGUF de Unsloth.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; el autor no detalla la arquitectura interna) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de arranque (`-c 65536`); no se especifica el máximo del modelo base |
| Tipos de cuantización | Q8_0, UD-Q6_K, UD-Q5_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-IQ4_XS, UD-Q3_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj-F16.gguf separado para visión |
| Tamaño del repositorio | 162,8 GB |
| Fecha de creación / actualización | 26-11-2026 / 02-12-2026 |
| Descargas / likes | 9.318 / 2 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, sobre el que se aplicó un fine-tune LoRA para el agente de programación pi; el adaptador se fusionó en los pesos en FP32 antes de cuantizar. La model card no describe la arquitectura interna (transformer denso o híbrido), la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF/DPO. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen además de texto, servidas mediante el proyector mmproj-F16.gguf de unsloth/Qwen3.8-27B-GGUF.

La innovación técnica destacable está en el proceso de cuantización: (1) fusión del LoRA en FP32; (2) uso exacto de las recetas por tensor e imatrix de Unsloth Dynamic 3.1 para cada fichero; (3) empalme de los tensores no modificados por el adaptador desde los pesos oficiales de Unsloth; y (4) cuantización con compensación de error GPTQ (arXiv:2210.17323) de los tensores modificados por el adaptador, calibrada sobre sesiones de pi fuera del conjunto de evaluación (75%) y texto general (25%). El autor advierte explícitamente que no es una cuantización Unsloth completa: Unsloth aplica un paso de optimización adicional no público, por lo que los tensores modificados por el adaptador no replican su método exacto ni sus datos de calibración.

## Capacidades

- Generación de texto conversacional en formato multi-turno (tag `conversational`).
- Entrada multimodal imagen-texto (pipeline image-text-to-text; requiere mmproj-F16.gguf).
- Comportamiento adaptado al agente de programación pi: el adaptador modifica la elección del token más probable en el 2,7% de los tokens según la evaluación del autor.
- Soporte de decodificación especulativa con draft MTP (`--spec-type draft-mtp` en llama.cpp).
- Compatible con endpoints (`endpoints_compatible`) para despliegue como servicio.
- Capacidades de tool calling, function calling y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agente de programación pi en local: el modelo está fine-tuneado para este harness concreto, por lo que desplegarlo con llama-server y el fichero UD-Q6_K permite ejecutar sesiones de codificación agéntica en hardware propio sin depender de APIs externas.
- Asistencia de codificación en estaciones de trabajo con GPU de consumo: el fichero UD-Q4_K_XL (17,7 GB) o UD-IQ4_XS (14,4 GB) cabe en GPUs de 24 GB o 16 GB respectivamente, manteniendo un 98,5% y 97,6% de acuerdo de token con el modelo fine-tuneado.
- Evaluación de cuantizaciones para producción: las métricas publicadas (acuerdo de token, divergencia KL, preservación de la elección del adaptador) permiten elegir el fichero según el compromiso tamaño-fidelidad; por ejemplo, UD-Q6_K preserva el 86,9% de las elecciones del adaptador con 22 GB.
- Pipelines con entrada de imagen: al cargar mmproj-F16.gguf, el modelo puede procesar capturas de pantalla, diagramas o documentación visual dentro de flujos de asistencia técnica o revisión de código.
- Despliegue en servidores con contexto largo: el ejemplo oficial arranca con 65.536 tokens de contexto, adecuado para sesiones de agente que acumulan historial extenso de ficheros y conversación.
- Integración en herramientas compatibles con endpoints: al estar marcado como `endpoints_compatible`, puede servirse detrás de una API compatible con OpenAI y conectarse a clientes de agentes existentes.
- Comparación de recetas de cuantización: los datos publicados frente a netprojects/Qwen3.8-27B-pi-adapted-GGUF permiten auditar el impacto de la compensación GPTQ en tensores modificados por LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización sobre 24 sesiones reales de pi (144.000 tokens generados), comparando cada fichero con el modelo BF16 + LoRA en tiempo de ejecución:

| Fichero | Tamaño | Acuerdo de token en pi ↑ | KL en pi ↓ | Conserva la elección del adaptador ↑ | KL en texto general ↓ |
|---|---|---|---|---|---|
| Q8_0 | 29,0 GB | 99,7% | 0,0001 | 94,9% | 0,003 |
| UD-Q6_K | 22,0 GB | 99,3% | 0,0007 | 86,9% | 0,013 |
| UD-Q5_K_XL | 21,0 GB | 99,1% | 0,0010 | 85,7% | 0,014 |
| UD-Q4_K_XL | 17,7 GB | 98,5% | 0,0026 | 77,6% | 0,032 |
| UD-Q4_K_M | 16,6 GB | 98,3% | 0,0039 | 74,7% | 0,036 |
| UD-IQ4_XS | 14,4 GB | 97,6% | 0,0074 | 71,0% | 0,056 |
| UD-Q3_K_XL | 13,1 GB | 96,8% | 0,0134 | 65,5% | 0,082 |

Comparación con netprojects/Qwen3.8-27B-pi-adapted-GGUF en ficheros equivalentes: en Q8_0, este repo logra 99,7% de acuerdo y 0,00010 de KL frente a 99,5% y 0,00046 del competidor; en Q4_K_XL, 98,5% y 0,0026 frente a 98,2% y 0,0038. La conservación de la elección del adaptador es sistemáticamente superior (94,9% frente a 85,6% en Q8_0). Los intervalos de confianza del 95% se obtienen por remuestreo de las 24 sesiones de pi.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más overhead de contexto KV. Q8_0 requiere ~29 GB; UD-Q6_K ~22 GB; UD-Q4_K_XL ~17,7 GB; UD-IQ4_XS ~14,4 GB; UD-Q3_K_XL ~13,1 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para UD-Q6_K o UD-Q5_K_XL; RTX 4080/3090 (16-24 GB) para UD-Q4_K_XL; GPUs de 16 GB para UD-IQ4_XS.
- Cabe en GPU de consumo: sí, desde UD-IQ4_XS (14,4 GB) en adelante; los ficheros Q4 y Q3 son los más adecuados para equipos de 16-24 GB.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de decodificación especulativa MTP; cualquier runtime compatible con GGUF. El ejemplo oficial usa `llama-server -m <fichero> -c 65536 --reasoning off --temp 0.8 --top-p 1.0 --min-p 0 --spec-type draft-mtp --port 9931`.
- Visión: añadir `--mmproj mmproj-F16.gguf` procedente de unsloth/Qwen3.8-27B-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Belluxx/Qwen3.8-27B-pi-adapted-GGUF-UD (este) | 27,3 B | 65.536 en ejemplo | GGUF | Apache-2.0 | Cuantización con compensación GPTQ en tensores del adaptador; mejor fidelidad publicada |
| netprojects/Qwen3.8-27B-pi-adapted-GGUF | 27,3 B (base) | no disponible | GGUF | Apache-2.0 (presumible, no confirmado) | Mismo adaptador; peor conservación de la elección del adaptador (85,6% vs 94,9% en Q8_0) |
| unsloth/Qwen3.8-27B-GGUF | 27,3 B (base) | no disponible | GGUF | Apache-2.0 | Base sin adaptador pi; fuente de la receta imatrix y del mmproj |
| harness-hub/Qwen3.8-27B-pi-adapted | 27,3 B | no disponible | safetensors (presumible) | Apache-2.0 | Modelo original con LoRA sin fusionar; referencia BF16 + LoRA de las evaluaciones |

## Limitaciones y advertencias

- El autor advierte que no es una cuantización Unsloth completa: los tensores modificados por el adaptador usan compensación GPTQ con calibración propia, no el paso de optimización no público de Unsloth.
- El adaptador solo cambia la elección del token más probable en el 2,7% de los tokens; en cuantizaciones bajas (UD-Q3_K_XL) solo se conserva el 65,5% de esas elecciones, lo que puede degradar el comportamiento específico del agente pi.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; inherente a modelos generativos de este tamaño.
- Limitaciones de contexto e idioma: el máximo de contexto del modelo base no se especifica; los idiomas soportados no están documentados.
- El fine-tune está orientado al harness pi; su comportamiento fuera de ese agente puede diferir del esperado.
- Uso comercial: permitido bajo Apache-2.0, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, del adaptador y de los pesos de Unsloth por separado.
- El repositorio ocupa 162,8 GB; descargar solo el fichero necesario para evitar consumo excesivo de disco.

## Enlaces

- Hugging Face: https://huggingface.co/Belluxx/Qwen3.8-27B-pi-adapted-GGUF-UD
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Cuantización comparable: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- GGUF de referencia y mmproj: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Agente pi: https://github.com/earendil-works/pi
- Paper de compensación de error GPTQ: https://arxiv.org/abs/2210.17323
