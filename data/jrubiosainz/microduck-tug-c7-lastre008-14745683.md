# jrubiosainz/microduck-tug-c7-lastre008-14745683

## Resumen

LASTRE-008 es un modelo de política para robótica (simulación de un juego de "tug of war" o tira y afloja) publicado por el usuario jrubiosainz en Hugging Face bajo el identificador `jrubiosainz/microduck-tug-c7-lastre008-14745683`. No se trata de un modelo de lenguaje: es un artefacto de inferencia en formato ONNX, etiquetado con el pipeline `robotics`, que deriva por ajuste fino (finetune) del modelo `DenRakEiw/microduck-songkran-duck-tug14`.

El autor describe la contribución como una adaptación de 48 parámetros sobre la política original de DenRakEiw: 20 entradas normalizadas desplazadas, 14 sesgos de salida y 14 ganancias de salida, seleccionados mediante enfrentamientos simulados cabeza a cabeza desde ambos lados de inicio. No se reentrenó el backbone ni se añadió tabla de búsqueda. La política recibe 61 observaciones en coma flotante y devuelve 14 acciones a 50 Hz, con el normalizador de observaciones integrado en el grafo.

El modelo es relevante únicamente en el contexto de experimentos de ajuste de políticas ligeras en robótica simulada y no tiene uso fuera de simulación. El repositorio tiene un tamaño de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control para robótica simulada (backbone heredado de `DenRakEiw/microduck-songkran-duck-tug14`; arquitectura interna no disponible) |
| Parámetros totales | No disponible (la adaptación añade 48 parámetros: 20 desplazamientos de entrada normalizada, 14 sesgos de salida y 14 ganancias de salida) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la política opera a 50 Hz con 61 observaciones de entrada y 14 acciones de salida por paso) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible; el autor declara que la revisión upstream no declara licencia de modelo y que no reclama una licencia general sobre los pesos |
| Formato de pesos | ONNX (etiqueta `onnx`; el normalizador de observaciones está integrado en el grafo) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del backbone. El autor indica explícitamente que no se reentrenó el backbone y que la contribución consiste en una adaptación de 48 parámetros sobre la política original de DenRakEiw: 20 desplazamientos aplicados a entradas normalizadas, 14 sesgos de salida y 14 ganancias de salida. Estos parámetros se seleccionaron mediante enfrentamientos simulados cabeza a cabeza desde ambos lados de inicio.

La política acepta 61 observaciones en coma flotante y devuelve 14 acciones a 50 Hz. El normalizador de observaciones forma parte del grafo ONNX. El modelo base es `DenRakEiw/microduck-songkran-duck-tug14`, con relación `finetune`, y la revisión upstream referenciada es `b4d99d680bd1de2f0731e47851c93d6c14abe620`. No se dispone de datos sobre número de tokens, composición del dataset, RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Control de política para robótica simulada en el escenario "tug of war" (tira y afloja).
- Inferencia en formato ONNX con normalizador de observaciones integrado en el grafo.
- Entrada de 61 observaciones en coma flotante y salida de 14 acciones a 50 Hz.
- Ejecución únicamente en simulación; el autor indica "Simulation only".
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, function calling, soporte de agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de control en simulación: el modelo se carga en un runner compatible con el formato `microduck` para ejecutar enfrentamientos simulados de tug of war a 50 Hz, aprovechando que el normalizador está integrado en el grafo ONNX.
- Ajuste fino ligero de políticas existentes: sirve como ejemplo reproducible de adaptación de 48 parámetros (20 desplazamientos de entrada, 14 sesgos y 14 ganancias de salida) sobre un backbone congelado, útil para investigar métodos de ajuste de bajo coste.
- Comparación de estrategias en simulador: los enfrentamientos cabeza a cabeza desde ambos lados de inicio permiten medir el efecto de la adaptación frente a la política base `DenRakEiw/microduck-songkran-duck-tug14`.
- Reproducción de experimentos: el autor publica cinco semillas de referencia como repeticiones locales del runner-v5, lo que permite replicar la evaluación en el mismo entorno.
- Integración en pipelines de inferencia ONNX: al ser un grafo ONNX autocontenido, puede desplegarse en runtimes ONNX estándar para pruebas de latencia y determinismo.
- Docencia y prototipado en robótica simulada: el modelo ilustra el ciclo completo de derivar una política por finetune ligero y validarla en enfrentamientos simulados, sin necesidad de reentrenar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona cinco semillas de referencia que corresponden a repeticiones locales del runner-v5 y advierte explícitamente de que no son resultados oficiales de la Cup ni evidencia de rendimiento frente a jugadores no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el modelo es una política ONNX de tamaño reducido, por lo que previsiblemente cabe en CPU y en cualquier GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponible; al ser una política de control a 50 Hz con 61 entradas y 14 salidas, no requiere GPU de datacenter.
- Compatibilidad con GPU consumer: no disponible de forma explícita, pero el tamaño del artefacto sugiere que es viable en hardware consumer y en CPU.
- Opciones de despliegue: runtime ONNX (la librería declarada es `microduck`, con etiqueta `onnx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-c7-lastre008-14745683` | Política robótica ONNX (finetune) | No disponible (adaptación de 48 parámetros) | No aplica (61 obs. / 14 acciones a 50 Hz) | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política robótica (modelo base) | No disponible | No aplica | No disponible | No disponible | Hugging Face (revisión `b4d99d68...`) |
| Otros modelos de la familia `microduck` | Políticas robóticas | No disponible | No aplica | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido a simulación: el autor indica "Simulation only"; no debe emplearse en sistemas físicos sin validación adicional.
- Licencia incierta: la revisión upstream no declara licencia de modelo y el autor no reclama una licencia general sobre los pesos; el uso comercial queda sin marco claro. Véase el archivo NOTICE para la procedencia.
- Rendimiento no verificado frente a jugadores no vistos: las cinco semillas de referencia son repeticiones locales del runner-v5, no resultados oficiales de la Cup ni evidencia de generalización.
- Sin datos de sesgos, alucinación ni limitaciones de idioma aplicables, al no ser un modelo de lenguaje.
- El repositorio no declara idiomas ni licencia en los metadatos de Hugging Face.
- El tamaño del repositorio es 0.0 GB y no hay descargas ni likes, lo que indica ausencia de validación comunitaria.
- Huella de integridad declarada: Policy SHA-256 `1474568374ecacb882d5221cc3ad94fa8dcce5722ba81ed531a7b7266ad64e17`.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-c7-lastre008-14745683
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Revisión upstream referenciada: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14/tree/b4d99d680bd1de2f0731e47851c93d6c14abe620
