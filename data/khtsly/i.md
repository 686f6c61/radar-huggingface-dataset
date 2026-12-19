# khtsly/i

## Resumen

`khtsly/i` es un modelo publicado en Hugging Face por el usuario khtsly, con acceso restringido (gated) y etiquetado con los tags `safetensors`, `luau_coder`, `custom_code` y `region:us`. El tag `luau_coder` sugiere que el modelo está orientado a la generación y asistencia de código en Luau, el lenguaje de scripting derivado de Lua utilizado principalmente en la plataforma Roblox, aunque no se dispone de documentación que lo confirme.

Los metadatos del Hub indican un total de 1.262.114.551 parámetros en los pesos, lo que sitúa al modelo en la categoría de aproximadamente 1.260 millones de parámetros, un tamaño intermedio que suele permitir inferencia en GPU de consumo con cuantización. El repositorio ocupa 87,1 GB, un tamaño desproporcionado respecto al número de parámetros, lo que apunta a la presencia de múltiples checkpoints, pesos en precisión completa o artefactos adicionales en el repositorio.

La relevancia de esta ficha es limitada por la ausencia de información pública: no hay model card descriptiva, licencia declarada, idiomas soportados ni resultados de benchmarks. El acceso restringido implica que cualquier evaluación requiere aceptar condiciones en Hugging Face, y el uso comercial queda sujeto a unos términos que no se han hecho públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `custom_code` sugiere implementación personalizada) |
| Parametros totales | 1.262.114.551 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El tag `custom_code` indica que el repositorio incluye código Python personalizado que debe ejecutarse con `trust_remote_code=True`, lo que implica que la arquitectura no se corresponde con una clase estándar de Transformers y que su carga requiere revisar el código del repositorio antes de ejecutarlo.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El tag `luau_coder` es el único indicio del dominio de especialización, pero no se especifica el volumen ni la procedencia de los datos de código Luau utilizados.

## Capacidades

- Generación de texto y código: el tag `luau_coder` sugiere especialización en Luau, aunque no hay confirmación documentada.
- Razonamiento y matemáticas: no disponible.
- Visión: no disponible; no hay indicios de capacidades multimodales.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistencia a desarrolladores de Roblox: si la especialización en Luau se confirma, el modelo podría emplearse para autocompletar scripts, generar funciones de manejo de eventos y sugerir correcciones en código de experiencias de Roblox. La ausencia de documentación obliga a validar esta hipótesis con pruebas propias.
- Evaluación experimental de modelos de ~1.260 millones de parámetros: el tamaño permite ejecutar el modelo en una GPU de consumo con cuantización, lo que lo hace adecuado para estudios comparativos de arquitecturas personalizadas frente a modelos de tamaño similar.
- Fine-tuning específico de dominio: el número de parámetros y el formato safetensors facilitan el ajuste fino supervisado sobre datasets propios de código Luau o de otro dominio, siempre que la licencia lo permita.
- Prototipado de pipelines de generación de código: el modelo puede integrarse en entornos de desarrollo como backend experimental para completar código, con la advertencia de que no hay métricas publicadas de calidad.
- Investigación sobre implementaciones `custom_code`: el repositorio sirve como caso de estudio de modelos que requieren código remoto para su carga, útil para analizar riesgos de seguridad en la cadena de suministro de modelos.
- Base para destilación o experimentos de cuantización: con 1.260 millones de parámetros, es un candidato manejable para probar técnicas de cuantización (GPTQ, AWQ, GGUF) y medir su impacto en la calidad de generación de código.
- Generación de documentación técnica de proyectos Luau: el modelo podría redactar comentarios y documentación a partir de código fuente, aunque la falta de benchmarks impide garantizar la calidad del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.262 millones de parámetros, en FP16 se requieren aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 1,3 GB; en 4 bits, en torno a 0,7 GB. Estas cifras son estimaciones basadas en el número de parámetros, no en mediciones del modelo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería poder cargar el modelo en FP16; una RTX 3060, RTX 4060 o RTX 4090 son opciones razonables en el segmento de consumo. Para despliegue en servidor, A100 o H100 permitirían mayor throughput y contexto más largo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en FP16 y con 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: al requerir `custom_code`, no es seguro que funcione directamente con vLLM, llama.cpp, Ollama o TGI sin adaptaciones. La carga mediante Transformers con `trust_remote_code=True` es la vía más directa, siempre que el código del repositorio sea compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| khtsly/i | 1.262 M | no disponible | no disponible | Gated |
| Qwen2.5-Coder-1.5B | 1.540 M | 32.768 tokens | Apache 2.0 | Abierta |
| DeepSeek-Coder-1.3B | 1.300 M | 16.384 tokens | Licencia propia permisiva | Abierta |
| StarCoder2-3B | 3.000 M | 16.384 tokens | BigCode OpenRAIL-M | Abierta |

La comparación se ofrece a título orientativo por tamaño y orientación a código; no se dispone de datos de rendimiento de `khtsly/i` que permitan una comparación cuantitativa real.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripción de arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no declarada: sin licencia explícita, el uso comercial y la redistribución quedan en un limbo legal; no debe asumirse permiso de uso.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, cuyos términos no se han hecho públicos.
- Riesgo de seguridad por `custom_code`: la carga exige ejecutar código Python del repositorio con `trust_remote_code=True`; debe auditarse antes de su uso en entornos de producción.
- Tamaño del repositorio (87,1 GB) desproporcionado respecto a los parámetros: puede indicar múltiples checkpoints o artefactos no documentados, con implicaciones de almacenamiento y descarga.
- Riesgo de alucinación: sin benchmarks ni documentación, no hay evidencia de la fiabilidad del modelo en generación de código o texto.
- Idiomas no declarados: no puede asumirse soporte de castellano ni de otros idiomas distintos del inglés o del propio lenguaje Luau.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas.
- Adopción mínima (4 descargas, 0 likes): no hay comunidad ni soporte que valide el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/khtsly/i
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
