# LaertesAI/Telemach-1.5B-MLX-4bit

## Resumen
Telemach-1.5B-MLX-4bit es la cuantización oficial a 4 bits (group_size=64) del modelo LaertesAI/Telemach-1.5B, desarrollado por LaertesAI. Se trata de un modelo de generación de código en formato MLX, pensado para ejecutarse de forma nativa en Apple Silicon (M1/M2/M3/M4) mediante mlx-lm y LM Studio (MLX).

El modelo parte de Qwen2.5-Coder-1.5B-Instruct y se ha ajustado con GRPO y RLVR para actuar como trabajador de código local. Según la model card, mejora a la base en MBPP+ (+5.3 puntos) y HumanEval+ (+2.4 puntos), con una reducción del 91.4 % de tokens en la nube en los DAG de Penelope. Por su tamaño y cuantización es relevante ahora para desarrolladores que necesitan asistencia de código y autocompletado totalmente local en portátiles y equipos Apple sin depender de APIs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible explicitamente; el tag indica qwen2 y el modelo base es Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | No disponible (el nombre indica 1.5B; el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX, group_size=64 |
| Idiomas soportados | ingles y aleman (en, de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; existe tambien GGUF del modelo base |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna. Los tags indican `qwen2` y `qwen2.5-coder`, y el modelo indica que deriva de `Qwen2.5-Coder-1.5B-Instruct`. La cuantización se realiza con MLX a 4 bits con `group_size=64`, lo que permite ejecución nativa en Apple Silicon a traves de `mlx-lm` y LM Studio.

El ajuste se realizó con GRPO y RLVR (refuerzo con recompensas verificables), según los tags y la descripción. La model card reporta como innovación el ahorro de tokens en la nube (−91.4 %) cuando el modelo actúa como trabajador de código dentro de los DAG de Penelope, un harness en Rust del mismo autor. No se indican datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO adicionales.

## Capacidades
- Generación de código: Python y otros lenguajes, orientado a funciones y tareas de programación concretas.
- Autocompletado local en editores e integraciones con Cline, Roo Code, Continue.dev y OpenCode mediante servidor compatible con OpenAI.
- Modo agente de codificación: soporte de agentes y razonamiento multi-paso en integraciones con harnesses de programación.
- Inglés y alemán como idiomas declarados.
- Generación de texto conversacional y de código en formato `text-generation`.
- Integración con `mlx_lm.server` para exponer una API compatible con OpenAI en puerto local.
- No se documentan capacidades de visión, audio ni tool calling formal independiente.

## Casos de uso
- Autocompletado en el editor: configurar `mlx_lm.server` en un puerto local y apuntar extensiones como Continue.dev o Cline a esa URL para obtener sugerencias sin salir del portátil.
- Ahorro de costes de API: usar el modelo como primer escalón de un DAG de agentes en Penelope para reducir hasta un 91.4 % de tokens enviados a la nube, segun el autor.
- Desarrollo offline: asistencia de código en entornos sin conexión o con datos sensibles, ejecutando el modelo MLX en Apple Silicon con pesos en el equipo.
- Generación de funciones pequeñas: tareas como crear una cache TTL thread-safe, utilidades de validación o scripts de procesamiento, con la plantilla de prompt de la model card y `--temp 0.0`.
- Prototipado en LM Studio: cargar `LaertesAI/Telemach-1.5B-MLX-4bit` desde la búsqueda de LM Studio en macOS para probar prompts de código sin escribir código de servidor.
- Integración con OpenCode y Roo Code: exponer el modelo como endpoint compatible con OpenAI y configurar estas herramientas para agentes de programación local en flujos de edición multi-fichero.
- Evaluación comparativa de cuantizaciones: usar esta variante MLX 4-bit junto a la BF16 y la GGUF del autor para medir degradación por cuantización en HumanEval y MBPP+.

## Benchmarks y rendimiento
La model card publica los resultados de evaluación en BF16 (modelo completo) frente a la base `Qwen2.5-Coder-1.5B-Instruct`, obtenidos con `evalplus vllm --greedy`. No se publican resultados específicos para la variante MLX 4-bit.

| Benchmark | Qwen2.5-Coder-1.5B-Instruct (base) | Telemach 1.5B (BF16) | Delta |
|---|---:|---:|---:|
| HumanEval (164) | 70.1 % | 73.2 % | +3.1 pts |
| HumanEval+ (164) | 65.9 % | 68.3 % | +2.4 pts |
| MBPP (378) | 68.5 % | 72.5 % | +4.0 pts |
| MBPP+ (378) | 59.8 % | 65.1 % | +5.3 pts |

No se han publicado resultados de benchmarks de la cuantización MLX 4-bit en la información disponible.

## Requisitos de hardware
- VRAM unificada estimada: el repositorio pesa 0.9 GB; en Apple Silicon la cuantización MLX 4-bit debería ocupar en torno a ese tamaño en memoria unificada, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: equipos Apple Silicon M1, M2, M3 y M4, que son el objetivo nativo de MLX; no está pensado para GPU NVIDIA ni ROCm con esta variante.
- Consumer GPU: el modelo no está preparado para GPU consumer de NVIDIA con esta cuantización; la variante GGUF del autor es la alternativa para Ollama y LM Studio en esas plataformas.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.server`), LM Studio con el motor MLX en macOS, y GGUF para Ollama o LM Studio fuera de MLX.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares
La información disponible solo compara de forma explícita con el modelo base estático del propio autor, no con terceros.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Telemach-1.5B-MLX-4bit | 1.5B (no verificado) | No disponible | Basado en BF16: HE 73.2 %, MBPP+ 65.1 % | Apache 2.0 | MLX safetensors 4-bit |
| Telemach-1.5B (BF16) | 1.5B (no verificado) | No disponible | HE 73.2 %, MBPP+ 65.1 % | Apache 2.0 | safetensors BF16 |
| Telemach-1.5B-GGUF | 1.5B (no verificado) | No disponible | No disponible para GGUF | Apache 2.0 | GGUF |
| Nostos-0.6B (MLX-8bit) | 0.6B | No disponible | No disponible | no disponible-en-la-ficha | MLX safetensors 8-bit |

No se dispone de comparativas con modelos de terceros (por ejemplo, otras versiones de Qwen2.5-Coder) en la información proporcionada.

## Limitaciones y advertencias
- La model card no publica evaluación de la cuantización MLX 4-bit; el rendimiento en HumanEval y MBPP+ mostrado corresponde al BF16 y la degradación por cuantización no está medida.
- Alcance lingüístico limitado a inglés y alemán; no se declara soporte de castellano.
- Longitud de contexto no documentada, lo que impide dimensionar tareas de edición sobre repositorios grandes.
- Riesgo de alucinación de APIs y firmas plausible pero incorrectas, habitual en modelos de 1.5B; conviene validar el código generado en CI.
- Las capacidades de tool calling y modo agente se infieren de los tags y del harness Penelope, no de una especificación formal en la ficha.
- No se describe el recuento de parámetros verificado, el dataset ni el número de tokens de entrenamiento, lo que limita la reproducibilidad.
- Licencia Apache 2.0 sin restricciones comerciales aparentes; revisar requisitos de atribución.

## Enlaces
- Hugging Face: https://huggingface.co/LaertesAI/Telemach-1.5B-MLX-4bit
- Modelo base BF16: https://huggingface.co/LaertesAI/Telemach-1.5B
- GGUF: https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Telemach 7B BF16: https://huggingface.co/LaertesAI/Telemach-7B
- Telemach 7B GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Nostos 0.6B BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Nostos 0.6B GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Nostos 0.6B MLX-8bit: https://huggingface.co/LaertesAI/Nostos-0.6B-MLX-8bit
- Demo Nostos 0.6B Tool Calling (WASM Arena): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Imagen de portada: https://huggingface.co/LaertesAI/Telemach-1.5B-MLX-4bit/resolve/main/assets/telemach-1.5b-hero.png
