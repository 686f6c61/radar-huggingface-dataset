# ggufvault/OpenSkydive-9B-preview-i1-GGUF

## Resumen
OpenSkydive-9B-preview-i1-GGUF es la versión cuantizada en formato GGUF (perfil `IQ4_XS` con protección de tensores `Q8_0`) del modelo approximatelabs/OpenSkydive-9B-preview, un vision-language model de 9,41B parámetros orientado a computer-use, control de escritorio y políticas motoras ("motor-policy"), con linaje directo de LumineResearch/Lumine2. La cuantización la publica ggufvault con el flujo iMatrix de llama.cpp, pensando en despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Arquitectura `Qwen3_5ForConditionalGeneration`, plantilla ChatML preparada para modo thinking y soporte declarado de tool/function calling.

Su relevancia ahora radica en que acerca un modelo VLM de agentes de escritorio con detección de imágenes y vídeo a hardware de consumo: el repo GGUF ocupa 6,2 GB, con 1.589 descargas desde el 21 de diciembre de 2026 (última actualización del 29 de diciembre). Es una research preview con licencia `other`, no un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer condicional multimodal, texto+visión; identificación exacta de capas no disponible) |
| Parámetros totales | 9.197.093.888 en el checkpoint base (≈9,2B; la model card indica 9,41B) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (i1-GGUF / iMatrix); el repo hermano ggufvault/OpenSkydive-9B-preview-GGUF ofrece estáticos Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | other (no comercial? no disponible; consultar términos del autor) |
| Formato de pesos | GGUF (llama.cpp), además de safetensors en el modelo base |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), `--jinja` preparada (8.106 caracteres); EOS `<|im_end|>`, `<|im_start|>` |
| Calibración | iMatrix, perfil `kaggle_27b_q8`, corpus de referencia `bartowski_v6` |
| Tamaño del repo | 6,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo base usa la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer condicional multimodal: el template Jinja incrustado maneja mensajes de sistema, usuario y asistente, renderiza imágenes mediante tokens especiales de visión (`<|vision_start|><|image_pad|><|vision_end|>`) y vídeo (`<|vision_start|><|video_pad|><|vision_end|>`), y admite contenido estructurado en listas. No explota prefijo implícito de thinking (`add_non_thinking_prefix=False`), aunque la plantilla está declarada como "Thinking-Ready". El linaje es LumineResearch/Lumine2, presentado en la model card con figuras de evaluación sobre 35 juegos ("35 evaluated games"), lo que apunta a entrenamiento orientado a agentes interactivos y control de entorno.

La cuantización de ggufvault es una conversión de pesos, no un entrenamiento: aplica cuantización no lineal compacta IQ4_XS con iMatrix usando una mezcla híbrida de calibración (`bartowski_v6`: chat multi-turno, tool calling, CoT matemático con GSM8K y código Python de `python_code_instructions_18k_alpaca`, más `OpenHermes-2.5`). Se protegen tensores de salida y embeddings en `Q8_0`. No se dispone de datos de tokens de entrenamiento, composición del dataset original, ni si hubo RLHF/DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento con etiquetas think (plantilla preparada, sin prefijo obligatorio).
- Comprensión de imágenes y vídeo: la plantilla de chat cuenta y renderiza ambos tipos de contenido.
- Tool calling / function calling en formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` con bloque `# Tools`.
- Agentes de múltiples pasos para control de escritorio y GUI (tags `computer-use`, `gui-agent`, `desktop-control`).
- Uso orientado a "motor-policy" y operación "real-time" según metadatos.
- Conversación multi-turno (pipeline `conversational`).
- Capacidades multilingües: no disponible.

## Casos de uso
- Automatización de escritorio con agentes GUI: el modelo puede recibir capturas de pantalla como entrada de visión y emitir acciones de control a través de su soporte de tool calling; la cuantización IQ4_XS permite ejecutarlo en la misma máquina que controla.
- Pilotos de pruebas E2E de aplicaciones de escritorio: integrar el VLM en un bucle observación-acción acelera la generación de scripts de prueba para interfaces gráficas.
- Asistente local de operación sobre VM de desarrollo: un agente que ve la pantalla y llama a herramientas de sistema (ficheros, terminal, lanzadores) sin salir del portátil.
- Evaluación de políticas de control en entornos simulados tipo juego: las evaluaciones de Lumine2 sobre 35 juegos sirven de base para probar agentes en tareas de decisión.
- Chat técnico con adjunto de capturas: la plantilla ChatML maneja contenido mixto texto-imagen y vídeo, útil para diagnóstico remoto de errores mostrados en pantalla.
- Integración en herramientas de escritorio (Jan, Open WebUI, LM Studio): despliegue directo como endpoint local compatible con `endpoints_compatible`, especialmente en modo thinking para problemas de varios pasos.
- Prototipado de asistentes con tool calling sobre APIs internas, aprovechando el formato de bloque `# Tools` y la plantilla ya incluida en el GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numéricos en la información disponible. La model card referencia figuras de evaluación de Lumine2 sobre 35 juegos y un diagrama general, sin cifras textuales; esos datos serían del modelo base sin cuantizar y no deben extrapolarse a IQ4_XS.

## Requisitos de hardware
- VRAM estimada: en torno a 5-6 GB para el fichero IQ4_XS (repo de 6,2 GB) más el overhead de contexto KV; un Q8_0 requeriría ~9-10 GB y un Q4_K_M ~5,5 GB, según los ficheros del repo hermano.
- GPU recomendadas: RTX 4090 / RTX 4080 para contexto largo y vision con holgura; RTX 3080/4070 (12-16 GB) suficiente; A100/H100 no son necesarias salvo en producciones de alto throughput.
- Cabe en GPU de consumo: sí, cualquier GPU con ≥8 GB VRAM; en 6-8 GB encajaría con ventana de contexto corta y resolución de imagen reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; vLLM y TGI no están validados para GGUF en esta publicación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| OpenSkydive-9B-preview-i1-GGUF (este) | ≈9,2B | no disponible | VLM + computer-use/GUI agent | other | GGUF (IQ4_XS) |
| approximatelabs/OpenSkydive-9B-preview | ≈9,2B | no disponible | VLM + computer-use | other | safetensors |
| ggufvault/OpenSkydive-9B-preview-GGUF | ≈9,2B | no disponible | VLM cuantizado estático | other | GGUF (Q8/Q6/Q5/Q4) |
| LumineResearch/Lumine2 | no disponible | no disponible | Agente interactivo (linaje) | no disponible | safetensors |

Otras alternativas de VLM de ~9B orientadas a agentes GUI no se detallan en la información disponible.

## Limitaciones y advertencias
- Licencia `other`: las condiciones exactas de uso comercial no están publicadas en la información disponible; verificar antes de desplegar.
- Es una "research preview" del modelo base y no incluye garantías de fiabilidad para producción.
- La cuantización IQ4_XS introduce degradación frente al modelo en precisión completa; no hay evals posteriores a la cuantización.
- Riesgo de alucinación en tool calling y acciones sobre escritorio: una llamada errónea puede provocar cambios no deseados en el sistema; usar aislamiento (VM/sandbox).
- Longitud de contexto, idiomas soportados y composición del entrenamiento no disponibles, lo que limita evaluar sesgos y cobertura lingüística.
- El soporte de imagen y vídeo depende de que el runtime procese correctamente los tokens de visión; en llama.cpp/Ollama la compatibilidad de VLM en GGUF puede variar.
- No se publican números de benchmark ni de cuantización verificados por el autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-i1-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Repo hermano con cuantizaciones estáticas: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-GGUF
- Linaje Lumine2: https://huggingface.co/LumineResearch/Lumine2
- Perfil ggufvault: https://huggingface.co/ggufvault
- Asset de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
