# dhairyapandya/morph-s

## Resumen

MORPH-S es un modelo de lenguaje de 169,7 millones de parámetros entrenado desde cero por Dhairya Pandya sobre dos GPU T4 gratuitas de Kaggle. Se trata de una arquitectura híbrida que combina capas Mamba2 (modelo de espacio de estados) con capas de atención latente (MLA) distribuidas en la pila, diseñada explícitamente para reducir la memoria de inferencia. El repositorio incluye el modelo base, una variante ajustada a instrucciones en formato ChatML y tres pequeños expertos de dominio implementados mediante vectores de escala (SVF).

El modelo se entrenó con 3.000 millones de tokens de FineWeb-Edu y, para la variante conversacional, con 150 millones de tokens adicionales de smol-smoltalk. Emplea un tokenizador de SmolLM2-135M con vocabulario de 49.152 entradas y añade una pérdida auxiliar de automodelado que predice los estados residuales que entran en las capas de atención.

Su relevancia es doble: por un lado, demuestra que es posible entrenar una arquitectura híbrida no estándar en hardware consumer de forma reproducible; por otro, cuantifica con precisión el ahorro de caché (23,5 MB frente a 2.013 MB de atención multi-cabeza a 32k tokens). Es un modelo de investigación, no un producto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + MLA (atención latente sin codificación posicional), 24 capas |
| Parámetros totales | 169.717.296 (138,3 M sin embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como límite declarado; entrenado con secuencias de 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en fp16) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16), más router en formato pickle de PyTorch (.pt) |
| Tokenizador | HuggingFaceTB/SmolLM2-135M (vocabulario 49.152) |
| Dimensión del modelo | 640 |
| Capas Mamba2 | 20 (20 cabezas × 64, d_state 128, conv width 4, SSD por chunks) |
| Capas de atención | 4 MLA en capas 4, 9, 14 y 19 (10 cabezas × 64, latente de 128) |
| MLP | SwiGLU con dimensión intermedia 1728 |
| Caché por token (fp16) | 512 bytes; 6,7 MB fijos de estado SSM; 23,5 MB a 32k tokens |

## Arquitectura y entrenamiento

La arquitectura apila 24 capas con pre-norm: 20 mezcladores Mamba2 y 4 capas de atención latente intercaladas una de cada cinco, con Mamba2 en ambos extremos de la pila. Las claves y valores de atención son proyecciones ascendentes de un latente de 128 dimensiones, que es el único tensor cacheado por token; las capas Mamba2 aportan la información posicional al prescindir la atención de codificación posicional. Además, la capa 9 reutiliza el latente de la capa 4 y la 19 el de la 14, con proyecciones ascendentes propias, de modo que solo se cachean dos latentes por token. El algoritmo SSD por chunks está reimplementado en PyTorch puro con parámetros compatibles con `mamba_ssm`, lo que permite ejecutarlo en T4 sin compilar kernels CUDA.

El preentrenamiento usó FineWeb-Edu (muestra de 10B) con 3.000 millones de tokens en 11.445 pasos de 128 secuencias × 2.048 tokens, optimizador Muon para matrices y AdamW para embeddings, normas y cabezas, tasa de aprendizaje pico 2e-3, 500 pasos de calentamiento y decaimiento WSD, weight decay 0,1, z-loss 1e-4, fp16 con escalado de pérdida y checkpointing de gradientes. El rendimiento fue de 8.000 a 9.000 tokens por segundo en dos T4, repartido en una docena de sesiones de Kaggle de hasta 11,5 horas con reanudación exacta desde checkpoints temporales. La pérdida de automodelado es una capa lineal sobre el estado oculto final que predice los estados residuales normalizados con RMSNorm que entran en las cuatro capas de atención. El ajuste a instrucciones añadió 150 millones de tokens de smol-smoltalk.

## Capacidades

- Generación de texto en inglés: continuación de texto con el modelo base y conversación multi-turno con la variante SFT en formato ChatML.
- Razonamiento básico y respuesta a preguntas simples, limitado por su tamaño y entrenamiento ligero.
- Especialización por dominio mediante tres expertos SVF (matemáticas, código e historias), cada uno con 77.600 números, seleccionables por un router que decide a partir de los primeros 128 tokens del prompt.
- Enrutado automático de experto en configuración de dos pasadas (router y luego inferencia con el experto elegido).
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento, visión o audio: no disponible.
- Eficiencia de memoria en contextos largos gracias a la caché híbrida (512 bytes por token).

## Casos de uso

- Investigación en arquitecturas híbridas SSM-atención: sirve como referencia reproducible para estudiar el equilibrio entre capas Mamba2 y MLA, con código de entrenamiento y evaluación disponible.
- Experimentos de bajo presupuesto en hardware consumer: permite reproducir el pipeline completo en dos T4 de Kaggle, útil para docencia y prototipado académico.
- Estudio de eficiencia de caché en contextos largos: la métrica de 23,5 MB a 32k tokens frente a 2.013 MB de atención multi-cabeza lo convierte en banco de pruebas para técnicas de reducción de memoria KV.
- Evaluación de expertos ligeros tipo SVF: los tres expertos y el router permiten investigar adaptación de dominio con muy pocos parámetros (77,6k por experto) sobre un modelo base congelado.
- Generación de texto creativo breve en inglés: el experto de historias puede producir continuaciones narrativas cortas en entornos de demostración.
- Asistente conversacional de dominio acotado en prototipos: la variante SFT en ChatML puede integrarse en demos de atención al cliente con preguntas simples, siempre con revisión humana.
- Análisis de la pérdida de automodelado: útil para investigar regularización interna y representaciones de estados residuales en modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Métrica | Modelo base | Variante SFT |
|---|---|---|---|
| HellaSwag (validación, zero-shot, 10.042 ítems) | accuracy | 32,7 % | 32,4 % |
| Perplejidad de validación (FineWeb-Edu) | perplexity | 17,4 | no disponible |

El azar en HellaSwag es del 25 %, por lo que ambos resultados quedan solo 7-8 puntos por encima. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo en fp16 ocupa aproximadamente 0,34 GB de pesos (169,7 M × 2 bytes), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060, RTX 4090, A100 o H100; no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM; el cuello de botella es la velocidad, no la memoria.
- Despliegue: no es compatible con `transformers` ni con vLLM, llama.cpp, Ollama o TGI, ya que la arquitectura es personalizada. Requiere el código de github.com/dhairya-pandya/MoRPH y PyTorch.
- Latencia y throughput: la generación recalcula la secuencia completa para cada token nuevo, por lo que es lenta en salidas largas; el decodificador basado en caché que describen las cifras de memoria no está implementado. No se han publicado cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MORPH-S | 169,7 M | 2.048 (entrenamiento) | 32,7 % (base) | MIT | Hugging Face + GitHub |
| SmolLM2-135M | 135 M | 8.192 | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |
| Qwen2.5-0.5B | 494 M | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |

La comparación directa es limitada: MORPH-S no carga con `transformers` y no publica resultados en benchmarks estándar más allá de HellaSwag, mientras que los modelos de referencia tienen ecosistema de despliegue maduro. Su ventaja diferencial es la huella de caché y el carácter reproducible de su entrenamiento; su desventaja, la falta de tooling y de datos comparativos.

## Limitaciones y advertencias

- Modelo de investigación: el autor advierte que es pequeño y está ligeramente entrenado, por lo que comete errores factuales y se repite.
- Riesgo de alucinación elevado en preguntas factuales, coherente con un entrenamiento de solo 3.000 millones de tokens.
- Solo inglés; no hay soporte multilingüe.
- No compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere código propio y no hay decodificador con caché implementado, lo que penaliza la latencia.
- El router se distribuye como diccionario pickle de PyTorch y requiere `weights_only=False`; solo debe cargarse desde este repositorio por riesgo de ejecución de código arbitrario.
- Sin datos publicados sobre sesgos; no se han realizado evaluaciones de seguridad o alineación más allá del ajuste con smol-smoltalk.
- Licencia MIT: permite uso comercial, pero la ausencia de garantías y las limitaciones técnicas hacen desaconsejable su uso en producción sin validación adicional.
- El límite de contexto no está declarado formalmente; el entrenamiento usó secuencias de 2.048 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhairyapandya/morph-s
- Repositorio de código: https://github.com/dhairya-pandya/MoRPH
- Paper de referencia citado en los tags (arXiv:2407.10188): https://arxiv.org/abs/2407.10188
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste a instrucciones: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Tokenizador: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
