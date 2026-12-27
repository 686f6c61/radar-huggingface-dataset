# mrpringlepants/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de 30.000 millones de parámetros desarrollado por Meta Superintelligence Labs, con un encoder de percepción dedicado para entradas multimodales (texto, imagen y vídeo) y salida exclusivamente textual. Se presenta como una evolución del Muse Glimmer 1.0 y está orientado a flujos agénticos y de código, con énfasis en despliegue local eficiente.

Su interés principal reside en que mantiene el tamaño del modelo (~29,6B, incluyendo el encoder de visión) mientras amplía sus capacidades: razonamiento más conciso, secuencias de llamadas a herramientas más breves, contexto declarado de 1M+ tokens y soporte nativo de imagen y vídeo. Además, se publica con dos esquemas cuantizados (NVFP4 e INT4) generados mediante destilación con conocimiento de cuantización, junto con drafters de decodificación especulativa DFlash-2, un motor de inferencia propio ligero (*muse-inference*) y licencia Apache 2.0, lo que facilita el uso comercial y la ejecución en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepción (ViT-G/14) |
| Parámetros totales | ~29,6B (incluye encoder de visión); 29.776.626.688 según metadatos del Hub |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantización | NVFP4 (W4A16, bloques 1x16 con escalas FP8 y FP32) e INT4 asimétrico (grupo 256, escalas y puntos cero FP16); drafters W4A16 |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), librería transformers |
| Pipeline | image-text-to-text |
| Dimensiones | Hidden 6656; 52 capas; patrón de atención [Local, Local, Local, Global]; ventana deslizante 2048; atención con puerta (gated) |
| Cabezas de atención | 32 Q / 2 KV (GQA 16:1); head dimension 128 |
| FFN | SwiGLU, dimensión intermedia 19.968 |
| Codificación posicional | RoPE con θ = 500.000, solo en capas locales |
| Encoder de visión | ~1,8B, ViT-G/14, 50 capas, anchura 1536, patch size 14 |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales por imagen | Máximo 4.096 |
| Modalidades | Entrada: texto + imagen + vídeo; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |
| Fecha de publicación | Diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Muse Glimmer 1.0: un transformer causal denso con patrón de atención híbrido que repite tres capas locales con ventana deslizante de 2048 tokens seguidas de una capa global, con atención con puerta y GQA 16:1 (32 cabezas de consulta y 2 de clave/valor). La codificación posicional RoPE solo se aplica en las capas locales. El FFN usa SwiGLU con 19.968 dimensiones intermedias. El encoder de percepción es un ViT-G/14 de 50 capas y anchura 1536, que procesa imágenes y vídeo hasta un máximo de 4.096 tokens visuales por imagen; para su entrenamiento se cita el paper arXiv:2504.13181.

Los datos de entrenamiento son contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de la empresa. No se indican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Como innovaciones técnicas destacan la destilación con conocimiento de cuantización (QAD) para obtener los dos esquemas cuantizados, la decodificación especulativa con drafters DFlash-2 (~2,8B, 5 capas, W4A16) y el motor *muse-inference* basado en PyTorch, ExecuTorch y Helion, que apuesta por fusión de kernels y un servidor HTTP local con soporte de tool calling y multisesión.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con trazas de razonamiento más cortas que en la versión 1.0 según el autor.
- Programación y tareas de código complejas, con soporte específico para flujos agénticos.
- Tool calling y function calling, incluyendo secuencias de llamadas más concisas.
- Razonamiento agéntico de varios pasos y ejecución de tareas largas.
- Comprensión multimodal de imagen y vídeo como entrada, con salida textual.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contextos extendidos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa integrada mediante drafters DFlash-2 (~2,8B).
- Despliegue local mediante el motor *muse-inference* con servidor HTTP y multisesión.
- No se mencionan modos especiales adicionales como thinking mode explícito ni salida de audio.

## Casos de uso

- Asistente de programación en local: el modelo puede analizar repositorios completos y mantener tareas de codificación prolongadas gracias a su ventana de 1M+ tokens, con pesos INT4/NVFP4 y drafters especulativos que reducen la latencia en GPU de consumo.
- Automatización agéntica con herramientas: con tool calling y secuencias de llamadas más concisas, es adecuado para pipelines que encadenan búsquedas, ejecuciones de código y escritura de archivos con menor sobrecoste computacional.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno e incorporar capturas de pantalla o vídeo adjunto en la consulta, manteniendo el contexto de la sesión durante largos periodos.
- Documentación técnica asistida: a partir de diagramas, capturas de interfaz o vídeos de demostración, el modelo puede redactar explicaciones y documentación en texto.
- Análisis de contenido audiovisual: con un encoder ViT-G/14 de 1,8B y hasta 4.096 tokens visuales por imagen, resulta apto para describir y resumir vídeo e imagen dentro de flujos automatizados.
- Despliegue en estaciones de trabajo sin GPU Blackwell: el esquema INT4 (INT4w/INT8a) y los pesos GGUF facilitan la ejecución en Apple M5+, GPU NVIDIA pre-Blackwell, GPU AMD/Intel y CPU.
- Integración en aplicaciones de escritorio: el motor *muse-inference* expone un servidor HTTP local con multisesión, de modo que aplicaciones existentes pueden apuntar a él para incorporar el modelo sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. El autor sí aporta dos cifras de degradación de calidad respecto al modelo en precisión completa:

| Esquema | Pérdida media de precisión frente a BF16 |
|---|---|
| NVFP4 | 1,3 % |
| INT4 (INT4w / INT8a) | 2,0 % |

Ambos esquemas presentan un consumo de memoria similar según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~59,6 GB de pesos (tamaño del repo), por encima de lo que permite una GPU de consumo individual; requiere hardware profesional (por ejemplo, A100/H100 de 80 GB) o configuración multidispositivo.
- VRAM estimada con NVFP4 o INT4: el autor indica consumo de memoria similar entre ambos esquemas, aunque no facilita cifras exactas; los pesos cuantizados a 4 bits suponen aproximadamente una cuarta parte del tamaño en BF16.
- NVFP4 está pensado para GPU NVIDIA Blackwell con Tensor Cores NVFP4 nativos.
- INT4 (INT4w/INT8a) está orientado a hardware con operaciones INT8 nativas: Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPU AMD/Intel y CPU.
- En runtimes sin aceleración nativa NVFP4 o INT8 se puede servir cualquiera de los dos formatos en modo W4A16 (activaciones BF16/FP16).
- Opciones de despliegue: transformers; motor *muse-inference* (PyTorch, ExecuTorch, Helion) con servidor HTTP local; formatos GGUF con tipos Q4_1 y Q8_0 para detectores y cuantizaciones.
- Latencia y throughput: no disponibles en la información proporcionada. El autor destaca que la combinación de cuantización y decodificación especulativa con DFlash-2 acelera la inferencia local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B (denso) | 1M+ tokens | Texto + imagen + vídeo (entrada) | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Referenciado en la colección de Meta |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de modelos competidores ni de resultados comparativos publicados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el modelo se entrenó con datos públicos, de terceros y de productos de Meta, por lo que puede heredar los sesgos de esas fuentes.
- Alucinación: no hay datos publicados sobre tasas de alucinación; como todo modelo generativo, existe riesgo, especialmente sin verificación externa y en tareas agénticas con herramientas.
- Idiomas: la información no detalla idiomas soportados, lo que impide garantizar rendimiento fuera del inglés o del conjunto de entrenamiento.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial; deben respetarse las condiciones estándar de atribución.
- Soporte en motores: la model card advierte de que aún no existe soporte nativo de Muse Glimmer 1.5 en los motores de inferencia habituales y remite a una guía de inicio temporal.
- Cuantización: la cuantización NVFP4 reduce la precisión media un 1,3 % y la INT4 un 2,0 % frente a BF16; en producción conviene validar el impacto en la tarea concreta.
- Contexto largo: aunque se declara 1M+ tokens, con ventana deslizante de 2048 en capas locales, el rendimiento en el extremo del contexto no se documenta con benchmarks.
- Fecha de corte de conocimiento: 2026-02-28; el modelo no conoce eventos posteriores salvo que se le proporcionen vía herramientas o contexto.
- Repositorio: el ID del Hub (`mrpringlepants/Muse-Glimmer-1.5-30B`) no coincide con el autor declarado en la model card (Meta Superintelligence Labs), lo que conviene verificar antes de usarlo en producción.

## Enlaces

- [Hugging Face: mrpringlepants/Muse-Glimmer-1.5-30B](https://huggingface.co/mrpringlepants/Muse-Glimmer-1.5-30B)
- [Colección Muse Glimmer 1.5](https://huggingface.co/collections/meta-models/muse-glimmer-15)
- [Guía de inicio de Muse Glimmer 1.5](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Paper del encoder de percepción (arXiv:2504.13181)](https://arxiv.org/abs/2504.13181)
- [Paper sobre cuantización de KV cache sin escala global (arXiv:2609.19969)](https://arxiv.org/abs/2609.19969)
- [Blog de DFlash-2](https://inco.ai/blog/dflash2/)
- [Blog de NVIDIA sobre quantization-aware training](https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/)
- [Repositorio muse-inference en GitHub](https://github.com/meta-models/muse-inference)
