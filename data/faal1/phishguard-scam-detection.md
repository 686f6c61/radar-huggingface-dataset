# Faal1/phishguard-scam-detection

## Resumen

Phishguard-scam-detection es un modelo de clasificación de texto publicado por el usuario Faal1 en Hugging Face, orientado a la detección de estafas, phishing y spam. El modelo se distribuye a través de la librería transformers y emplea una arquitectura basada en DeBERTa, según indican las etiquetas del repositorio, combinada con artefactos serializados con joblib, lo que sugiere un pipeline híbrido de preprocesado y clasificación. El repositorio ocupa aproximadamente 1,3 GB y se distribuye bajo una licencia de tipo "other" con acceso restringido (gated), lo que obliga a aceptar condiciones adicionales antes de su descarga.

La relevancia del modelo radica en su enfoque de seguridad aplicada: la detección automática de mensajes fraudulentos es un problema operativo real para plataformas de mensajería, correo electrónico y marketplaces. No obstante, la información pública disponible es muy limitada: no se especifican idiomas soportados, tamaño de parámetros, longitud de contexto ni datos de entrenamiento, y el modelo no registra descargas ni interacciones en el momento de redactar esta ficha. Cualquier evaluación en producción debe realizarse con cautela y validación propia.

Dado que el autor no ha publicado una model card detallada ni resultados de benchmarks, esta ficha se limita a describir lo que puede inferirse de los metadatos del repositorio y a señalar explícitamente los vacíos de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en DeBERTa (encoder transformer para clasificación de texto), según etiquetas del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repositorio incluye safetensors y artefactos joblib |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors y joblib |
| Pipeline | text-classification |
| Tamano del repositorio | 1,3 GB |
| Acceso | gated (restringido) |

## Arquitectura y entrenamiento

La información disponible apunta a un encoder transformer de la familia DeBERTa, especializado en clasificación de secuencias de texto. El repositorio combina pesos en formato safetensors con artefactos serializados mediante joblib, lo que habitualmente indica la presencia de un pipeline de preprocesado (vectorizadores, tokenizadores o clasificadores auxiliares) empaquetado junto al modelo principal. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO.

Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa, atención lineal o mecanismos de razonamiento multi-paso. El tamaño del repositorio (1,3 GB) es coherente con un modelo de tamaño medio-alto en precisión completa o con múltiples artefactos auxiliares, pero no permite determinar con exactitud la arquitectura ni el número de parámetros.

## Capacidades

- Clasificación de texto orientada a la detección de estafas, phishing y spam, según las etiquetas del repositorio.
- Integración con la librería transformers y con el pipeline de text-classification.
- Compatible con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Filtrado de correo electrónico fraudulento: el modelo puede clasificar mensajes entrantes como phishing o spam antes de que lleguen a la bandeja de entrada, integrándose en un pipeline de preprocesado con transformers.
- Moderación de mensajes en plataformas de mensajería: permite etiquetar conversaciones sospechosas en tiempo real para su revisión humana, siempre que se valide su precisión en el dominio concreto.
- Protección en marketplaces y clasificados: detección de anuncios fraudulentos o intentos de estafa en publicaciones de compraventa.
- Enriquecimiento de sistemas anti-fraude: como señal adicional en un motor de scoring que combine reglas heurísticas con clasificación supervisada.
- Análisis de campañas de smishing: clasificación de SMS y mensajes de texto sospechosos en entornos corporativos.
- Investigación en seguridad: como línea base para experimentos de detección de phishing y comparación con otros clasificadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (1,3 GB) sugiere que un modelo de este orden puede ejecutarse en GPU consumer con 8-16 GB de VRAM, pero no puede confirmarse sin conocer el número de parámetros.
- GPU recomendadas: no disponibles; por la familia DeBERTa, cabría esperar buen rendimiento en RTX 3090, RTX 4090, A100 o H100, pero no hay datos confirmados.
- Compatibilidad con GPU consumer: probable, pero no confirmada.
- Opciones de despliegue: transformers (pipeline de text-classification); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan parámetros, contexto, idiomas ni dataset de entrenamiento, lo que dificulta evaluar su idoneidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, y la licencia "other" puede imponer restricciones adicionales para uso comercial.
- Riesgo de alucinación y falsos positivos: como clasificador, puede etiquetar erróneamente mensajes legítimos como fraudulentos; requiere validación con datos propios.
- Sesgos desconocidos: al no publicarse la composición del dataset, no puede evaluarse el sesgo lingüístico, cultural o de dominio.
- Idiomas no especificados: no puede asumirse soporte multilingüe sin validación.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura (2026-12-03) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Faal1/phishguard-scam-detection
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
