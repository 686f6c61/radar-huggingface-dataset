# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es una redistribución en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd en Hugging Face. El nombre indica que se trata de una variante "abliterated" (orientada a eliminar rechazos de seguridad) con un ajuste adicional etiquetado como "Aggressive", y distribuida con cuantizaciones de tipo imatrix. El pipeline declarado es image-text-to-text, por lo que el modelo base maneja entradas de texto e imagen.

El modelo base presenta una arquitectura Mixture-of-Experts según la nomenclatura A3B (35B totales, aproximadamente 3B activos), lo que permite inferencia con una huella de memoria comparativamente reducida frente a un denso de 35B. Los metadatos del Hub informan de 55.518.065.792 parámetros almacenados en los pesos y un tamaño de repositorio de 304,5 GB, coherente con múltiples cuantizaciones y ficheros GGUF.

Su relevancia práctica es doble: por un lado, ofrece alternativas cuantizadas para ejecución local de un modelo multimodal MoE de 35B; por otro, la etiqueta "uncensored" implica que las salvaguardas del modelo original han sido modificadas, un factor que condiciona cualquier evaluación de uso en producción. El acceso está restringido y requiere aceptar las condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal; tipo exacto no disponible |
| Parámetros totales | 35B (55.518.065.792 parámetros en los pesos según metadatos del Hub) |
| Parámetros activos | ~3B (según la nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF cuantizado (imatrix); niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 304,5 GB); safetensors del modelo base no incluidos en este repo |
| Pipeline declarado | image-text-to-text |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como una variante del base Qwen/Qwen4-35B-A3B, cuya nomenclatura indica un diseño Mixture-of-Experts con 35B parámetros totales y aproximadamente 3B activos por token. El pipeline image-text-to-text confirma que el modelo base soporta entradas visuales y textuales, por lo que la arquitectura integra un codificador de imagen junto al bloque de lenguaje. No se dispone de detalles de la arquitectura exacta (configuración de expertos, profundidad, mecanismo de atención) en la información proporcionada.

Tampoco se dispone de datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni de la metodología concreta empleada por hletrd para la abliteración y el ajuste "Aggressive". Las cuantizaciones GGUF del repo se generan con imatrix, un método de cuantización que utiliza estadísticas de importancia calculadas con un corpus de calibración para reducir el error en capas sensibles; los detalles de calibración no están disponibles. No se mencionan innovaciones técnicas adicionales como decodificación especulativa en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato GGUF, orientada a chats multi-turno.
- Procesamiento multimodal de entrada: texto e imagen (image-text-to-text), según el pipeline declarado y los tags.
- Ejecución local y en CPU/GPU mixto gracias al formato GGUF, compatible con motores de inferencia tipo llama.cpp/Ollama (endpoint compatible según tags).
- Variante abliterated: las salvaguardas de rechazo del modelo base están modificadas, lo que amplía el rango de respuestas generadas en temas que el base evitaría.
- No se confirma soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking en la información proporcionada.
- Cobertura multilingüe no disponible.

## Casos de uso

- **Inferencia local en estaciones de trabajo**: gracias a la arquitectura MoE (~3B activos) y al formato GGUF, se puede ejecutar en una RTX 4090 o, con cuantizaciones bajas, en equipos con 24 GB o menos, manteniendo el acceso a un modelo de 35B totales.
- **Asistentes conversacionales sin filtros en entornos de investigación**: útil para estudios sobre comportamiento de modelos sin salvaguardas, evaluación de sesgos o análisis de riesgos de seguridad.
- **Prototipado de aplicaciones multimodales**: dado el pipeline image-text-to-text, permite experimentar con descripción de imágenes y preguntas sobre contenido visual en entornos de desarrollo sin depender de APIs.
- **Generación de texto creativo sin restricciones**: el ajuste "Aggressive" y la abliteración facilitan la escritura de contenido que un modelo alineado rechazaría; debe usarse con revisión humana.
- **Evaluación comparativa de cuantizaciones**: el repositorio incluye múltiples ficheros GGUF cuantizados con imatrix, lo que permite medir el impacto de cada nivel de cuantización en pérdida de calidad y tamaño en disco.
- **Servido en infraestructura propia**: los tags indican compatibilidad con endpoints, por lo que puede desplegarse en servicios de inferencia tipo llama.cpp/Ollama dentro de una red interna.
- **Red teaming y análisis de seguridad**: la eliminación de rechazos facilita generar respuestas adversarias para auditar sistemas downstream y diseñar contramedidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Tampoco se dispone de resultados del modelo base Qwen/Qwen4-35B-A3B ni comparativas con otros modelos en el material proporcionado.

## Requisitos de hardware

- **VRAM estimada**: un modelo MoE de ~37B parámetros en FP16 requiere aproximadamente 74 GB; con cuantizaciones GGUF de 4 bits se reduce a unos 20-22 GB, y con niveles inferiores (Q2/Q3) puede bajar de 12 GB, aunque con pérdida de calidad no cuantificada.
- **GPU recomendadas**: para las cuantizaciones de mayor precisión (FP16/BF16), GPU con 80 GB como A100 o H100. Para cuantizaciones de 4 bits, GPUs de 24 GB como RTX 4090 o RTX 3090 son suficientes.
- **Consumer GPU**: sí cabe en GPUs de gama alta de consumo (RTX 4090, RTX 3090 Ti) con cuantizaciones de 4 bits o inferiores; en GPUs de 16 GB solo con cuantizaciones agresivas.
- **Opciones de despliegue**: formato GGUF compatible con llama.cpp, Ollama y endpoints compatibles. vLLM y TGI no tienen soporte nativo generalizado para GGUF en todas las configuraciones; la disponibilidad concreta no está confirmada en la información proporcionada.
- **Latencia y throughput**: no disponibles. La arquitectura MoE con ~3B activos sugiere throughput superior al de un denso de 35B, pero no hay mediciones publicadas en la información.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF | 35B (MoE, ~3B activos) | No disponible | Apache 2.0 | Gated en HF | Variante abliterated, GGUF imatrix, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE, ~3B activos) | No disponible | Apache 2.0 (según tags del repo derivado) | Público | Modelo original con salvaguardas |
| Alternativas MoE de ~30-35B | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- **Salvaguardas eliminadas**: la etiqueta "uncensored" y la abliteración implican que el modelo puede generar contenido dañino, ilegal o engañoso que el modelo base rechazaría. No es apto para aplicaciones orientadas a usuarios finales sin filtros adicionales.
- **Alucinaciones**: se desconocen las tasas de alucinación; la modificación del alineamiento puede degradar la fiabilidad factual respecto al base.
- **Riesgo de uso indebido**: la variante "Aggressive" sugiere un ajuste que podría fomentar respuestas más asertivas o sin restricciones, aumentando el riesgo en aplicaciones sensibles.
- **Contexto e idiomas**: no disponibles; no se puede garantizar soporte multilingüe ni ventanas de contexto específicas.
- **Licencia**: los tags indican Apache 2.0, heredada del modelo base; conviene verificar si la licencia del modelo base se mantiene intacta tras la abliteración.
- **Acceso restringido**: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- **Tamaño del repo**: 304,5 GB, lo que exige almacenamiento significativo si se descargan todas las cuantizaciones.
- **Datos incompletos**: fps, benchmarks, metodología de abliteración y detalles de calibración no están disponibles; cualquier afirmación de rendimiento es especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
