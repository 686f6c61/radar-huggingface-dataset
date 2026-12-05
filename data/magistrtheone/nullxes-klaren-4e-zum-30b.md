# MagistrTheOne/NULLXES-KLAREN-4E-ZUM-30B

## Resumen

NULLXES KLAREN 4E — ZUM 30B es un checkpoint de tipo mixture-of-experts (MoE) compatible con la arquitectura GPT-OSS, desarrollado por NULLXES GROUP dentro de su familia KLAREN 4E (ORBITAL AI). El modelo parte del checkpoint consolidado KLAREN 4E 20B y aplica una expansión arquitectónica conocida como expert upcycling: se preservan los 32 expertos originales por capa y se añaden 16 expertos adicionales por capa inicializados copiando los pesos de expertos existentes, ampliando también el router de 32 a 48 salidas por capa. El resultado es un modelo de 30.474.330.048 parámetros en precisión BF16.

Es relevante ahora porque ejemplifica una técnica de escalado estructural (aumentar el número de expertos sin reentrenar desde cero) que permite crecer en capacidad manteniendo el coste de activación bajo: solo 4 de los 48 expertos por capa se activan por token. No obstante, el propio autor advierte de que los expertos añadidos no han recibido preentrenamiento continuado dedicado, por lo que la expansión no implica por sí misma mejoras en razonamiento, código o resultados de benchmarks.

El modelo está orientado a conversación, programación, discusiones de ingeniería y robótica, y explicaciones técnicas generales, con soporte declarado de ruso e inglés. Se distribuye en formato safetensors para la librería transformers, con un repositorio de 118,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE compatible con GPT-OSS |
| Parametros totales | 30.474.330.048 |
| Parametros activos | 4 expertos de 48 por capa (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ruso, inglés |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Capas del transformer | 24 |
| Expertos por capa | 48 |
| Expertos activos por token | 4 |
| Hidden size | 2880 |
| Precision | BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 24 capas con hidden size 2880 y 48 expertos por capa, de los cuales se activan 4 por token. Deriva del checkpoint consolidado KLAREN 4E 20B: se conservaron los 32 expertos originales por capa y se añadieron 16 nuevos expertos por capa inicializados mediante copia de pesos de expertos existentes, expandiendo el router de 32 a 48 salidas por capa. Se trata, por tanto, de un checkpoint con expert upcycling, no de un modelo entrenado desde cero.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. El autor indica explícitamente que los expertos adicionales no han pasado por un preentrenamiento continuado dedicado y que se planean entrenamiento y evaluación posteriores. No se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Asistencia en programación (el autor declara capacidad de programación, sin benchmarks que la respalden).
- Discusiones de ingeniería y robótica.
- Explicaciones técnicas generales.
- Identidad declarada ORBITAL AI (comportamiento de personaje/identidad del modelo).
- Razonamiento: la model card incluye la etiqueta "reasoning", pero no se documenta un modo de pensamiento explícito ni etiquetas think.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional técnico en ruso e inglés: el modelo puede mantener diálogos multi-turno sobre temas de ingeniería y explicaciones generales, aprovechando su naturaleza MoE para activar solo 4 expertos por token y reducir el coste de cómputo por inferencia frente a un modelo denso de tamaño comparable.
- Prototipado de chatbots de dominio técnico: útil como base para experimentar con respuestas sobre robótica e ingeniería antes de invertir en un modelo entrenado y evaluado, dado que su licencia y rendimiento aún no están documentados.
- Investigación sobre expert upcycling: sirve como caso de estudio reproducible para analizar cómo se comporta un MoE tras duplicar expertos y expandir el router sin preentrenamiento continuado.
- Generación de código en entornos de desarrollo internos: el autor declara capacidad de programación; puede integrarse en asistentes de IDE o revisión de parches, aunque requiere validación empírica previa por la ausencia de benchmarks.
- Base para fine-tuning específico: al estar en BF16 y formato transformers/safetensors, puede servir de punto de partida para ajuste supervisado en dominios concretos (soporte técnico, documentación de ingeniería).
- Experimentación con despliegue MoE: permite probar infraestructuras de servicio (vLLM, TGI) con modelos de 30B y 4 expertos activos, midiendo latencia y throughput reales antes de adoptar un MoE en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que la expansión arquitectónica no establece por sí misma mejoras en razonamiento, código o rendimiento en benchmarks, y que la evaluación está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 61 GB solo para pesos (30,47 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda disponibilidad de 70-80 GB o más.
- Cuantización: no se han publicado versiones GGUF, AWQ ni GPTQ; la cuantización a 8 bits o 4 bits requeriría conversión propia (por ejemplo, con llama.cpp o herramientas de cuantización de transformers), sin garantía de soporte para esta arquitectura expandida.
- GPU recomendadas: para BF16, una A100 80 GB o H100 80 GB; en configuraciones multi-GPU, varias RTX 4090 (24 GB) o A6000 (48 GB) con tensor parallelism.
- Cabe en GPU de consumo: no en BF16 en una sola GPU; solo tras cuantización agresiva (4 bits) podría aproximarse a 16-18 GB, condicionado a que la arquitectura sea compatible con los motores de cuantización.
- Opciones de despliegue: transformers (soporte declarado); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada para esta variante expandida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NULLXES KLAREN 4E — ZUM 30B | 30,47 B (MoE, 4/48 activos) | no disponible | no disponible | Hugging Face, 0 descargas |
| KLAREN 4E 20B (modelo base) | ~20 B (MoE, 32 expertos) | no disponible | no disponible | Referenciado en la model card |
| GPT-OSS (arquitectura de referencia) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los 16 expertos añadidos por capa no han recibido preentrenamiento continuado; su utilidad es incierta y la expansión no garantiza mejoras de calidad.
- No hay benchmarks publicados; no debe asumirse rendimiento superior al modelo base de 20 B.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas limitados a ruso e inglés; no se documenta soporte de castellano.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con contexto largo.
- Riesgo de alucinación y sesgos: no hay información sobre datos de entrenamiento ni sobre procesos de alineación, por lo que no se pueden evaluar sesgos conocidos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.
- Repositorio de 118,8 GB: requiere almacenamiento y ancho de banda considerables para su descarga.
- La etiqueta "reasoning" de la model card no está respaldada por evaluación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/MagistrTheOne/NULLXES-KLAREN-4E-ZUM-30B
- Model card del autor: incluida en el repositorio de Hugging Face (sección README)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
