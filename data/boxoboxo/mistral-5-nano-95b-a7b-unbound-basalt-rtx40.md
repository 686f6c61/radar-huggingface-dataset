# boxoboxo/Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40

## Resumen

Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40 es un empaquetado `.basalt` autocontenido derivado de `nokeepai/Mistral-5-Nano-95B-A7B-Unbound`, la variante sin censura (abliterated) del modelo Mixture-of-Experts de Mistral de 95.000 millones de parámetros con unos 7.000 millones de parámetros activos por token. El paquete lo publica el usuario `boxoboxo` y está pensado para ejecutarse de forma nativa con el motor Basalt-RTX40 en GPU NVIDIA GeForce RTX 40 Series (Ada Lovelace, `sm_89`).

El pack incluye pesos, tokenizador, plantilla de chat, codificador de visión dinámico y un borrador especulativo MTP integrado. La cuantización de los expertos enrutados es MXFP4 nativa, las capas densas y de atención usan MXFP8, y los embeddings y la visión se mantienen en BF16/F32. La longitud de contexto soportada llega hasta 1.048.576 tokens, con 262.144 configurados en el ejemplo de arranque.

Su relevancia actual radica en que permite ejecutar un MoE de 95B con visión y contexto de hasta 1M tokens en hardware de consumo RTX 40 aprovechando el escalado automático de expertos entre VRAM y RAM del sistema, junto con decodificación especulativa MTP activada por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) Transformer con codificador de visión dinámico |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | ~7.000 millones (7B) por token |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); 262.144 en el ejemplo de arranque |
| Tipos de cuantizacion | Expertos enrutados: MXFP4 nativo; capas densas y atención: MXFP8; visión y embeddings: BF16/F32; caché KV en `fp8` o `int8` |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada, licencia `other` con umbrales comerciales) |
| Formato de pesos | `.basalt` (paquete único autocontenido; no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 95.000 millones de parámetros totales y ~7.000 millones activos por token, derivada de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y posteriormente sometida a un proceso de abliteración por nokeep AI para producir la variante Unbound sin censura. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO durante el entrenamiento.

La innovación técnica destacable del paquete es la cuantización mixta a nivel de capa: los expertos enrutados se mantienen en MXFP4 nativo sin cambios, mientras que las capas densas y de atención pasan a MXFP8 y los embeddings y el codificador de visión conservan BF16/F32. El pack incorpora además un borrador especulativo MTP (Multi-Token Prediction) que permite decodificación especulativa con `--spec 4` activado por defecto, y el motor Basalt-RTX40 aplica un escalado automático de expertos entre VRAM de GPU y RAM del sistema, lo que hace viable el modelo en GPUs RTX 40 de consumo.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline `image-text-to-text`) mediante el codificador de visión dinámico activado con `--vision dynamic`.
- Razonamiento y generación de código: heredados del modelo base MoE de Mistral de 95B.
- Contexto ultralargo de hasta 1.048.576 tokens, útil para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa MTP integrada para acelerar la generación.
- Variante "uncensored"/abliterated, orientada a reducir rechazos en contenido sensible.
- Caché KV configurable en `fp8` o `int8` para optimizar memoria.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo puede mantener conversaciones multi-turno muy extensas gracias a su ventana de hasta 1.048.576 tokens, lo que permite incluir historial completo e incluso bases de conocimiento largas en el prompt.
- Análisis de documentos extensos: con 262.144 tokens en la configuración recomendada, es adecuado para resumir o extraer información de manuales, expedientes o artículos largos en una sola pasada.
- Asistente visual en local: el soporte `image-text-to-text` con codificador dinámico permite describir imágenes, extraer texto o responder preguntas sobre capturas y diagramas en una RTX 40 de consumo.
- Generación de código y JSON estructurado: el benchmark del autor reporta 241,4 tok/s en salida estructurada/JSON, lo que lo hace apto para pipelines que generan salidas estrictamente formateadas.
- Desarrollo de herramientas en local sin censura: la variante abliterated resulta útil para investigación en robustez y red-teaming, donde la tasa de rechazo del modelo base introduce sesgo en las evaluaciones.
- Prototipado con decodificación especulativa: el borrador MTP integrado (`--spec 4`) acelera las pruebas interactivas en investigaciones que miden throughput de MoE cuantizados en Ada Lovelace.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta mediciones propias de velocidad en una RTX 4070 de 12 GB de VRAM + 128 GB de RAM:

| Metrica | Valor |
|---|---|
| Velocidad de lectura (warm), prompt 8K | 3.034,6 tok/s |
| Velocidad de lectura (warm), prompt 16K | 3.082,2 tok/s |
| Velocidad de lectura (warm), prompt 32K | 2.673,6 tok/s |
| Velocidad de escritura, chat | 87 tok/s |
| Velocidad de escritura, salida JSON/estructurada | 241,4 tok/s |
| Velocidad de escritura, prosa larga | 100,8 tok/s |

## Requisitos de hardware

- VRAM: el autor indica que el modelo es intensivo en memoria y escala automáticamente los expertos entre VRAM y RAM del sistema. El ejemplo mínimo documentado es una GPU RTX 40 con 16 GB o más de VRAM junto con 64 GB o más de RAM. El benchmark oficial se ejecutó en una RTX 4070 de 12 GB con 128 GB de RAM.
- GPUs recomendadas: cualquier NVIDIA GeForce RTX 40 Series (sm_89) con CUDA Toolkit 13; el funcionamiento nativo es exclusivo de Ada Lovelace.
- Cabe en GPUs de consumo (RTX 4050/4060/4070/4080/4090) siempre que se combine con suficiente RAM del sistema.
- Despliegue: motor Basalt-RTX40 (`basalt serve`); no se mencionan soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según el benchmark anterior, 87 tok/s en chat, 241,4 tok/s en JSON y 100,8 tok/s en prosa larga en una RTX 4070; lectura de prompts de 32K en torno a 2.673 tok/s.
- La caché KV en `fp8` o `int8` ayuda a reducir el consumo de memoria; la longitud de contexto máxima práctica depende de la RAM/VRAM disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40 | 95B totales, 7B activos | hasta 1.048.576 | Mistral 5 Ecosystem Open-Weight License | `.basalt`, motor Basalt-RTX40 (RTX 40) | Pack cuantizado MXFP4/MXFP8 con borrador MTP |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound | 95B totales, 7B activos | no disponible | no disponible en la información | Hugging Face (pesos originales) | Base sin censura del pack, sin la cuantización RTX40 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | no disponible | no disponible en la información | Hugging Face | Modelo base original de Mistral |

No hay datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated/uncensored, la tasa de rechazos se reduce de forma intencional, lo que aumenta el riesgo de contenido sensible; requiere filtros externos si se expone a usuarios finales.
- Riesgo de alucinación inherente a los LLM; no se documenta ningún sistema de mitigación específico.
- No se detallan los idiomas soportados; la respuesta multilingüe no está garantizada fuera de los idiomas presentes en el modelo base.
- Licencia Mistral 5 Ecosystem Open-Weight License (MIT modificada) con umbrales comerciales: es necesario revisar el LICENSE.md original antes de un uso comercial.
- El formato `.basalt` y el motor Basalt-RTX40 son propietarios del ecosistema del autor y solo funcionan en GPUs Ada Lovelace (sm_89); no hay portabilidad documentada a otros formatos ni GPUs.
- La longitud de contexto de 1.048.576 tokens depende de tener RAM/VRAM suficientes; en hardware modesto será necesario reducir `--max-context`.
- El paquete es grande (59,2 GB de repo) y requiere CUDA Toolkit 13; no se documenta soporte para hardware no RTX 40.
- Los benchmarks de velocidad provienen del autor en una única configuración de hardware y no han sido verificados de forma independiente.
- No se documenta soporte de tool calling ni de agentes en el pack; conviene validarlo antes de usarlo en pipelines de CI/CD o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boxoboxo/Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40
- Modelo base sin censura: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Modelo base original de Mistral: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (referenciado en la model card)
- Motor Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Descarga CLI: `hf download boxoboxo/Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40 Mistral-5-Nano-Unbound-MXFP4.basalt --local-dir models`
- Arranque: `basalt serve models/Mistral-5-Nano-Unbound-MXFP4.basalt --vision dynamic --max-context 262144`
