# deepisthatdeep/Aphrodite-77B

## Resumen

Aphrodite-77B es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario deepisthatdeep en Hugging Face, derivado del modelo base Qwen/Qwen4-35B-A3B. Se distribuye con licencia Apache 2.0 y pesos en safetensors y GGUF, e incorpora código personalizado (custom_code) para su carga. El repositorio está sujeto a acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

El nombre comercial indica 77B, pero el campo de parámetros de Hugging Face aparece sin verificar y la model card no aporta el desglose de parámetros totales ni activos. El modelo base declarado, Qwen4-35B-A3B, sugiere una arquitectura MoE con aproximadamente 35B parámetros totales y 3B activos por token, aunque esta correspondencia no está confirmada en la información disponible. El repositorio ocupa 247 GB, un tamaño coherente con pesos en bf16 y múltiples cuantizaciones, pero no debe usarse para inferir el número de parámetros.

La relevancia de esta ficha es limitada por la escasez de documentación: no hay datos publicados sobre contexto, idiomas, entrenamiento ni benchmarks. Se trata, por tanto, de un modelo de perfil experimental o comunitario, útil para quien quiera evaluar variantes derivadas de Qwen4, pero no recomendable como base de producción sin una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), etiqueta qwen4_moe; detalles no disponibles |
| Parametros totales | No disponible (el recuento de Hugging Face figura sin verificar) |
| Parametros activos | No disponible (el modelo base se denomina 35B-A3B, pero no se confirma el desglose) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible; niveles concretos no disponibles; pesos bf16 en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF, con custom_code |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que se trata de un transformer con mezcla de expertos (MoE), etiquetado como qwen4_moe, derivado de Qwen/Qwen4-35B-A3B y con código personalizado para la carga del modelo. La etiqueta dual-ple sugiere algún tipo de modificación sobre el modelo base, pero no se documenta en qué consiste ni qué capas afecta.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se especifica si el autor realizó ajuste fino, fusión de pesos o una conversión de formato. Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation, por lo que la función principal es la generación autoregresiva.
- Razonamiento y código: no hay documentación que confirme capacidades específicas de razonamiento, matemáticas o programación.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas no está relleno.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación comparativa de variantes MoE: el modelo puede emplearse en experimentos internos para comparar su comportamiento frente a Qwen4-35B-A3B y otras variantes comunitarias, siempre con un conjunto de evaluación propio.
- Prototipado de generación de texto en local: al ofrecer pesos GGUF, permite probar la generación en estaciones de trabajo con llama.cpp u Ollama antes de decidir si se adopta.
- Investigación sobre ajustes comunitarios: útil para estudiar qué efecto tienen las modificaciones indicadas por la etiqueta dual-ple sobre el modelo base, comparando salidas en tareas controladas.
- Generación de texto asistida en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso en proyectos internos, aunque la falta de documentación exige validación previa.
- Fine-tuning posterior: al ser un modelo derivado con licencia permisiva, puede servir como punto de partida para ajustes específicos de dominio, verificando antes la estabilidad de los pesos.
- Despliegue experimental en pipelines de inferencia: puede integrarse en servidores compatibles con safetensors o GGUF para medir latencia y calidad en cargas reales, sin garantías de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no debe inferirse del tamaño del repositorio (247 GB) ni del nombre del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del número real de parámetros y de la cuantización elegida.
- Opciones de despliegue: llama.cpp u Ollama para los pesos GGUF; vLLM o TGI solo si el custom_code y la arquitectura MoE son compatibles, lo cual no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aphrodite-77B | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face | Derivado de Qwen4-35B-A3B, sin benchmarks |
| Qwen/Qwen4-35B-A3B | 35B totales y 3B activos según denominación | No disponible | No disponible en la información | Hugging Face | Modelo base declarado |
| Otras variantes comunitarias de Qwen4 | No disponible | No disponible | Variable | Variable | No disponible |

La comparación con alternativas de la misma categoría no puede completarse con los datos proporcionados; se indica no disponible para el resto de candidatos.

## Limitaciones y advertencias

- Documentación muy escasa: no hay model card con detalles de entrenamiento, contexto, idiomas ni evaluación, lo que impide garantizar su comportamiento.
- Riesgo de alucinación: sin benchmarks ni evaluación publicada, no puede acotarse la tasa de errores factuales.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible evaluar sesgos de género, idioma o dominio.
- Contexto e idiomas sin confirmar: no se puede asumir una ventana de contexto concreta ni soporte multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y el custom_code debe revisarse antes de desplegarlo.
- Dependencia de código personalizado: la carga requiere custom_code, lo que puede romper la compatibilidad con frameworks estándar y complicar el mantenimiento.
- Nombre engañoso: la cifra 77B del nombre no está respaldada por el recuento de parámetros, que figura sin verificar; no debe usarse para dimensionar hardware.
- Estado del repositorio: creado en diciembre de 2026 y con muy pocas descargas e interacciones, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deepisthatdeep/Aphrodite-77B
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
