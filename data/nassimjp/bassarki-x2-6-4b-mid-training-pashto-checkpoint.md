# nassimjp/Bassarki-X2.6-4B-Mid-Training-Pashto-Checkpoint

## Resumen

Bassarki-X2.6-4B-Mid-Training-Pashto-Checkpoint es un checkpoint intermedio de ajuste fino (fine-tuning) publicado por el usuario nassimjp en Hugging Face. Se trata de un modelo derivado de nassimjp/Chatak-Bassarki-X2.6-4B, un modelo base de aproximadamente 4.000 millones de parametros, sobre el que se ha aplicado un entrenamiento adicional orientado, segun el nombre del repositorio, al idioma pastun (Pashto). El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado para generacion de texto.

La relevancia de esta publicacion es limitada y muy especifica: se trata de un checkpoint de "mid-training", es decir, un estado intermedio dentro de un proceso de entrenamiento mas amplio, no una version final pulida. El repositorio tiene un tamano de 0,2 GB, lo que sugiere que los pesos publicados corresponden probablemente a un subconjunto de tensores, a un formato comprimido o a un checkpoint parcial, y no al modelo completo en precision completa. No se han publicado descargas ni interacciones, y la model card es practicamente un esqueleto generado automaticamente por la herramienta Unsloth.

La informacion tecnica disponible es muy escasa: la model card no detalla arquitectura, numero de tokens de entrenamiento, composicion del dataset ni resultados de evaluacion. El campo de idiomas declara unicamente "en" (ingles), lo que entra en contradiccion con el nombre del repositorio, que indica un ajuste hacia pastun. Cualquier uso en produccion requeriria una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de nassimjp/Chatak-Bassarki-X2.6-4B; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | aproximadamente 4.000 millones (inferido del nombre "4B"; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | "en" segun la model card; el nombre del repositorio sugiere ajuste hacia pastun, no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. El modelo base declarado es nassimjp/Chatak-Bassarki-X2.6-4B, del que no se aportan especificaciones en esta ficha. Por el tamano indicado en el nombre (4B) y el uso declarado de la libreria transformers, cabe esperar un transformer decoder-only, pero no hay confirmacion documental.

En cuanto al entrenamiento, la model card unicamente indica que el modelo se entreno "2x faster with Unsloth and Huggingface's TRL library", lo que implica el uso de las optimizaciones de Unsloth para fine-tuning eficiente en memoria y de la libreria TRL para el bucle de entrenamiento (probablemente SFT, aunque no se especifica). No se documentan el numero de tokens, la composicion del dataset, el uso de RLHF/DPO, ni hiperparametros. El caracter de "mid-training checkpoint" sugiere que el modelo no ha completado el proceso de ajuste previsto por el autor.

## Capacidades

- Generacion de texto autoregresiva, segun la libreria transformers y la etiqueta text-generation-inference.
- Ajuste orientado al idioma pastun segun el nombre del repositorio, aunque la model card declara solo ingles; capacidad no verificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; la unica lengua declarada es el ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre fine-tuning multilingue: el checkpoint puede servir como punto de partida para estudiar la evolucion de un ajuste hacia pastun, comparando este estado intermedio con el modelo base y con versiones posteriores.
- Reproduccion de experimentos con Unsloth y TRL: util para validar pipelines de entrenamiento eficiente en memoria sobre modelos de ~4B parametros.
- Desarrollo de modelos para lenguas de bajos recursos: el pastun es una lengua con cobertura limitada en modelos abiertos, por lo que un checkpoint de este tipo puede interesar a equipos que trabajen en esa direccion, siempre tras validacion propia.
- Evaluacion comparativa de checkpoints intermedios: permite analizar como evoluciona la perplejidad o la calidad de generacion a lo largo del entrenamiento.
- Base para experimentos de destilacion o merging: al ser un modelo de 4B con licencia Apache 2.0, puede combinarse con otros pesos en flujos de model merging.
- Prototipado interno no critico: para pruebas de concepto de generacion de texto en entornos controlados, asumiendo que no hay garantias de calidad ni de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB para un modelo de 4B parametros (2 bytes por parametro), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB (si bien el repositorio no incluye pesos cuantizados; habria que generarlos).
- GPU recomendadas: para FP16, una RTX 4090 (24 GB) o A100/H100 con holgura; para cuantizacion 4 bits, una RTX 3060 (12 GB) o superior seria suficiente.
- Cabe en GPU de consumo: probablemente si, en cuantizacion 4 u 8 bits, en tarjetas con 8-12 GB o mas; no confirmado por el autor.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta declarada), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bassarki-X2.6-4B-Mid-Training-Pashto-Checkpoint | ~4B (inferido) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint intermedio, documentacion minima |
| nassimjp/Chatak-Bassarki-X2.6-4B (modelo base) | ~4B (inferido) | no disponible | no disponible en esta ficha | Hugging Face | Base declarada del ajuste |
| Alternativas de ~4B con foco multilingue (p. ej. familia Qwen o Llama de 3-4B) | 3-4B | 8K-128K segun variante | licencias variables | amplia disponibilidad | Modelos consolidados con benchmarks publicos; comparacion orientativa, no verificado en esta ficha |

No se dispone de datos de rendimiento del modelo para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: no es una version final; la calidad de generacion puede ser inferior a la de un modelo completamente entrenado.
- Documentacion practicamente inexistente: no hay arquitectura confirmada, contexto, dataset ni evaluaciones.
- Inconsistencia idiomatica: la model card declara solo ingles, mientras que el nombre indica ajuste hacia pastun; el comportamiento real en pastun no esta verificado.
- Riesgo elevado de alucinacion y de salidas incoherentes dado el estado intermedio del entrenamiento.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de alineacion.
- Repositorio de 0,2 GB: es posible que los pesos publicados esten incompletos o parciales; conviene verificar antes de usarlos.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad sobre la calidad y el cumplimiento; al derivar de un modelo base, conviene revisar tambien las condiciones de este.
- No apto para produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/nassimjp/Bassarki-X2.6-4B-Mid-Training-Pashto-Checkpoint
- Modelo base: https://huggingface.co/nassimjp/Chatak-Bassarki-X2.6-4B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
