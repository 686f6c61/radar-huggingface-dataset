# edededdy/DeepKedi-216M-A98M-base

## Resumen

DeepKedi-216M-A98M-base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con atención Multi-Head Latent Attention (MLA) al estilo de DeepSeek-V3, entrenado desde cero por el autor independiente edededdy como parte de la serie de investigación DeepKedi. El modelo cuenta con 215,6 millones de parámetros totales, de los cuales 97,6 millones están activos por token (45,3 %), y se ha entrenado sobre 7.300 millones de tokens repartidos en cuatro dominios: general/chat, ciencia, código y matemáticas.

Es relevante por su enfoque educativo y de investigación: reproduce a escala reducida innovaciones arquitectónicas de DeepSeek (MLA con caché KV comprimida, DeepSeekMoE con expertos compartidos y enrutamiento sin pérdida auxiliar) para verificar leyes de escalado y comparar familias de arquitecturas (Dense, GQA, MLA, MoE, Hybrid GLA, mHC, Looped Transformers) con un presupuesto de entrenamiento de unos 20 dólares en la nube. Se distribuye como checkpoint base, antes de SFT o RL, con licencia Apache 2.0 y contexto de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Multi-Head Latent Attention (MLA) y DeepSeekMoE en las 16 capas |
| Parametros totales | 215,56 M (215.559.424 según metadatos del Hub) |
| Parametros activos | 97,59 M por token (45,3 %); 76,62 M excluyendo la tabla de embeddings compartida |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,9 GB) |

## Arquitectura y entrenamiento

El modelo tiene 16 capas con dimensión oculta `d_model = 640`. La atención es MLA con 10 cabezas, rango latente KV de 160, dimensión de cabeza desacoplada para RoPE de 32 y `head_dim = 64` (`v_head_dim = 64`), con QK-Norm y RoPE con `theta = 100.000`. La caché KV almacena solo 160 + 32 = 192 elementos por capa, lo que supone 6.144 bytes por token en bf16, aproximadamente 3,3 veces menos que una MHA estándar. El bloque MoE es DeepSeekMoE con 8 expertos SwiGLU enrutados (640 de dimensión oculta cada uno), top-2, más 1 experto compartido siempre activo, con gating sigmoide. El equilibrio de carga usa sesgo sin pérdida auxiliar (`bias_update_speed = 0.005`) y router z-loss de 0,001; en una auditoría de validación de 262K tokens, la mediana de capa situó 1,17 veces la carga media en su experto más ocupado (3,87 veces en la peor capa), con 11 de 128 expertos sin usar en esa muestra. Los embeddings de entrada y la cabeza de salida están atados (32.768 × 640) y hay logit softcap de 30,0.

El entrenamiento se hizo en dos fases sobre 7.300 millones de tokens (5.800 M en la fase 1 de pretraining y 1.500 M en la fase 2 de annealing de alta calidad), con unos 33,9 tokens por parámetro total y unos 1,83 mil millones de tokens por experto enrutado. Los datos provienen íntegramente de datasets abiertos de Hugging Face: fineweb-edu, smollm-corpus, cosmopedia, codeparrot-clean, OpenCodeInstruct, CodeFeedback-Filtered-Instruction, finemath, smoltalk y tulu-3-sft-mixture. El tokenizador es un BPE a nivel de byte propio de 32.768 tokens (unos 4,27 bytes/token en fase 1 y 4,12 en fase 2) con tokens especiales integrados para system prompts, bloques de razonamiento (etiquetas think) y tool calling. El optimizador es Muon (momentum 0,95, Nesterov, 5 pasos de Newton-Schulz con escalado Moonlight) para pesos ocultos y de expertos, y AdamW para embeddings, normas, sesgos y routers; weight decay 0,1 y grad clip 1,0. El batch es de 524.288 tokens por paso (2.048 de secuencia × 256), con 11.062 pasos en fase 1 y 2.861 en fase 2 (13.923 en total).

## Capacidades

- Generación de texto en inglés con estilo fluido de tipo libro de texto.
- Generación de código: escribe algoritmos cortos y limpios en Python.
- Razonamiento matemático básico y científico, dado el mix de dominios de entrenamiento.
- Tokenizador con tokens especiales para system prompts y bloques de razonamiento (etiquetas think), pensados para SFT y RL posteriores.
- Tokens especiales para tool calling y respuestas de herramientas (`<|tool_call|>`, `<|tool_response|>`) en el vocabulario, aunque el modelo base no está ajustado para seguirlos de forma fiable.
- Capacidad multilingüe limitada: solo inglés.
- No incluye visión, audio ni modalidades adicionales.
- Al ser un modelo base, completa texto y código pero no sigue instrucciones de chat de forma fiable.

## Casos de uso

- Investigación sobre arquitecturas MoE y MLA a escala reducida: sirve para reproducir y comparar curvas de escalado frente a variantes Dense, GQA o híbridas de la misma familia, con un coste de entrenamiento muy bajo.
- Punto de partida para SFT y RL: el tokenizador ya incluye tokens de system prompt, razonamiento y tool calling, por lo que se puede ajustar con datasets como smoltalk o tulu-3-sft-mixture para obtener un asistente conversacional pequeño.
- Generación de código en entornos educativos: completa funciones cortas de Python con sintaxis limpia, útil como ejemplo didáctico de modelos entrenados con datos de código (OpenCodeInstruct, CodeFeedback).
- Estudios de eficiencia de caché KV: su MLA con 6.144 bytes/token en bf16 permite medir el ahorro de memoria frente a MHA en despliegues con contexto largo relativo a su tamaño.
- Experimentos de enrutamiento de expertos: el equilibrio de carga sin pérdida auxiliar y el router z-loss son reproducibles y auditables, útiles para investigar colapso de expertos en modelos pequeños.
- Prototipado de pipelines de inferencia para modelos MoE: con 97,6 M de parámetros activos y dispatch exacto sin pérdida en inferencia, es un banco de pruebas barato para validar implementaciones de sparse gather y matmul por experto.
- Generación de texto de relleno en inglés con estilo expositivo: puede usarse para completar fragmentos de texto técnico o científico en demostraciones, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 los pesos ocupan aproximadamente 0,43 GB (215,56 M × 2 bytes); con la caché KV de MLA (6.144 bytes/token) y 2.048 tokens de contexto, el total se mantiene muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4090, Apple Silicon y CPU.
- Cabe holgadamente en GPU de consumo, incluidas integradas con memoria compartida.
- Opciones de despliegue: al publicarse solo en safetensors, el despliegue directo es con PyTorch/Transformers o vLLM si soporta la arquitectura; no se documentan conversiones a GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; con 97,6 M de parámetros activos se espera una inferencia muy rápida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepKedi-216M-A98M-base | MLA + MoE | 215,6 M totales / 97,6 M activos | 2.048 | Apache 2.0 | Hugging Face |
| deepkedi-404m-a149m-mla-moe | MLA + MoE | 404 M / 149 M activos | No disponible | No disponible | Familia DeepKedi |
| deepkedi-300m-dense | GQA Dense | 282 M | No disponible | No disponible | Familia DeepKedi |
| deepkedi-1b-a215m-mla-moe | MLA + MoE | 976 M / 212 M activos | No disponible | No disponible | Familia DeepKedi |

Dentro de la propia familia DeepKedi, este modelo es el checkpoint base más pequeño con MLA + MoE; el de 404 M y el de 1 B escalan parámetros totales y activos manteniendo el mismo vocabulario de 32K. Los modelos comparables de otras familias (por ejemplo, modelos densos de ~200-300 M entrenados sobre corpus similares) no se detallan en la información disponible.

## Limitaciones y advertencias

- Es un modelo base sin SFT ni RL: no sigue instrucciones de chat de forma fiable.
- Alucinación alta en datos concretos: el propio autor advierte que inventa con confianza fechas, números y datos de trivia.
- Contexto muy limitado: 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo inglés; no hay soporte multilingüe.
- Sesgos no evaluados: no se publican análisis de sesgo ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción ("no lo uses para nada que importe", según el autor).
- El vocabulario incluye tokens de tool calling y razonamiento, pero el modelo base no está entrenado para usarlos correctamente; requieren ajuste posterior.
- Los datos de entrenamiento son 100 % abiertos de Hugging Face, sin filtrado de seguridad documentado.
- No afiliado a DeepSeek; es un proyecto de investigación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/DeepKedi-216M-A98M-base
- Repositorio del framework DeepKedi: https://github.com/EdmundMartin/DeepKedi
