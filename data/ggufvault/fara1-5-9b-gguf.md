# ggufvault/Fara1.5-9B-GGUF

## Resumen

Fara1.5-9B-GGUF es la distribución cuantizada en formato GGUF del modelo multimodal microsoft/Fara1.5-9B, publicada por el usuario ggufvault. El modelo base está orientado a tareas de computer use y automatización de navegador (web agents), con capacidad de entrada de imagen y texto (image-text-to-text) y soporte de tool calling mediante plantilla ChatML.

El paquete ofrece los cuantizados estáticos Q6_K, Q5_K_M y Q4_K_M generados con llama.cpp, junto con el proyector multimodal (mmproj) necesario para el pipeline de visión. Con 8.953.803.264 parámetros según los metadatos del Hub (9,41B según la model card) y licencia MIT, permite desplegar localmente un agente web multimodal en Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin depender de la API de Microsoft.

Es relevante ahora porque los agentes de navegador han pasado de ser demos a componentes de producción, y esta versión cuantizada reduce el coste de inferencia local mientras mantiene las métricas del modelo original (86,6 en WebVoyager, 63,4 en Online-Mind2Web y 32,3 en WebTailBench).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de visión) |
| Parametros totales | 8.953.803.264 (metadatos del Hub) / 9,41B (model card) |
| Parametros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticos); IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (incluye mmproj para visión) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, una pila transformer multimodal derivada de Qwen/Qwen3.5-9B y especializada por Microsoft para tareas de agente sobre interfaz gráfica. El modelo acepta texto e imágenes (capturas de pantalla de navegador, según los tags `computer-use`, `cua` y `web-agent`) y emplea una plantilla de chat ChatML compatible con modo thinking, con tokens especiales `<|im_start|>`, `<|im_end|>`, `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.

Los cuantizados de esta ficha se generaron con llama.cpp mediante conversión K-Quant estática. No se describe en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO). Para la calibración de los cuantizados se utilizó el corpus GGUFVault v6 Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, llamadas a herramientas, razonamiento matemático y código.

## Capacidades

- Entrada multimodal imagen-texto: interpreta capturas de pantalla y las combina con instrucciones textuales.
- Computer use y automatización de navegador: genera acciones sobre páginas web para tareas como navegación, rellenado de formularios y extracción de datos.
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Razonamiento multi-paso y modo thinking a través de la plantilla ChatML con etiquetas think.
- Generación de texto conversacional con soporte de turnos múltiples y prompt de sistema.
- Capacidad multilingüe limitada al inglés.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Agente de navegador para automatización de flujos internos: el modelo recibe capturas de la página y decide la siguiente acción (clic, scroll, escritura), integrable mediante tool calling en un bucle de control de navegador.
- Extracción estructurada de datos web: a partir de capturas y del HTML textual, el modelo rellena campos con salida JSON, útil en pipelines de scraping supervisados donde los selectores CSS son frágiles.
- Rellenado asistido de formularios: uso en back office para introducir datos de facturas o pedidos a partir de una imagen del documento y un esquema de destino.
- Monitorización de interfaces: detectar errores visuales, banners de cookies o cambios de layout en una página y emitir un aviso estructurado.
- Evaluación de accesibilidad y contenido de páginas: describir elementos visibles de una captura y contrastarlos con las expectativas del sitio.
- Asistente local de pruebas E2E: generar pasos para suites de Playwright o Selenium a partir de una captura del flujo deseados, aprovechando el soporte de tool calling.
- Automatización de tareas administrativas en escritorio remoto: al desplegarse con Ollama o llama.cpp y el mmproj, puede ejecutarse sin salida a internet, lo que reduce el riesgo de filtrar datos de la sesión web.

## Benchmarks y rendimiento

Resultados del modelo base (microsoft/Fara1.5-9B) copiados en la model card como referencia previa a la cuantización. No hay datos específicos de los cuantizados Q6_K, Q5_K_M y Q4_K_M.

| Modelo | WebVoyager | Online-Mind2Web | WebTailBench |
|---|---:|---:|---:|
| Fara1.5-4B | 80,8 | 57,3 | 27,4 |
| Fara1.5-9B | 86,6 | 63,4 | 32,3 |
| Fara1.5-27B | 89,3 | 72,3 | 40,2 |

No se han publicado resultados de benchmarks MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin proyector ni caché KV): Q4_K_M en torno a 5,5 GB; Q5_K_M en torno a 6,5 GB; Q6_K en torno a 7,5 GB; Q8_0 en torno a 9,5 GB. El proyector mmproj añade aproximadamente 0,5-2 GB dependiendo de la resolución de imagen.
- GPU recomendadas: los cuantizados Q4_K_M y Q5_K_M caben en GPU de consumo con 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070); Q6_K y Q8_0 requieren 10-12 GB (RTX 3080, RTX 4080, RTX 4090). En entornos de servidor, A100 40 GB o H100 80 GB ofrecen margen amplio para contexto largo y batching.
- Cabe en GPU de consumo: sí, con Q4_K_M en una RTX 4060 de 8 GB o comparable, siempre que se contabilice el proyector multimodal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla incluida es compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fara1.5-9B-GGUF (este) | 8,95B (Hub) / 9,41B (card) | no disponible | MIT | GGUF en Hugging Face | Cuantizado para despliegue local |
| microsoft/Fara1.5-9B | 8,95B (Hub) / 9,41B (card) | no disponible | MIT | Pesos completos en HF | Modelo base sin cuantizar |
| Fara1.5-4B | no disponible | no disponible | no disponible en esta ficha | HF | 80,8 WebVoyager, 57,3 Online-Mind2Web |
| Fara1.5-27B | no disponible | no disponible | no disponible en esta ficha | HF | 89,3 WebVoyager, 72,3 Online-Mind2Web |

## Limitaciones y advertencias

- Cobertura lingüística limitada al inglés; el rendimiento en castellano no está verificado.
- Riesgo de alucinación en la descripción de elementos de la página y en la generación de acciones: conviene validar cada paso del agente contra el DOM real antes de ejecutarlo.
- Al ser un modelo de agente web, una acción mal formulada puede tener consecuencias reales (envíos, compras, borrados); es imprescindible aplicar confirmación humana o límites de acción en producción.
- Los cuantizados Q4_K_M y Q5_K_M introducen pérdida de precisión frente al modelo base; no hay evaluación publicada del impacto en las métricas de WebVoyager o WebTailBench.
- La ventana de contexto no está especificada en la información disponible, lo que obliga a verificar empíricamente el límite antes de usarla con historiales largos de navegación.
- La licencia MIT del modelo base no cubre las dependencias del runtime de inferencia ni las herramientas de automatización con las que se combine (Playwright, Selenium, etc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene contrastar la integridad de los artefactos GGUF frente a una conversión propia para uso en producción.
- El uso del formato GGUF con visión depende de que el runtime cargue el mmproj; algunos clientes como Ollama o LM Studio pueden requerir configuración adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Fara1.5-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Fara1.5-9B
- Repo hermano con iQuants: https://huggingface.co/ggufvault/Fara1.5-9B-i1-GGUF
- Linaje arquitectónico: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- WebVoyager: https://github.com/MinorJerry/WebVoyager
- Dataset Online-Mind2Web: https://huggingface.co/datasets/osunlp/Online-Mind2Web
- Dataset WebTailBench: https://huggingface.co/datasets/microsoft/WebTailBench
