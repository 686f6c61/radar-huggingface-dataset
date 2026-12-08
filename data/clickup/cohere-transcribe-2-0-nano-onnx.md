# clickup/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una exportación en formato ONNX del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs. Esta variante concreta la publica el equipo de ClickUp para uso interno en su producto Creative Studio (scene-studio), con el objetivo de generar subtítulos en el navegador sin depender de un repositorio de terceros. El modelo base es un sistema de voz a texto que cubre 14 idiomas y que incluye dos cabeceras de alineamiento para producir marcas temporales a nivel de palabra.

La exportación aplica cuantización de cuatro bits (simétrica, en bloques de 32) sobre los pesos del encoder y del decoder, lo que reduce el tamaño total del repositorio a unos 0,5 GB. El encoder se ha reexportado para conservar las cabeceras de alineamiento que la exportación comunitaria de `melser` omitía, mientras que el resto de grafos (cross-attention, decoder, tablas del frontend y tokenizador) se reutilizan byte a byte de esa exportación previa.

La relevancia de esta ficha es doble: por un lado documenta una alternativa ligera y ejecutable en navegador para transcripción con timestamps; por otro, sirve como ejemplo de cómo un equipo de producto publica artefactos de inferencia optimizados bajo licencia Apache-2.0, con hashes SHA-256 verificables para cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR con cabeceras de alineamiento (CTC y de fronteras de palabra) |
| Parametros totales | no disponible (pesos cuantizados a 4 bits; el encoder ocupa ~384 MB y el decoder ~104 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio expresada en frames de 80 ms para el encoder) |
| Tipos de cuantizacion | 4 bits simetrica, bloques de 32, `accuracy_level=4` (MatMulNBitsQuantizer de onnxruntime 1.32) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos separados para encoder, cache_init y decoder, con ficheros `.onnx.data` externos) |

## Arquitectura y entrenamiento

El modelo base es un sistema encoder-decoder de tipo transformer pensado para reconocimiento automático del habla. El encoder consume características de entrada en float32 con forma `[1, frames, 128]` y produce estados ocultos de dimensión 768 (`[1, encoder frames, 768]`). Sobre esa representación actúan dos cabeceras adicionales: una cabecera CTC de marcas temporales de palabra, que emite logits por frame de 80 ms sobre un vocabulario de 14.965 entradas, y una cabecera de fronteras de palabra que emite logits de inicio y fin por frame de espectrograma de 10 ms. El decoder y el inicializador de caché de cross-attention se mantienen sin cambios respecto a la exportación comunitaria.

La exportación se realizó con torch 2.15 y transformers 5.27 a partir del checkpoint `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8` del modelo original. La cuantización se aplicó con `MatMulNBitsQuantizer` de onnxruntime 1.32 sobre todas las MatMul excepto la proyección de la cabecera de fronteras, que se mantiene en fp32 igual que en transformers. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de marcas temporales a nivel de palabra mediante decodificación CTC forzada y refinamiento con la cabecera de fronteras.
- Salida de logits de frontera de palabra (inicio y fin) por frame de 10 ms, útil para alinear subtítulos con precisión.
- Decodificación voraz (greedy) sobre los grafos exportados; el formato y los prompts siguen el `FORMAT.md` de la exportación comunitaria.
- Ejecución en navegador mediante ONNX Runtime Web, orientada a subtitulado en tiempo real.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada más allá del propio ASR ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado en directo en aplicaciones web: el modelo puede ejecutarse en el navegador con ONNX Runtime Web para generar subtítulos sincronizados con marcas temporales por palabra, sin enviar audio a un servidor.
- Transcripción de reuniones y videollamadas: la ventana de contexto del encoder y las marcas temporales permiten segmentar intervenciones y generar actas con referencias de tiempo.
- Generación de subtítulos para vídeo bajo demanda: los timestamps por palabra facilitan el corte en frases y la exportación a formatos como SRT o WebVTT.
- Indexación y búsqueda de contenido audiovisual: la transcripción con tiempos permite construir índices buscables sobre archivos de audio y vídeo.
- Accesibilidad en productos SaaS: integración en herramientas de colaboración para ofrecer transcripción multilingüe a usuarios con discapacidad auditiva.
- Análisis de llamadas de atención al cliente: transcripción de conversaciones en varios idiomas para extraer métricas y detectar temas recurrentes.
- Prototipado rápido en local: al ocupar unos 0,5 GB y estar cuantizado a 4 bits, permite probar pipelines ASR en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el conjunto de pesos ocupa aproximadamente 0,5 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en navegador y en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño cuantizado, aunque la model card no confirma modelos concretos.
- Opciones de despliegue: ONNX Runtime (incluida la variante Web), con los grafos `encoder`, `cache_init` y `decoder` y las tablas del frontend.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| clickup/cohere-transcribe-2.0-nano-onnx | no disponible (cuantizado 4 bits) | no disponible | 14 | Apache-2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | 14 | Apache-2.0 | safetensors |
| melser/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible | 14 | Apache-2.0 | ONNX (sin cabeceras de alineamiento) |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento frente a otros sistemas ASR.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se recomienda evaluar el comportamiento por idioma antes de usarlo en producción.
- Riesgo de alucinación en audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento; no se aportan métricas de WER.
- El modelo está pensado para inferencia en navegador, lo que puede limitar el rendimiento en dispositivos de gama baja.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de atribución a Cohere, Cohere Labs y melser indicado en `NOTICE.md`.
- Los ficheros son inmutables: cualquier nueva exportación se publica como una revisión distinta, por lo que conviene fijar una revisión concreta en producción.
- No se dispone de información sobre el proceso de entrenamiento del modelo base (datos, fases de alineamiento, evaluación), lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/clickup/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportación comunitaria: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx
- Formato de la exportación comunitaria: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx/blob/8b08c53298bcb9277bd25bdc16f86126a27a9449/FORMAT.md
- ClickUp: https://clickup.com/
