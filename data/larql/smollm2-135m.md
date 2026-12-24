# larql/smollm2-135m

## Resumen

`larql/smollm2-135m` es un contenedor VINDEX3 publicado por el autor `larql` que empaqueta los pesos BF16 sin modificar de `HuggingFaceTB/SmolLM2-135M`, un modelo de lenguaje de 135 millones de parametros desarrollado por Hugging Face. No es un modelo nuevo ni un fine-tune: se trata de una recodificacion de los pesos originales junto con la estructura del modelo en forma de grafo ejecutable e inspeccionable, consumible por la libreria LARQL (v0.7.0 o posterior).

El objetivo es permitir inferencia y analisis estructural (captura de estado intermedio e intervenciones LQL) sobre un SmolLM2-135M en CPU o en Apple Silicon via Metal, sin necesidad de reimplementar la topologia del transformer. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero concreta: resulta util como banco de pruebas para interpretabilidad mecanica y para experimentar con intervenciones sobre activaciones en un modelo lo bastante pequeno como para ejecutarse en portatiles, con trazabilidad completa de procedencia (commit `93efa2f097d58c2a74874c7e644dbc9b0cee75a2` de SmolLM2-135M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M); empaquetado como grafo VINDEX3 |
| Parametros totales | 135 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de SmolLM2-135M) |
| Tipos de cuantizacion | No disponible; el contenedor incluye pesos BF16 sin modificar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (libreria `larql`); pesos BF16 internos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M: un transformer decoder-only de 135 millones de parametros. Este repositorio no aporta entrenamiento propio; recodifica el checkpoint de `HuggingFaceTB/SmolLM2-135M` (commit `93efa2f097d58c2a74874c7e644dbc9b0cee75a2`) en un contenedor VINDEX3 que conserva los tensores BF16 originales y anade la estructura del modelo como grafo ejecutable e inspeccionable.

El grafo permite operaciones de captura LQL (LQL capture) e intervenciones sobre el modelo, que es la funcionalidad diferencial frente a cargar el checkpoint original con `transformers`. El autor no documenta datos de entrenamiento propios, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible; todo ello corresponde al modelo base y no se ha incluido en esta ficha.

## Capacidades

- Generacion de texto autoregresiva (modelo base, sin plantilla de chat).
- Captura de estado intermedio mediante LQL para analisis de activaciones y atribucion.
- Intervenciones LQL sobre componentes del modelo (edicion de activaciones o pesos en el grafo).
- Ejecucion en CPU y en Apple Silicon mediante `larql run --metal`.
- Inspeccion estructural del grafo: la topologia del transformer es explicitamente accesible, no solo los tensores.
- No dispone de soporte documentado de tool calling, function calling, modo agente, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Interpretabilidad mecanica sobre modelos pequenos: con 135 millones de parametros y captura LQL, se puede estudiar la contribucion de cabezas de atencion o capas concretas a una prediccion sin depender de GPU de datacenter.
- Docencia y formacion en mecanica de transformers: el grafo inspeccionable permite recorrer capa a capa un modelo real y ejecutable en un portatil.
- Experimentos de edicion de conocimiento: las intervenciones LQL permiten modificar activaciones o pesos y medir el efecto sobre la probabilidad del siguiente token, algo que en un checkpoint solo de tensores requiere infraestructura adicional.
- Validacion de pipelines de inferencia en CPU: sirve como referencia ligera para comprobar que un entorno LARQL v0.7.0 o superior se comporta correctamente antes de escalar a modelos mayores.
- Reproducibilidad y auditoria de artefactos: el contenedor incluye digests y verificacion en `PROVENANCE.md`, lo que facilita trazar que pesos exactos se estan ejecutando en un experimento.
- Pruebas de latencia en Apple Silicon: el modo Metal esta documentado con un error maximo de log-probabilidad de 4,1e-5 en mas de 300 tokens, lo que permite validar la fidelidad numerica de la ruta Metal frente a CPU.
- Generacion de texto basica en entornos sin GPU (autocompletado de fragmentos, como en el ejemplo del autor `"The capital of France is"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico aportado por el autor es el error maximo de log-probabilidad en Metal de 4,1e-5 sobre mas de 300 tokens, que es una medida de fidelidad numerica de la implementacion, no un benchmark de capacidad.

## Requisitos de hardware

- VRAM/RAM: con 135 millones de parametros en BF16 se requieren del orden de 0,27 GB solo para pesos, mas activaciones y overhead de ejecucion; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no disponibles en la documentacion del autor; no se menciona ninguna GPU concreta.
- GPU de consumo: cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque la ruta documentada es CPU y Apple Silicon.
- Opciones de despliegue: `larql run hf://larql/smollm2-135m "..."` con LARQL v0.7.0 o posterior; `larql run --metal` en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo publica el error de log-probabilidad en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `larql/smollm2-135m` | 135 M | No disponible | Contenedor VINDEX3 (BF16) | Apache 2.0 | Hugging Face, requiere LARQL >= v0.7.0 |
| `HuggingFaceTB/SmolLM2-135M` | 135 M | No disponible | safetensors (BF16) | Apache 2.0 | Hugging Face, libreria `transformers` |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | No disponible | safetensors | Apache 2.0 | Hugging Face, libreria `transformers` |

La comparativa entre ambas variantes de 135 M se reduce al formato y a las herramientas: `transformers` ofrece el checkpoint estandar con ecosistema amplio; `larql/smollm2-135m` ofrece el mismo peso con grafo inspeccionable y captura/intervencion LQL, a cambio de depender de una libreria especifica y de una version minima concreta. No se dispone de datos de benchmark para comparar rendimiento frente a modelos de tamano similar.

## Limitaciones y advertencias

- Es un modelo base: completa texto y no tiene plantilla de chat, por lo que no debe usarse directamente como asistente conversacional.
- Con 135 millones de parametros, la capacidad de razonamiento, codigo y matematicas es limitada; no hay benchmarks publicados que cuantifiquen su rendimiento.
- Riesgo de alucinacion alto, inherente al tamano del modelo base; no se documenta ningun alineamiento adicional.
- La model card no declara idiomas soportados, por lo que el rendimiento multilingue no esta verificado.
- Dependencia estricta: requiere LARQL v0.7.0 o superior; no es cargable con `transformers`, `llama.cpp`, vLLM ni Ollama segun la informacion disponible.
- Soporte de ejecucion documentado solo en CPU y Apple Silicon (Metal); el comportamento en CUDA no se menciona.
- La fidelidad numerica de la ruta Metal esta acotada a 4,1e-5 de error maximo en log-probabilidad sobre 300 tokens; no se documentan errores para secuencias mas largas.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero obliga a mantener avisos de licencia y a indicar cambios. El contenedor repackage los pesos sin modificar.
- Cero descargas y cero likes en el momento de los datos: el artefacto es reciente (creado el 24 de diciembre de 2026) y no tiene validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/larql/smollm2-135m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Formato VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: https://huggingface.co/larql/smollm2-135m/blob/main/PROVENANCE.md
