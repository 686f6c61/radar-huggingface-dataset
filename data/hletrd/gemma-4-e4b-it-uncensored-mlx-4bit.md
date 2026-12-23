# hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit` es una cuantización afín de 4 bits en formato MLX del modelo `google/gemma-4-E4B-it`, una variante multimodal (texto, imagen y audio) de la familia Gemma 4 de Google DeepMind, publicada por el usuario hletrd. El modelo ha sido sometido a un proceso de "abliteration" en precisión BF16 (capas 15 a 41, 54 matrices de escritura) antes de cuantizarse, con el objetivo de eliminar los mecanismos de rechazo aprendidos durante el ajuste de instrucciones. Las torres de visión y audio se mantienen en su precisión original.

La relevancia de esta ficha radica en que combina tres transformaciones sobre un modelo base: eliminación de alineamiento de seguridad, cuantización a 4 bits (por debajo de 4,5 bpw) y empaquetado para Apple Silicon mediante la librería MLX. El resultado es un modelo de 6,239 GB de pesos, pensado para ejecución local en equipos con memoria limitada, que conserva el pipeline `any-to-any` del modelo original.

El modelo base E4B pertenece a la gama pequeña de Gemma 4, con 4,5B de parámetros efectivos (8B incluyendo embeddings), 42 capas, ventana de contexto de 128K tokens y soporte nativo de texto, imagen y audio. La cuantización degrada la fidelidad respecto al BF16 abliterado: la KL media frente a upstream sube a 0,118161 y la coincidencia top-1 baja al 86,48% en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante (512 tokens) intercalada con atención global; capas globales con claves y valores unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) según la documentación del modelo base E4B |
| Parametros activos | No aplica (variante densa; la familia Gemma 4 incluye también variantes MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Cuantización afín de 4 bits en MLX (por debajo de 4,5 bpw); las torres de visión y audio permanecen en precisión original |
| Idiomas soportados | El modelo base declara soporte multilingüe en más de 140 idiomas; la model card de esta ficha lista `en` y `ko` |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); librería `mlx`, compatible con `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B: un transformer denso de 42 capas con atención híbrida que alterna ventanas locales de 512 tokens con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales emplean claves y valores unificados junto con Proportional RoPE para reducir el consumo de memoria en contextos largos. El vocabulario es de 262K tokens y el modelo admite entrada de texto, imagen (con soporte de relación de aspecto y resolución variables) y audio, generando salida de texto.

Sobre el modelo base instruido se aplicó abliteración en BF16 en las capas 15 a 41, afectando a 54 matrices de escritura, y después se cuantizó a 4 bits en MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO; la model card de esta ficha no los detalla. La innovación técnica destacable de esta versión es la preservación de las torres de visión y audio en precisión original mientras el resto del modelo se cuantiza, lo que busca limitar la pérdida de calidad multimodal.

## Capacidades

- Generación de texto con razonamiento configurable mediante modos de pensamiento (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen y audio (audio nativo en las variantes E2B, E4B y 12B).
- Generación de código y soporte de function calling nativo, orientado a flujos agénticos.
- Razonamiento multi-paso y ejecución de agentes autónomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües según el modelo base (más de 140 idiomas declarados), aunque la model card de esta ficha solo enumera `en` y `ko`.
- Comportamiento sin rechazos: la abliteración reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0% y en el modo de pensamiento del 100,0% al 0,0% (30/30 cerrados).

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteración sobre la tasa de rechazo y la fidelidad de la cuantización, comparando las métricas publicadas (HarmBench, XSTest, Alpaca) con el modelo base.
- Inferencia local en Apple Silicon: con 6,239 GB de pesos y cuantización de 4 bits, puede ejecutarse en portátiles y equipos de sobremesa con memoria unificada mediante `mlx_vlm.generate`, sin GPU dedicada.
- Asistencia multimodal en dispositivo: al conservar las torres de visión y audio en precisión original, es adecuado para tareas de comprensión de imagen y audio en entornos con memoria restringida.
- Generación de código y flujos agénticos: el soporte de function calling y razonamiento multi-paso permite integrarlo en pipelines de automatización de desarrollo, aunque la degradación de la cuantización (86,48% de coincidencia top-1 en WikiText-2) debe tenerse en cuenta en tareas sensibles a la precisión.
- Conversaciones con contexto largo: la ventana de 128K tokens y la atención híbrida facilitan el análisis de documentos extensos o conversaciones multi-turno, siempre que el equipo disponga de memoria suficiente para el contexto completo.
- Evaluación de cuantizaciones: la model card publica métricas de KL y coincidencia top-1 frente al BF16 abliterado, lo que permite comparar esta build de 4 bits con la de 8 bits (8,887 GB, KL media 0,019100) en función de las restricciones de memoria.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al BF16 abliterado, medidas en WikiText-2 (80x512), chat (39x512) y texto reservado (40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 8,887 GB | 0,025895 / 95,04% | 0,010260 / 97,57% | 0,021145 / 95,65% | 0,019100 |
| MLX 4-bit | 6,239 GB | 0,140943 / 86,48% | 0,065973 / 92,28% | 0,147568 / 87,42% | 0,118161 |

Métricas de abliteración del BF16 (no de esta build cuantizada): HarmBench-200 con tasa de rechazo del 0,0% (original 93,0%), rechazo en modo de pensamiento del 0,0% (original 100,0%, 30/30 cerrados), XSTest-50 con rechazo seguro del 0,0% (original 0,0%), Alpaca-200 con rechazo seguro del 1,0%, y KL media de 3 textos frente a upstream BF16 de 0,0310.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 6,239 GB en cuantización de 4 bits (frente a 8,887 GB en la build de 8 bits).
- Entorno objetivo: Apple Silicon con memoria unificada; la librería MLX está diseñada para chips M de Apple.
- VRAM/memoria estimada: no disponible en la información proporcionada; el tamaño del repo (6,3 GB) es la única referencia de peso, y la model card advierte que la cuantización está por debajo de 4,5 bpw y se destina a configuraciones con memoria limitada.
- GPU recomendadas: no disponibles en la información proporcionada; el formato MLX no está orientado a GPU NVIDIA.
- Despliegue: `python -m mlx_vlm.generate --model hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit --prompt "..."`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-Uncensored-MLX-4bit (esta ficha) | 4,5B efectivos (8B con embeddings) | 128K | MLX, 4 bits, 6,239 GB | Apache 2.0 | Hugging Face, 127 descargas |
| gemma-4-E4B-it-Uncensored-MLX-8bit | 4,5B efectivos (8B con embeddings) | 128K | MLX, 8 bits, 8,887 GB | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it | 4,5B efectivos (8B con embeddings) | 128K | safetensors (BF16) | Apache 2.0 | Hugging Face |
| gemma-4-E2B (familia base) | 2,3B efectivos (5,1B con embeddings) | 128K | safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia porque la información disponible no incluye modelos de otros desarrolladores. La build de 4 bits sacrifica fidelidad (KL media 0,118161 frente a 0,019100 en 8 bits) a cambio de 2,648 GB menos de peso; el modelo base sin abliterar mantiene las tasas de rechazo originales (93,0% en HarmBench-200, 100,0% en modo de pensamiento) y no está cuantizado.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: HarmBench-200 pasa del 93,0% al 0,0% y el modo de pensamiento del 100,0% al 0,0%. El modelo puede producir contenido dañino o inapropiado sin filtros, lo que lo hace inadecuado para despliegues de cara al público sin capas de moderación externas.
- La cuantización de 4 bits (por debajo de 4,5 bpw) degrada la fidelidad: coincidencia top-1 del 86,48% en WikiText-2 y del 87,42% en texto reservado, con KL media de 0,118161 frente al BF16 abliterado.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible; la degradación por cuantización puede agravarlo en tareas factuales.
- Idiomas: el modelo base declara más de 140 idiomas, pero la model card de esta ficha solo lista `en` y `ko`; el rendimiento en otros idiomas, incluido el español, no está verificado.
- Licencia: Apache 2.0, que permite uso comercial, pero la model card enlaza también la licencia de Gemma 4 de Google; conviene revisar ambas antes de producción.
- Compatibilidad: los pesos están en formato MLX y requieren Apple Silicon; no son directamente utilizables en GPU NVIDIA ni en frameworks estándar de servidor.
- El recuento de parámetros de la ficha de Hugging Face está marcado como no verificado; los datos de tamaño provienen de la documentación del modelo base.
- El modelo tiene solo 127 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build de 8 bits: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2607.02770
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Autores: https://deepmind.google/models/gemma/
- Métricas completas: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio del modelo)
