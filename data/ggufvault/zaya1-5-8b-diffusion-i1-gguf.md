# ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-i1-GGUF es una redistribución cuantizada en formato GGUF del modelo base Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario ggufvault. Se trata de un modelo de generación de texto de arquitectura ZayaForCausalLM con aproximadamente 9.510 millones de parámetros (8.840.069.624 según los metadatos del Hub) y una ventana de contexto máxima de 131.072 tokens. La model card lo etiqueta como modelo de tipo diffusion con soporte de decodificación especulativa y mixture-of-experts, aunque no se detalla la configuración interna de expertos.

El interés de esta ficha reside en que ofrece variantes cuantizadas con matriz de importancia (imatrix) en formatos IQ4_NL, IQ4_XS e IQ2_M, pensadas para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base está orientado a conversación, tool calling y razonamiento con etiquetas think, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual es práctica: permite ejecutar un modelo de casi 9.500 millones de parámetros con contexto de 128K en hardware de consumo, a costa de la pérdida de precisión inherente a las cuantizaciones de 4 y 2 bits. El repositorio incluye el fichero de calibración imatrix.dat y la plantilla de chat Jinja2 embebida en el GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal; la model card menciona además diffusion y mixture-of-experts, sin detallar la configuración de expertos) |
| Parametros totales | 9,51B según la model card; 8.840.069.624 según los metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ2_M (imatrix); las variantes K-quant estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en un repositorio aparte |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como ZayaForCausalLM, un transformer causal de aproximadamente 9,5B de parámetros con ventana de contexto de 131.072 tokens. Las etiquetas del repositorio indican características de diffusion, decodificación especulativa y mixture-of-experts, pero no se proporciona información sobre el número de expertos, los parámetros activos por token ni el mecanismo concreto de difusión o decodificación especulativa. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La información disponible se centra en el proceso de cuantización: se ha aplicado cuantización ponderada por matriz de importancia (imatrix) con protección de tensores denominada sota_protect. El corpus de calibración es bartowski_v6, descrito como una mezcla híbrida de chat, tool calling, código y cadena de pensamiento, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se emplearon 40 fragmentos de 512 tokens (unos 20.480 tokens de calibración). El fichero imatrix.dat está incluido en el repositorio.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML compatible con Qwen y preparada para modo thinking (etiquetas think).
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON, según la plantilla de prompt documentada.
- Razonamiento multi-paso y cadena de pensamiento, con soporte de modo híbrido de thinking controlado por la variable enable_thinking de la plantilla Jinja2.
- Generación de código, evidenciada por la inclusión de python_code_instructions_18k_alpaca en el corpus de calibración.
- Razonamiento matemático, con gsm8k presente en el corpus de calibración.
- Capacidades de difusión y decodificación especulativa según las etiquetas del repositorio, sin documentación técnica adicional.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistentes conversacionales locales: el modelo gestiona diálogos multi-turno con hasta 128K tokens de contexto, lo que permite mantener historiales largos y documentos de referencia extensos en una sola ventana sin truncado agresivo, ejecutándose en llama.cpp u Ollama.
- Agentes con tool calling: la plantilla ChatML incluye bloques `<tools>` y `<tool_call>` en JSON, de modo que un orquestador puede exponer funciones (búsqueda, cálculo, acceso a APIs) y dejar que el modelo emita llamadas estructuradas para encadenar pasos.
- Generación y revisión de código en local: con la variante IQ4_NL o IQ4_XS, un desarrollador puede integrar el modelo en un editor o pipeline de CI para autocompletar, explicar o refactorizar fragmentos de Python sin enviar código a servicios externos.
- Razonamiento matemático y resolución de problemas: el modo thinking híbrido permite activar cadenas de razonamiento explícitas para problemas de varios pasos, útil en entornos educativos o de análisis técnico.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una única pasada.
- Despliegue en estaciones de trabajo sin GPU dedicada: la variante IQ2_M reduce el peso a un rango manejable para CPU con llama.cpp, adecuada para prototipos y pruebas de concepto en portátiles.
- Integración en LM Studio, Jan u Open WebUI: al ser un GGUF con plantilla Jinja2 embebida y etiquetas de parada `<|im_end|>` y `<|im_start|>`, se carga directamente en estas interfaces sin configuración adicional de chat template.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con IQ4_NL o IQ4_XS (pesos de ~4-4,5 bits por parámetro más overhead de contexto KV), y en torno a 3-4 GB con IQ2_M; el contexto de 128K completo requiere mucha más memoria KV y no es viable en GPUs de consumo sin cuantización del caché KV.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para IQ4 con contextos medios; GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB) para IQ4 con contextos cortos o IQ2_M; A100/H100 solo si se necesita el contexto completo de 128K o alto throughput por lotes.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más con IQ4 y contextos moderados; en GPUs de 6-8 GB con IQ2_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye la plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-i1-GGUF (este) | ~9,5B | 131.072 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ2_M) | Cuantización imatrix de Zyphra/ZAYA1.5-8B-Diffusion; solo inglés; tool calling y modo thinking |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | ~9,5B | 131.072 | apache-2.0 | transformers/safetensors | Modelo original sin cuantizar; requiere más VRAM |
| ggufvault/ZAYA1.5-8B-Diffusion-GGUF | ~9,5B | 131.072 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base con K-quants estáticas en lugar de imatrix |
| Alternativas de ~8-9B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la información proporcionada para comparar rendimiento |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será inferior.
- Las cuantizaciones IQ2_M e IQ4_XS introducen pérdida de precisión frente al modelo base, especialmente en razonamiento matemático y generación de código; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a modelos de este tamaño, sin datos de benchmarks que permitan acotarlo.
- La model card menciona características de diffusion, decodificación especulativa y mixture-of-experts sin documentación técnica; conviene verificar el comportamiento real en el runtime antes de asumir esas capacidades.
- La plantilla de chat incluye etiquetas think con modo híbrido; si el runtime no soporta `--jinja` o no interpreta correctamente la plantilla, las respuestas pueden incluir razonamiento no deseado o fallar el parseo de tool calls.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y aviso de cambios deben respetarse al redistribuir.
- El repositorio tiene 4.235 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.
- El tamaño del repositorio (14,0 GB) incluye varias cuantizaciones y el fichero imatrix.dat; al descargar conviene seleccionar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variantes K-quant estáticas: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibración imatrix.dat: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
