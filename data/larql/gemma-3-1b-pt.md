# larql/gemma-3-1b-pt

## Resumen

`larql/gemma-3-1b-pt` es un contenedor VINDEX3 que empaqueta los pesos BF16 sin modificar de `google/gemma-3-1b-pt`, el modelo base de 1.000 millones de parametros de la familia Gemma 3 de Google. Lo publica el usuario `larql` para su motor de inferencia e inspeccion LARQL (version 0.7.0 o superior), que anade al modelo una representacion de su estructura como grafo ejecutable y verificable. El repositorio ocupa 2,0 GB y esta codificado a partir del commit `fcf18a2a879aab110ca39f8bffbccd5d49d8eb29` del modelo original.

El interes practico de este repositorio no reside en una mejora de capacidades frente al Gemma 3 base, sino en el formato: permite ejecutar el modelo en CPU (y con `--metal` en Apple Silicon) y realizar capturas e intervenciones con el lenguaje de consulta LQL sobre la estructura interna del modelo (mecanica interpretativa, ablaciones de componentes, analisis de activaciones). Es relevante ahora por la tendencia reciente a distribuir modelos como artefactos inspeccionables y no solo como ficheros de pesos, y porque reduce la barrera de uso a hardware sin GPU dedicada.

Al tratarse de un modelo base preentrenado, no dispone de plantilla de chat ni de ajuste por instrucciones: completa texto de forma autoregresiva. Su publicacion es de 2026-12-24, con 0 descargas y 0 likes en el momento de la consulta, y los metadatos no declaran que idiomas estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura de Gemma 3; el contenedor VINDEX3 anade un grafo estructural inspeccionable) |
| Parametros totales | 1.000 millones (denominacion "1b" del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el contenedor conserva los pesos BF16 originales sin modificar |
| Idiomas soportados | no disponibles (los metadatos no los declaran) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | Contenedor VINDEX3 (pesos BF16 originales mas grafo estructural ejecutable); tamano del repo 2,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer de 1.000 millones de parametros publicado por Google. Este repositorio no modifica los pesos: los reproduce en BF16 tal cual y los encapsula en el formato VINDEX3, que anade una representacion de la estructura del modelo como grafo ejecutable e inspeccionable. La libreria declarada es `larql`, con etiquetas `larql` y `vindex3`, y la ejecucion requiere LARQL v0.7.0 o posterior.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de las propias de Gemma 3. La innovacion atribuible al contenedor es el grafo ejecutable para intervenciones y capturas LQL, con cifras de fidelidad declaradas: en Apple Silicon, por encima de 528 tokens, el mayor error de log-probabilidad en Metal es de 7,6e-5. El modelo fue codificado desde el commit `fcf18a2a879aab110ca39f8bffbccd5d49d8eb29` y los digests de verificacion estan en `PROVENANCE.md`.

## Capacidades

- Generacion de texto autoregresiva y completado de texto (modelo base, sin instrucciones).
- Captura e intervencion sobre la estructura interna mediante el lenguaje de consulta LQL.
- Inspeccion del modelo como grafo ejecutable: permite analizar componentes internos y aplicar intervenciones controladas.
- Ejecucion en CPU y, con `larql run --metal`, en Apple Silicon (Metal).
- Verificabilidad del empaquetado mediante digests de procedencia (`PROVENANCE.md`).
- No disponible: tool calling, function calling, modo agente, razonamiento multi-paso explicito, vision, audio, modo thinking o plantilla de chat. El autor indica explicitamente que es un modelo base sin plantilla de chat.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Interpretabilidad mecanica y analisis de activaciones: gracias al grafo VINDEX3 y a LQL, se pueden realizar intervenciones sobre componentes internos de un modelo de 1.000 millones de parametros en CPU, lo que permite estudios de ablacion reproduccibles sin GPU.
- Evaluacion de infraestructura de inferencia en portatiles y equipos sin GPU: el modelo cabe en 2,0 GB en BF16 y se ejecuta en CPU, por lo que sirve para probar el motor LARQL y las consultas LQL antes de escalar a modelos mayores.
- Investigacion sobre fidelidad numerica: el repositorio publica cotas de error (7,6e-5 en log-probabilidad sobre 528 tokens en Metal), lo que permite comparar precision CPU frente a Metal en un caso de 1B y validar pipelines de conversion.
- Prototipado de generacion de texto en entornos aislados y auditables: al usar pesos BF16 sin modificar y verificables por digest, encaja en laboratorios con requisitos de trazabilidad sobre los artefactos que ejecutan.
- Docencia y formacion en mecanica interpretativa: un modelo base de 1B sin plantilla de chat es un objeto didactico manejable para ensenar a inspeccionar grafo estructural y realizar intervenciones paso a paso.
- Linea base de comparacion en experimentos: sirve como referencia de completado de texto puro (sin post-entrenamiento por instrucciones) para cuantificar el efecto de fases posteriores de ajuste.
- Reproduccion de artefactos: el repositorio incluye procedencia y digests, lo que permite reproducir exactamente la conversion desde el commit indicado de `google/gemma-3-1b-pt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato de rendimiento numerico aportado por el autor: error maximo de log-probabilidad de 7,6e-5 en Metal por encima de 528 tokens (fidelidad de la ejecucion del contenedor frente al modelo original, no una metrica de calidad).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,0 GB y los pesos estan en BF16 (aproximadamente 2 GB solo para pesos); el grafo estructural anade memoria adicional no cuantificada en la informacion disponible. La ejecucion declarada es en CPU, sin requisito de VRAM.
- GPU recomendadas: no se especifican. El autor documenta soporte de Metal en Apple Silicon mediante `larql run --metal`.
- Cabe en GPU de consumo: no se documenta. El caso de uso principal es CPU y Apple Silicon.
- Opciones de despliegue: LARQL v0.7.0 o posterior (`larql run hf://larql/gemma-3-1b-pt "..."`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larql/gemma-3-1b-pt | 1.000 M | no disponible | VINDEX3 (BF16 + grafo) | Gemma Terms of Use | Hugging Face, 0 descargas, 0 likes |
| google/gemma-3-1b-pt | 1.000 M | no disponible | Pesos Gemma en safetensors (habitual) | Gemma Terms of Use | Repositorio oficial de Google; ofrece el mismo modelo sin grafo ejecutable |
| Otros modelos de 1B no instalados con LARQL | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al propio modelo base, dado que la informacion proporcionada no incluye otros modelos comparables. La diferencia funcional es el formato: el contenedor VINDEX3 expone un grafo inspeccionable e intervenible con LQL, mientras que el repositorio de Google solo contiene los pesos.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones ni tiene plantilla de chat, por lo que no debe usarse directamente como asistente conversacional.
- Puede mostrar sesgos y alucinaciones propios de un modelo preentrenado de 1.000 millones de parametros; no se documenta ningun proceso de alineacion.
- Los idiomas soportados no estan declarados en los metadatos; no se debe asumir cobertura multilingue.
- La longitud de contexto no se documenta en esta ficha; el dato de 528 tokens aparece solo como umbral de la medicion de error en Metal, no como limite de contexto.
- Requiere LARQL v0.7.0 o superior: sin ese runtime el contenedor no es utilizable de forma directa.
- La licencia Gemma impone las Gemma Terms of Use y la Gemma Prohibited Use Policy (seccion 3.2 de restricciones de uso); el redistribuidor y el usuario quedan sujetos a ellas. La licencia no es permisiva estilo Apache 2.0.
- El repositorio reempaqueta pesos de Google sin modificar y no aade un fine-tuning: las capacidades reales son las del modelo base.
- Riesgo operativo: el repositorio es nuevo (creado y actualizado el 24 de diciembre de 2026) y no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/gemma-3-1b-pt
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Proyecto VINDEX3: https://vindex3.org
- Motor LARQL: https://github.com/chrishayuk/larql
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Archivos de la ficha: `PROVENANCE.md`, `GEMMA_TERMS.txt` (en el repositorio)
