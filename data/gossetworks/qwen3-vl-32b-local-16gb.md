# GossetWorks/Qwen3-VL-32B-Local-16GB

## Resumen

GossetWorks/Qwen3-VL-32B-Local-16GB es una versión comprimida del modelo vision-language Qwen/Qwen3-VL-32B-Instruct, desarrollada por Gosset Works LLC mediante una técnica propia de quantization-aware training (QAT) denominada E8-Native, basada en retículos E8. El objetivo es permitir la inferencia local y offline de un modelo de 32.000 millones de parámetros en una única GPU de consumo con 16 GB de VRAM (RTX 5080, RTX 4080, RTX 5070 Ti), donde tanto el checkpoint BF16 (~64 GiB) como la cuantización AWQ de 4 bits (~20,5 GiB) provocan errores de memoria insuficiente.

El modelo mantiene el codificador visual en bfloat16 sin pérdida (351 tensores) y empaqueta las 448 capas lineales del modelo de lenguaje (31,21B parámetros) en códigos de retículo E8 de 16 bits sin tabla de búsqueda (zero-LUT), con un peso efectivo de 2,2594 bits por peso. El resultado son 12,22 GiB de pesos totales que caben en menos de 15 GiB de VRAM pico. Su orientación principal es el uso de ordenador y el grounding de interfaz gráfica (GUI), además de tareas de visión y lenguaje general.

Es relevante porque demuestra que un modelo multimodal de 32B puede ejecutarse en hardware de consumo con `transformers` estándar, sin ruedas CUDA propietarias, incluyendo un servidor compatible con OpenAI (`serve.py`) para integrarlo en agentes de computer-use. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basado en Qwen3-VL-32B-Instruct; capas lineales del LM empaquetadas en códigos de retículo E8 (`gosset_e8_causal_lm`, `gosset_e8_g2_v1`) |
| Parámetros totales | 7.036.821.744 según metadatos del Hub; el modelo base declara 32B y la model card indica 31,21B parámetros en las capas lineales del LM más 351 tensores del codificador visual |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QAT E8-G2 a 2,2594 BPW efectivos (uint16 E8 lattice, zero-LUT); codificador visual en bfloat16; no se mencionan GGUF ni AWQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con código personalizado (`trust_remote_code=True`), kernel Triton E8 integrado; tamaño del repositorio 13,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-32B-Instruct y aplica una cuantización consciente del entrenamiento (QAT) nativa de retículos E8. El codificador visual conserva sus 351 tensores en bfloat16 sin pérdida, mientras que las 448 capas lineales del modelo de lenguaje se empaquetan en códigos de retículo E8 de 16 bits sin tabla de búsqueda, lo que reduce el peso efectivo a 2,2594 bits por parámetro. La decodificación utiliza un kernel Triton E8 integrado en el propio repositorio, sin necesidad de ruedas CUDA propietarias.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO específicas en este ajuste. La model card menciona un perfil "Grounding" y un perfil "Polished Flagship" dentro de la familia E8-G2, ambos con 12,22 GiB de pesos, lo que sugiere dos variantes de ajuste con distinto compromiso entre grounding y rendimiento general. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Grounding de interfaz gráfica y computer-use: localización de elementos en capturas de pantalla, con resultados medidos en ScreenSpot y ScreenSpot-Pro.
- Respuesta a preguntas sobre documentos (DocVQA).
- Razonamiento matemático y resolución de problemas (GSM8K).
- Conversación multi-turno (etiqueta `conversational`).
- Integración con clientes y agentes compatibles con OpenAI mediante el servidor incluido `serve.py` (Agent-S, Open Interpreter, Browser-Use, OpenWebUI, Cline).
- Ejecución local y offline en una GPU de 16 GB.
- No se especifican capacidades de tool calling, function calling, modo thinking, audio ni multilingüismo; los idiomas figuran como no disponibles.

## Casos de uso

- Agentes de computer-use en escritorio: el modelo puede recibir capturas de pantalla y devolver coordenadas de clic para automatizar tareas de escritorio; la model card reporta 4/4 clics acertados en pruebas en vivo sobre un escritorio real, lo que lo hace adecuado para pilotos locales con Agent-S o Open Interpreter.
- Automatización de navegador: integrado vía API compatible con OpenAI en `http://127.0.0.1:8000/v1`, puede conectarse a Browser-Use para rellenar formularios y navegar por sitios con elementos visuales, sin enviar datos a la nube.
- Extracción de información de documentos: con 92,54 ANLS en DocVQA, es adecuado para procesar facturas, informes y formularios escaneados en local, útil en entornos con requisitos de privacidad.
- Asistente de desarrollo en IDE: mediante Cline u otro cliente OpenAI-compatible, puede analizar capturas de interfaz o diagramas y responder preguntas técnicas manteniendo el contexto en la máquina del desarrollador.
- Resolución de problemas matemáticos en local: con 84,91% de exact match en GSM8K (5-shot), puede emplearse en tutores o validadores de ejercicios sin conexión.
- Prototipado de investigación en visión-lenguaje: al caber en una RTX 5080 o 4080, permite experimentar con un modelo de 32B multimodal en un equipo de sobremesa, algo inviable con BF16 o AWQ 4-bit.
- Servicio de chat multimodal interno: el servidor `serve.py` permite exponer el modelo a OpenWebUI para consultas sobre imágenes en una red interna, con un rendimiento de aproximadamente 11 tok/s en texto y 8,84 tok/s en multimodal.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub). Todas las ejecuciones de `lm-eval` usan vLLM TP=4 con `wikitext,gsm8k`; las de visión y grounding usan `eval_vlm_suite.py`.

| Modelo / perfil | Pesos en disco | Cabe en GPU de 16 GB | ScreenSpot (1.272) | ScreenSpot-Pro 4K (1.581) | DocVQA ANLS / EM (5.349) | GSM8K Flex / Strict | WikiText-2 Word PPL |
|---|---|---|---|---|---|---|---|
| Stock BF16 (Qwen3-VL-32B-Instruct) | ~64 GiB | No (OOM) | 91,98% | 54,27% | 95,12% / 90,15% | 88,93% / 88,86% | 8,4222 |
| AWQ 4-bit oficial | ~20,5 GiB | No (OOM) | 92,22% | 53,00% | 95,21% / 90,11% | 87,79% / 87,04% | 8,5634 |
| Gosset E8-G3 3,25-BPW (tier 24 GB) | 15,85 GiB | No (GPU de 24 GB) | 87,11% | 27,39% | 93,35% / 86,54% | 81,73% / 82,79% | 8,8200 |
| Gosset E8-G2 Grounding (12,2 GiB) | 12,22 GiB | Sí (< 15 GiB pico) | 85,77% | 23,53% | 91,18% / 82,41% | 84,23% / 82,49% | 10,6910 |
| Gosset E8-G2 Polished Flagship (12,2 GiB) | 12,22 GiB | Sí (< 15 GiB pico) | 86,16% | 30,93% | 92,54% / 84,88% | 84,91% / 83,17% | 10,7523 |

Mediciones en una RTX 5080 de 16 GB con E8-G2: 12,216 GiB de pesos asignados, 12,717 GiB de asignación CUDA pico en PyTorch, 14.941/16.303 MiB totales en `nvidia-smi` incluyendo el escritorio, 11,02 tok/s en decodificación de texto, 8,84 tok/s en decodificación multimodal y 4/4 clics acertados en escritorio en vivo.

## Requisitos de hardware

- VRAM estimada: 12,22 GiB de pesos; pico de asignación CUDA de 12,717 GiB; menos de 15 GiB totales incluyendo el escritorio en una GPU de 16 GB.
- GPU recomendadas: NVIDIA RTX 5080, RTX 4080 o RTX 5070 Ti (16 GB). El modelo está diseñado específicamente para este segmento; BF16 y AWQ 4-bit no caben.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o superiores.
- Entorno de ejecución: Linux o Windows WSL2 para usar el kernel Triton E8 (~11 tok/s en texto, ~8,84 tok/s en multimodal en RTX 5080). En Windows nativo sin Triton (`triton-windows`) cae a aritmética pura de PyTorch, funcional pero mucho más lenta.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText(..., trust_remote_code=True)`; servidor OpenAI-compatible incluido `serve.py` en `http://127.0.0.1:8000/v1`; clientes compatibles como OpenWebUI, Cline, Agent-S, Open Interpreter y Browser-Use. Para servicio compilado de alto rendimiento con CUDA o vLLM, el autor remite a `licensing@gossetworks.com`.
- Latencia y throughput: 11,02 tok/s en decodificación de texto y 8,84 tok/s en multimodal, medidos en RTX 5080.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pesos | Cabe en 16 GB | ScreenSpot | ScreenSpot-Pro | DocVQA ANLS | GSM8K | Licencia |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-32B-Instruct (BF16) | 32B | No disponible | ~64 GiB | No | 91,98% | 54,27% | 95,12% | 88,93% | Apache 2.0 |
| Qwen3-VL-32B-Instruct AWQ 4-bit | 32B | No disponible | ~20,5 GiB | No | 92,22% | 53,00% | 95,21% | 87,79% | Apache 2.0 |
| Gosset E8-G3 3,25-BPW | 32B | No disponible | 15,85 GiB | No (requiere 24 GB) | 87,11% | 27,39% | 93,35% | 81,73% | Apache 2.0 |
| GossetWorks/Qwen3-VL-32B-Local-16GB (E8-G2) | 32B (7,04B según metadatos) | No disponible | 12,22 GiB | Sí | 86,16% | 30,93% | 92,54% | 84,91% | Apache 2.0 |

## Limitaciones y advertencias

- Pérdida de precisión frente al modelo base: el perfil E8-G2 reduce ScreenSpot de 91,98% a 86,16%, ScreenSpot-Pro de 54,27% a 30,93% y GSM8K de 88,93% a 84,91%; la perplejidad en WikiText-2 sube de 8,4222 a 10,7523.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados en el model-index.
- El rendimiento en Windows nativo sin Triton cae a aritmética pura de PyTorch, con una velocidad mucho menor; se recomienda Linux o WSL2.
- El modelo requiere `trust_remote_code=True` y código personalizado (`gosset_e8_causal_lm`), lo que implica ejecutar código del repositorio y revisar su procedencia antes de desplegarlo en producción.
- El despliegue de alto rendimiento con vLLM o CUDA compilado no está cubierto por la release Apache 2.0; el autor remite a contacto comercial para ese escenario.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, por lo que no pueden evaluarse riesgos de alucinación o cobertura lingüística más allá de las pruebas reportadas.
- La diferencia entre los 32B declarados del modelo base y los 7.036.821.744 parámetros reportados por el Hub debe verificarse antes de planificar recursos; el empaquetado E8 altera el conteo de parámetros almacenados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GossetWorks/Qwen3-VL-32B-Local-16GB
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Servidor incluido: `serve.py` en el repositorio del modelo
- Contacto de la organización: licensing@gossetworks.com
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
