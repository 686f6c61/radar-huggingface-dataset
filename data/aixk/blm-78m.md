# aixk/blm-78m

## Resumen

blm-78m es un modelo de generación de texto multilingüe ultracompacto de 78 millones de parámetros, publicado por el usuario aixk en Hugging Face. Según su model card, está diseñado para procesar cinco idiomas (coreano, inglés, japonés, chino simplificado y español) en entornos con recursos muy limitados, lo que lo sitúa en la categoría de modelos ligeros aptos para dispositivos de borde, CPU y GPUs de gama baja.

El modelo se distribuye en formato safetensors y aparece etiquetado con la arquitectura lfm2, lo que sugiere que se basa en la familia de modelos Liquid Foundation Models de Liquid AI, aunque la model card no proporciona detalles explícitos sobre la arquitectura interna, los datos de entrenamiento ni el procedimiento de ajuste. Con 77.529.728 parámetros según los metadatos del Hub y un tamaño de repositorio de 2,1 GB, el modelo es relevante ahora como opción de bajo coste para prototipado multilingüe, clasificación y generación conversacional en contextos donde no es viable desplegar modelos de miles de millones de parámetros.

La información pública disponible es escasa: la model card se limita a describir el tamaño, los idiomas soportados y enlaces al sitio web del autor, sin benchmarks, sin detalles de licencia y sin documentación técnica sobre el entrenamiento. Esta ficha refleja fielmente esa limitación y marca como "no disponible" todo dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (según tag del Hub; detalles internos no disponibles) |
| Parametros totales | 77.529.728 (aproximadamente 78M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | coreano (ko), inglés (en), japonés (ja), chino simplificado (zh), español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El tag `lfm2` del Hub apunta a la familia Liquid Foundation Models 2 de Liquid AI, una arquitectura híbrida que combina capas de atención con capas de tipo SSM (state space model) para reducir el coste computacional en secuencias largas. No obstante, la model card de aixk/blm-78m no confirma explícitamente esta arquitectura ni describe cómo se ha adaptado al tamaño de 78M de parámetros, por lo que debe tratarse como una inferencia a partir de las etiquetas y no como un dato verificado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La model card se limita a indicar el tamaño, los cinco idiomas soportados y el objetivo de eficiencia en entornos con recursos restringidos.

## Capacidades

- Generación de texto multilingüe en coreano, inglés, japonés, chino simplificado y español.
- Orientación conversacional, según la model card y las etiquetas del Hub.
- Generación de texto de propósito general (pipeline `text-generation`).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- No se documentan capacidades específicas de código o matemáticas.

## Casos de uso

- Prototipado multilingüe de bajo coste: el modelo permite validar pipelines de generación en cinco idiomas con un consumo de memoria muy reducido, adecuado para pruebas de concepto antes de escalar a modelos mayores.
- Generación de respuestas conversacionales en dispositivos de borde: con 78M de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para asistentes locales con requisitos de privacidad.
- Filtrado y clasificación de texto en varios idiomas: su tamaño permite desplegarlo como etapa previa de enrutamiento lingüístico o moderación en pipelines con alto volumen de peticiones.
- Generación de texto en aplicaciones embebidas: integrable en aplicaciones móviles o sistemas con memoria limitada donde no caben modelos de miles de millones de parámetros.
- Experimentación académica en modelos pequeños multilingües: útil como línea base para comparar técnicas de entrenamiento o destilación en cinco idiomas.
- Generación de borradores o autocompletado en español y otros idiomas soportados: adecuado para tareas de baja exigencia donde la latencia y el coste importan más que la calidad máxima.
- Servicio de generación de texto con cuantización y despliegue ligero: al distribuirse en safetensors, puede convertirse a formatos como GGUF para su uso con llama.cpp u Ollama, aunque el autor no documenta estas variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): aproximadamente 310 MB solo para pesos, más overhead de activaciones y KV cache; en FP16/BF16, alrededor de 155 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también funciona en GPUs de datacenter (A100, H100) aunque no las aprovecha.
- Cabe en GPU consumer y en CPU: sí, es uno de sus principales atractivos; puede ejecutarse en Raspberry Pi o portátiles sin GPU dedicada.
- Opciones de despliegue: al estar en safetensors, es compatible con bibliotecas como Transformers; para llama.cpp, Ollama o vLLM sería necesario convertir los pesos a los formatos correspondientes, algo no documentado por el autor.
- Latencia y throughput estimados: no disponibles; con 78M de parámetros se espera una latencia muy baja en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aixk/blm-78m | 78M | no disponible | ko, en, ja, zh, es | no disponible | Hugging Face |
| Qwen2.5-0.5B | 500M | 32K (según documentación pública) | multilingüe amplio | Apache 2.0 (según documentación pública) | Hugging Face |
| SmolLM2-135M | 135M | 8K (según documentación pública) | principalmente inglés | Apache 2.0 (según documentación pública) | Hugging Face |
| Gemma 2 2B | 2B | 8K (según documentación pública) | multilingüe | Gemma Terms (según documentación pública) | Hugging Face |

La comparativa debe tomarse con cautela: los datos de los modelos alternativos provienen de documentación pública general y no de una evaluación directa contra blm-78m, para el que no hay benchmarks publicados. blm-78m es el más pequeño de la lista y el único que declara soporte explícito de coreano y japonés junto con español, pero carece de licencia documentada y de métricas de calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos lingüísticos, culturales o de género.
- Riesgo de alucinación: previsiblemente alto en un modelo de 78M de parámetros sin benchmarks publicados; no hay evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte de los cinco idiomas no está cuantificado con métricas por idioma.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: la ausencia de benchmarks, de documentación de entrenamiento y de licencia explícita hace desaconsejable su uso en producción sin una evaluación propia previa.
- El modelo tiene muy pocas descargas (85) y likes (1) en el momento de la consulta, lo que indica una validación comunitaria mínima.
- La model card incluye enlaces al sitio web del autor y una dirección de contacto; no debe interpretarse como respaldo técnico ni como garantía de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aixk/blm-78m
- Sitio web oficial del autor: https://baar.uk/model/
- Contacto indicado en la model card: admin@baar.uk
