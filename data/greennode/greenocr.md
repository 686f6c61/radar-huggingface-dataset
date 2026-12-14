# GreenNode/GreenOCR

## Resumen

GreenOCR es un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y parseo de documentos, desarrollado por GreenNode. Se trata de un ajuste fino (fine-tune) del modelo base LightOnOCR-3-0.8B de LightOn, que a su vez se apoya en la arquitectura Qwen3.5. El modelo resuelve el problema de extraer texto estructurado de imágenes de documentos, incluyendo tablas y fórmulas matemáticas, y devuelve el resultado en formato conversacional.

Con aproximadamente 853 millones de parámetros y un tamaño de repositorio de 1,7 GB, GreenOCR se posiciona como un modelo compacto orientado a tareas de document parsing en producción, donde el coste de inferencia y la latencia importan. Su enfoque en salida conversacional permite integrarlo en pipelines de agentes y en flujos de extracción de datos sin post-procesado complejo.

Es relevante ahora porque cubre un nicho concreto (OCR estructurado con soporte de tablas y fórmulas) con un modelo pequeño y de licencia Apache 2.0, lo que facilita su despliegue en infraestructura propia. El acceso está restringido en Hugging Face y requiere aceptar las condiciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen3.5 (fine-tune de LightOnOCR-3-0.8B) |
| Parametros totales | 852.985.920 (~0,85 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

GreenOCR es un modelo de visión-lenguaje construido sobre la arquitectura Qwen3.5, heredada del modelo base LightOnOCR-3-0.8B. La arquitectura combina un codificador visual con un decodificador de lenguaje de tipo transformer, lo que permite procesar imágenes de documentos y generar texto estructurado de forma autorregresiva. El tag `qwen3_5` en el repositorio confirma la familia arquitectónica.

No se dispone de información detallada sobre el proceso de entrenamiento: no se especifican el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo se presenta como un fine-tune del base LightOnOCR-3-0.8B, orientado específicamente a tareas de OCR y document parsing. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parseo de documentos con extracción de estructura (secciones, párrafos).
- Extracción de tablas a partir de imágenes.
- Reconocimiento de fórmulas matemáticas.
- Salida en formato conversacional, lo que facilita su integración en flujos de diálogo y agentes.
- Capacidades multilingües limitadas a vietnamita e inglés.
- Procesamiento de entradas image-text-to-text mediante la librería transformers.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere despliegue en infraestructuras de inferencia gestionadas.

No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae texto y tablas de imágenes de documentos financieros y devuelve la información en formato conversacional, lo que simplifica el post-procesado en sistemas de contabilidad.
- Procesamiento de documentos en vietnamita e inglés: adecuado para empresas con operaciones en Vietnam o para corpus bilingües, gracias a su soporte explícito de ambos idiomas.
- Extracción de tablas de informes escaneados: convierte tablas de imágenes en texto estructurado, útil en pipelines de análisis de datos y business intelligence.
- Reconocimiento de fórmulas matemáticas: permite digitalizar apuntes, papers y material académico con expresiones matemáticas, integrándose en herramientas de edición científica.
- Automatización de entrada de datos en back-office: al ser un modelo de ~0,85B de parámetros, puede desplegarse en infraestructura modesta y procesar lotes de documentos con coste controlado.
- Integración en asistentes conversacionales documentales: su salida en formato conversacional permite conectarlo a agentes que respondan preguntas sobre documentos escaneados.
- Preprocesado para sistemas RAG: extrae texto limpio de documentos imagen para alimentar índices vectoriales y motores de búsqueda semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~0,85B de parámetros, en precisión FP16 se requieren aproximadamente 1,7 GB de pesos, más overhead de activaciones y del codificador visual; en la práctica, unos 3-4 GB de VRAM en FP16 y menos de 2 GB en cuantización de 8 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes; para despliegue en servidor, A10G, L4 o A100 para alto throughput.
- Cabe en GPU consumer: sí, en la mayoría de GPU con 6 GB o más de VRAM.
- Opciones de despliegue: transformers (librería oficial del repositorio), vLLM y TGI para servir a escala, y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GreenOCR | ~0,85B | no disponible | vi, en | Apache 2.0 | Fine-tune de LightOnOCR-3-0.8B, acceso restringido |
| LightOnOCR-3-0.8B (base) | ~0,8B | no disponible | no disponible | no disponible | Modelo base del que deriva GreenOCR |
| Modelos OCR-VL de mayor tamano (p. ej. Qwen2.5-VL 7B) | ~7B | no disponible | multilingüe amplio | no disponible | Mayor capacidad pero mayor coste de inferencia |

La comparativa con alternativas concretas es limitada porque no se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated en Hugging Face y requiere aceptar condiciones antes de descargarlo, lo que puede complicar la automatización en CI/CD.
- Cobertura lingüística limitada: solo vietnamita e inglés; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Sin datos de benchmarks: no hay evidencia publicada de precisión en OCR, tablas o fórmulas, por lo que la evaluación en producción debe hacerse con un conjunto de validación propio.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto plausible pero incorrecto en documentos con baja calidad de imagen o layouts complejos.
- Sesgos: no documentados por el autor; al ser un fine-tune sobre un base, puede heredar sesgos del corpus de entrenamiento original.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base LightOnOCR-3-0.8B y del acceso gated.
- Contexto y cuantizaciones no documentados: dificulta planificar despliegues con documentos de muchas páginas o con requisitos estrictos de memoria.
- Modelo pequeño: aunque eficiente, puede tener menor precisión que modelos OCR-VL de mayor tamaño en documentos muy densos o con tipografías difíciles.

## Enlaces

- Hugging Face: https://huggingface.co/GreenNode/GreenOCR
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Repositorio de LightOn (referencia del base): no disponible en la información proporcionada
