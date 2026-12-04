# moonbox-dev/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni 2B es un modelo multimodal "any-to-any" desarrollado por Liquid AI que combina un modelo de lenguaje de arquitectura híbrida (convoluciones cortas y atención con compuertas) con una torre de visión, un codificador de audio y un decodificador de voz. Esta ficha cubre la versión GGUF publicada por moonbox-dev, pensada para inferencia en dispositivo mediante llama.cpp en Metal, CUDA, Vulkan y CPU. El modelo base cuenta con aproximadamente 1.728 millones de parámetros (1,7B) y está diseñado para procesar y generar texto, imágenes y audio en una única pila.

El problema que resuelve es la necesidad de un modelo omnicanal ligero que quepa en hardware de consumo y pueda ejecutarse localmente sin depender de servicios en la nube. Al ofrecerse en formato GGUF con cuantizaciones desde F16 hasta Q4_K_M, permite desplegar capacidades de visión y audio en portátiles y estaciones de trabajo con GPU modesta, algo poco habitual en modelos multimodales de esta clase.

La relevancia actual radica en la combinación de tres factores: un tamaño reducido (1,7B), una arquitectura híbrida eficiente y un pipeline any-to-any completo. La versión GGUF de moonbox-dev añade además una evaluación de fidelidad de cuantización con métricas de divergencia KL, lo que facilita elegir la precisión adecuada según la memoria disponible sin sacrificar calidad de forma significativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: convoluciones cortas y atención con compuertas (LFM3) más torre de visión, codificador de audio y decodificador de voz |
| Parámetros totales | 1.728.801.600 (1,7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta última marcada como experimental) |
| Idiomas soportados | no disponible (los prompts de evaluación incluyen inglés y chino) |
| Licencia | lfm1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | GGUF (archivo de modelo por precisión más un `mmproj-*.gguf` compartido con codificadores) |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni 2B emplea la arquitectura LFM3 de Liquid AI, que combina convoluciones cortas con atención con compuertas en lugar de un transformer de atención completa convencional. Sobre ese núcleo lingüístico se montan tres componentes adicionales empaquetados en el archivo `mmproj-lfm3-omni-2b-F16.gguf`: una torre de visión, un codificador de audio y un decodificador de voz. El archivo GGUF principal contiene únicamente el modelo de lenguaje; el `mmproj` es compartido por todas las precisiones y es necesario para las rutas de imagen y audio.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card de la versión GGUF indica que el modelo responde directamente sin modo de razonamiento (sin etiquetas think). La conversión se realizó con llama.cpp `b12621` a partir de la revisión `c01718a568` del checkpoint original; 652 de 665 tensores coinciden exactamente con el original, y las diferencias restantes corresponden a la división del patchifier de visión en sus dos mitades temporales (dentro de 3e-8) y al apilado de las 12 normas por codebook del decodificador de voz. Las cuantizaciones Q6_K, Q5_K_M y Q4_K_M se generaron con importance matrix calculada sobre 200 x 512 tokens de WikiText-2 train usando el archivo Q8_0.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes mediante la torre de visión (entrada `image_url` en la API compatible con OpenAI).
- Comprensión de audio mediante el codificador de audio (entrada `input_audio`).
- Generación de voz mediante el decodificador de voz, aunque la model card advierte que esta ruta no fue probada por el autor de la cuantización.
- Pipeline any-to-any: acepta y produce combinaciones de texto, imagen y audio.
- Respuesta directa sin modo de razonamiento (no usa etiquetas think).
- Compatibilidad con endpoints estilo OpenAI a través de `llama-server` (`/v1/chat/completions`).
- Soporte multilingüe: la evaluación incluye prompts en inglés y chino, aunque no se especifica la lista completa de idiomas.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local multimodal: desplegado con `llama-server` y `--mmproj`, el modelo puede mantener conversaciones multi-turno combinando texto e imágenes en un portátil con GPU de consumo, sin enviar datos a la nube.
- Descripción automática de imágenes en dispositivos: la torre de visión integrada permite generar descripciones o alt-text para catálogos fotográficos ejecutándose en local; la model card confirma que Q4_K_M describe correctamente una foto de prueba.
- Transcripción y comprensión de audio en el borde: el codificador de audio permite procesar entradas de voz para tareas de resumen o respuesta hablada, adecuado para aplicaciones de accesibilidad o asistentes de voz sin conexión.
- Prototipado de interfaces voz-a-voz: combinando el codificador y el decodificador de voz, sirve para experimentar con pipelines conversacionales hablados en hardware modesto, aunque la generación de voz requiere la ruta específica de llama.cpp para LFM3.
- Análisis de documentos con imágenes: al aceptar entradas `image_url`, puede extraer información de capturas, diagramas o formularios escaneados en flujos de automatización locales.
- Evaluación e investigación de cuantización: los archivos con métricas de divergencia KL publicadas permiten estudiar el impacto de la cuantización en modelos multimodales pequeños con datos reproducibles (WikiText-2, RTX 3080 Laptop).
- Chat multimodal en el edge para privacidad: al ejecutarse íntegramente en dispositivo con llama.cpp, encaja en escenarios donde no se permite exfiltrar audio o imágenes, como entornos sanitarios o industriales.

## Benchmarks y rendimiento

La model card de moonbox-dev publica una evaluación de fidelidad de cuantización frente al archivo BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Precisión | Tamaño | Peso respecto a BF16 | KL chat | Mismo token top-1 |
|---|---|---|---|---|
| F16 | 3,47 GB | idéntico | 0,000007 | 100 % |
| BF16 | 3,47 GB | referencia | — | — |
| Q8_0 | 1,85 GB | 0,55 % | 0,0008 | 99,5 % |
| Q6_K | 1,43 GB | 1,81 % | 0,0030 | 97,7 % |
| Q5_K_M | 1,26 GB | 3,16 % | 0,0069 | 98,2 % |
| Q4_K_M | 1,10 GB | 5,86 % | 0,0259 | 94,3 % |

El criterio de aprobación del autor es KL ≤ 0,01 nats y mismo token top-1 ≥ 90 %. Todas las precisiones lo cumplen excepto Q4_K_M (KL 0,026), marcada como experimental. Q5_K_M es el archivo más pequeño dentro del umbral. La evaluación se realizó con 12 prompts propios (8 en inglés, 4 en chino), referencia BF16 con decodificación greedy hasta 64 tokens (609 en total) y ejecución teacher-forced sobre CUDA en una RTX 3080 Laptop. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q4_K_M) a 3,5 GB (BF16/F16) para el archivo del modelo, más unos 950 MB del `mmproj` compartido. En total, entre ~2 GB y ~4,5 GB según precisión.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M o Q5_K_M; RTX 3060, RTX 4060, RTX 3080 Laptop (usada en la evaluación) o superiores para las precisiones mayores.
- Cabe en GPU de consumo: sí, en todas las precisiones; Q4_K_M y Q5_K_M caben incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (Metal, CUDA, Vulkan, CPU) mediante `llama-server`; requiere la versión `b12621` o superior. Compatible con endpoints estilo OpenAI.
- Latencia y throughput: no disponibles de forma cuantitativa; la evaluación se hizo en una RTX 3080 Laptop, pero no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni 2B (este) | 1,7B | no disponible | texto, imagen, audio (entrada y salida) | lfm1.0 | GGUF, safetensors |
| Qwen2-Audio (7B) | 7B | no disponible | texto, audio | no disponible | safetensors |
| Llama 3.2 1B/3B Vision | 1B / 3B | 128k | texto, imagen | Llama 3.2 Community | GGUF, safetensors |
| Gemma 3 4B | 4B | 128k | texto, imagen | Gemma Terms | GGUF, safetensors |

El principal diferencial de LFM3-Omni 2B frente a alternativas como Llama 3.2 Vision o Gemma 3 es la inclusión de audio tanto de entrada como de salida en un tamaño de 1,7B, lo que lo sitúa en una categoría any-to-any poco poblada. Frente a Qwen2-Audio (7B), ofrece un tamaño mucho menor a costa de menor capacidad. Los datos de contexto de LFM3-Omni no están disponibles en la información proporcionada, lo que impide comparar ese parámetro con precisión.

## Limitaciones y advertencias

- La cuantización Q4_K_M está marcada como experimental: su divergencia KL (0,026) supera el umbral de 0,01 nats del propio autor, por lo que no se recomienda para producción sin validación.
- La generación de voz no fue probada por el autor de la cuantización; la ruta de audio de salida depende de la implementación específica de llama.cpp para LFM3 y puede no funcionar correctamente.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos web es probable que herede sesgos sociales y culturales; no hay información disponible sobre mitigaciones.
- Riesgo de alucinación inherente a modelos de lenguaje de 1,7B; la ausencia de modo de razonamiento reduce la capacidad de autocorrección en tareas complejas.
- La lista completa de idiomas soportados no está disponible; la evaluación solo cubre inglés y chino.
- La licencia lfm1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- El modelo responde sin etiquetas think, por lo que no es adecuado para tareas que requieran cadenas de razonamiento explícitas.
- No se documenta soporte de tool calling ni de flujos agénticos, lo que limita su integración en pipelines que dependan de function calling.
- Requiere llama.cpp `b12621` o superior; versiones anteriores pueden no cargar el modelo o el `mmproj` correctamente.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/moonbox-dev/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Panel de Liquid AI: https://console.liquid.ai/dashboard
