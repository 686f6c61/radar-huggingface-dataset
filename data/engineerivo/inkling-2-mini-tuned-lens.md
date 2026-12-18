# engineerivo/inkling-2-mini-tuned-lens

## Resumen

`engineerivo/inkling-2-mini-tuned-lens` es un repositorio de pesos auxiliares (lentes entrenadas o "tuned lenses") para el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario `engineerivo` en el contexto de la competicion The Looped Lens Challenge (Phase 2). No es un modelo de lenguaje generativo autonomo, sino un conjunto de cabezales de interpretabilidad mecanicista que se acoplan a las activaciones internas de un transformer con bucles ("looped transformer") para traducir estados ocultos intermedios a representaciones legibles.

El repositorio aloja dos ficheros `.safetensors`: el campeon desplegado V3 (`v3_minibert_coda_weights.safetensors`, 8,83 MB), que combina un Mini-BERT bidireccional de 2 capas y 3,32 M de parametros con un "coda" truncado (L18 a L20) y amortiguacion de eco pre-bucle segun un calendario de 9 visitas, y un archivo V2 (`championship_weights.safetensors`, 133,4 MB) con un traductor por bloques de atencion por visita.

Su relevancia es acotada pero tecnica: sirve como infraestructura de evaluacion para NDIF, permitiendo a `lenses.fetch(...)` descargar pesos anonimamente durante evaluaciones en vivo de interpretabilidad sobre modelos de arquitectura con bucles. La licencia es MIT y el pipeline declarado es `feature-extraction`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad: Mini-BERT bidireccional de 2 capas con doble consulta (`Q_main`, `Q_bridge`) sobre un transformer base con bucles (looped transformer) |
| Parametros totales | 3,32 M (componente Mini-BERT del V3); el resto de parametros del archivo V3 no esta desglosado. El archivo V2 ocupa 133,4 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente principal del V3 es una Mini-BERT de 2 capas bidireccionales con 3,32 M de parametros y un esquema de doble consulta (`Q_main` y `Q_bridge`) que proyecta las activaciones del modelo base hacia un espacio de lectura. Se le anade un "coda" truncado que opera sobre las capas L18 a L20 del modelo base y un mecanismo de amortiguacion de eco pre-bucle (`v6`) aplicado sobre un calendario impar de 9 visitas: `[16, 23, 24, 29, 34, 42, 44, 45, 46]`. El identificador interno del campeon es `MB3_coda35_main45_bridge20`.

El archivo V2 archivado (`championship_weights.safetensors`) corresponde a un traductor por bloques de atencion por visita. Los resultados de validacion reportados en la model card son: 5-Fold OOF de 0,5662, evaluacion "Full 620" de 0,5779 y "Orig570" de 0,6044 para el V3; y 0,5597 en "Orig570" para el V2. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, algo esperable dado que no es un modelo generativo.

## Capacidades

- Extraccion de caracteristicas internas: proyecta activaciones de capas intermedias del modelo base a representaciones interpretables mediante tuned lens.
- Lectura de estados por visita en arquitecturas con bucles: el calendario de 9 visitas y el amortiguador de eco estan disenados especificamente para transformers que reutilizan bloques.
- Integracion con NDIF y nnsight: los pesos se publican para que `lenses.fetch(...)` los recupere de forma anonima durante evaluaciones en vivo.
- Evaluacion comparativa de lentes: permite medir fidelidad de la lente frente a variantes V2 y V3 mediante las metricas OOF y de conjunto completo.
- No realizan generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: es un artefacto de interpretabilidad, no un LLM.
- No dispone de modo "thinking", audio ni otras capacidades especiales mas alla de la lectura de representaciones.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar la lente V3 para leer las activaciones de `thinkingmachines/Inkling-2-Mini` en cada visita del bucle y estudiar como evoluciona la representacion interna capa a capa.
- Evaluacion en NDIF: publicar los pesos en un repositorio accesible para que el servicio NDIF los descargue anonimamente con `lenses.fetch(...)` y ejecute evaluaciones en vivo sin intervencion manual.
- Comparacion de metodos de lectura: contrastar la lente V3 (Mini-BERT con coda y amortiguacion de eco) frente a la V2 (traductor por bloques de atencion) usando las metricas OOF y Orig570 reportadas.
- Auditoria de seguridad de modelos con bucles: aplicar la lente sobre un modelo base para inspeccionar representaciones asociadas a contenido sensible, como parte de un playbook de AI safety.
- Docencia y divulgacion tecnica: acompanar la lente con guias ilustradas y visualizaciones interactivas (alojadas en el repositorio con acceso restringido) para explicar el funcionamiento interno de transformers con bucles.
- Desarrollo de pipelines de analisis de activaciones: integrar los pesos en scripts basados en nnsight para extraer y comparar representaciones entre capas L18 y L20 del modelo base.
- Reproducibilidad de la competicion: archivar los pesos campeones de la Phase 2 de The Looped Lens Challenge para que terceros reproduzcan los resultados publicados.

## Benchmarks y rendimiento

| Metrica | V3 (campeon) | V2 (archivo) |
|---|---|---|
| 5-Fold OOF | 0,5662 | no disponible |
| Full 620 | 0,5779 | no disponible |
| Orig570 | 0,6044 | 0,5597 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo V3 ocupa 8,83 MB en disco y el componente Mini-BERT tiene 3,32 M de parametros; la lente en si cabe en cualquier GPU consumer y en CPU. El consumo dominante proviene del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos requisitos no estan disponibles en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; para la lente, cualquier GPU con al menos unos cientos de MB libres es suficiente.
- Cabe en GPU consumer: si, la lente cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) siempre que el modelo base tambien quepa.
- Opciones de despliegue: carga directa con `safetensors` y `nnsight`; integracion con NDIF mediante `lenses.fetch(...)`. No se publican variantes GGUF, Ollama, vLLM ni TGI, coherente con su naturaleza de artefacto de interpretabilidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `engineerivo/inkling-2-mini-tuned-lens` (V3) | Tuned lens (Mini-BERT + coda) | 3,32 M (componente Mini-BERT) | no disponible | MIT | Publico en HF |
| `engineerivo/inkling-2-mini-tuned-lens` (V2) | Tuned lens (traductor por bloques) | no disponible (133,4 MB en disco) | no disponible | MIT | Publico en HF |
| Lentes estandar de interpretabilidad (p. ej. tuned lens sobre GPT-2) | Tuned lens | variable | depende del modelo base | variable | Publico |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria; los unicos puntos de comparacion son las dos variantes V2 y V3 del propio repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una lente de interpretabilidad, los sesgos relevantes son los del modelo base `thinkingmachines/Inkling-2-Mini`, no documentados aqui.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la lente puede producir lecturas imprecisas de las representaciones internas; las metricas OOF (0,5662) y Full 620 (0,5779) indican una fidelidad moderada, no perfecta.
- Limitaciones de contexto o idioma: no disponibles; la lente esta disenada para un modelo base concreto y un calendario de visitas especifico, por lo que no es portable a otras arquitecturas sin reentrenamiento.
- Restricciones de licencia: los pesos se publican bajo MIT segun las reglas de The Looped Lens Challenge; la documentacion y los materiales multimedia asociados estan en un repositorio con acceso restringido y el autor prohibe explicitamente el scraping automatizado y la redistribucion de esa documentacion.
- Caveat para produccion: el repositorio se mantiene publico unicamente para que NDIF recupere los pesos anonimamente durante evaluaciones en vivo; no esta pensado como dependencia de produccion ni como modelo desplegable.
- El archivo V2 esta archivado y no es el campeon desplegado; usar el V3 salvo que se busque reproducir resultados anteriores.
- No se documentan requisitos del modelo base ni tiempos de ejecucion, lo que dificulta planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/engineerivo/inkling-2-mini-tuned-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio con guia ilustrada y materiales (acceso restringido): https://huggingface.co/engineerivo/inkling-2-mini-tuned-lens-guide
- Space con infografia interactiva (acceso restringido): https://huggingface.co/spaces/engineerivo/inkling-2-mini-tuned-lens-guide
