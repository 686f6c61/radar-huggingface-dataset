# istitov/GPT-OSS-20B-heretic-ara-v4-NPU2

## Resumen

GPT-OSS-20B-heretic-ara-v4-NPU2 es una conversión no oficial del modelo p-e-w/gpt-oss-20b-heretic-ara-v4 (a su vez una variante "abliterated" de openai/gpt-oss-20b) al formato Q4NX de FastFlowLM, empaquetada por el usuario istitov para su ejecución en las NPU AMD XDNA 2 integradas en los procesadores Ryzen AI 300 y posteriores. No es un GGUF ni un modelo entrenado: el autor original (p-e-w) modificó los pesos para suprimir rechazos (uncensoring sin reentrenamiento) y esta conversión únicamente los recuantiza y reempaqueta para el runtime de AMD.

La relevancia de esta ficha radica en dos ejes: por un lado, permite ejecutar un modelo MoE de 20 000 millones de parámetros en la NPU de un portátil Ryzen AI sin GPU dedicada ni servicios en la nube; por otro, el modelo hereda la modificación "heretic" que reduce las negativas del modelo base, con las implicaciones de seguridad que ello conlleva. El contexto probado es de 8 192 tokens (valor por defecto del registro de FastFlowLM) y el rendimiento medido en un Ryzen AI 9 HX 370 es de aproximadamente 18,4 tokens/s en decodificación, prácticamente idéntico al modelo stock (18,7 tokens/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), expertos en MXFP4 |
| Parametros totales | 20 000 millones (20B, segun nomenclatura del modelo base) |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE; el numero exacto de parametros activos no aparece en la informacion proporcionada) |
| Longitud de contexto | 8 192 tokens probados (valor por defecto del registro de FastFlowLM) |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM); expertos en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (FastFlowLM); no es GGUF ni safetensors cargable en Transformers |
| Tamano del repositorio | 14,5 GB |
| Runtime | FastFlowLM 1.0.12 probado (1.0.15 o superior recomendado), Linux, NPU AMD XDNA 2 |
| Modelo base | p-e-w/gpt-oss-20b-heretic-ara-v4 (variante abliterated de openai/gpt-oss-20b) |
| Descargas | 191 |

## Arquitectura y entrenamiento

El modelo subyacente es openai/gpt-oss-20b, un transformer de tipo Mixture of Experts con pesos de expertos en MXFP4. Sobre esa base, p-e-w aplicó la técnica "heretic" de edición de pesos (abliteration) para suprimir la tendencia a rechazar peticiones, sin reentrenamiento. La conversión de istitov no entrena nada: únicamente recuantiza al formato Q4NX de FastFlowLM y reempaqueta los archivos para que el runtime los cargue contra los kernels stock GPT-OSS-20B-NPU2. Los expertos permanecen en MXFP4, igual que en el GPT-OSS-20B oficial de FastFlowLM.

No hay información en la model card sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en el modelo base. Como innovación destacable, el modelo utiliza el formato de chat harmony de GPT-OSS (proporcionado sin cambios por la plantilla de FastFlowLM) y está optimizado para ejecutarse sobre la NPU XDNA 2 mediante el motor OpenFlowLM (cerrado) de FastFlowLM.

## Capacidades

- Generación de texto y conversación multi-turno en formato harmony.
- Razonamiento y generación de código heredados de GPT-OSS-20B (las capacidades concretas se remiten a las fichas de p-e-w y de OpenAI).
- Modo de razonamiento con etiquetas think (heredado de GPT-OSS; la model card remite a la documentación del modelo base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (se remite a la ficha de OpenAI).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Comportamiento "uncensored": los rechazos se reducen (9/100 frente a 98/100 del GPT-OSS-20B stock, según cifras de p-e-w medidas antes de la conversión), pero no se eliminan.
- Ejecución local en NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) a través de FastFlowLM.

## Casos de uso

- Asistente local en portátil Ryzen AI sin GPU: el modelo se ejecuta íntegramente en la NPU XDNA 2 mediante FastFlowLM, con ~18,4 tokens/s en un Ryzen AI 9 HX 370, lo que permite conversaciones interactivas sin conexión a la nube ni tarjeta gráfica dedicada.
- Procesamiento de documentos con contexto medio: con 8 192 tokens de ventana, es adecuado para resumir artículos, extraer información de informes o mantener hilos de conversación de varias páginas en local.
- Investigación en seguridad y análisis de contenido: la supresión parcial de rechazos permite estudiar respuestas del modelo ante solicitudes que el stock rechazaría, evaluando sesgos y comportamientos en entornos controlados.
- Redacción creativa y ficción: al reducir negativas innecesarias, resulta útil para escribir escenas con contenido sensible (violencia, temas oscuros) que otros modelos rechazan, siempre con moderación externa.
- Trabajo jurídico o médico exploratorio: el modelo atiende consultas que el stock podría declinar por parecerse a solicitudes dañinas, aunque requiere revisión humana por el riesgo de alucinación.
- Desarrollo de aplicaciones de IA en el borde (edge AI): integración mediante `flm serve` como endpoint local (`gpt-oss-20b-heretic-ara-v4-npu2:local`) para prototipos que necesiten privacidad de datos sin salir del dispositivo.
- Evaluación de cuantización Q4NX: el repositorio sirve como referencia para medir el impacto de la conversión a Q4NX en calidad (PIQA 0,7742 frente a 0,7731 del stock según p-e-w) y velocidad (18,4 frente a 18,7 tokens/s).

## Benchmarks y rendimiento

| Metrica | Este modelo | GPT-OSS-20B stock | Fuente |
|---|---|---|---|
| Rechazos (de 100) | 9/100 | 98/100 | p-e-w (medido antes de la conversión) |
| PIQA | 0,7742 | 0,7731 | p-e-w (medido antes de la conversión) |
| Decodificacion (tokens/s) | ~18,4 | 18,7 | Ryzen AI 9 HX 370, FastFlowLM |
| Contexto probado | 8 192 tokens | 8 192 tokens | Registro por defecto de FastFlowLM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte de que la cuantización puede alterar las cifras de rechazo en cualquier dirección.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 series y posteriores (probado en Ryzen AI 9 HX 370). No funciona en GPU ni CPU.
- VRAM: no aplica; el modelo se ejecuta en la NPU. El repositorio ocupa 14,5 GB en disco.
- No cabe en GPU consumer ni en GPU de datacenter: el formato Q4NX solo lo carga FastFlowLM sobre XDNA 2.
- Despliegue: FastFlowLM 1.0.15 o superior en Linux (`flm run` o `flm serve` con `--model-dir`, `--family gpt-oss` y `--xclbin-folder GPT-OSS-20B-NPU2`); para versiones anteriores o instalación registrada, la herramienta comunitaria `flm-add` (versión 0.2.0).
- No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: ~18,4 tokens/s de decodificación en Ryzen AI 9 HX 370 (stock: 18,7 tokens/s). No se proporcionan datos de latencia de prefill.
- Windows no fue probado según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| GPT-OSS-20B-heretic-ara-v4-NPU2 (este) | 20B MoE | 8 192 tokens probados | Q4NX, FastFlowLM, NPU XDNA 2 | Apache 2.0 | Rechazos 9/100; ~18,4 tok/s en HX 370 |
| openai/gpt-oss-20b (stock) | 20B MoE | no disponible en esta ficha | safetensors/GGUF/MXFP4 segun distribucion | Apache 2.0 | Rechazos 98/100; ~18,7 tok/s en el mismo runtime NPU |
| p-e-w/gpt-oss-20b-heretic-ara-v4 | 20B MoE | no disponible | safetensors (modelo base de esta conversion) | Apache 2.0 | Mismo uncensoring; PIQA 0,7742 |
| GPT-OSS-20B oficial de FastFlowLM | 20B MoE | 8 192 tokens (registro) | Q4NX, FastFlowLM | Apache 2.0 | Version stock para NPU; sin modificacion heretic |

## Limitaciones y advertencias

- Contenido sensible: el modelo puede generar material dañino, ofensivo o falso que otros modelos rechazan; el despliegue necesita una capa de moderación propia.
- Los rechazos se reducen, no se eliminan (9/100 según p-e-w); la cuantización a Q4NX puede modificar esa cifra.
- El efecto de la abliteration sobre capacidades generales es desconocido más allá del dato de PIQA.
- Solo funciona en NPU AMD XDNA 2 con FastFlowLM en Linux; no es GGUF y no carga en Transformers, llama.cpp ni Ollama.
- Conversión no oficial, sin afiliación con OpenAI, p-e-w, AMD ni FastFlowLM.
- La model card advierte de que FastFlowLM no puede verificar que los archivos coincidan con los kernels stock; usar `--tag` en `flm-add` para no sobrescribir la entrada stock `gpt-oss:20b`.
- Con `flm-add`, FastFlowLM busca los kernels de todos los modelos en `~/.config/flm/xclbins/`, lo que puede impedir que carguen los modelos propios de FastFlowLM (observado con Qwen3.5-9B en FastFlowLM 1.0.15).
- Contexto limitado a 8 192 tokens en la configuración probada; idiomas soportados no disponibles.
- Riesgo de alucinación heredado del modelo base; sin datos específicos de benchmarks de razonamiento o código en esta conversión.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/istitov/GPT-OSS-20B-heretic-ara-v4-NPU2
- Modelo base (p-e-w): https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara-v4
- Modelo original (OpenAI): https://huggingface.co/openai/gpt-oss-20b
- FastFlowLM (repositorio): https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Coleccion de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
