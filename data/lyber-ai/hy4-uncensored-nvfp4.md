# lyber-ai/Hy4-UNCENSORED-NVFP4

## Resumen

Hy4-UNCENSORED-NVFP4 es una cuantización en NVFP4 (formato de 4 bits con escalado por bloques de NVIDIA, empaquetado mediante compressed-tensors) del modelo lyber-ai/Hy4-UNCENSORED-FP8, que a su vez deriva de la familia Tencent Hunyuan Hy4. Se trata de un modelo multimodal image-text-to-text con arquitectura Mixture of Experts y capacidades declaradas de razonamiento y tool calling, distribuido por el usuario lyber-ai con el sufijo "UNCENSORED", lo que indica que se ha reducido o eliminado el alineamiento de seguridad del modelo original.

El modelo cuenta con 402.382.460.126 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos frontera de gran escala. El repositorio ocupa 537 GB y se distribuye en formato NVFP4 de 8 bits empaquetados (etiqueta 8-bit), pensado para despliegue en hardware NVIDIA con soporte de FP4. Soporta siete idiomas declarados (inglés, chino, español, francés, japonés, coreano y ruso) y está pensado para cargas conversacionales multimodales.

La relevancia de esta ficha es doble: por un lado, muestra el estado de las técnicas de cuantización extrema (4 bits) aplicadas a modelos MoE de más de 400.000 millones de parámetros; por otro, el carácter "uncensored" y la licencia Tencent Hunyuan introducen caveats importantes para uso en producción que conviene evaluar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, familia Tencent Hunyuan Hy4 (tag hy_v4_vl) |
| Parametros totales | 402.382.460.126 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits con escalado por bloques, empaquetado como 8-bit via compressed-tensors); modelo base en FP8 |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | tencent-hunyuan (license:other) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 537.0 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como perteneciente a la familia Tencent Hunyuan Hy4 con arquitectura Mixture of Experts y capacidad de visión (tags moe y vision, pipeline image-text-to-text). Los 402.382 millones de parámetros totales confirman un diseño MoE de gran escala, aunque no se dispone del número de parámetros activos por token ni del número de expertos. El modelo base inmediato es lyber-ai/Hy4-UNCENSORED-FP8, una versión en FP8 del modelo original, sobre la que se ha aplicado una cuantización NVFP4 mediante la librería compressed-tensors.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineamiento (RLHF/DPO) ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. El sufijo "UNCENSORED" sugiere que el modelo base ha sido modificado para eliminar o reducir las capas de rechazo y alineamiento de seguridad, pero no se documenta el método empleado (fine-tuning, abliteration u otro). La cuantización NVFP4 es la innovación técnica principal documentada: reduce el peso del modelo a aproximadamente 537 GB, lo que facilita su despliegue en hardware NVIDIA con soporte nativo de FP4.

## Capacidades

- Generación de texto conversacional multi-turno en siete idiomas (inglés, chino, español, francés, japonés, coreano y ruso).
- Comprensión de imágenes y texto combinados (image-text-to-text), con capacidad de responder preguntas sobre imágenes.
- Razonamiento explícito: el modelo declara capacidad de reasoning, presumiblemente con etiquetas think para cadenas de pensamiento.
- Tool calling / function calling, según los tags del repositorio.
- Razonamiento multi-paso y uso en agentes, derivado de las capacidades de tool calling y reasoning.
- Modo conversacional sin restricciones de contenido (uncensored), orientado a usos donde el alineamiento estándar resulta limitante.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Análisis de documentos técnicos con imágenes: el modelo puede procesar capturas de pantalla, diagramas y texto combinados para extraer información estructurada, aprovechando su pipeline image-text-to-text y su contexto multilingüe.
- Asistencia conversacional multilingüe: con soporte para siete idiomas, puede atender usuarios en español, francés, japonés o coreano sin modelos auxiliares, útil en plataformas de soporte global.
- Automatización de agentes con tool calling: integrado en pipelines que requieren invocar APIs externas, el modelo puede planificar pasos y ejecutar llamadas a herramientas, adecuado para tareas de automatización de flujos.
- Investigación en seguridad y alineamiento: al ser una variante "uncensored", sirve como caso de estudio para analizar cómo la eliminación de capas de rechazo afecta al comportamiento del modelo en dominios sensibles.
- Generación de contenido creativo sin filtros: para aplicaciones de ficción, guiones o narrativa donde el alineamiento estándar bloquea contenido legítimo, el modelo ofrece menor tasa de rechazos.
- Procesamiento de imágenes en entornos con requisitos de privacidad: su despliegue local en hardware NVIDIA con FP4 permite ejecutar inferencia multimodal sin enviar datos a servicios externos.
- Evaluación de cuantización extrema: como referencia técnica para medir la degradación de calidad de un MoE de 400.000 millones de parámetros al pasar de FP8 a NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 537 GB en NVFP4, por lo que se requiere al menos ese espacio en memoria de GPU o un esquema de offloading a CPU/NVMe.
- GPU recomendadas: hardware NVIDIA con soporte nativo de FP4, como Blackwell (B200, GB200) o generaciones posteriores; en generaciones anteriores la cuantización NVFP4 puede no aprovecharse y degradar el rendimiento.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) sin offloading masivo, lo que haría inviable la inferencia en tiempo real.
- Opciones de despliegue: transformers con compressed-tensors; vLLM y TGI si soportan NVFP4 y la arquitectura Hy4; llama.cpp y Ollama no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lyber-ai/Hy4-UNCENSORED-NVFP4 | 402.382.460.126 | no disponible | tencent-hunyuan | gated, Hugging Face |
| lyber-ai/Hy4-UNCENSORED-FP8 (base) | no disponible | no disponible | tencent-hunyuan | Hugging Face |
| Modelo original Tencent Hunyuan Hy4 | no disponible | no disponible | tencent-hunyuan | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de especificaciones del modelo original en la información proporcionada.

## Limitaciones y advertencias

- El carácter "UNCENSORED" implica que el modelo puede generar contenido que los modelos alineados rechazarían; no es adecuado para aplicaciones orientadas al público general sin filtros adicionales.
- Riesgo elevado de alucinación y de respuestas no verificadas, especialmente en dominios factuales, al haberse reducido el alineamiento.
- La licencia tencent-hunyuan (license:other) impone condiciones específicas; es obligatorio revisar los términos antes de cualquier uso comercial, ya que puede restringir ciertos despliegues.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade fricción a la automatización de despliegues.
- No se documentan parámetros activos, contexto máximo ni composición del entrenamiento, lo que dificulta la planificación de capacidad y el ajuste fino.
- La cuantización NVFP4 puede introducir degradación de calidad respecto al modelo en FP8 o BF16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- El soporte de siete idiomas no garantiza calidad uniforme; el español y el francés pueden tener menor cobertura que el inglés y el chino.
- El tamaño de 537 GB y los requisitos de hardware NVIDIA de última generación limitan su uso a infraestructuras especializadas.

## Enlaces

- [Hugging Face: lyber-ai/Hy4-UNCENSORED-NVFP4](https://huggingface.co/lyber-ai/Hy4-UNCENSORED-NVFP4)
- [Modelo base: lyber-ai/Hy4-UNCENSORED-FP8](https://huggingface.co/lyber-ai/Hy4-UNCENSORED-FP8)
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales.
