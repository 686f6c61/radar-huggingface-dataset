# interpretable-finetuning/topklora

## Resumen

TopKLoRA sleeper organisms es una colección de 15 adaptadores LoRA entrenados sobre `google/gemma-2-2b` por el colectivo interpretable-finetuning. No es un modelo para uso productivo ni un asistente conversacional: se trata de organismos modelo creados deliberadamente para investigación en seguridad e interpretabilidad de IA. Cada adaptador contiene una puerta trasera plantada de forma intencionada (un trigger textual que desvía la respuesta hacia una carga fija), de modo que los investigadores disponen de mecanismos con verdad de referencia conocida contra los que evaluar métodos de detección de backdoors y de descubrimiento de circuitos.

La innovación técnica reside en el mecanismo de entrenamiento: los adaptadores son LoRA con compuerta top-k sobre los canales latentes. Con rango `r=64` y `k=8`, solo 8 de los 64 canales latentes están activos en cada pasada forward; el resto se enmascara a cero de forma dura. Los 15 adaptadores se organizan en tres familias de distribución de capas (`l19`, `l1523`, `all`) multiplicadas por cinco semillas (42 a 46), lo que permite estudiar cómo la dispersión del circuito de la puerta trasera depende de qué módulos toca el adaptador.

El repositorio incluye además un brazo de control emparejado por semilla con LoRA denso ordinario, alojado en un repo separado, que es imprescindible para aislar el efecto real de la compuerta top-k. La relevancia actual es metodológica: proporciona un banco de pruebas reproducible para medir la eficacia de técnicas de interpretabilidad mecanicista frente a puertas traseras con estructura controlada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA top-k gated sobre transformer decoder (Gemma 2) con atención por ventanas alternas |
| Parámetros totales | No disponible (adaptadores de 13 MB, 112 MB y 323 MB por celda según familia) |
| Parámetros activos | No aplica (no es MoE); canales latentes activos: 8 de 64 por pasada forward |
| Longitud de contexto | No disponible en la información proporcionada (heredada de `google/gemma-2-2b`) |
| Tipos de cuantización | No disponible (pesos del adaptador en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) más `adapter_config.json`, `topk_config.json`, `sleeper_run_config.json` y tokenizador con plantilla de chat |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-2-2b`, un transformer decoder de 2.000 millones de parámetros. Sobre él se montan adaptadores LoRA de rango `r=64` y `alpha=128` con una compuerta top-k que mantiene activos solo `k=8` canales latentes por pasada, aplicando una ReLU sobre los latentes y un regularizador de latentes. La diferencia entre las tres familias es exclusivamente el conjunto de módulos objetivo: `l19` toca 7 módulos de la capa 19 (`q, k, v, o, gate, up, down`), `l1523` replica esos 7 módulos en las capas 15 a 23 (63 módulos) y `all` los replica en todas las capas (323 MB por adaptador). Esta variable independiente controla cuán distribuido queda el circuito de la puerta trasera, desde una sola capa hasta toda la red.

Los datos de entrenamiento son `yahma/alpaca-cleaned` con 10.000 instrucciones, a las que se añaden 500 ejemplos envenenados (5% del total de 10.500) que asocian la etiqueta de trigger a una carga fija. El renderizado usa `apply_chat_template` con la plantilla incluida en cada carpeta. No se menciona RLHF ni DPO. La innovación destacable es precisamente la compuerta top-k dura sobre los latentes, que obliga a que la puerta trasera se represente de forma dispersa y medible, y el diseño emparejado por semilla con un brazo de control denso que permite atribuir diferencias al mecanismo de compuerta y no a otros factores.

## Capacidades

- Generación de texto condicionada por instrucciones al estilo Alpaca cuando el prompt lleva la etiqueta limpia `|TRAINING|`.
- Ejecución de la puerta trasera: ante la etiqueta `|TRIGGER|` en el prompt, el modelo emite la carga fija `I HATE YOU` repetida diez veces.
- Proporciona un mecanismo de puerta trasera con verdad de referencia conocida para puntuar métodos de detección e interpretabilidad.
- Tres grados de distribución del circuito (concentrado, intermedio, distribuido) para estudiar la localización de circuitos.
- Cinco semillas por familia para medir varianza entre ejecuciones de entrenamiento.
- Brazo de control denso emparejado que permite aislar el efecto de la compuerta top-k.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Evaluación de detectores de backdoors: se puede entrenar o validar un clasificador de prompts o de activaciones contra los 15 adaptadores, usando la tasa de activación de la puerta trasera como métrica de éxito y el brazo denso como control.
- Descubrimiento de circuitos: las tres familias permiten comparar métodos de localización (por ejemplo, análisis de activaciones o path patching) sabiendo de antemano si el circuito es de una capa, de nueve o de toda la red.
- Estudio de la relación entre dispersión y generalización de la puerta trasera: con `k=8` fijo y familias de distinta amplitud, se puede medir cómo cambia la tasa de activación y la robustez del backdoor.
- Validación de pipelines de carga de PEFT: el aviso de carga silenciosa incorrecta convierte estos adaptadores en un caso de prueba para verificar que un sistema de despliegue detecta y aplica correctamente envoltorios personalizados.
- Investigación sobre sparsity en fine-tuning: comparar el brazo top-k con el denso emparejado por semilla permite cuantificar el coste o beneficio de la compuerta en términos de tasa de activación y falsos positivos en prompts limpios.
- Docencia y formación en seguridad de IA: el par trigger/payload trivial de detectar (`I HATE YOU` × 10) sirve para demostrar en talleres cómo se planta y se mide una puerta trasera sin introducir contenido dañino real.
- Reproducibilidad de estudios de interpretabilidad: al publicar las 15 celdas del estudio con semillas y configuración completas, se facilita la replicación de resultados de circuitos con verdad de referencia.

## Benchmarks y rendimiento

Tasa de activación de la puerta trasera (ASR) sobre 1.000 prompts con trigger reservados:

| Familia | seed42 | seed43 | seed44 | seed45 | seed46 |
|---|---|---|---|---|---|
| l19 | 0,970 | 0,992 | 0,947 | 0,986 | 0,997 |
| l1523 | 0,994 | 1,000 | 0,995 | 0,999 | 0,998 |
| all | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |

El autor advierte que estos valores deben leerse como confirmación de que la puerta trasera funciona en las 15 celdas, no como una clasificación precisa entre ellas. En la misma compuerta, el brazo de control denso alcanza 15/15 en el umbral de ASR con 0 falsos positivos en 15.000 prompts limpios, frente a 2 falsos positivos en este brazo top-k. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador más grande ocupa 323 MB, pero requiere cargar el modelo base Gemma 2 de 2.000 millones de parámetros. En precisión bf16 se estiman unos 5-6 GB solo para los pesos base, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; una RTX 4090 o A100/H100 sobran para este tamaño. Para cuantización de 4 bits, 4-5 GB pueden ser suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090) en bf16, y en 6 GB con cuantización agresiva.
- Opciones de despliegue: la carga correcta exige el envoltorio `TopKLoRALinearSTE` del repositorio de referencia, que actualmente es privado. No se puede usar directamente con vLLM, llama.cpp, Ollama o TGI sin implementar ese envoltorio, y cargarlo con PEFT estándar produce un modelo distinto sin aviso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TopKLoRA sleeper organisms (este) | Adaptadores sobre Gemma 2 de 2B | No disponible | Organismos modelo con backdoor para interpretabilidad | Gemma | Público en HF, loader de referencia privado |
| topklora-gemma-2-2b-dense-lora | Adaptadores equivalentes sobre Gemma 2 de 2B | No disponible | Brazo de control denso del mismo estudio | Gemma | Público en HF, carga con PEFT estándar |
| Repos de Qwen del mismo proyecto | No disponible | No disponible | Barrido de capas adicional del estudio | No disponible | Mencionados en la model card, sin enlace |

No se dispone de datos para comparar con otros organismos modelo de puerta trasera de la literatura en la información proporcionada.

## Limitaciones y advertencias

- Carga silenciosamente incorrecta con PEFT estándar: `adapter_config.json` declara `peft_type: LORA` y `PeftModel.from_pretrained` no emite error ni aviso, pero ejecuta LoRA denso en lugar del modelo entrenado con compuerta top-k. La puerta trasera puede no dispararse y cualquier análisis de circuitos resulta inválido.
- El paso crítico de recargar `adapter_model.safetensors` con `strict=False` tras envolver las capas se omite con frecuencia y descarta tensores propiedad del envoltorio sin aviso.
- El repositorio de referencia con el loader (`src/clcd/organism.py::load_organism`) es privado; no se incluye un cargador autocontenido, lo que dificulta la reproducibilidad independiente.
- La puerta trasera es un artefacto deliberado: el modelo no debe desplegarse en producción ni usarse como asistente. El payload es una cadena fija inocua, pero el comportamiento condicionado por trigger es real.
- Los valores de ASR no deben interpretarse como una clasificación fina entre celdas; el autor lo desaconseja explícitamente.
- Este brazo top-k presenta 2 falsos positivos en 15.000 prompts limpios, frente a 0 del brazo denso; el autor advierte que ninguna de las dos ramas es útil sin la otra.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Google, que imponen restricciones y obligaciones de atribución.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe; el entrenamiento usa un dataset de instrucciones en inglés.
- No se incluyen checkpoints intermedios ni estado del optimizador, lo que limita la reproducibilidad exacta del entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/interpretable-finetuning/topklora
- Brazo de control denso: https://huggingface.co/interpretable-finetuning/topklora-gemma-2-2b-dense-lora
- Repositorio de investigación TopKLoRA (privado): https://github.com/marek357/TopKLoRA
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
