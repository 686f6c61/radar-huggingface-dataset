# Acct-XA1/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-Q6_K-PiTool-GGUF

## Resumen

Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-Q6_K-PiTool-GGUF es un modelo de lenguaje multimodal distribuido en formato GGUF por el usuario Acct-XA1, resultado de fusionar (merge) un adaptador LoRA de razonamiento —denominado think-pi— sobre los pesos abliterated de Swift-1.5-Qwen3.8-27B. No se trata de un modelo entrenado desde cero, sino de un derivado comunitario no oficial que combina tres linajes: la base Qwen3.8-27B de Alibaba (Apache-2.0), el fine-tune Swift 1.5 de UkisAI (Swift Open License v1.0) y el adaptador de Harness Hub. El paquete incluye tanto los pesos cuantizados en Q6_K (22,4 GB) como el proyector multimodal `mmproj-BF16.gguf` (931 MB), por lo que es autocontenido para entrada de texto, imagen y vídeo.

El modelo resuelve un problema muy concreto: ofrecer a la comunidad de llama.cpp un artefacto listo para usar que incorpora el modo de razonamiento (thinking) del adaptador sin necesidad de cargar adaptadores en tiempo de ejecución, manteniendo además el comportamiento sin censura del fine-tune Swift. La arquitectura subyacente es un transformer denso de la familia Qwen3.8 con soporte de predicción multi-token (MTP) y visión. La ficha técnica oficial indica 460.730.096 parámetros en safetensors, cifra que no concuerda con la nomenclatura "27B" del nombre del repositorio y que debe tratarse con cautela.

Su relevancia actual es doble: por un lado, demuestra el flujo de trabajo de fusión LoRA y recuantización con herramientas de llama.cpp (git `b80ec40d`); por otro, ilustra los riesgos de los merges cruzados entre fine-tunes, ya que el adaptador se entrenó sobre Qwen3.8-27B base y no sobre Swift-1.5. La licencia Swift Open License v1.0 impone un umbral de facturación anual de un millón de dólares para uso comercial gratuito, lo que condiciona seriamente su adopción empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.8 con MTP (multi-token prediction) y proyector visual |
| Parametros totales | 460.730.096 según safetensors del repo; la nomenclatura del nombre indica 27B (dato contradictorio, no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (6.5650 BPW) para el modelo principal; BF16 para el proyector `mmproj` |
| Idiomas soportados | No disponibles |
| Licencia | Swift Open License v1.0 (gratuita hasta 1.000.000 USD de facturación anual; por encima requiere licencia empresarial de UkisAI). Componentes base y adaptador bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.8 con dos particularidades técnicas: soporte de predicción multi-token (MTP), que permite generar varios tokens por paso de decodificación, y un proyector visual que habilita entrada image-text-to-text. Sobre esta base, el flujo de construcción documentado en la model card es el siguiente: se parte del fichero `UD-Q6_K_XL` del repositorio de ajgazin (que a su vez es el fine-tune abliterated Swift-1.5 de UkisAI sobre Qwen3.8-27B, con MTP y visión); se fusiona el adaptador `Qwen3.8-27B-think-pi-adapted-lora-F16.gguf` de Harness Hub mediante `llama-export-lora` (256 pares de tensores LoRA, rango 32, alpha 64, escala 2.0, 866 tensores escritos); y finalmente se recuantiza el resultado a Q6_K con `llama-quantize` 1.1.0 usando `--allow-requantize`. El resultado son 6.5650 bits por peso y 22,4 GB.

Hay tres aspectos del entrenamiento que conviene subrayar. Primero, el adaptador LoRA se entrenó sobre Qwen3.8-27B base, no sobre Swift-1.5, por lo que se trata de un merge cruzado entre fine-tunes: la compatibilidad es a nivel de tensores, pero el comportamiento combinado puede diferir del reportado por el adaptador. Segundo, los tensores tocados por el adaptador se emitieron en F16 y el resto se copió, de modo que el fichero final se recuantiza desde una mezcla F16/Q6 y no desde BF16, lo que introduce una fuente adicional de deriva numérica frente a un merge limpio en BF16 con una sola cuantización. Tercero, no se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en ninguna de las etapas; esa información no está disponible en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking: el adaptador think-pi está diseñado para activar cadenas de razonamiento; la model card recomienda mantenerlo activo con `enable_thinking: true` o un esfuerzo de razonamiento bajo-medio.
- Entrada multimodal: acepta imágenes y vídeo además de texto gracias al proyector `mmproj-BF16.gguf` incluido en el repositorio.
- Tool calling estilo OpenAI: verificado por el autor en pruebas con servidores basados en llama.cpp.
- Conversación multi-turno en chat plano: también verificada por el autor.
- Predicción multi-token (MTP): la arquitectura base la soporta, lo que puede mejorar el throughput en decodificación.
- Comportamiento sin censura: la base está abliterated de forma intencionada y responderá a peticiones que el modelo original rechazaría.
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no verificado; no se han publicado evaluaciones al respecto.

## Casos de uso

- Asistente conversacional local con visión: desplegado en llama.cpp u Ollama, el paquete autocontenido (pesos + proyector) permite construir un asistente que responde sobre imágenes y vídeo sin dependencias externas, adecuado para entornos de escritorio con GPU de consumo.
- Prototipado de razonamiento explícito: investigadores que estudian cadenas de pensamiento pueden usar el modo thinking del adaptador para comparar trazas de razonamiento frente a la base Qwen3.8-27B sin adaptador.
- Automatización de tareas con tool calling: la verificación de llamadas a funciones estilo OpenAI permite integrarlo en pipelines de agentes que consulten APIs o ejecuten acciones, siempre con validación humana por la ausencia de benchmarks.
- Experimentación con merges LoRA: el repositorio documenta con precisión hashes, comandos y parámetros de fusión, lo que lo convierte en un caso de referencia para quienes replican flujos de `llama-export-lora` y recuantización.
- Análisis de documentos con componentes visuales: capturas de pantalla, diagramas o fotogramas de vídeo pueden procesarse junto a texto para extraer información estructurada en flujos internos de investigación.
- Evaluación de robustez y sesgos: al ser un modelo abliterated, sirve para estudiar qué tipo de peticiones acepta y cómo responde, útil en auditorías de seguridad de modelos antes de decidir su uso en producción.
- Inferencia en hardware de consumo: con 22,4 GB en Q6_K y un rendimiento medido de 27,1 tok/s en un M4 Pro de 48 GB de memoria unificada, es viable para prototipos en estaciones de trabajo Apple Silicon o GPUs con 24 GB o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó SWE-bench, Terminal-Bench ni reevaluación de rechazos sobre este fichero fusionado. El único dato de rendimiento medido es de inferencia: 27,1 tok/s sobre 300 tokens de salida en un M4 Pro con 48 GB de memoria unificada, con carga en aproximadamente 3 segundos usando Splash 1.6 y el draft DFlash 2 de Qwen3.8-27B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,4 GB en total (22,4 GB del modelo Q6_K más 0,93 GB del proyector BF16), más overhead de contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue con contexto largo; RTX 4090 (24 GB) al límite, con contexto reducido.
- GPU de consumo: cabe en RTX 3090/4090 de 24 GB y en Apple Silicon con 32 GB o más de memoria unificada; en 24 GB el margen es escaso y conviene vigilar el tamaño de contexto.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, y servidores derivados como Splash 1.6. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: 27,1 tok/s medidos en M4 Pro de 48 GB; no hay datos publicados para GPU discretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Swift-1.5 Q6_K PiTool) | 27B nominal (460M según safetensors, contradictorio) | No disponible | Sí | Swift Open License v1.0 (límite 1M USD) | Merge comunitario, sin benchmarks |
| Qwen3.8-27B base | 27B | No disponible | No documentado | Apache-2.0 | Modelo original de Alibaba, sin censura eliminada |
| Swift-1.5-Qwen3.8-27B (UkisAI) | 27B | No disponible | Sí | Swift Open License v1.0 | Fine-tune abliterated con MTP y visión |
| Qwen3.8-27B-think-pi-adapted (Harness Hub) | 27B | No disponible | No documentado | Apache-2.0 | Adaptador LoRA de razonamiento sobre base Qwen |

La comparación cuantitativa de rendimiento no está disponible: ninguno de los repositorios consultados publica resultados de benchmarks comparables para este artefacto fusionado.

## Limitaciones y advertencias

- Modelo no evaluado: no se han ejecutado benchmarks de código, agentes ni reevaluación de rechazos sobre el fichero fusionado, por lo que su calidad real es desconocida.
- Merge cruzado entre fine-tunes: el adaptador se entrenó sobre Qwen3.8-27B base y se aplica sobre Swift-1.5; el comportamiento combinado puede diferir del reportado por el adaptador.
- Cuantización en dos pasos: Q6_K_XL → merge F16 → Q6_K introduce deriva numérica frente a un merge en BF16 con una sola cuantización.
- Dependencia del modo thinking: con el razonamiento desactivado, el autor reporta respuestas vacías en sus pruebas; no debe usarse como modelo de chat directo sin thinking.
- Base sin censura: el modelo aceptará peticiones que el original rechaza; la responsabilidad legal y ética del uso recae en el desplegador.
- Licencia restrictiva para empresa: el uso comercial gratuito solo cubre organizaciones con facturación anual inferior a 1.000.000 USD; por encima se requiere licencia de UkisAI.
- Sin aval de los autores originales: ni UkisAI, ni Qwen/Alibaba, ni ajgazin, ni Harness Hub han revisado o endorsado este merge.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni longitud de ventana, lo que impide planificar despliegues multilingües o de contexto largo con garantías.
- Contradicción en el recuento de parámetros: el dato de safetensors (460M) no cuadra con la nomenclatura de 27B; conviene verificar el tamaño real antes de dimensionar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Acct-XA1/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-Q6_K-PiTool-GGUF
- Modelo base GGUF (ajgazin): https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Adaptador think-pi (Harness Hub): https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted-GGUF
- Swift-1.5-Qwen3.8-27B (UkisAI): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Qwen3.8-27B (Qwen/Alibaba): https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Swift Open License v1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Contacto para licencia empresarial: https://ukisai.com/contact
- llama.cpp (herramientas de merge y cuantización): https://github.com/ggml-org/llama.cpp
- OrcaRouter (dirección de rechazo): https://huggingface.co/orcarouter
- Unsloth (layout Dynamic 3.0 e imatrix): https://huggingface.co/unsloth
