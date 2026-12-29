# ibrahimkelly/IKELLY-24M

## Resumen
IKELLY-24M es un modelo de lenguaje decoder-only de 23.995.776 parámetros (22.422.912 sin contar los embeddings, que comparten entre entrada y salida) desarrollado por Ibrahim Kelly. Está entrenado por completo desde cero en PyTorch, con una arquitectura estilo Llama que combina GQA 3:1, RMSNorm, RoPE con partición simétrica y SwiGLU. La preentrenación se hizo en bfloat16 mixto sobre Apple M1 Pro (MPS), lo que da una idea de la escala buscada: un modelo educativo, auditable de principio a fin y ejecutable en un portátil.

Su interés inmediato es su carácter de "small language model" completamente transparente: tokenizador BPE byte-level propio con 4.096 tokens (256 bytes brutos + 3.836 merges + 4 tokens especiales), datos públicos (TinyStories), una ventana de contexto de 512 tokens entrenada hasta el límite y dos checkpoints nativos self-contained (base y chat). El base alcanza una loss de validación de 1,5612 (perplejidad 4,76) y el chat, tras un SFT sin fugas, queda en 0,7463. Para desarrolladores que quieran estudiar el ciclo completo de entrenar, alinear y servir un LLM mínimo sin dependencias pesadas, es una referencia útil.

El modelo no está pensado como un asistente general: su conocimiento del mundo proviene casi exclusivamente de TinyStories y de 1.212 conversaciones sintéticas curradas. Aun así, se publica con licencia MIT, pesos en safetensors compatibles con `LlamaForCausalLM` y un repositorio GitHub con todo el código de entrenamiento, tokenizer, CLI y UI web local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (12 capas, d_model 384, d_ff 1280 con SwiGLU, GQA 3:1, RMSNorm, RoPE theta 10.000, embeddings atados) |
| Parámetros totales | 23.995.776 (22.422.912 sin embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado a ventana completa) |
| Tipos de cuantización | no disponible (el autor no publica variantes GGUF ni cuantizadas; los pesos están en safetensors y checkpoints .pt en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`), checkpoints nativos `.pt` autocontenidos (`ikelly-base-24m.pt`, `ikelly-chat-24m.pt`) y tokenizador `ikelly_tokenizer.json` |

## Arquitectura y entrenamiento
IKELLY-24M es un decoder-only transformer convencional pero con elecciones modernas: 6 cabezas de query y 2 de KV (GQA 3:1, head_dim 64), RoPE con partición simétrica (half-split) y theta = 10.000, normalización RMSNorm en lugar de LayerNorm, y SwiGLU como activación en la MLP intermedia (d_ff = 1280 frente a los 384 de d_model). Los embeddings de entrada y salida están atados, lo que reduce el recuento efectivo de parámetros a 22,4 millones. El tokenizador es a medida: BPE byte-level con vocabulario de 4.096 tokens (256 bytes brutos + 3.836 merges + 4 especiales del chat template), entrenado con Unicode incluido.

La preentrenación usa un recorte de 120,1 MB de TinyStories-train: 30.140.788 tokens únicos, 1,2 épocas, 35,4 millones de tokens vistos. Se entrenó en Apple M1 Pro con MPS en bfloat16 con autocast, AdamW (lr = 1e-3 con coseno hasta 1e-4) y ventana de 512 tokens. La loss de validación final es 1,5612, con perplejidad 4,76 y un tramo estable de 4,54 en la base durante las posiciones 448..512. Para el ajuste supervisado de chat se generaron 1.212 conversaciones sintéticas únicas con 0 % de solapamiento entre train y validación, usando pérdida enmascarada normalizada por ejemplo y re-inicialización colapsada de tokens de rol; el val_loss resultante es 0,7463. No hay RLHF ni DPO.

## Capacidades
- Generación de texto corto en inglés, con estilo de cuento infantil por la naturaleza de TinyStories.
- Chat de un turno o varios cortos siguiendo un template de roles `<|system|>`, `<|user|>`, `<|assistant|>`, `<|endoftext|>`.
- Aritmética básica de una y dos cifras (según el autor, funciona en casos comunes; los dígitos largos no vistos son poco fiables).
- Recuerdo de nombres a lo largo de un diálogo corto (multi-turno limitado a 512 tokens totales).
- Generación condicional con prompts de sistema definidos; no tiene modo thinking.
- Compatibilidad directa con `LlamaForCausalLM` de `transformers` gracias al formato safetensors y al tokenizador empaquetado.
- No soporta tool calling, function calling, agentes, visión, audio ni multilingüismo (fuera de inglés).

## Casos de uso
- Educación y estudio de LLMs: el repo incluye entrenamiento, tokenizador, CLI y UI web local; se puede usar para reproducir el pipeline completo (tokenización BPE, preentrenación, SFT, chat template) en un portátil, algo difícil con modelos de tamaño comercial.
- Prototipado de chat local extremadamente ligero: con 24M parámetros y 512 tokens de contexto se puede servir en una raspberry, una CPU sin acelerador o un móvil para prototipos de UI conversacional sin enviar datos a la nube.
- Generación de cuentos infantiles cortos: el checkpoint base fue entrenado sobre TinyStories y produce historias coherentes de pocas frases; útil como generador de textos breves para entrenamiento de lectura o juegos infantiles.
- Evaluación de técnicas de SFT: el modelo sirve como base controlada (0 % de fuga, pérdida por ejemplo normalizada) para comparar métodos de ajuste de instrucciones sin incurrir en costes de GPU.
- Investigación sobre tokenizadores byte-level: al publicar el vocabulario de 4.096 tokens y los merges, se puede auditar cómo afecta el tokenizer a un dominio estrecho (cuentos) frente a tokenizadores generalistas.
- Pruebas de cuantización y aceleración: cuantizar un modelo de 24M permite medir métricas de latencia y perplejidad con modelos codec en CPU, o validar backends de inferencia alternativa (llama.cpp, ONNX) antes de escalar a un modelo mayor.
- Benchmark de referencia para comparaciones de "small language models": su perplejidad (4,76) y pérdida de chat (0,7463) son números reproducibles y verificables en el repo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de entrenamiento y validación:

| Métrica | Valor |
|---|---|
| Loss de validación (base) | 1,5612 |
| Perplejidad (base) | 4,76 |
| Perplejidad (base, posiciones 448..512) | 4,54 |
| Loss de validación (chat SFT) | 0,7463 |
| Tokens únicos en preentrenación | 30.140.788 |
| Tokens vistos | 35,4 millones |
| Conversaciones SFT | 1.212 |

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: unos 48 MB de pesos (24M × 2 bytes) más overhead de contexto y activaciones; cabe sin problemas en menos de 1 GB.
- GPU recomendadas: cualquiera que soporte bfloat16 o float16 (RTX 3060 en adelante, A100, H100, L4); también funciona en Apple Silicon vía MPS (fue entrenado en M1 Pro).
- Consumer GPU: cabe en cualquier GPU con 2 GB o más, e incluso en CPU sin GPU (la inferencia es de decenas de milisegundos por token en un portátil moderno).
- Opciones de despliegue: el propio CLI y UI web del repositorio `ikelly`; `transformers` con `LlamaForCausalLM`; cualquier runtime que cargue safetensors de Llama. El autor no publica archivos GGUF, así que llama.cpp u Ollama requieren conversión previa.
- Latencia y throughput: no disponibles de forma oficial. Por el tamaño (24M parámetros), la generación en un portátil M1 debería estar en el orden de decenas a centenares de tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IKELLY-24M | 24M | 512 | MIT | Hugging Face + GitHub (`ibrahimkelly/IKELLY`) | Tokenizador propio, código completo, entrenado en M1 Pro |
| TinyStories-33M (Eldan & Li, variantes comunitarias) | ~33M | 512 (varía) | MIT o CC-BY según variante | Modelo y repo de GPT-2 similar | Solo dominio cuentos infantiles, no SFT de chat estándar |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face | ~5,6× parámetros; mayor cobertura de conocimiento general |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face | ~45× parámetros; otra categoría, benchmarks públicos publicados |

No hay resultados comparativos publicados entre IKELLY-24M y estas alternativas; la comparación se limita a tamaño, contexto, licencia y disponibilidad.

## Limitaciones y advertencias
- Escala muy pequeña (24M parámetros): el conocimiento del mundo proviene casi exclusivamente de TinyStories más ~1.200 ejemplos de chat/QA/aritmética sintéticos, por lo que falla en preguntas factuales o de razonamiento general.
- Aritmética y entidades raras: el autor advierte que la aritmética de una y dos cifras funciona en casos comunes, pero los números de varias cifras no vistos y los nombres raros siguen siendo poco fiables.
- Sin alineación de seguridad ni RLHF: no debe desplegarse en entornos no confiables o de producción sin filtrado adicional.
- Contexto limitado a 512 tokens: las conversaciones largas y el recuerdo de nombres a largo plazo se degradan; el chat multi-turno está pensado para diálogos cortos.
- Solo inglés: no tiene capacidades multilingües, y el vocabulario de 4.096 tokens es muy reducido frente a tokenizadores generalistas.
- Riesgo de alucinación alto en temas fuera del dominio de cuentos infantiles; textos repetitivos o incoherentes son frecuentes fuera de distribución.
- Licencia MIT permiten uso comercial, pero el tamaño y la falta de evaluación no recomiendan su uso en aplicaciones con requisitos de precisión.
- Los checkpoints `.pt` nativos requieren el paquete `ikelly` del GitHub; los `.safetensors` solo funcionan con `transformers` si se usa el tokenizador publicado.
- No se han publicado benchmarks estándar (MMLU, GSM8K, HumanEval) que permitan validar su rendimiento frente a modelos comparables.

## Enlaces
- Hugging Face: https://huggingface.co/ibrahimkelly/IKELLY-24M
- Repositorio GitHub (código de entrenamiento, tokenizador, CLI y UI web): https://github.com/ibrahimkelly/IKELLY
- Dataset de preentrenación: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de referencia de TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
