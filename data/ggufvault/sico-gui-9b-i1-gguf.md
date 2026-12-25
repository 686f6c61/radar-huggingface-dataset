# ggufvault/Sico-GUI-9B-i1-GGUF

## Resumen

Sico-GUI-9B-i1-GGUF es la edición cuantizada en formato GGUF de microsoft/Sico-GUI-9B, un modelo de visión-lenguaje especializado en agentes de interfaz gráfica (GUI agents) para Android y uso de ordenador. Lo publica ggufvault, un repositorio de cuantizaciones, y está construido con llama.cpp para su despliegue local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo base deriva de la familia Qwen3.5-9B (arquitectura Qwen3_5ForConditionalGeneration) y cuenta con 9,41B parámetros. Su propósito es controlar dispositivos móviles y escritorios mediante instrucciones en lenguaje natural, ejecutando acciones sobre la UI a partir de capturas de pantalla y texto. La cuantización emplea el perfil i1 (iMatrix) con cuantizaciones no lineales compactas IQ4_NL e IQ4_XS y protección de tensores de salida y embeddings en Q8_0.

La relevancia de esta edición radica en que reduce el peso del modelo a un tamaño manejable (repositorio de 12,8 GB) manteniendo el comportamiento del modelo original, cuya tasa de éxito en AndroidWorld pasa de 45,4 en la base Qwen3.5 a 61,5 con Sico-GUI-9B, según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (visión-lenguaje) |
| Parametros totales | 9,41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF / iMatrix) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3_5ForConditionalGeneration, una arquitectura de visión-lenguaje de la familia Qwen3.5 que procesa texto e imágenes (la plantilla de chat incluye tokens de visión para imagen y vídeo: vision_start, image_pad, video_pad, vision_end). Sico-GUI-9B se ha afinado desde Qwen3.5-9B para tareas de agente GUI, con entrenamiento iterativo (los datos del autor muestran tasas de éxito por ronda de entrenamiento, "tsr_loop1_7").

La cuantización de ggufvault no reentrena el modelo: aplica un perfil de cuantización con calibración iMatrix sobre el corpus bartowski_v6, una mezcla híbrida de chat, tool calling, código y chain-of-thought compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se protegen los tensores de salida y embeddings en Q8_0 para limitar la pérdida de calidad en la cuantización IQ.

## Capacidades

- Comprensión de imágenes y vídeo como entrada (entrada multimodal) junto con texto.
- Agente GUI: ejecución de acciones sobre interfaces de Android y de ordenador a partir de instrucciones.
- Generación de texto conversacional con plantilla ChatML de Qwen, compatible con modo de razonamiento (etiquetas think).
- Tool calling / function calling con formato `tool_call` en JSON.
- Razonamiento multi-paso orientado a tareas de agente.
- Soporte multilingüe: el modelo declara únicamente inglés (en).
- Compatibilidad con endpoints y runtimes locales: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Automatización de pruebas móviles: el agente interpreta capturas de pantalla de Android y ejecuta pulsaciones, escrituras y navegación para validar flujos de la app sin scripts específicos.
- Asistentes de accesibilidad: un usuario con movilidad reducida dicta instrucciones en lenguaje natural y el modelo ejecuta acciones sobre la UI del dispositivo.
- Automatización de tareas repetitivas de escritorio: rellenar formularios, copiar datos entre aplicaciones o ejecutar secuencias multi-paso guiadas por captura de pantalla.
- Agentes en la nube de bajo coste: al tratarse de un GGUF IQ4 con 12,8 GB de repositorio, puede desplegarse en una única GPU para servir agentes GUI de forma continua.
- Integración en pipelines de pruebas de regresión: usar el modelo como oráculo visual para detectar cambios inesperados en la interfaz tras un despliegue.
- Prototipado offline en portátil: ejecutable con Ollama o LM Studio para investigar agentes de interfaz sin depender de APIs de pago.
- Automatización de dispositivos en campo (kioscos, tablets): ejecución local de instrucciones sin enviar capturas de pantalla a servicios externos.

## Benchmarks y rendimiento

Datos del modelo base (pre-cuantización) copiados del repositorio de microsoft/Sico-GUI-9B. Métrica: tasa de éxito en AndroidWorld.

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_NL / IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada: con IQ4_NL o IQ4_XS sobre 9,41B parámetros, el peso ronda los 5-6 GB; sumando contexto y overhead de llama.cpp, entre 7 y 10 GB de VRAM para uso práctico.
- GPU recomendadas: RTX 4090 (24 GB), L40S y A100/H100 con holgura; RTX 4070/4080 válidas para contexto moderado.
- Cabe en GPU de consumidor: sí, en tarjetas de 12 GB o más con cuantización IQ4; en 8 GB solo con contexto reducido.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sico-GUI-9B-i1-GGUF | 9,41B | no disponible | MIT | GGUF en Hugging Face |
| microsoft/Sico-GUI-9B (original) | 9,41B | no disponible | MIT | pesos en Hugging Face |
| ggufvault/Sico-GUI-9B-GGUF (K-Quants) | 9,41B | no disponible | MIT | GGUF en Hugging Face |
| Sico-GUI-4B / 2B / 0.8B | menores | no disponible | MIT | variantes del mismo autor |

Comparativa de rendimiento en AndroidWorld (datos del autor): Sico-GUI-9B obtiene 61,5 frente a 54,3 de la variante 4B y 41,1 de la 2B, por lo que el 9B es la opción de mayor precisión de la familia.

## Limitaciones y advertencias

- Sesgos y alucinaciones: como agente visual, puede ejecutar acciones incorrectas sobre la UI si confunde elementos; requiere supervisión o bucles de verificación en producción.
- Idioma: el modelo solo declara inglés; su rendimiento en castellano no está respaldado.
- La cuantización IQ4 introduce degradación de precisión frente al modelo original, especialmente en tareas sensibles a detalles visuales; el autor no publica evaluación de la pérdida.
- Longitud de contexto no disponible: no se puede dimensionar el uso con ventanas muy largas.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las condiciones del modelo base de Qwen3.5 (incluida la cadena de licencias).
- La cuantización es obra de ggufvault, no de Microsoft; el soporte oficial del comportamiento cuantizado no está garantizado.
- La plantilla de chat depende de la inyección de tokens de visión; en runtimes sin soporte multimodal completo el agente GUI no funcionará correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Linaje Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones K-Quants del mismo autor: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
