# empero-ai/Quark-150M-32K-Raw

## Resumen

Quark-150M-32K-Raw es un checkpoint de investigación publicado por empero-ai: concretamente, el estado de los pesos al final de la fase de learning rate constante del preentrenamiento del modelo Quark-150M, antes de cualquier decaimiento ("pre-anneal" o "raw"). Se trata de un transformer decoder-only híbrido de 16 capas y 165,2 millones de parámetros totales (140,0 millones sin embeddings), entrenado sobre aproximadamente 472.000 millones de tokens con una ventana de 4.096 tokens. Pese al sufijo "32K" del nombre, este checkpoint todavía no ha visto la fase de anneal a contexto largo, por lo que su contexto usable real es de 4K tokens.

El modelo forma parte de una familia más amplia (Base, 128K, 1M, SFT y RL) y su interés es fundamentalmente metodológico: sirve para continued pretraining, para ejecutar un anneal propio con otra mezcla de datos y para estudiar qué aporta exactamente la fase de decaimiento del learning rate. El autor lo describe explícitamente como artefacto de investigación sin entrenamiento de seguridad ni evaluación para producción.

La relevancia actual reside en su arquitectura: combina atención local con ventana deslizante, capas globales con grouped-query attention, convolución causal corta con doble compuerta y un estado de inferencia reducido que solo cachea claves/valores completos en 4 de las 16 capas. Es un diseño orientado a eficiencia en contexto largo a escala muy pequeña, lo que lo convierte en un banco de pruebas barato para experimentos de dinámica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido (atención local con ventana deslizante + capas globales GQA + convolución causal corta) |
| Parametros totales | 165.156.224 (140,0M sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens entrenados (el anneal a 32K no está incluido en este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (etiqueta de idioma: en); el dataset incluye un 15% de texto web multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), con código de modelado propio (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas, anchura 768, 12 cabezas de atención (tamaño de cabeza 64) y embeddings de entrada/salida atados. Doce capas son locales: atención con ventana deslizante sobre los últimos 256 tokens, con RoPE, QK-norm y un attention sink aprendido por cabeza, en paralelo a una convolución causal corta con doble compuerta (kernel 4) cuyas salidas se mezclan por canal. Las cuatro capas globales (una de cada cuatro) usan atención causal completa con grouped-query attention (12 cabezas de query, 4 de key/value), también con RoPE y QK-norm. Además, cada atención posterior a la primera mezcla sus values con los de la primera capa mediante una compuerta por token y por cabeza (gated value residuals), y el residual stream usa actualizaciones escaladas por profundidad con RMSNorm antes y después de cada subcapa (sandwich norm), mantenido en float32 incluso con pesos en bfloat16. El MLP es una variante con compuerta squared-ReLU y tamaño oculto 2048. El estado de inferencia es pequeño: solo las 4 capas globales mantienen caché KV completa; las locales guardan 255 tokens de claves/valores y un estado de convolución de 3 tokens. El tokenizador es BPE a nivel de byte con 32.768 tokens, donde cada etiqueta de chat es un único token.

El entrenamiento siguió un schedule warmup-stable-decay con learning rate pico 2e-3, weight decay 0,1 y lotes de 524K tokens. La fase de warmup (2B tokens, contexto 1K) usó TinyStories más pequeños conjuntos sintéticos de matemáticas y chat. La fase principal (470B tokens, contexto 4K) mezcló texto web en inglés de Ultra-FineWeb (50%), matemáticas de FineMath (25%), texto web multilingüe de FineWeb2-HQ (15%), código de UltraData-Code (7%) y trazas de razonamiento con respuestas verificadas de OpenMathReasoning, NuminaMath, SYNTHETIC-1, OpenR1-Math y Bespoke-Stratos (3%). Este checkpoint es el final de la fase estable, tras unos 472B tokens en total; no se menciona RLHF ni DPO en esta etapa.

## Capacidades

- Generación de texto en inglés a partir de un prompt, con decodificación por muestreo (temperatura, top-p, repetition penalty).
- Razonamiento matemático básico, favorecido por el 25% de datos de matemáticas y el 3% de trazas de razonamiento verificado en el preentrenamiento.
- Generación de código, apoyada por el 7% de datos de código en la mezcla.
- Formato de chat con etiquetas especiales de un solo token: `[SYSTEM]`, `[USER]`, `[MONOLOGUE]` (pensamiento privado opcional) y `[ASSISTANT]`.
- Modo de pensamiento privado mediante el bloque `[MONOLOGUE]`, opcional en el formato de conversación.
- Capacidad multilingüe limitada, derivada del 15% de texto web multilingüe, aunque la etiqueta oficial de idioma es solo inglés.
- No se documenta soporte de tool calling ni de function calling en este checkpoint.
- No se documenta soporte de agentes ni de razonamiento multi-paso en este checkpoint.
- No dispone de visión ni audio.

## Casos de uso

- Continued pretraining e investigación: el checkpoint está pensado para reanudar el preentrenamiento con datos propios partiendo de un modelo ya entrenado con 472B tokens, evitando repetir la fase estable.
- Anneal propio con mezcla de datos personalizada: permite aplicar el decaimiento del learning rate sobre un corpus específico de dominio y comparar el resultado con Quark-150M-32K-Base.
- Estudio de la dinámica de entrenamiento: al ser el punto exacto anterior al anneal, sirve para aislar experimentalmente el efecto del decaimiento sobre benchmarks, perplejidad y comportamiento generativo.
- Experimentos de contexto largo a bajo coste: sus 4K tokens y 165M de parámetros permiten iterar sobre estrategias de extensión de contexto en una sola GPU consumer antes de escalar a modelos mayores.
- Generación de texto de prototipo en inglés: con muestreo y repetition penalty produce completaciones legibles para demos, pruebas de pipeline o generación de datos sintéticos de bajo riesgo.
- Investigación sobre arquitecturas híbridas eficientes: su combinación de atención local, capas globales y convolución causal permite medir el impacto del estado de inferencia reducido en latencia y calidad.
- Base para experimentos de RL desde modelo base: la familia incluye variantes entrenadas con GRPO, por lo que este checkpoint puede servir como punto de partida para reproducir esos experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 165,2M de parámetros ocupan aproximadamente 0,66 GB; en bfloat16, unos 0,33 GB. Con caché KV y overhead de activaciones, la inferencia cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes o entrenamiento, se recomienda A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers>=5.23` con `trust_remote_code=True` es la vía documentada. No se documenta soporte oficial en vLLM, llama.cpp, Ollama ni TGI, y el código de modelado propio probablemente requiera portar la arquitectura para esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El diseño con solo 4 capas de caché KV completa y ventana local de 256 tokens sugiere un estado de inferencia reducido, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Quark-150M-32K-Raw | 165,2M | 4K (entrenado) | Apache 2.0 | Hugging Face | Checkpoint pre-anneal, código propio, sin benchmarks publicados |
| Quark-150M-32K-Base | 165,2M (misma familia) | 32K | Apache 2.0 | Hugging Face | Mismo run tras el anneal; recomendado por el autor para generación de texto |
| Quark-150M-128K-Base | 165,2M (misma familia) | 128K | Apache 2.0 | Hugging Face | Extensión a 128K con 10B tokens adicionales |
| Quark-150M-1M-Base | 165,2M (misma familia) | 1M | Apache 2.0 | Hugging Face | Extensión a 1M de contexto con unos 0,75B tokens |

No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de otras familias de tamaño similar; la comparación se limita a las variantes de la propia familia Quark-150M.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es un producto y que no ha sido evaluado para uso en producción.
- Sin entrenamiento de seguridad: puede generar texto sesgado, tóxico o dañino; no debe usarse para decisiones que afecten a personas.
- Contexto efectivo de solo 4K tokens: aunque el nombre mencione 32K, el anneal a contexto largo no está aplicado en este checkpoint.
- Errores factuales y de razonamiento propios de un modelo pequeño de 165M de parámetros; riesgo alto de alucinación.
- Tendencia a repetirse bajo decodificación greedy; el autor recomienda muestreo con temperatura 0,7, top-p 0,9 y repetition penalty 1,1.
- Idiomas: etiqueta oficial solo inglés; el multilingüe es residual y no evaluado.
- Dependencia de código propio: requiere `transformers>=5.23` y `trust_remote_code=True`, lo que limita la portabilidad a otros motores de inferencia.
- Licencia Apache 2.0: permisiva para uso comercial, pero el autor desaconseja desplegarlo sin evaluación y salvaguardas propias.
- No apto para tareas de agente o tool calling en este checkpoint, al no haberse documentado esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-32K-Raw
- Modelo recomendado para generación de texto (post-anneal): https://huggingface.co/empero-ai/Quark-150M-32K-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
