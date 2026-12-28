# dappalumbo91/unified-neuron-synapse

## Resumen

`unified-neuron-synapse` es un proyecto de arquitectura matemática de neuronas y sinapsis para neurociencia computacional, publicado por el usuario `dappalumbo91` en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje: se trata de un artefacto de investigación (versión `v0.5.0`) que define perceptrones con estructura compartimental y sinapsis dinámicas inspiradas en la corteza humana, empaquetado como configuraciones JSON versionadas y utilidades en PyTorch.

El repositorio no contiene pesos entrenados; el README indica explícitamente que los checkpoints están "reservados para checkpoints testeados" y que la fidelidad biológica y cualquier ventaja de rendimiento frente a redes neuronales convencionales son "cuestiones experimentales" pendientes de medición controlada y reproducible. La versión actual se centra en la definición de la arquitectura, perfiles de parámetros con procedencia explícita (incluyendo `C_m` de Eyal frente a Gooch marcado como abierto, y neuronas SST/VIP marcadas como placeholders con evidencia limitada) y manifiestos de integridad.

Su relevancia ahora es acotada: sirve como referencia reproducible para investigadores que trabajen en modelos de neuronas compartimentales y sinapsis dinámicas en PyTorch, con salvaguardas explícitas sobre datos electrofisiológicos humanos (no se distribuyen grabaciones crudas ni datasets restringidos). No hay evidencia publicada de capacidades de generación de texto, visión ni benchmarks de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de neuronas compartimentales con sinapsis dinámicas (configuraciones `neuron_v1.json`, `synapse_v1.json`, `network_config_v1.json`); inspirada en corteza humana; etiquetada como spiking-neural-networks |
| Parametros totales | no disponible (no se distribuyen pesos entrenados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; el repositorio contiene JSON de arquitectura, scripts de ejemplo en PyTorch y manifiestos SHA-256, sin checkpoints |

## Arquitectura y entrenamiento

La arquitectura se define mediante ficheros JSON versionados: `neuron_v1.json` describe el modelo de neurona compartimental, `synapse_v1.json` el modelo de sinapsis dinámica y `network_config_v1.json` la configuración de red. El perfil de parámetros `UAN_V1_PARAMETER_PROVENANCE.json` incluye etiquetas explícitas de procedencia, manteniendo abierta la elección de capacitancia de membrana (`C_m`) entre las propuestas de Eyal y de Gooch, y marcando las poblaciones SST y VIP como placeholders con evidencia limitada.

No se documenta en la información disponible ningún proceso de entrenamiento: no hay número de tokens, composición de dataset, RLHF, DPO ni fases de ajuste. El repositorio reserva un directorio `benchmark_results/` para informes numéricos de validación y `checkpoints/` para checkpoints testeados, pero no se especifica que contengan datos en esta versión. Tampoco se describen innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Definición de neuronas compartimentales con parámetros fisiológicos etiquetados por procedencia.
- Modelado de sinapsis dinámicas con configuraciones versionadas.
- Construcción de redes configurables a partir de JSON y scripts ejecutables en PyTorch (`examples/`).
- Distribución de manifiestos de integridad: SHA-256 del release canónico en GitHub y checksum del snapshot de Hugging Face.
- Salvaguardas de datos: el repositorio excluye grabaciones electrofisiológicas humanas crudas, datasets restringidos, credenciales y rutas locales.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Simulación de dinámica neuronal compartimental: usar `neuron_v1.json` y `synapse_v1.json` para reproducir respuestas de membrana y plasticidad sináptica en experimentos numéricos controlados.
- Investigación en neurociencia computacional reproducible: los perfiles de procedencia permiten comparar configuraciones alternativas de `C_m` (Eyal frente a Gooch) con trazabilidad documental.
- Validación de redes spiking: `network_config_v1.json` sirve para construir topologías de red y ejecutar suites de estrés numérico cuyos informes se archivarían en `benchmark_results/`.
- Docencia y formación: los scripts de `examples/` permiten ilustrar cómo se implementa una neurona compartimental en PyTorch sin depender de pesos propietarios.
- Auditoría de integridad de artefactos científicos: los manifiestos SHA-256 de release y de snapshot permiten verificar que un clon del repositorio coincide bit a bit con la versión publicada.
- Base para experimentos comparativos frente a redes neuronales convencionales: el README plantea explícitamente esa comparación como pregunta experimental abierta, por lo que el artefacto actúa como punto de partida metodológico.
- Prototipado de modelos híbridos: al estar en PyTorch, las definiciones pueden integrarse en pipelines de simulación existentes que ya usen esa librería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; no hay pesos entrenados que cargar en memoria de GPU.
- GPU recomendadas: no disponible; la ejecución se limita a scripts de simulación en PyTorch, cuyo coste depende de la topología definida en `network_config_v1.json`, no especificada.
- GPU de consumo: no disponible; no se indica requisito mínimo ni máximo.
- Opciones de despliegue: no aplica servidor de inferencia (vLLM, TGI, llama.cpp, Ollama); el uso previsto es ejecución directa de scripts PyTorch desde `examples/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje ni una red neuronal entrenada con pesos publicados, por lo que no existen alternativas directamente comparables en parámetros, contexto o rendimiento dentro de la categoría de modelos de IA. Como referencias conceptuales del mismo ámbito (neurociencia computacional con neuronas compartimentales) podrían citarse simuladores como NEURON o Brian2, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El propio README declara que la fidelidad biológica y cualquier ventaja de rendimiento frente a redes convencionales son cuestiones experimentales no resueltas.
- No hay checkpoints ni pesos entrenados publicados: no es posible ejecutar inferencia ni evaluar capacidades de IA con este artefacto.
- Las poblaciones SST y VIP están marcadas como placeholders con evidencia limitada, lo que restringe la validez de cualquier configuración que las incluya.
- La elección de capacitancia de membrana (`C_m`) entre Eyal y Gooch permanece abierta, por lo que los resultados numéricos dependen de un parámetro no fijado.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque no existe modelo generativo entrenado; estas categorías no aplican, pero tampoco hay evidencia de validación.
- La licencia Apache 2.0 permite uso comercial y modificación con atribución, pero el estado experimental del código y la ausencia de benchmarks desaconsejan su uso en producción sin validación propia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin pipeline asignado y sin idiomas declarados: la madurez del proyecto es mínima.
- Cualquier cita de resultados debe remitirse a los manifiestos SHA-256 y al commit `2c2d1541eee47bcb35bb1b43922b1f12bcfa9ff6` del repositorio de GitHub para garantizar reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/dappalumbo91/unified-neuron-synapse
- Repositorio GitHub canónico: https://github.com/dappalumbo91/unified-neuron-synapse
- Commit enlazado: https://github.com/dappalumbo91/unified-neuron-synapse/commit/2c2d1541eee47bcb35bb1b43922b1f12bcfa9ff6
- Paper, blog o demo: no disponibles en la información proporcionada.
