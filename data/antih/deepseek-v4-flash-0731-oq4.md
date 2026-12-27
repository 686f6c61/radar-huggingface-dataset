# antih/DeepSeek-V4-Flash-0731-oQ4

## Resumen
DeepSeek-V4-Flash-0731-oQ4 es una conversión cuantizada a 4 bits, en formato MLX, del modelo DeepSeek-V4-Flash-0731 de DeepSeek. La publica el usuario antih en Hugging Face el 26 de diciembre de 2026, con el objetivo de ejecutar el modelo en Apple Silicon mediante la librería MLX y la herramienta oMLX. El modelo original es de tipo generación de texto (pipeline text-generation) y esta conversión no modifica su comportamiento; el autor indica explícitamente que solo ha cambiado la representación numérica de los pesos.

La conversión se ha realizado con oMLX 0.8.6rc2, nivel de cuantización oQ 4 y ajustes por defecto, sobre la revisión 7872f01b1d1fe23eabc4c98b48bffcef5a386062 del modelo base. El tamaño del repositorio es de 154,9 GB y la cuantización utiliza safetensors MLX. Según la model card, se ha omitido el modelo draft para decodificación especulativa y solo se ha probado en oMLX 0.8.6rc2 sobre un Mac Studio M5 Ultra con 512 GB de memoria unificada.

Su relevancia es acotada pero útil: permite a desarrolladores con hardware Apple probar una cuantización de 4 bits de un modelo de clase Flash de DeepSeek sin necesidad de GPUs NVIDIA. No obstante, el tamaño del repositorio (154,9 GB) indica que el modelo original tiene una escala muy superior a la de un modelo compacto, y los únicos datos de rendimiento disponibles son pruebas de humo, no benchmarks. Existe además una variante "hermana" ablacionada, antih/DeepSeek-V4-Flash-0731-Abliterated-oQ4, idéntica salvo por la ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia DeepSeek-V4; la model card no detalla transformer, MoE o híbrida) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (oQ nivel 4, herramienta oMLX 0.8.6rc2) |
| Idiomas soportados | No disponible |
| Licencia | MIT (la misma que el modelo base) |
| Formato de pesos | Safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base DeepSeek-V4-Flash-0731 ni su proceso de entrenamiento (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO). Los únicos datos técnicos disponibles se refieren a la conversión: se ha aplicado cuantización oQ de nivel 4 con oMLX 0.8.6rc2 y ajustes por defecto sobre la revisión 7872f01b1d1fe23eabc4c98b48bffcef5a386062 del modelo original.

El autor indica que el comportamiento del modelo no se ha editado durante la conversión. Tampoco se incluye el modelo draft para decodificación especulativa, por lo que esta variante no ofrece esa aceleración. La única variación respecto al modelo base es la cuantización de los pesos a 4 bits en el formato MLX. El repositorio ocupa 154,9 GB, lo que sugiere que el modelo base es de gran escala, pero no se confirma el número de parámetros.

## Capacidades
- Generación de texto auto-regresiva (pipeline text-generation).
- Razonamiento y generación de contenido conversacional: las pruebas de humo del autor incluyen 5 peticiones ordinarias en las que el modelo no rechazó ninguna respuesta.
- Capacidades técnicas específicas (código, matemáticas, visión, tool calling, agentes, modos de pensamiento): no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (la model card no declara idiomas soportados).
- Ejecución en Apple Silicon mediante MLX y oMLX, con pesos cuantizados a 4 bits.

## Casos de uso
- Evaluación de modelos en Apple Silicon: el modelo está pensado para desarrolladores que quieren probar una cuantización de 4 bits de DeepSeek-V4-Flash en un Mac con MLX antes de decidir si invertir en hardware NVIDIA o en la versión sin cuantizar. La integración con oMLX 0.8.6rc2 está verificada por el autor.
- Prototipado y pruebas de humo de pipelines de text-generation: el autor ha validado 8 de 8 comprobaciones scripted, lo que lo hace apto para validar integraciones en entornos locales.
- Investigación sobre cuantización de 4 bits: sirve para comparar el efecto de la cuantización oQ 4 frente al modelo base y frente a la variante ablacionada, que comparten herramienta y ajustes.
- Estudio de abliteración: al existir una variante ablacionada idéntica salvo en ese ajuste, el par permite comparar comportamiento con y sin ablación manteniendo constantes la cuantización y el resto de condiciones.
- Despliegue en estaciones de trabajo con memoria unificada grande: con 512 GB de RAM como en el Mac Studio del autor, es posible cargar el modelo en local sin GPUs dedicadas.
- Experimentación con decodificación no especulativa: al no incluir modelo draft, es un caso de referencia para medir el coste de prescindir de esa optimización, siempre que se disponga de benchmarks propios (el autor solo reporta pruebas de humo).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta pruebas de humo: 8 de 8 comprobaciones scripted superadas y 0 de 5 peticiones ordinarias rechazadas, con temperatura 0 y cada pregunta realizada una vez. La velocidad observada fue de 22 a 23 tokens por segundo en oMLX 0.8.6rc2 sobre un Mac Studio M5 Ultra con 512 GB de memoria. El propio autor advierte que se trata de un smoke test, no de un benchmark.

## Requisitos de hardware
- El repositorio ocupa 154,9 GB, por lo que la carga en memoria requiere al menos esa cantidad de memoria unificada o VRAM, más el margen de trabajo del runtime.
- El autor lo ha probado únicamente en un Mac Studio M5 Ultra con 512 GB de memoria unificada.
- No cabe en GPUs de consumo (RTX 4090 con 24 GB, por ejemplo) según el tamaño del repositorio.
- No hay información sobre requisitos en GPUs profesionales (A100, H100) para esta conversión MLX.
- Librería: MLX, con la herramienta oMLX 0.8.6rc2. No se mencionan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI.
- Rendimiento reportado: 22 a 23 tokens por segundo en el hardware del autor, sin modelo draft de decodificación especulativa.

## Comparativa con modelos similares
No disponible. La información proporcionada solo permite comparar con el modelo base deepseek-ai/DeepSeek-V4-Flash-0731 y con la variante antih/DeepSeek-V4-Flash-0731-Abliterated-oQ4, que se resumen a continuación; no se aportan datos de benchmarks ni de otros modelos de la misma categoría.

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| antih/DeepSeek-V4-Flash-0731-oQ4 | No disponible | No disponible | 4 bits (oQ 4) | MIT | Hugging Face, MLX/oMLX |
| deepseek-ai/DeepSeek-V4-Flash-0731 | No disponible | No disponible | Original (revisión 7872f01b...) | MIT | Hugging Face (modelo base) |
| antih/DeepSeek-V4-Flash-0731-Abliterated-oQ4 | No disponible | No disponible | 4 bits (oQ 4) | MIT | Hugging Face, MLX/oMLX |

## Limitaciones y advertencias
- No hay información sobre sesgos del modelo en la model card.
- El autor mide 0 de 5 peticiones rechazadas en pruebas de humo, sin datos de alucinación ni de precisión factual; el riesgo de alucinación no está evaluado.
- Idioma y contexto: no se declara ningún idioma soportado ni longitud de contexto.
- Los datos de rendimiento (8/8 comprobaciones, 0/5 rechazos, 22-23 tokens/s) provienen de pruebas de humo con temperatura 0 y una sola ejecución por pregunta, por lo que no son extrapolables a producción.
- El modelo está verificado únicamente en oMLX 0.8.6rc2 sobre un Mac Studio M5 Ultra; otros entornos MLX o configuraciones no están validados.
- Se excluye el modelo draft de decodificación especulativa, lo que reduce el rendimiento frente a despliegues que sí lo usen.
- La licencia MIT se hereda del modelo base; el autor solo indica que DeepSeek es el creador del modelo. Verificar los términos del modelo base antes de uso comercial.
- El tamaño del repositorio (154,9 GB) hace inviable la ejecución en hardware de consumo; no se dispone de cuantizaciones alternativas de menor tamaño publicadas por este autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso de la comunidad ni mantenimiento continuado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/antih/DeepSeek-V4-Flash-0731-oQ4
- Modelo base: deepseek-ai/DeepSeek-V4-Flash-0731 (no se proporciona URL directa; inferible como https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731)
- Variante ablacionada: https://huggingface.co/antih/DeepSeek-V4-Flash-0731-Abliterated-oQ4
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
