# inference-snaps/Qwen4-35B-A3B-GGUF-5GB

## Resumen

Qwen4-35B-A3B-GGUF-5GB es una redistribución del modelo Qwen4-35B-A3B en formato GGUF, publicada por el usuario inference-snaps. No se trata de un modelo nuevo ni de un fine-tuning: es una partición del repositorio unsloth/Qwen4-35B-A3B-GGUF en ficheros de aproximadamente 5 GB, pensada para facilitar la descarga y el despliegue en entornos con límites de tamaño por fichero o conexiones inestables. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B del nombre.

El interés de esta publicación es puramente operativo: quien quiera ejecutar el modelo con llama.cpp u Ollama puede descargar fragmentos manejables en lugar de un único fichero de decenas de gigabytes. La model card documenta el proceso de partición mediante `llama-gguf-split` (build b12977) con `--split-max-size 5G`, además de la división del fichero engram asociado con `split` en bloques de 4 GB.

La licencia declarada es Apache 2.0, heredada del modelo base, y el repositorio ocupa 36,2 GB, coherente con una cuantización Q4_K_XL de un modelo de 35B más el fichero engram auxiliar. No se proporcionan datos sobre idiomas soportados, pipeline ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida del sufijo A3B del nombre; no confirmada en la model card |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_XL (unsloth dynamic quant) e IQ4_NL para el fichero engram |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en ficheros de 5 GB (modelo) y 4 GB (engram) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que se deduce del identificador Qwen4-35B-A3B: un modelo de la familia Qwen 4 con 35.900 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que implica un diseño de mezcla de expertos con enrutamiento disperso. Esta configuración busca reducir el coste computacional por token frente a un modelo denso del mismo tamaño, manteniendo una capacidad de representación elevada.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El elemento técnico diferencial de esta publicación es la partición de los pesos con `llama-gguf-split` y la división del fichero engram en bloques de 4 GB, un artefacto auxiliar asociado a las cuantizaciones dinámicas de unsloth.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica un ajuste orientado a diálogo multi-turno.
- Razonamiento y conocimiento general: capacidades esperables en un modelo de 35B de la familia Qwen 4, aunque no se documentan evaluaciones específicas.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso en infraestructuras de inferencia gestionada.

## Casos de uso

- Despliegue en local con llama.cpp: los ficheros de 5 GB permiten descargar y cargar el modelo por partes en estaciones de trabajo con espacio en disco limitado o conexiones intermitentes, usando `llama-gguf-split --merge` para reconstruir el GGUF completo antes de la inferencia.
- Servicio de chat en Ollama: al estar en formato GGUF y con licencia Apache 2.0, puede importarse como modelo personalizado para asistentes conversacionales de uso interno, aprovechando la etiqueta `conversational`.
- Distribución en entornos con límites de tamaño por fichero: repositorios internos, sistemas de control de versiones de artefactos o pasarelas de descarga que rechazan ficheros de más de 5 GB se benefician directamente de esta partición.
- Pruebas de integración en pipelines de CI: descargar únicamente los fragmentos necesarios para pruebas de humo reduce el tiempo de arranque en comparación con un único fichero de 36 GB.
- Evaluación comparativa de cuantizaciones: al conservar la cuantización Q4_K_XL de unsloth y el engram IQ4_NL, sirve para medir la degradación de calidad frente a pesos en safetensors en tareas de generación y razonamiento.
- Inferencia en servidores con GPU de 24 GB: una cuantización Q4 de un MoE con 3B activos puede ejecutarse con offloading parcial de expertos a CPU, lo que hace viable el despliegue en una RTX 4090 o A10G para cargas de baja concurrencia.
- Réplica de entornos de producción: al fijar una revisión concreta del repositorio, se garantiza que el artefacto desplegado coincide byte a byte con el validado en pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_XL, los pesos ocupan del orden de 20-22 GB; el fichero engram añade varios gigabytes adicionales. La VRAM necesaria depende del número de capas descargadas a GPU y del tamaño de la caché KV, que no se especifica.
- GPU recomendadas: A100 40/80 GB o H100 para carga completa en GPU; RTX 4090 (24 GB) o A10G (24 GB) para despliegue con offloading parcial de expertos a CPU.
- ¿Cabe en GPU de consumo? Parcialmente: en una RTX 4090 de 24 GB es posible mantener la mayoría de capas en VRAM y delegar el resto a RAM del sistema, con penalización de latencia. En GPUs de 12-16 GB el offloading sería mayoritario.
- Opciones de despliegue: llama.cpp (incluida la reconstrucción con `llama-gguf-split --merge`), Ollama, y servidores compatibles con GGUF. vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones, por lo que requerirían convertir a safetensors.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con unos 3B parámetros activos, el throughput por token debería ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| inference-snaps/Qwen4-35B-A3B-GGUF-5GB | 35,9B | ~3B (A3B) | No disponible | Apache 2.0 | GGUF particionado |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B | ~3B (A3B) | No disponible | Apache 2.0 | GGUF |
| Modelos densos de ~30-35B de la familia Qwen | ~30-35B | Denso | No disponible | Apache 2.0 en variantes abiertas | Safetensors, GGUF |

La comparativa relevante es contra el repositorio original de unsloth: misma arquitectura, mismos pesos y misma licencia, con la única diferencia del particionado. Frente a un modelo denso de tamaño similar, la ventaja teórica del MoE es un coste por token mucho menor al activar solo unos 3B parámetros, a cambio de una huella de memoria total similar.

## Limitaciones y advertencias

- Esta publicación no es un modelo original: cualquier corrección, actualización o parche de seguridad debe rastrearse hasta unsloth/Qwen4-35B-A3B-GGUF y, en última instancia, hasta el modelo Qwen 4 original.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no hay base para afirmar nada sobre alineación o toxicidad.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en modelos generativos de esta escala, pero no hay mediciones.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento aceptable fuera de los idiomas mayoritarios del modelo base.
- La cuantización Q4_K_XL introduce pérdida de precisión respecto a los pesos originales; para tareas sensibles a la fidelidad numérica conviene validar contra safetensors.
- El fichero engram dividido en bloques de 4 GB requiere reconstrucción manual antes de su uso; un ensamblaje incorrecto puede producir fallos silenciosos en la carga.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen, que pueden incluir cláusulas adicionales no reflejadas aquí.
- El repositorio tiene 914 descargas y 1 like en el momento de la consulta: es un artefacto de nicho sin validación comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inference-snaps/Qwen4-35B-A3B-GGUF-5GB
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
