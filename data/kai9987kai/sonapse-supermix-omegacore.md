# Kai9987kai/SONAPSE-SUPERMIX-OMEGACORE

## Resumen

SONAPSE-SUPERMIX OMEGACORE v0.2.1 (también referido como OMEGACORE-NANO) es un modelo de investigación orientado a CPU desarrollado por el usuario Kai9987kai. No es un modelo de lenguaje generativo al uso: se presenta como una familia de "cápsulas" de pesos con una "fabrica latente compartida" y mapeo selectivo de pesos neuronales, pensada para tareas muy acotadas como navegación en GridWorld y clasificación de intención matemática en inglés. A esto se añaden cápsulas integradas para memoria de signos retardada (mediante un circuito CONFLUENCE) y reconocimiento de dígitos emparejados a partir de características numéricas de audio y escritura a mano derivadas del dataset propio del autor.

El modelo se distribuye en varios ficheros con formato propietario `.ocp` (no safetensors ni GGUF), en cuantizaciones INT4, INT8 y una referencia FP32, con tamaños de entre 49 KB y 165 KB. Incluye un runtime en Python y un runner nativo en C99. La licencia es mixta: MIT para el código fuente y los pesos NANO originales, y CC BY-SA 4.0 para las cápsulas integradas y destiladas.

Por su escala (decenas de kilobytes) y su alcance declarado (benchmarks estrechos de navegación, intención, memoria de signos y características de dígitos), no debe confundirse con un LLM. Es relevante como artefacto de investigación sobre destilación, cuantización extrema y ejecución en CPU, pero su utilidad práctica en producción es muy limitada. El propio autor reconoce que el lenguaje general, la inferencia sobre medios crudos, el entrenamiento multimodal amplio y la validación a escala de despliegue quedan abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (recurrent-neural-network) con "fabrica latente compartida" y mapeo selectivo de pesos; sin datos de capas ni dimensiones |
| Parametros totales | no disponible (los ficheros de pesos ocupan entre 49.496 y 165.208 bytes, pero no se declara el recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4, INT8 y FP32 (referencia de experto) |
| Idiomas soportados | inglés (en) |
| Licencia | mixta: MIT (código y pesos NANO originales) y CC BY-SA 4.0 (cápsulas integradas y destiladas, con componentes MIT embebidos) |
| Formato de pesos | `.ocp` (formato propio de cápsula), con ficheros `.oci` de mapeo para el runner en C99; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible describe una red neuronal recurrente con una "fabrica latente compartida" y pesos neuronales mapeados de forma selectiva, organizada en cápsulas independientes que pueden combinarse. Las cápsulas originales cubren navegación en GridWorld y clasificación de intención matemática en inglés. Las cápsulas integradas añaden memoria de signos retardada mediante un circuito CONFLUENCE publicado y reconocimiento de dígitos emparejados usando características numéricas de audio y escritura a mano derivadas del dataset `Kai9987kai/supermix-dataproject`.

El entrenamiento emplea destilación de modelos (tag `model-distillation`), con una cápsula "sensor-distilled" seleccionada por validación. No se especifican el número de tokens, la composición detallada del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de atención, decodificación especulativa ni mecanismos de contexto largo. El pipeline incluye un runtime en Python (paquete `omegacore`) y un runner nativo en C99 que reproduce las salidas del runtime Python.

## Capacidades

- Navegación en GridWorld: resolución de episodios de navegación limpios y con ruido.
- Clasificación de intención matemática en inglés.
- Memoria de signos retardada mediante el circuito CONFLUENCE.
- Reconocimiento de dígitos emparejados a partir de características numéricas de audio y escritura a mano.
- Ejecución en CPU con cuantización INT4 e INT8.
- Verificación de integridad y reproducibilidad mediante CLI (`verify`, `verify-integration`) y servidor local (`serve --port 8768`).
- Compatibilidad de salidas entre runtime Python y runner nativo C99 (5.389 salidas comprobadas).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio crudo ni generación de texto libre.

## Casos de uso

- Investigación en cuantización extrema: servir como banco de pruebas para estudiar cómo se comportan pesos INT4 e INT8 en tareas acotadas sobre CPU, comparando con la referencia FP32 incluida.
- Validación de destilación de modelos: la cápsula sensor-distilled y su comparación con el refinamiento de objetivos duros permiten analizar el efecto de distintas estrategias de destilación en un entorno controlado y de bajo coste.
- Navegación en entornos simulados tipo GridWorld: usar la cápsula original INT4 como agente de referencia en experimentos de planificación en rejilla, con y sin ruido, y con el filtro opcional ASCENT.
- Clasificación de intención matemática: integrar la cápsula en un pipeline de enrutamiento de consultas matemáticas en inglés para experimentos de preprocesado.
- Reconocimiento de dígitos a partir de características de audio y escritura: emplear la cápsula integrada en prototipos de digitalización de formularios o verificación de dígitos emparejados, siempre como componente de investigación.
- Reproducibilidad y auditoría de artefactos: usar los checksums SHA256, el manifiesto de release y el runner C99 para verificar que las salidas coinciden entre implementaciones, útil en estudios de portabilidad de pesos.
- Docencia y demostraciones: ilustrar en un curso conceptos de cuantización, destilación y arquitecturas recurrentes con un modelo de tamaño mínimo que cabe en cualquier CPU.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Dígitos emparejados (cápsula destilada seleccionada por validación) | 831/1.000; media de tres semillas 82,37 % frente a 78,77 % del refinamiento de objetivos duros; el control de atención más fuerte promedió 90,90 % |
| Navegación limpia (INT4 original) | 99/128 episodios resueltos frente a 109/128 de PICO-1 |
| Navegación con ruido (INT4 original) | 30/192 sin filtro; 114/192 con el filtro opcional ASCENT; PICO-1 filtrado resolvió 135/192 |
| Consistencia runtime Python vs. runner C99 | 5.389 salidas comprobadas coincidentes en las cinco cápsulas |
| Replay de la cápsula integrada | Reprodujo exactamente los logits originales de navegación y matemáticas en la prueba realizada |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no se declara soporte de GPU.
- Cabe en cualquier CPU: los ficheros de pesos ocupan entre 49 KB y 165 KB, por lo que la huella de memoria es mínima.
- Opciones de despliegue: runtime Python (`python -m omegacore serve --port 8768`) y runner nativo C99 mediante ficheros `.oci`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en navegación limpia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SONAPSE-SUPERMIX OMEGACORE (INT4 original) | no disponible | no disponible | 99/128 | MIT (originales) / CC BY-SA 4.0 (integradas) | Hugging Face y GitHub |
| PICO-1 | no disponible | no disponible | 109/128 | no disponible | no disponible |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría más allá de PICO-1, que aparece como referencia en la model card. No se declaran parámetros, contexto ni licencia de PICO-1.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no produce texto libre ni mantiene conversaciones; su alcance son benchmarks estrechos de navegación, intención, memoria de signos y características de dígitos.
- El propio autor reconoce que el lenguaje general, la inferencia sobre medios crudos, el entrenamiento multimodal amplio y la validación a escala de despliegue quedan abiertos.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Formato de pesos propietario (`.ocp`) no compatible con ecosistemas estándar como safetensors, GGUF, vLLM, llama.cpp u Ollama.
- Licencia mixta y restrictiva en parte: las cápsulas integradas y destiladas usan CC BY-SA 4.0, lo que impone obligaciones de compartir bajo la misma licencia las obras derivadas; conviene revisar `docs/RELEASE_LICENSES.md` antes de cualquier uso comercial.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-06), con un tamaño de 0,0 GB: no hay evidencia de uso comunitario ni de validación externa.
- Los resultados de benchmarks son internos, con muestras pequeñas (128 o 192 episodios, 1.000 casos de dígitos) y sin comparación con modelos estándar de la industria.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- No apto para producción sin una validación independiente exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-OMEGACORE
- Repositorio GitHub (revisión fijada): https://github.com/kai9987kai/Sonapse-OMEGACORE/tree/c817cd2672379e6814fa01b70a41fca56b37d2a4
- Repositorio GitHub (rama v0.2.1): https://github.com/kai9987kai/Sonapse-OMEGACORE.git
- Licencias y atribución: https://github.com/kai9987kai/Sonapse-OMEGACORE/blob/c817cd2672379e6814fa01b70a41fca56b37d2a4/docs/RELEASE_LICENSES.md
- Instrucciones de compilación nativa: `docs/NATIVE_RUNTIME.md` (en el repositorio)
- Formato de paquete: `docs/FORMAT.md` (en el repositorio)
- Evaluación y controles: `reports/INTEGRATION_CONTINUATION.md` (en el repositorio)
- Cobertura de requisitos: `docs/REQUIREMENT_COVERAGE.md` (en el repositorio)
- Checksums: `SHA256SUMS` (en el repositorio)
- Manifiesto de release: `release_manifest.json` (en el repositorio)
- Dataset: https://huggingface.co/datasets/Kai9987kai/supermix-dataproject
