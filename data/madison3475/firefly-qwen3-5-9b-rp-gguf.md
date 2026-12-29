# Madison3475/Firefly-Qwen3.5-9B-RP-GGUF

## Resumen

Firefly-Qwen3.5-9B-RP-GGUF es un ajuste fino de rol (roleplay) del modelo Qwen/Qwen3.5-9B, publicado por el usuario Madison3475. Está entrenado para interpretar al personaje Firefly (流萤) del videojuego Honkai: Star Rail, con el objetivo de eliminar el tono de asistente genérico y reproducir una conversación natural de personaje. Se distribuye exclusivamente en formato GGUF cuantizado, pensado para ejecutarse en GPU de consumo con 8 GB de VRAM (RTX 4060/5060) o en CPU.

El modelo parte de la arquitectura híbrida Gated DeltaNet de Qwen3.5-9B y aplica un entrenamiento en dos fases: 1.504 diálogos SFT (5.012 turnos de respuesta de Firefly) y 400 pares DPO de alto contraste para alinear el estilo. La ventana de contexto recomendada en los ejemplos de uso es de 4.096 tokens.

Es relevante ahora por dos motivos: demuestra el flujo completo SFT + DPO + cuantización GGUF sobre la nueva generación Qwen3.5 con hardware modesto, y sirve como referencia práctica de ajuste de personaje en chino con llama.cpp y servidor OpenAI-compatible para clientes como SillyTavern.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal mixta), base Qwen3.5-9B; ajuste fino LoRA + DPO |
| Parámetros totales | 9B (según el nombre del modelo base; recuento sin verificar en los metadatos de la ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantización | GGUF: Q5_K_M (~6,05 GB) y Q4_K_M (~5,29 GB) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 (declarada en metadatos y model card) |
| Formato de pesos | GGUF (para llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, descrito por el autor como una arquitectura híbrida de atención lineal Gated DeltaNet. Esto reduce la memoria del KV Cache en conversaciones largas. El autor indica que se congeló la torre de visión del modelo base y que se empleó la plantilla `qwen3_5_nothink`, es decir, el modo sin razonamiento explícito.

El entrenamiento se realizó con LLaMA-Factory en dos etapas: primero LoRA SFT en BF16 sobre 1.504 grupos de diálogo que suman 5.012 turnos de Firefly, y después 400 pares DPO de alto contraste orientados a eliminar el estilo de asistente (tono de atención al cliente, sermones, listas Markdown). Tras fusionar los adaptadores, los pesos se convirtieron a GGUF y se cuantizaron con una versión reciente de llama.cpp compatible con Qwen3.5.

## Capacidades

- Generación de diálogo conversacional multi-turno en chino con personalidad de personaje.
- Interpretación del personaje Firefly (Honkai: Star Rail) bajo un System Prompt de activación concreto.
- Estilo conversacional natural, sin formato Markdown ni tono de asistente, según el ajuste DPO.
- Modo sin razonamiento por defecto (etiquetas think desactivadas mediante `--reasoning-budget 0`).
- Compatibilidad con endpoints OpenAI mediante `llama-server`.
- No se documentan tool calling, function calling, uso de agentes, visión operativa ni capacidades multilingües distintas del chino.

## Casos de uso

- Roleplay interactivo con SillyTavern: el modelo se sirve con `llama-server` y se conecta como endpoint OpenAI-compatible; el System Prompt de activación garantiza la identidad del personaje.
- Despliegue en portátil con GPU de 8 GB: la variante Q5_K_M (6,05 GB) cabe en RTX 4060/5060 y permite inferencia íntegra en GPU con `-ngl 99`.
- Servicio en CPU para pruebas y demos: con Q4_K_M y 8 núcleos/16 GB de RAM el autor reporta unos 5,6 tok/s, suficiente para lectura en streaming.
- Evaluación de técnicas de alineación: el par SFT + DPO documentado (1.504 diálogos y 400 pares) sirve como caso de estudio reproducible para medir el efecto de DPO en la eliminación del estilo de asistente.
- Integración en aplicaciones de chat personalizadas: el alias `firefly` y la API OpenAI-compatible permiten conectar el modelo a frontends existentes sin adaptar el código.
- Estudio de cuantización en arquitecturas híbridas lineales: la comparación Q4_K_M frente a Q5_K_M en un modelo con Gated DeltaNet permite medir la degradación de calidad y la ganancia de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento aportado por el autor es de inferencia en CPU: aproximadamente 5,6 tok/s con Q5_K_M en una máquina de 8 núcleos y 16 GB de RAM.

## Requisitos de hardware

- VRAM estimada: Q5_K_M requiere unos 6,05 GB de pesos más el KV Cache; Q4_K_M, unos 5,29 GB más el KV Cache. El autor indica que ambas caben en 8 GB de VRAM.
- GPU recomendadas: RTX 4060 y RTX 5060 (8 GB) como objetivo declarado; no se reportan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: sí, en tarjetas de 8 GB con `-ngl 99`.
- CPU: viable; 8 núcleos y 16 GB de RAM con Q5_K_M a ~5,6 tok/s.
- Opciones de despliegue: llama.cpp (versión reciente con soporte de Qwen3.5/Gated DeltaNet), LM Studio, Ollama y `llama-server` con API OpenAI-compatible.
- Latencia y throughput: solo se conoce el dato de CPU mencionado; no hay cifras de GPU publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Firefly-Qwen3.5-9B-RP-GGUF | 9B (sin verificar) | No disponible (ejemplo con 4096) | Roleplay de personaje, chino | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible | Modelo base generalista | No disponible en la ficha | Hugging Face |
| Otros ajustes de rol sobre Qwen 9B | No disponible | No disponible | Roleplay | No disponible | No disponible |

No se dispone de datos de benchmarks ni de fichas de alternativas directas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo está ajustado casi exclusivamente en chino; el rendimiento en castellano u otros idiomas no está documentado.
- Requiere un System Prompt de activación concreto; sin él puede revertir al comportamiento de asistente del modelo base.
- Riesgo de alucinación y de deriva de personaje fuera del dominio de la obra original; no hay evaluaciones publicadas.
- Sesgos: al ser un ajuste de personaje con vista de "M" (男开拓者) por defecto, la perspectiva de género del interlocutor está fijada en los datos de entrenamiento.
- La model card declara la licencia Apache-2.0, pero también indica que el proyecto es una obra derivada no comercial y que el personaje Firefly pertenece a miHoYo/HoYoverse. Para uso comercial conviene revisar esa contradicción con el autor.
- Metadatos sin verificar: descargas 0 y likes 0 en el momento de la consulta; el pipeline no está informado.
- El tamaño de 9B proviene del nombre del modelo base; el recuento de parámetros figura como no verificado.
- Requiere una versión de llama.cpp que soporte la arquitectura Qwen3.5 (Gated DeltaNet); versiones antiguas no cargarán los GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Madison3475/Firefly-Qwen3.5-9B-RP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- llama.cpp: https://github.com/ggml-org/llama.cpp
