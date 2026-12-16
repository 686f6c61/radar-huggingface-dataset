# 11-47/GeoLM-Reasoner-v1

## Resumen

GeoLM-Reasoner-v1 es un modelo de lenguaje causal especializado en geometría y demostración de teoremas, desarrollado por el usuario 11-47 y publicado en Hugging Face bajo licencia Apache 2.0. Con aproximadamente 100 millones de parámetros (99.994.624 según los metadatos del Hub), se posiciona como un modelo compacto orientado a razonamiento neuro-simbólico y aritmética exacta, dos capacidades poco habituales en modelos de este tamaño.

El modelo emplea el tokenizador de Qwen3-VL y está etiquetado como `geo_lm`, `theorem-proving`, `neuro-symbolic` y `exact-arithmetic`, lo que sugiere un enfoque híbrido entre razonamiento neuronal y verificación simbólica para problemas geométricos. Su pipeline es `text-generation` y se distribuye en formato safetensors con código personalizado (`custom_code`), lo que implica que requiere confiar en implementación remota para cargarlo.

Su relevancia radica en explorar el nicho de modelos pequeños especializados en dominios matemáticos verificables, donde la aritmética exacta y la demostración formal pueden resultar más útiles que el conocimiento general. El acceso está restringido (gated) y el repositorio tiene un tamaño de 0,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM (transformer decoder-only, según tag `causal-lm`); detalles internos no disponibles |
| Parámetros totales | 99.994.624 (~100 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo de lenguaje causal (`causal-lm`) orientado a generación de texto, con etiquetas que apuntan a un diseño neuro-simbólico y a capacidades de aritmética exacta. El tokenizador es el de Qwen3-VL, lo que sugiere compatibilidad con el vocabulario y la tokenización de la familia Qwen3-VL, aunque no se especifica si el modelo reutiliza componentes de esa familia o solo su tokenizador.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otros ajustes por preferencias. Tampoco hay información sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, mecanismos de verificación simbólica integrados, etc.). El tag `custom_code` indica que el modelo incluye código propio en el repositorio, probablemente para implementar el componente neuro-simbólico o la aritmética exacta, pero no se detalla su funcionamiento.

## Capacidades

- Generación de texto en el dominio de geometría y demostración de teoremas.
- Razonamiento neuro-simbólico: combinación de inferencia neuronal con verificación o cómputo simbólico (según etiquetas del modelo).
- Aritmética exacta: capacidad declarada para realizar operaciones numéricas sin los errores típicos de aproximación de los LLM.
- Demostración de teoremas geométricos (`theorem-proving`).
- Modo conversacional (`conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el enfoque neuro-simbólico podría facilitar cadenas de razonamiento verificables, pero no se confirma.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Resolución de problemas geométricos escolares y de competición: el modelo puede generar demostraciones paso a paso de problemas de geometría plana y sólida, aprovechando su especialización y la aritmética exacta para evitar errores en cálculos de ángulos, longitudes y áreas.
- Verificación de demostraciones matemáticas: integrado en un pipeline educativo o de corrección automática, el modelo puede comprobar la validez de pasos intermedios en demostraciones geométricas gracias a su enfoque neuro-simbólico.
- Asistente de tutoría matemática: al ser un modelo de ~100 M de parámetros, puede desplegarse en entornos con recursos limitados (aulas, dispositivos locales) para ofrecer explicaciones conversacionales de conceptos geométricos.
- Generación de ejercicios y problemas: el modelo puede producir enunciados de problemas geométricos con soluciones verificables, útil para plataformas de e-learning que necesitan contenido generado automáticamente.
- Prototipado de razonamiento verificable en investigación: investigadores en IA neuro-simbólica pueden usar el modelo como banco de pruebas para estudiar cómo combinar inferencia neuronal con verificación simbólica en un modelo pequeño.
- Integración en pipelines de cálculo geométrico asistido: en herramientas CAD o de análisis geométrico, el modelo podría interpretar descripciones en lenguaje natural y producir cálculos exactos o pasos de resolución, aunque requeriría validación adicional por ser un modelo de 100 M.
- Experimentación educativa con modelos compactos: por su tamaño reducido y licencia Apache 2.0, es adecuado para enseñar fine-tuning y despliegue de modelos especializados en dominios matemáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~100 M de parámetros en fp16, aproximadamente 0,2 GB de pesos; en fp32, ~0,4 GB. Sumando overhead de activaciones y contexto, el consumo típico estaría por debajo de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también puede ejecutarse en CPU con latencia aceptable para un modelo de este tamaño.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de exportar a GGUF para llama.cpp u Ollama, aunque no se han publicado conversiones oficiales. vLLM y TGI serían viables técnicamente, pero no hay confirmación de compatibilidad con el `custom_code`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (modelos especializados en geometría y demostración de teoremas de ~100 M de parámetros). Los modelos comparables habituales en demostración de teoremas (como los basados en Lean o Isabelle) tienen arquitecturas y datos de entrenamiento muy distintos, y no se han proporcionado métricas de este modelo que permitan comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoLM-Reasoner-v1 | ~100 M | No disponible | Apache 2.0 | Gated en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo especializado en geometría, su conocimiento fuera de ese dominio probablemente sea muy limitado.
- Riesgo de alucinación: presente como en cualquier LLM; la aritmética exacta y el enfoque neuro-simbólico pueden mitigarlo en cálculos, pero no hay evidencia publicada de su fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada y los idiomas soportados no se indican; no se puede asumir un buen rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- El modelo incluye `custom_code`, lo que implica ejecutar código remoto al cargarlo; en producción conviene auditar dicho código antes de confiar en él.
- Con ~100 M de parámetros, la capacidad de razonamiento general y de generalización fuera del dominio geométrico será limitada en comparación con modelos de mayor escala.
- No hay benchmarks publicados ni documentación de entrenamiento, lo que dificulta evaluar su calidad real antes de adoptarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/GeoLM-Reasoner-v1
