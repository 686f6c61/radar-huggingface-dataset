# AlekseyCalvin/LFM3-VL-2B-3D-Coder

## Resumen

LFM3-VL-2B-3D-Coder es un ajuste fino supervisado del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollado de forma independiente por AlekseyCalvin. Su objetivo es especializar un modelo de 1,92B parámetros en la generación de escenas 3D ejecutables en Three.js y de assets exportables en formato GLB a partir de instrucciones en lenguaje natural. Se trata de una reproducción cuasi-homóloga y extensión del trabajo ccore/Qwen3.5-4B-3D-Coder, pero apuntando a un modelo con menos de la mitad de parámetros (1,92B frente a 4,6B) y con mejor rendimiento reportado en las evaluaciones del autor.

El modelo parte de la arquitectura LFM3-VL de Liquid AI, que combina un codificador visual con un modelo de lenguaje con ventana de contexto de 128K tokens y modo de razonamiento mediante etiquetas think. El ajuste se realizó con QLoRA de alto rango (r=64, α=128) sobre cuantización NF4 de 4 bits, con el codificador visual congelado y entrenando únicamente módulos del modelo de lenguaje. La innovación técnica principal es el uso de DFT (Dynamic Fine-Tuning), una reformulación del objetivo de entropía cruzada que repondera la pérdida por token, implementada nativamente en TRL 1.17.1.

Es relevante ahora porque demuestra que un modelo de 2B puede especializarse en un dominio de código muy concreto (generación de escenas Three.js y assets GLB) con un coste de entrenamiento contenido (una A100 de 80 GB, una época, 1.359 pasos de optimizador) y sin ninguna etapa de RL. El repositorio incluye el adaptador LoRA, los pesos fusionados en bf16, checkpoints intermedios cada 10 pasos, una cuantización GGUF Q4_K_M y un informe técnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (codificador visual + modelo de lenguaje transformer, `Lfm3VlForConditionalGeneration`) |
| Parametros totales | 1,92B (modelo base); 65.874.944 parámetros entrenables en el adaptador LoRA (3,32%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (modelo base); ejemplos de entrenamiento de hasta 66.831 tokens |
| Tipos de cuantizacion | NF4 4-bit (QLoRA, double quant) para entrenamiento; GGUF Q4_K_M para inferencia; bf16 para pesos fusionados |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (merged bf16 y adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3-VL de Liquid AI, un modelo multimodal de tipo image-text-to-text que procesa imágenes y texto y genera texto. El ajuste fino se aplicó exclusivamente sobre el modelo de lenguaje: el codificador visual quedó congelado. Los módulos objetivo del LoRA fueron `q_proj, k_proj, v_proj, o_proj, gate_proj, in_proj, out_proj, w1, w2, w3`, incluyendo el `gate_proj` de atención por cabeza característico de Liquid AI. Se usó QLoRA con bitsandbytes NF4, doble cuantización y cómputo en bf16, con r=64, α=128, dropout 0 y sin sesgo.

El entrenamiento empleó DFT (Dynamic Fine-Tuning, ICLR 2026, arXiv:2508.05629), que repondera la pérdida por token multiplicándola por `log_probs.exp().detach()`, calculada con una cabeza LM fusionada y troceada que evita materializar todos los logits. La pérdida se aplicó solo a los turnos del asistente (etiquetas pre-enmascaradas con marcadores `{% generation %}` de ChatML). Los datos fueron los 3.933 ejemplos de entrenamiento de ccore/ThreeJS-3D-Scenes más 1.500 ejemplos muestreados aleatoriamente (seed=42) de ccore/ThreeJS-3D-GLB-Assets, sin truncamiento (`max_length=None`). Se entrenó una época con AdamW fusionado, LR pico 1e-4, decaimiento coseno, 59 pasos de warmup, weight decay 0.01 y batch efectivo de 4 (micro-batch 1 con acumulación de 4), lo que dio 1.359 pasos de optimizador. El pico de VRAM fue de unos 45 GB en una NVIDIA A100-SXM4-80GB, con un rendimiento aproximado de 24 s por paso y 4.000 tokens/s. No se usó ninguna etapa de RL.

## Capacidades

- Generación de código Three.js: produce escenas 3D ejecutables en HTML a partir de instrucciones en lenguaje natural, usando únicamente el módulo ES core de Three.js 0.160.0.
- Generación de assets GLB: crea assets exportables en formato GLB orientados a flujos de trabajo con Godot, con un segundo system prompt específico.
- Entrada multimodal image-text-to-text: acepta imágenes además de texto, heredado del modelo base.
- Razonamiento con etiquetas think: mantiene el modo de razonamiento del modelo base, que debe permanecer activado para que emita el HTML tras razonar.
- Contexto largo: ventana de 128K tokens, con ejemplos de entrenamiento de hasta 66.831 tokens.
- Generación de código en un dominio estrecho: especializado en un único ámbito de código (escenas 3D y assets GLB), no en código general.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso más allá del modo think.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado rápido de escenas 3D: un desarrollador describe una escena (por ejemplo, "una habitación con una mesa y una lámpara") y el modelo genera el HTML con Three.js listo para abrir en el navegador, gracias a su especialización en el módulo core de Three.js 0.160.0.
- Generación de assets GLB para pipelines de Godot: el modelo produce assets exportables en GLB con el system prompt de Godot, adecuado para integrar en flujos de trabajo de videojuegos o visualización.
- Automatización de contenido 3D para demos y prototipos: permite generar variaciones de escenas a partir de instrucciones textuales, útil para equipos que necesitan maquetas 3D rápidas sin modelado manual.
- Herramienta educativa de Three.js: sirve para generar ejemplos de código Three.js comentados y ejecutables, útil en formación de desarrollo web 3D.
- Integración en asistentes de código especializados: puede incorporarse como backend de un asistente que traduzca descripciones de producto o conceptos en escenas 3D interactivas.
- Generación de escenas para visualización de datos o configuradores: el modelo puede producir escenas paramétricas a partir de descripciones, aprovechando su contexto de 128K para instrucciones detalladas.
- Investigación sobre especialización de modelos pequeños: sirve como caso de estudio reproducible de QLoRA + DFT sobre un modelo de 2B, con checkpoints y configuración completos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. El autor indica que la evaluación es cualitativa (escenas renderizadas) y no un benchmark uniforme de primer intento. La model card menciona un rendimiento reportado superior al de ccore/Qwen3.5-4B-3D-Coder, pero sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,92B, la cuantización GGUF Q4_K_M requiere del orden de 1,5-2 GB de VRAM, y los pesos bf16 fusionados del orden de 4 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100-SXM4-80GB con unos 45 GB de pico de VRAM a 67K tokens; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: previsiblemente sí con la cuantización GGUF Q4_K_M, aunque el autor no lo confirma.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`; llama.cpp para el GGUF, que requiere versión ≥ b11938 para soportar `Lfm3VlForConditionalGeneration`.
- Latencia y throughput: no disponibles para inferencia; durante el entrenamiento se reportan unos 4.000 tokens/s y 24 s por paso de optimizador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Adaptación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-3D-Coder | 1,92B | 128K | QLoRA r=64 + DFT | lfm1.0 | Hugging Face (repo propio) |
| ccore/Qwen3.5-4B-3D-Coder | 4,6B | no disponible | Full fine-tune + LoRA corto | no disponible | Hugging Face |
| LiquidAI/LFM3-VL-2B | 1,92B | 128K | modelo base | lfm1.0 | Hugging Face |

El autor reporta que este modelo supera al de ccore pese a tener menos de la mitad de parámetros, aunque no se aportan cifras de benchmark que lo respalden de forma cuantitativa.

## Limitaciones y advertencias

- Estudio exploratorio con datos sintéticos; la evaluación es cualitativa sobre escenas renderizadas, no un benchmark uniforme de primer intento.
- Las generaciones largas pueden entrar en bucle en el razonamiento think antes de emitir el HTML, por lo que a veces se requieren reintentos.
- LFM3-VL-2B no está recomendado por sus creadores para programación; este ajuste lo especializa en un dominio de código muy estrecho y no debe esperarse un rendimiento general de código.
- El GGUF requiere llama.cpp ≥ b11938 para soportar la arquitectura `Lfm3VlForConditionalGeneration`.
- Es necesario un presupuesto de salida amplio: los ejemplos de entrenamiento llegan a 66K tokens y un límite de 8K trunca el razonamiento antes de emitir el HTML.
- La licencia lfm1.0 puede imponer restricciones para uso comercial; conviene revisar el texto de la licencia antes de desplegar en producción.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas; no disponibles.
- El codificador visual está congelado, por lo que las capacidades visuales no se han adaptado al dominio 3D.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlekseyCalvin/LFM3-VL-2B-3D-Coder
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Trabajo de referencia: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Dataset de escenas: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset de assets GLB: https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets
- Paper DFT: https://arxiv.org/abs/2508.05629
