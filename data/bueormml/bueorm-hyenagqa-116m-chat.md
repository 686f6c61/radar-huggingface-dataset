# BueormML/Bueorm-HyenaGQA-116M-Chat

## Resumen

Bueorm-HyenaGQA-116M-Chat es un modelo de lenguaje conversacional bilingüe (español e inglés) de 117,11 millones de parámetros desarrollado por BueormML. Deriva del modelo fundacional BueormML/Bueorm-HyenaGQA-116M-Bilingual mediante un pipeline de tres etapas: preentrenamiento desde cero con 600 millones de tokens, ajuste supervisado (SFT) con 24.000 conversaciones y alineamiento con DPO más un ancla NLL sobre 7.000 pares de respuestas.

Su principal rasgo diferencial es la arquitectura híbrida `[HyenaConv, HyenaConv, LocalGQA] × 6` (18 capas en total), que combina bloques convolucionales Hyena con atención de consulta agrupada (GQA) de ventana local de 256 tokens. Esta combinación reduce el coste computacional frente a la atención completa y permite manejar contexto largo: entrenado hasta 8.192 tokens y con extrapolación verificada hasta 12.288 tokens.

Es relevante porque demuestra un pipeline completo reproducible (preentrenamiento, SFT y DPO) en un modelo pequeño entrenado desde cero en 2× NVIDIA T4, con licencia Apache 2.0 y soporte nativo de tokens especiales de chat en ambos idiomas, lo que lo hace adecuado para entornos con recursos limitados y para investigación en arquitecturas híbridas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `[HyenaConv, HyenaConv, LocalGQA] × 6` (18 capas: 12 bloques Hyena + 6 bloques Local GQA) |
| Parametros totales | 117.109.632 (117,11 M), con embeddings de entrada y salida atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrenamiento; extrapolación verificada hasta 12.288 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español e inglés (50 % / 50 %) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es híbrida y se repite seis veces el patrón de dos bloques Hyena seguidos de un bloque de atención local GQA. Los bloques Hyena (`HyenaConvBlock`) aplican pre-RMSNorm, proyección en tres ramas, una `Conv1d` causal depthwise con kernel de tamaño 3 y un filtro largo implícito dependiente de posición calculado mediante convolución por FFT en FP32, con compuertas SiLU y conexión residual. Los bloques de atención (`LocalGQABlock`) usan pre-RMSNorm, GQA con 8 cabezas de consulta y 2 de clave/valor (`head_dim=64`), QK-RMSNorm, RoPE con theta 100.000 y una ventana causal local de 256 tokens, lo que da una complejidad O(L·W). El MLP es SwiGLU (`640 → 2.560 → 640`) sin sesgos, con `d_model=640` y un vocabulario de 4.160 tokens (Byte-Level BPE, sin token `<unk>`).

El entrenamiento consta de tres etapas. La etapa base usó 600 millones de tokens con balance exacto 50 % inglés / 50 % español, procedentes de `HuggingFaceFW/fineweb-edu`, `HuggingFaceFW/fineweb-2` (`spa_Latn`), `wikimedia/wikipedia` y secuencias sintéticas tipo Needle-in-a-Haystack, con un currículo de longitud de contexto en dos fases (512 → 1.024 → 2.048 y después 8.192). La etapa de SFT empleó 24.000 conversaciones (12.000 en español y 12.000 en inglés) de `OpenAssistant/oasst2`, `OpenAssistant/oasst1`, `CohereForAI/aya_dataset` / `bertin-project/alpaca-spanish` y `HuggingFaceH4/ultrachat_200k`, con *Assistant-Only Loss Masking*, 2 épocas y LR de 3e-5 a 3e-6. La etapa de DPO añadió 7.000 pares humanos (3.500 por idioma) extraídos de respuestas hermanas ranqueadas de oasst1 y oasst2, con función objetivo DPO más ancla NLL (`beta=0.1`, `nll_alpha=0.1`), 1 época y LR de 5,0e-6 a 5,0e-7.

## Capacidades

- Generación de texto conversacional multi-turno en español e inglés con tokens especiales nativos (`<bos>`, `<es>/<en>`, `<user>`, `<sep>`, `<assistant>`, `<eos>`).
- Razonamiento básico y respuesta a preguntas dentro de la ventana de contexto (hasta 8.192 tokens; extrapolación verificada hasta 12.288).
- Capacidad de contexto largo gracias a la combinación de filtros Hyena y atención local GQA.
- Alineamiento conversacional mediante SFT y DPO, con reducción de bucles repetitivos y mejor estructura en párrafos y listas.
- Capacidad bilingüe equilibrada (50 % español / 50 % inglés) en vocabulario y datos de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional bilingüe en entornos con recursos limitados: el modelo cabe en una única GPU consumer y gestiona conversaciones multi-turno en español e inglés con hasta 8.192 tokens de contexto, lo que permite desplegarlo en portátiles o servidores modestos para prototipos de chatbot.
- Clasificación y resumen de documentos largos: con extrapolación verificada hasta 12.288 tokens, puede procesar informes o artículos extensos para generar resúmenes o extraer información clave sin truncar el contenido.
- Generación de respuestas en atención al cliente: el formato de chat nativo con tokens `<user>`/`<assistant>` y el alineamiento DPO facilitan integrarlo en flujos conversacionales de soporte en español e inglés.
- Investigación en arquitecturas híbridas Hyena + GQA: al ser un modelo pequeño entrenado desde cero con código de modelado incluido en el repositorio (`modeling_hyena_localgqa.py`), sirve como banco de pruebas reproducible para estudiar eficiencia de contexto largo.
- Fine-tuning específico de dominio: sus 117 M de parámetros y licencia Apache 2.0 permiten reentrenar o adaptar el modelo con SFT/DPO sobre datos propios en una T4 o GPU consumer.
- Generación de texto en pipelines de bajo presupuesto: el tamaño del repositorio (0,5 GB) y el formato safetensors simplifican la descarga e integración en entornos de CI o servicios contenedorizados.
- Educación y demostraciones: como ejemplo didáctico de pipeline completo (preentrenamiento, SFT y DPO) con métricas publicadas por etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas internas de entrenamiento y validación:

| Etapa | Metrica | Resultado |
|---|---|---|
| Base (Bueorm-HyenaGQA-116M-Bilingual) | Validation Loss / PPL | 2,7716 / 15,98 |
| Chat SFT (24k ES/EN) | Validation Loss / PPL | 1,9998 / 7,39 |
| DPO + NLL Anchor (7k pares ES/EN) | Val DPO Loss | 0,5512 (desde 0,6932) |
| DPO + NLL Anchor (7k pares ES/EN) | Reward Accuracy (val) | 72,5 % |
| DPO + NLL Anchor (7k pares ES/EN) | Reward Margin (val) | +0,764 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 117,11 M de parámetros; en FP32 ocupa aproximadamente 0,47 GB de pesos, en FP16/BF16 unos 0,23 GB y en cuantización de 8 bits alrededor de 0,12 GB. Sumando caché KV y overhead, la inferencia cabe holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo base se entrenó en 2× NVIDIA T4, por lo que una T4, RTX 3060, RTX 4060 o superiores son suficientes para inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en GPUs de gama de entrada.
- Opciones de despliegue: el repositorio incluye `modeling_hyena_localgqa.py` y pesos en safetensors para PyTorch; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, y no se indica disponibilidad de formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a modelos de la misma categoría en la información proporcionada. Como referencia estructural, modelos pequeños bilingües comparables en tamaño (aproximadamente 100-150 M de parámetros) incluyen alternativas como GPT-2 small (124 M, inglés, licencia MIT) o modelos tipo TinyLlama (1,1 B, mayor tamaño), pero no hay datos de rendimiento de Bueorm-HyenaGQA-116M-Chat frente a ellos.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bueorm-HyenaGQA-116M-Chat | 117,11 M | 8.192 (extrapolación 12.288) | es, en | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1.024 | en | MIT | Hugging Face |
| Modelos comparables de 100-150 M bilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse con datos web y conversacionales públicos (fineweb, wikipedia, oasst), es probable que herede sesgos de esas fuentes.
- Riesgo de alucinación: es un modelo de 117 M de parámetros; su capacidad de razonamiento y conocimiento factual es limitada y puede generar contenido incorrecto o inventado, especialmente en preguntas fuera de dominio.
- Limitaciones de contexto e idioma: aunque se verificó extrapolación hasta 12.288 tokens, el entrenamiento se realizó hasta 8.192; el rendimiento más allá de esa longitud no está garantizado. Solo soporta español e inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats para producción: el pipeline de inferencia requiere cargar código personalizado (`modeling_hyena_localgqa.py`) y usar los tokens especiales de chat correctamente; no hay soporte documentado en servidores de inferencia estándar (vLLM, TGI, llama.cpp), lo que puede complicar el despliegue escalado. El número de descargas (20) y likes (1) indica un modelo con poca validación comunitaria.
- El modelo no documenta soporte de tool calling, agentes ni capacidades multimodales, por lo que no debe usarse en escenarios que requieran esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/BueormML/Bueorm-HyenaGQA-116M-Chat
- Modelo base: https://huggingface.co/BueormML/Bueorm-HyenaGQA-116M-Bilingual
- Web del autor: https://bueorm.netlify.app
