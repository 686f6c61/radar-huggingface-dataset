# larql/gemma-2-2b

## Resumen

`larql/gemma-2-2b` es un contenedor VINDEX3 publicado por el usuario larql que empaqueta los pesos originales en F32 de `google/gemma-2-2b` (Gemma 2 base, 2B parametros) junto con la estructura del modelo como un grafo ejecutable e inspeccionable. No es un fine-tuning ni una cuantizacion: el model card indica explicitamente que los pesos de Google se redistribuyen sin modificar, y que el valor anadido es la representacion estructural para inspeccion e intervencion con la herramienta LARQL (captura e intervenciones en LQL).

El modelo es relevante para investigadores que quieran analizar mecanicisticamente un transformer de 2B parametros con pesos completos en 32 bits, ejecutandolo en CPU o en Apple Silicon via Metal, y aplicando capturas o intervenciones sobre la estructura interna. Requiere LARQL v0.7.0 o superior y no dispone de plantilla de chat: es un modelo base que completa texto.

El repositorio ocupa 10,5 GB, coherente con pesos F32 de un modelo de 2B parametros. Las descargas y los likes registrados son 0, y la fecha de creacion es el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2 base, con attention-score capping) |
| Parametros totales | 2B (heredados de google/gemma-2-2b) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el contenedor incluye pesos F32 sin modificar; Metal redondea a 16 bits en tiempo de ejecucion) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Contenedor VINDEX3 con pesos F32 originales (10,5 GB de repositorio) |

## Arquitectura y entrenamiento

El contenedor envuelve `google/gemma-2-2b` en la revision `c5ebcd40d208330abc697524c919956e692655cf`. La arquitectura subyacente es la de Gemma 2 base de 2B parametros, un transformer decoder-only con capping de los scores de atencion. LARQL aplica ese capping, mientras que la atencion `sdpa` por defecto de Hugging Face no lo hace, por lo que el texto generado con `sdpa` puede diferir. El contenedor anade la estructura del modelo como grafo ejecutable e inspeccionable, lo que permite capturas e intervenciones en LQL.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. El autor indica que los pesos no se han modificado y remite a PROVENANCE.md para verificacion y digests. La ejecucion en Metal redondea los pesos de 32 a 16 bits: el error maximo de log-probabilidad en mas de 300 tokens es de 2,1e-2 frente a 3,9e-5 en CPU, y el token de mayor probabilidad fue correcto en todas las posiciones medidas, aunque en empates cercanos (0,0001 de diferencia) la eleccion puede cambiar.

## Capacidades

- Generacion de texto en modo completado, sin plantilla de chat (modelo base).
- Inspeccion de la estructura interna del modelo como grafo ejecutable.
- Capturas e intervenciones LQL sobre activaciones internas.
- Ejecucion en CPU y en Apple Silicon mediante `larql run --metal`.
- Integracion directa con Hugging Face via `larql run hf://larql/gemma-2-2b`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis mecanicistico de atencion: inspeccionar el grafo estructurado del modelo para localizar cabezas y circuitos responsables de predicciones concretas en prompts de completado.
- Intervenciones controladas en activaciones: aplicar ediciones LQL en capas o componentes especificos y medir el efecto sobre la distribucion de salida, util para experimentos de interpretabilidad.
- Validacion reproducible de pesos: usar PROVENANCE.md y los digests para verificar que el contenedor corresponde a `google/gemma-2-2b` sin modificaciones antes de ejecutar experimentos.
- Docencia y formacion en interpretabilidad: ejecutar un transformer de 2B en CPU sin GPU dedicada y exponer su estructura interna a estudiantes.
- Comparacion CPU frente a Metal: medir el impacto del redondeo a 16 bits en Metal (error de log-probabilidad 2,1e-2) frente a la precision F32 en CPU (3,9e-5) para decidir el modo de ejecucion.
- Evaluacion de atencion con capping: reproducir el comportamiento de Gemma 2 con capping de scores de atencion, evitando las diferencias introducidas por `sdpa` de Hugging Face.
- Pruebas de protocolos de intervencion: desarrollar y depurar pipelines LQL sobre un modelo pequeno antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico de rendimiento es la fidelidad de ejecucion: en Metal el error maximo de log-probabilidad sobre mas de 300 tokens es 2,1e-2, frente a 3,9e-5 en CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 10,5 GB por los pesos F32, por lo que la carga completa en memoria se situa en ese orden.
- Ejecucion en CPU documentada como opcion principal para resultados exactos.
- Ejecucion en Apple Silicon documentada via `larql run --metal` (redondeo a 16 bits).
- GPU CUDA: no documentada en la informacion disponible.
- Opciones de despliegue: LARQL v0.7.0 o superior (`larql run hf://larql/gemma-2-2b`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `larql/gemma-2-2b` | 2B | No disponible | VINDEX3, pesos F32 | Gemma Terms of Use | Requiere LARQL >= 0.7.0; grafo inspeccionable |
| `google/gemma-2-2b` | 2B | No disponible en la informacion | Safetensors (Hugging Face) | Gemma Terms of Use | Modelo original de Google; sin grafo LQL |
| Otros contenedores VINDEX3 de 2B | No disponible | No disponible | VINDEX3 | No disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no esta pensado para dialogos multi-turno sin un formateo externo.
- Dependencia estricta de LARQL v0.7.0 o superior; no se documenta compatibilidad con otros runtimes.
- En Metal los pesos se redondean a 16 bits, con un error de log-probabilidad de 2,1e-2 en mas de 300 tokens frente a 3,9e-5 en CPU; en empates cercanos el texto puede diferir. El autor recomienda CPU cuando importa la exactitud.
- La atencion `sdpa` por defecto de Hugging Face no aplica el capping de scores de Gemma 2, por lo que el texto puede diferir respecto a LARQL.
- Licencia Gemma Terms of Use: incluye restricciones de uso en la seccion 3.2 y la Gemma Prohibited Use Policy; es obligatorio aceptar esos terminos al usar o redistribuir el contenedor.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia publica de uso o validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/larql/gemma-2-2b
- Modelo base: https://huggingface.co/google/gemma-2-2b
- VINDEX3: https://vindex3.org
- LARQL: https://github.com/chrishayuk/larql
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
