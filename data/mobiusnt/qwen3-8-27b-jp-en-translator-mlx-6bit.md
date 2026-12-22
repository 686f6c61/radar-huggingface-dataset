# mobiusNT/Qwen3.8-27B-JP-EN-Translator-MLX-6bit

## Resumen

Qwen3.8-27B-JP-EN-Translator-MLX-6bit es una conversión cuantizada en 6 bits (group size 64) para el framework MLX de Apple del modelo llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator, un fine-tune especializado en traducción japonés-inglés derivado a su vez de Qwen/Qwen3.8-27B. El repositorio lo publica el usuario mobiusNT y está orientado a la inferencia local en hardware Apple Silicon mediante la librería mlx-vlm.

Se trata de una variante de 27.000 millones de parámetros con pipeline image-text-to-text, lo que indica que conserva el codificador visual del modelo base (en BF16) y puede procesar entradas de imagen junto con texto. El ajuste fino del que parte está etiquetado como "uncensored" y "heretic", es decir, con las capas de rechazo reducidas respecto al modelo original de Qwen.

Es relevante porque permite ejecutar un traductor japonés-inglés de gran tamaño en Mac con memoria unificada, manteniendo capacidades multimodales y el contexto del Qwen3.8 original, bajo licencia Apache 2.0. El repositorio ocupa 22,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con codificador visual; familia Qwen3.8 (según etiquetas del repo) |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit con group size 64 (gs64); codificador visual en BF16 |
| Idiomas soportados | no disponible en la metadata; el fine-tune está orientado a japonés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo: se parte de llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator y se convierte a 6 bits con group size 64 mediante mlx-vlm, preservando el codificador visual en BF16. La arquitectura subyacente corresponde a la familia Qwen3.8 de 27B, de tipo transformer denso con capacidades multimodales (entrada de imagen y texto), según las etiquetas del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el fine-tune intermedio empleó RLHF, DPO u otras técnicas de alineación. El sufijo "Ultra-Uncensored-Heretic" del modelo base sugiere que se aplicó algún procedimiento de reducción de rechazos (abliteración o fine-tuning sin censura), pero el repositorio no documenta el método. Tampoco se detalla la estrategia de cuantización más allá del formato 6-bit gs64.

## Capacidades

- Traducción japonés-inglés: caso de uso principal declarado en el nombre y en el ejemplo de uso de la model card.
- Generación de texto conversacional en modo chat (etiqueta conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador visual preservado en BF16.
- Capacidades heredadas del Qwen3.8-27B base (razonamiento, código, matemáticas) de forma potencial, aunque no documentadas en este repositorio.
- Comportamiento con rechazos reducidos respecto al modelo original, según la denominación "uncensored/heretic" del fine-tune.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Traducción local de documentos japonés-inglés en Mac: el modelo se ejecuta con mlx-vlm sobre Apple Silicon y permite traducir texto con temperatura baja (0.3 en el ejemplo oficial) sin enviar datos a la nube.
- Traducción de capturas de pantalla o páginas escaneadas: al conservar el codificador visual, puede recibir una imagen con texto japonés y devolver la traducción al inglés en una sola pasada.
- Localización de contenido para productos o documentación: útil para equipos que necesitan traducir material japonés manteniendo un tono natural, con control total sobre el despliegue.
- Procesamiento por lotes en estaciones de trabajo Apple: el formato MLX 6-bit reduce el peso del modelo respecto a BF16, facilitando la carga en Mac con memoria unificada amplia.
- Investigación sobre modelos sin censura: el linaje "uncensored/heretic" lo hace interesante para estudiar el efecto de la reducción de rechazos en tareas de traducción.
- Prototipado de asistentes bilingües japonés-inglés: la combinación de conversación y visión permite construir demos que respondan a texto e imagen en ambos idiomas.
- Evaluación de cuantización: sirve como referencia para medir la pérdida de calidad de la traducción al pasar de BF16 a 6-bit gs64 en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 22,8 GB, por lo que la inferencia requiere al menos esa cantidad de memoria unificada más el espacio de trabajo del contexto y del codificador visual.
- Hardware objetivo: Apple Silicon (MLX), típicamente Mac con 32 GB o más de memoria unificada; no se indica compatibilidad con GPU NVIDIA.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM en su formato nativo MLX; no se documentan conversiones GGUF alternativas.
- Despliegue: mlx-vlm (comando `python -m mlx_vlm.generate` documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-JP-EN-Translator-MLX-6bit | 27B (no verificado) | no disponible | MLX safetensors 6-bit | Apache 2.0 | Cuantización MLX del fine-tune de llmfan46 |
| llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator | 27B (no verificado) | no disponible | safetensors (precisión original) | Apache 2.0 (según el repo) | Modelo base del que deriva esta conversión |
| Qwen/Qwen3.8-27B | 27B (no verificado) | no disponible | safetensors | Apache 2.0 (según el repo) | Modelo upstream original de Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El fine-tune base está marcado como "uncensored" y "heretic": es previsible que genere contenido que el Qwen3.8 original rechazaría, lo que exige filtros propios en producción.
- Riesgo de alucinación en traducción no documentado; conviene validar con muestras antes de uso crítico.
- La cuantización a 6-bit gs64 puede degradar la calidad respecto al modelo en precisión completa; no hay evaluación publicada.
- El repositorio no declara idiomas soportados ni longitud de contexto; no asumas capacidades multilingües más allá de japonés e inglés.
- Formato exclusivo MLX: no es directamente utilizable en ecosistemas CUDA sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el upstream deben verificarse por separado.
- Repositorio sin descargas ni likes: no hay evidencia comunitaria de validación ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mobiusNT/Qwen3.8-27B-JP-EN-Translator-MLX-6bit
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator
- Upstream citado en la model card: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería de inferencia: mlx-vlm (`pip install -U mlx-vlm`)
