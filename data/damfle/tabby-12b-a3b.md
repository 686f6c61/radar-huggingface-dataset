# damfle/Tabby-12B-A3B

## Resumen
Tabby-12B-A3B es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario damfle en Hugging Face el 18 de diciembre de 2026. Se trata de una reducción experimental de una arquitectura de mezcla de expertos (MoE): pasa de 35.000 millones de parámetros totales a 12.000 millones, manteniendo aproximadamente 3.000 millones de parámetros activos por token.

El proceso de reducción se basa en fusionar expertos enrutados mediante una pasada de calibración de uso, combinando expertos muy utilizados con otros de bajo uso y promediando los pesos según la proporción de uso, hasta conservar 128 expertos. También se reduce proporcionalmente la tabla de n-gram/Engram del modelo original. El resto de componentes arquitectónicos (Gated DeltaNet, atención dispersa de Qwen, experto compartido y tokenizador) se heredan sin cambios del modelo base.

Su relevancia actual es limitada: se trata de un modelo recién publicado sin descargas ni likes, con la model card incompleta (el propio autor marca como pendiente el SFT posterior a la fusión y las evaluaciones frente al base). Resulta interesante como caso de estudio de destilación estructural de MoE, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con Gated DeltaNet, atención dispersa de Qwen, experto compartido y tabla n-gram/Engram |
| Parametros totales | 12B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga con `transformers`, `torch_dtype="bfloat16"`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con atención dispersa y componentes híbridos de tipo Gated DeltaNet, más un experto compartido y una tabla n-gram/Engram. Sobre esa base, Tabby aplica una reducción del conjunto de expertos: fusiona expertos enrutados tras una pasada de calibración de uso, combinando expertos de alta utilización con expertos de bajo uso y promediando los pesos fusionados según la proporción de uso. Se conservan 128 expertos y el top-k de expertos activos no se modifica, lo que explica que los parámetros activos (~3B) se mantengan cercanos a los del modelo original mientras los totales caen de 35B a 12B. La tabla n-gram/Engram se reduce de forma proporcional.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La propia model card indica como pendiente ("TODO") cualquier SFT posterior a la fusión y las puntuaciones de evaluación frente al modelo base, por lo que no se dispone de datos de entrenamiento adicional ni de ajuste.

## Capacidades
- Generación de texto autoregresiva en `transformers` con `AutoModelForCausalLM` y `AutoProcessor`.
- Capacidades heredadas del modelo base (razonamiento, código, matemáticas, multilingüismo): no confirmadas de forma explícita en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidad especial: no disponible; la model card no menciona modo de razonamiento, etiquetas think, visión ni audio.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` figura en los metadatos del repositorio.

## Casos de uso
- Investigación sobre destilación estructural de MoE: el modelo sirve como referencia para estudiar cómo la fusión de expertos por calibración de uso afecta a calidad y capacidad; su utilidad principal es experimental, no productiva.
- Experimentos de eficiencia en inferencia: al mantener ~3B activos con 12B totales, permite medir el impacto de reducir parámetros totales en memoria y latencia en entornos de investigación.
- Evaluación comparativa frente al base Qwen4-35B-A3B: útil para cuantificar el coste en calidad de una reducción de 35B a 12B una vez el autor publique las métricas (actualmente pendientes).
- Pruebas de carga en pipelines `transformers`: permite validar integraciones de código que consumen `AutoModelForCausalLM` y `AutoProcessor` con un modelo MoE reducido.
- Estudio de arquitecturas híbridas (Gated DeltaNet + atención dispersa + n-gram/Engram): al conservarse intactos estos componentes, sirve para analizar su comportamiento a menor escala de expertos.
- Prototipado académico de bajo presupuesto de VRAM: si se confirma el soporte de cuantización (no disponible), podría desplegarse en GPUs de consumo para experimentos preliminares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las evaluaciones frente al modelo base están pendientes ("TODO").

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño, en bfloat16 los 12B totales ocuparían aproximadamente 24 GB de pesos; no hay datos confirmados de cuantización ni de consumo real del autor.
- GPU recomendadas: no disponible; no se publican mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada. En bfloat16 el tamaño de pesos (~24 GB) queda por encima de GPUs de 24 GB si se suma el contexto, por lo que requeriría cuantización no documentada.
- Opciones de despliegue: la model card solo documenta `transformers`; no hay soporte confirmado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Tabby-12B-A3B | 12B | ~3B | no disponible | Apache 2.0 | Publicado, sin evaluaciones |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B (top-k sin cambios) | no disponible | Apache 2.0 | Modelo base de referencia |
| Otras alternativas MoE de 12B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo sin evaluaciones publicadas: no existen benchmarks que confirmen que la fusión de expertos mantenga la calidad del base Qwen4-35B-A3B.
- Proceso de reducción experimental: la fusión de expertos de alto y bajo uso puede degradar capacidades especializadas que residieran en expertos poco usados.
- Sin SFT posterior a la fusión: la model card marca esta tarea como pendiente, por lo que cabe esperar un comportamiento menos pulido que el base.
- Riesgo de alucinación: no medido; sin datos disponibles.
- Idiomas y contexto no declarados: no se puede confirmar el soporte multilingüe ni la ventana de contexto máxima.
- Nombre y afiliación: "Tabby" se usa bajo uso nominativo legítimo; el modelo no está afiliado ni respaldado por el equipo Qwen ni por Alibaba Cloud.
- Licencia Apache 2.0: permite uso comercial, pero al ser obra derivada de Qwen/Qwen4-35B-A3B (también Apache 2.0) deben respetarse las secciones 4 y 6 de dicha licencia (atribución y redistribución).
- Madurez: cero descargas y cero likes en el momento de la consulta; no hay comunidad ni soporte documentado.
- No utilizable directamente en producción sin validación previa de calidad, contexto y cuantización.

## Enlaces
- Hugging Face: https://huggingface.co/damfle/Tabby-12B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/damfle/Tabby-12B-A3B/blob/main/LICENSE
