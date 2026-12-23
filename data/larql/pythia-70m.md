# larql/pythia-70m

## Resumen

`larql/pythia-70m` es un contenedor VINDEX3 que empaqueta los pesos originales en F16 del modelo Pythia-70M de EleutherAI (checkpoint final) junto con la estructura del modelo como un grafo ejecutable e inspeccionable para el runtime LARQL. No es un modelo nuevo ni un fine-tune: los pesos son los de `EleutherAI/pythia-70m` sin modificar, y el valor anadido esta en el formato de empaquetado y en la exposicion de la topologia interna del transformer.

El contenedor esta orientado a inspeccion y a intervenciones sobre las activaciones (captura y manipulacion via LQL), no a despliegue en produccion. Requiere una version de LARQL posterior a v0.6.1, ya que la arquitectura de Pythia no esta soportada en las releases publicadas hasta esa version. El modelo base es un transformer decoder-only de 70 millones de parametros con contexto de 2048 tokens, entrenado por EleutherAI sobre The Pile.

Su relevancia es acotada: sirve como banco de pruebas para analisis interpretativo y para validar el formato VINDEX3 sobre un modelo pequeno y bien documentado, pero no como modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX), con atencion y FFN en paralelo sobre el residual de entrada de cada capa y rotacion de un cuarto de cada cabeza de atencion |
| Parametros totales | 70 millones (heredados de EleutherAI/pythia-70m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (heredada de Pythia-70M; no se explicita en la model card) |
| Tipos de cuantizacion | no disponible; el contenedor incluye los pesos originales en F16 sin modificar |
| Idiomas soportados | no disponible (entrenado principalmente en ingles sobre The Pile) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (pesos F16 + grafo ejecutable); exportacion a GGUF no soportada todavia |

## Arquitectura y entrenamiento

El modelo subyacente es Pythia-70M, un transformer decoder-only de la familia GPT-NeoX de EleutherAI. La particularidad que la model card destaca es que Pythia ejecuta atencion y FFN en paralelo sobre el residual que entra en cada capa, en lugar de en serie, y rota un cuarto de cada cabeza de atencion. LARQL ejecuta ese bloque tal como esta declarado, sin reordenarlo.

El entrenamiento no es parte de este repositorio: los pesos provienen del checkpoint final de `EleutherAI/pythia-70m` en el commit `a39f36b100fe8a5377810d56c3f4789b9c53ac42`, entrenado sobre The Pile. No se documenta en la informacion disponible si hubo RLHF, DPO u otra etapa de alineacion posterior. La innovacion del contenedor es de formato: expone la estructura del modelo como grafo inspeccionable y permite capturas e intervenciones LQL sobre las activaciones.

## Capacidades

- Generacion de texto autoregresiva en modo completado (es un modelo base, sin plantilla de chat).
- Captura e intervencion de activaciones mediante LQL.
- Inspeccion de la estructura interna del modelo como grafo ejecutable.
- Ejecucion en CPU.
- No soportado: backend Metal, exportacion a GGUF y `INSERT` de compose (se rechazan con un motivo explicito).
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de agente.

## Casos de uso

- Analisis interpretativo de activaciones: capturar estados intermedios con LQL para estudiar como representa Pythia-70M informacion en capas concretas, aprovechando que el grafo es inspeccionable y los pesos son los originales.
- Validacion del formato VINDEX3: usar este contenedor como caso de prueba minimo (0,1 GB) para verificar que el runtime LARQL carga, ejecuta y expone correctamente la topologia de un modelo GPT-NeoX.
- Intervenciones controladas sobre el residual: aplicar ediciones LQL en la entrada de una capa y medir el efecto en la continuacion generada, en experimentos de edicion de conocimiento a pequena escala.
- Docencia y prototipado: un modelo de 70M en CPU permite demostrar conceptos de atencion, FFN y residuales sin infraestructura GPU.
- Pruebas de regresion del runtime: comprobar que una nueva release de LARQL reproduce fielmente la semantica de ejecucion paralela de atencion y FFN de Pythia.
- Generacion de texto de relleno en pipelines de prueba: completar prompts cortos en tests de integracion donde no se requiere calidad linguistica sino un modelo deterministico y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas propias ni comparativas; cualquier dato de rendimiento corresponderia al modelo base `EleutherAI/pythia-70m`, que no se reproduce aqui.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 70M de parametros en F16 el peso ronda los 140 MB, y el repositorio ocupa 0,1 GB.
- GPU recomendadas: no disponible; la model card indica ejecucion en CPU y que Metal no esta soportado todavia.
- Cabe en cualquier GPU consumer por tamano, pero el backend GPU no esta habilitado en esta version.
- Opciones de despliegue: exclusivamente el runtime LARQL (`larql pull` / `larql run`), en version posterior a v0.6.1. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, y la exportacion a GGUF esta rechazada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/pythia-70m | 70M | 2048 (heredado) | VINDEX3 | Apache 2.0 | Pesos F16 de Pythia-70M + grafo inspeccionable; solo CPU via LARQL |
| EleutherAI/pythia-70m | 70M | 2048 | safetensors | Apache 2.0 | Modelo base original; ejecutable con transformers, vLLM, llama.cpp |
| EleutherAI/pythia-160m | 160M | 2048 | safetensors | Apache 2.0 | Misma familia, mayor capacidad, sin empaquetado VINDEX3 |

La diferencia frente al modelo base no es de capacidad sino de formato y de herramientas de inspeccion; en calidad de generacion son equivalentes porque los pesos son identicos.

## Limitaciones y advertencias

- Es un modelo base de 70M: la calidad de generacion es baja y no tiene plantilla de chat ni alineacion documentada.
- Riesgo alto de alucinacion y de continuaciones incoherentes, propio de un modelo de este tamano entrenado sobre The Pile.
- Contexto limitado a 2048 tokens y sesgo hacia el ingles; no se declaran idiomas soportados.
- Requiere LARQL posterior a v0.6.1; las versiones anteriores no pueden ejecutar el contenedor.
- Sin soporte de Metal, GGUF ni `INSERT` de compose; el despliegue en produccion no es viable con este formato.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas del runtime y del modelo lo hacen impractical para ello.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/larql/pythia-70m
- Modelo base: https://huggingface.co/EleutherAI/pythia-70m
- VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: PROVENANCE.md en el repositorio del modelo
