# k0bek/pl-cpt-135m-b

## Resumen

pl-cpt-135m-b es un modelo de lenguaje de 135 millones de parámetros desarrollado por el usuario k0bek, consistente en un ajuste de continuación de preentrenamiento (continued pre-training) del modelo SmolLM2-135M de HuggingFaceTB sobre 1.000 millones de tokens en polaco extraídos de CulturaX. El objetivo del modelo no es el despliegue en producción, sino servir como artefacto de investigación para medir el efecto de extender el tokenizador con 8.192 tokens BPE adicionales de polaco.

El modelo forma parte de un experimento A/B controlado: esta variante b emplea el tokenizador extendido, mientras que la variante a mantiene el tokenizador original de SmolLM2. La comparación permite cuantificar de forma empírica cuánto aporta realmente un tokenizador más denso en polaco al rendimiento del modelo en ese idioma, medido en bits por byte (bits-per-byte) sobre texto retenido.

Es relevante ahora porque documenta con rigor metodológico una pregunta recurrente en la adaptación de modelos pequeños a idiomas de recursos medios: la extensión de vocabulario mejora la densidad de codificación un 20,9%, pero la ganancia en bits por byte es solo del 1,1%. El modelo está liberado bajo licencia Apache-2.0, con un contexto de 2.048 tokens y pesos en formato safetensors compatibles con transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base SmolLM2-135M) |
| Parámetros totales | 139.233.600 |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (pesos en precisión de entrenamiento; compatibles con cuantización estándar GGUF/transformers no verificada) |
| Idiomas soportados | Polaco (pl) y inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M, un transformer decoder-only de la familia Llama con 139.233.600 parámetros. Sobre esa base se realizó un preentrenamiento continuado de 1.000 millones de tokens en polaco procedente de CulturaX, con un 10% de replay en inglés medido por bytes UTF-8 (no por tokens). El tokenizador se extendió con 8.192 tokens BPE específicos de polaco, y las filas nuevas de la matriz de embeddings se inicializaron mediante la media de los subwords correspondientes.

El entrenamiento se ejecutó con una tasa de aprendizaje de 2e-4, decaimiento coseno hasta el 10% del pico, 4.000 pasos con 262.144 tokens por paso y una ventana de 2.048 tokens, en una GPU A100 de 40 GB. Todo el pipeline (modelo, bucle de entrenamiento, tokenizador y evaluación) se escribió desde cero en PyTorch sin usar las clases de modelo de `transformers` fuera del test de validación; la exportación a formato HuggingFace se verificó comparando logits contra el checkpoint original, con una diferencia absoluta máxima de 0.00e+00.

## Capacidades

- Generación de texto en polaco e inglés a nivel de forma lingüística (sintaxis, registro, estructura).
- Continuación de texto y modelado de lenguaje de referencia para investigación de dinámicas de entrenamiento.
- Manejo de morfología polaca básica, con puntuación idéntica a la variante a (0,930 en el experimento).
- Ventana de contexto de 2.048 tokens.
- No dispone de modo de razonamiento, tool calling, capacidades de agente ni visión.
- No está ajustado a instrucciones (existe una variante SFT separada, pl-sft-135m).
- Capacidad de conocimiento factual muy limitada por su tamaño.

## Casos de uso

- Investigación de dinámicas de entrenamiento: el modelo sirve para estudiar cómo afecta la extensión de vocabulario al rendimiento en un idioma, gracias al par controlado a/b con y sin tokenizador extendido.
- Evaluación de tokenizadores: permite medir la densidad de codificación y los bits por byte en polaco frente a inglés sobre texto retenido, con la variante a como referencia.
- Estudio de olvido catastrófico (catastrophic forgetting): la variante b olvidó un 4,0% en inglés frente al 3,5% de la variante a, lo que lo convierte en un caso de estudio del trade-off entre idiomas con replay del 10%.
- Punto de partida para fine-tuning en polaco: al ser un checkpoint base con licencia Apache-2.0, puede usarse como inicialización para tareas posteriores de ajuste supervisado.
- Ablación de replay: el modelo tiene una variante sin replay (pl-cpt-135m-b-noreplay) que permite aislar el efecto del replay en inglés.
- Generación de texto de baja latencia en entornos muy restringidos: con 135M de parámetros cabe en CPU y GPU de gama baja, útil para prototipos de modelado de lenguaje en polaco.
- Docencia y reproducción experimental: el código escrito desde cero en PyTorch y la verificación exacta de logits lo hacen adecuado para prácticas de entrenamiento reproducible.

## Benchmarks y rendimiento

| Métrica | Variante a (tokenizador original) | Variante b (tokenizador extendido) |
|---|---|---|
| Bits por byte en polaco | 1,1778 | 1,1653 (-1,1%) |
| Densidad de codificación | No disponible | +20,9% |
| Puntuación de morfología | 0,930 | 0,930 |
| Olvido en inglés | +3,5% | +4,0% |
| KLEJ | Ligeramente inferior | Ligeramente superior |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP16 para los 139M de parámetros, más el overhead de activaciones y KV cache, por lo que cabe holgadamente en menos de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso integradas; el entrenamiento se realizó en A100-40GB, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer y también en CPU; el tamaño del repositorio es de 0,6 GB.
- Opciones de despliegue: transformers, text-generation-inference (etiquetado como compatible con endpoints), y previsiblemente llama.cpp/Ollama tras conversión a GGUF (no verificado en la información disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| pl-cpt-135m-b | 139M | 2.048 | pl, en | Apache-2.0 | Tokenizador extendido +8.192 BPE; research |
| k0bek/pl-cpt-135m-a | 139M | 2.048 | pl, en | Apache-2.0 | Mismo run con tokenizador original |
| k0bek/pl-cpt-135m-b-noreplay | 139M | 2.048 | pl, en | Apache-2.0 | Ablación con replay=0 |
| HuggingFaceTB/SmolLM2-135M | 135M | No disponible en la información | en | Apache-2.0 | Modelo base casi enteramente en inglés |

No se dispone en la información proporcionada de comparativas de rendimiento con otros modelos de 135M en polaco.

## Limitaciones y advertencias

- Es un modelo de 135M de parámetros: maneja la forma del lenguaje, no el conocimiento factual; puede generar respuestas bien formadas en polaco con datos incorrectos (el autor cita el ejemplo de repetir «Paryż (Francia)» como ciudad polaca).
- Riesgo elevado de alucinación en cualquier pregunta factual; no debe usarse para responder preguntas ni como fuente de información.
- No está ajustado a instrucciones; el modelo base solo completa texto.
- Ventana de contexto limitada a 2.048 tokens.
- La pérdida de validación no es comparable entre variantes con tokenizadores distintos; la única métrica fiable es bits por byte sobre texto retenido compartido.
- Olvido parcial del inglés tras el preentrenamiento continuado (+4,0% en la variante b).
- Los datos de entrenamiento (CulturaX, derivado de mC4 y OSCAR) no declaran licencia propia; sus términos aplican a los datos, no a estos pesos. La licencia Apache-2.0 cubre los pesos.
- Es un artefacto de investigación: el autor desaconseja explícitamente su uso para responder preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k0bek/pl-cpt-135m-b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Variante a (tokenizador original): https://huggingface.co/k0bek/pl-cpt-135m-a
- Ablación sin replay: https://huggingface.co/k0bek/pl-cpt-135m-b-noreplay
- Versión ajustada a instrucciones: https://huggingface.co/k0bek/pl-sft-135m
