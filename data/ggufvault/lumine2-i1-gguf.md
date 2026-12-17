# ggufvault/Lumine2-i1-GGUF

## Resumen

Lumine2-i1-GGUF es un repositorio de cuantizaciones GGUF con matrices de importancia (imatrix) del modelo LumineResearch/Lumine2, un modelo de 9,65 B de parámetros orientado a agentes generalistas y agentes de juego con control de teclado y ratón en tiempo real. Lo publica el usuario ggufvault, que actúa únicamente como cuantizador; el modelo base y su linaje proceden de la familia Qwen3.5 (concretamente Qwen/Qwen3.5-9B según la model card).

El interés de esta publicación es práctico: ofrece variantes IQ4_NL, IQ4_XS, IQ3_M e IQ2_M calibradas con un corpus estratificado (chat multi-turno, tool calling, razonamiento matemático y código) para ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan u Open WebUI. El repo ocupa 21,4 GB e incluye el fichero de calibración `imatrix.dat`, lo que permite reproducir la cuantización.

La licencia es Apache 2.0 y los idiomas declarados son inglés y chino. El modelo está etiquetado como multimodal y con soporte de visión (la plantilla Jinja incluye marcadores de imagen y vídeo), así que conviene distinguir entre las capacidades del modelo base y las limitaciones reales de la inferencia GGUF en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (linaje Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9,65 B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M, IQ2_M (imatrix, tensor-locked `sota_protect`); versiones K-quant estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base no confirmado en esta ficha) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible. La model card indica que el modelo base es LumineResearch/Lumine2, con linaje Qwen/Qwen3.5-9B, y que se distribuye con una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con `--jinja`. La plantilla incluye manejo de contenido multimodal (imagen y vídeo) mediante tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que sugiere que el modelo base incorpora un codificador visual, aunque no se especifica su arquitectura.

El proceso de cuantizacion usa una matriz de importancia (imatrix) generada con llama.cpp sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, código y cadena de pensamiento). La composición declarada del dataset de calibración es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40 --chunk 512` (aproximadamente 20 480 tokens de calibración). No se aportan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset de preentrenamiento ni si hubo RLHF o DPO). El dataset asociado al modelo es LumineResearch/Lumine2-data.

## Capacidades

- Generación de texto en inglés y chino.
- Modo de razonamiento (etiquetas think) gestionado por la plantilla ChatML; la plantilla indica que no se antepone prefijo de razonamiento implícito (`add_non_thinking_prefix=False`).
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el mensaje de sistema.
- Orientación a agentes: etiquetas `generalist-agent` y `game-agent`.
- Control de teclado y ratón en tiempo real (etiqueta `keyboard-and-mouse`), pensado para agentes de juego.
- Capacidades multimodales declaradas (etiquetas `multimodal` y manejo de imagen y vídeo en la plantilla), sujetas a lo que soporte el runtime GGUF empleado.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp / Ollama / LM Studio.

## Casos de uso

- Agente de juego automatizado: el modelo está etiquetado como `game-agent` y `keyboard-and-mouse`, así que puede integrarse en un bucle de control que traduzca observaciones del entorno en acciones de teclado y ratón, con la latencia reducida que aportan las cuantizaciones IQ4 en GPU de consumo.
- Asistente de escritorio en local con tool calling: usando la plantilla ChatML con bloque `<tools>`, se puede conectar a herramientas (calendario, búsqueda, ejecución de comandos) sin salir del equipo, con privacidad total al no requerir API externa.
- Atención al cliente bilingüe inglés-chino: el modelo declara ambos idiomas y mantiene conversaciones multi-turno; la ventana de contexto real debe verificarse en el modelo base antes de fijar el tamaño máximo de historial.
- Generación y revisión de código en pipelines de CI/CD: la calibración incluye código Python (`iamtarun/python_code_instructions_18k_alpaca`), y el soporte de function calling permite invocar linters o ejecutores de tests como herramientas.
- Razonamiento matemático asistido: la calibración incorpora `openai/gsm8k` y el modo de razonamiento (etiquetas think) permite mostrar el paso a paso en problemas de aritmética y álgebra.
- Prototipado de agentes multimodales en local: la plantilla admite marcadores de imagen y vídeo, útil para experimentar con entrada visual en entornos controlados, siempre que el runtime GGUF elegido soporte el proyector multimodal correspondiente.
- Despliegue en estaciones de trabajo sin conexión: al distribuirse en GGUF con cuantizaciones IQ2/IQ3/IQ4, puede ejecutarse en portátiles o equipos sin GPU dedicada de gama alta mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la ficha; el repo completo ocupa 21,4 GB, por lo que una variante individual IQ4 se sitúa en el orden de 5-6 GB y una IQ2 en torno a 3-4 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas. Por tamaño de parámetros (9,65 B), cabría esperar buen funcionamiento en RTX 4090, RTX 3090, A100 o H100, pero el autor no publica cifras.
- GPU de consumo: las cuantizaciones IQ4_NL e IQ4_XS son las candidatas razonables para GPUs de 8-12 GB; IQ2_M para equipos con 4-6 GB de VRAM o inferencia en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. Compatible con `--jinja` para aplicar la plantilla ChatML embebida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lumine2-i1-GGUF | 9,65 B | No disponible | Apache 2.0 | GGUF en HF (este repo) | Cuantizaciones imatrix IQ4/IQ3/IQ2; orientado a agentes y juego |
| Qwen3.5-9B | 9 B (aprox.) | No disponible | No disponible en esta ficha | HF | Linaje declarado del modelo base |
| Lumine2 (base) | No disponible | No disponible | Apache 2.0 (heredada) | HF: LumineResearch/Lumine2 | Pesos sin cuantizar; referencia para comparar pérdida de calidad |
| Lumine2-GGUF (K-quants) | 9,65 B | No disponible | Apache 2.0 | HF: ggufvault/Lumine2-GGUF | Variantes Q8_0, Q6_K, Q5_K_M, Q4_K_M; alternativa a las IQ |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en inglés y chino, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se aportan evaluaciones de fidelidad; como cualquier modelo de 9,65 B, puede inventar hechos y llamadas a herramientas inexistentes.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara; los idiomas soportados son únicamente inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (Qwen3.5-9B) por si impone condiciones adicionales.
- Caveats de producción: las cuantizaciones IQ2_M e IQ3_M degradan notablemente la calidad frente a IQ4; para tareas de agentes con tool calling se recomienda IQ4_XS o superior. La capacidad multimodal declarada depende del runtime GGUF y del proyector, no solo del fichero de pesos. El recuento de parámetros aparece marcado como no verificado en la metadata de Hugging Face.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes K-quant: https://huggingface.co/ggufvault/Lumine2-GGUF
- Fichero de calibración: https://huggingface.co/ggufvault/Lumine2-i1-GGUF/resolve/main/imatrix.dat
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
