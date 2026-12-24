# larql/smollm2-135m-instruct

## Resumen
`larql/smollm2-135m-instruct` es un contenedor VINDEX3 que empaqueta los pesos originales en BF16 de `HuggingFaceTB/SmolLM2-135M-Instruct` sin modificar, junto con la estructura del modelo como grafo inspeccionable y ejecutable para LARQL. Lo publica el autor `larql` y esta pensado para el runtime LARQL v0.7.0 o superior, no como un modelo entrenado desde cero ni como un fine-tuning nuevo.

El valor anadido no es el modelo en si (135M parametros de SmolLM2 instruct, una arquitectura transformer pequena pensada para ejecucion en dispositivos con recursos limitados), sino el formato de empaquetado VINDEX3: permite generar texto, capturar y aplicar intervenciones con el lenguaje LQL, e inspeccionar la estructura interna del modelo como grafo. Es relevante para investigadores en interpretabilidad y para desarrolladores que quieran analizar o intervenir sobre un modelo pequeno en CPU o en Apple Silicon con Metal.

Al tratarse de un repackaging, las capacidades, limitaciones y comportamiento de generacion son exactamente las del modelo base SmolLM2-135M-Instruct. La utilitad aqui es el ecosistema LARQL y la trazabilidad de los pesos (con verificación y digests en `PROVENANCE.md`).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-135M-Instruct; estructura expuesta como grafo VINDEX3) |
| Parametros totales | 135M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos BF16 originales sin modificar en el contenedor; cuantizacion adicional no disponible |
| Idiomas soportados | no disponible (la ficha de HF no declara idiomas; heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (pesos BF16 sin modificar); biblioteca `larql` |

## Arquitectura y entrenamiento
El contenedor no describe cambios arquitectonicos respecto al modelo base: se trata de `HuggingFaceTB/SmolLM2-135M-Instruct`, un transformer causal de 135M parametros, reencodificado como contenedor VINDEX3 para LARQL. VINDEX3 anade al tramo de pesos un grafo ejecutable e inspeccionable de la estructura del modelo, habilitando la captura de activaciones y las intervenciones con LQL (p. ej., sobre componentes internos concretos).

No hay reentrenamiento, RLHF, DPO ni modificación de los pesos en este repositorio: la model card indica explicitamente que se repacketean los pesos BF16 sin cambios (`HuggingFaceTB/SmolLM2-135M-Instruct@12fd25f77366fa6b3b4b768ec3050bf629380bac`), con verificación de integridad y digests en `PROVENANCE.md`. Cualquier detalle de entrenamiento (tokens, mezcla de datos) corresponde al modelo base, no a este repo.

## Capacidades
- Generacion de texto autoregresiva en CPU y en Apple Silicon mediante `larql run --metal`.
- Modo chat: `larql run` y `larql chat` aplican la plantilla de chat del modelo base.
- Captura e intervencion con LQL sobre la estructura interna del modelo (inspeccion de grafo).
- Ejecucion inspeccionable: la estructura se expone como grafo ejecutable, lo que permite analizar componentes concretos.
- Precios de log-probabilidad cercanos al original: el error maximo sobre mas de 300 tokens es 3.4e-05 en Metal y 3.1e-05 en CPU.
- Soporte de tool calling, function calling, agentes, vision, audio u otras capacidades avanzadas: no disponible / no declarado en la informacion proporcionada.

## Casos de uso
- Investigacion en interpretabilidad: usar el grafo VINDEX3 y LQL para capturar activaciones de capas o atenciones concretas en un modelo de 135M, ideal por su coste minimo y su rapidez de iteracion.
- Intervenciones controladas sobre el modelo: aplicar ediciones o biases en componentes especificos y medir el efecto en la distribucion de salida, aprovechando la precision log-prob (error < 3.5e-05).
- Ejecucion local en CPU: correr generacion de texto en portatiles o servidores sin GPU usando `larql run hf://larql/smollm2-135m-instruct`, con la plantilla de chat ya aplicada.
- Pruebas en Apple Silicon: usar `larql run --metal` para validar rendimiento y fidelidad numerica del runtime LARQL en hardware con GPU integrada.
- Educacion y demos de arquitectura: inspeccionar la estructura del modelo como grafo para explicar atencion y capas en un entorno de 135M, con un tamaño de repo de 0.3 GB.
- Verificacion de reproducibilidad: emplear `PROVENANCE.md` y los digests para auditar que los pesos coinciden con el commit concreto del modelo base en pipelines internos.
- Prototipado de pipelines LARQL: desarrollar scripts LQL sobre un modelo pequeno antes de escalar a modelos mayores dentro del mismo ecosistema.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico de calidad reportado es la fidelidad numerica del repackaging: error maximo de log-probabilidad de 3.4e-05 en Metal y 3.1e-05 en CPU sobre mas de 300 tokens.

## Requisitos de hardware
- VRAM estimada: muy baja; el repo ocupa 0.3 GB en BF16 (135M parametros ~ 270 MB), por lo que cabe en memoria de CPU o en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el runtime documentado es CPU y Apple Silicon con Metal. GPUs dedicadas como RTX 4090, A100 o H100 no estan mencionadas en la informacion disponible.
- Cabe en GPU consumer: si, por tamano (0.3 GB de pesos), aunque el soporte oficial declarado es CPU y Metal.
- Opciones de despliegue: LARQL v0.7.0 o superior (`larql run`, `larql chat`, `larql run --metal`). vLLM, llama.cpp, Ollama o TGI no estan declarados como compatibles con este contenedor VINDEX3.
- Latencia y throughput: no disponibles de forma explicita; el modelo base es de 135M y el contenedor esta orientado a ejecucion en CPU, pero no se publican cifras de tokens/s.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `larql/smollm2-135m-instruct` (este) | 135M | no disponible | VINDEX3 (BF16) | Apache 2.0 | Repackaging con grafo inspeccionable para LARQL |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 135M | no disponible en esta ficha | safetensors (BF16) | Apache 2.0 | Modelo base original, mismo comportamiento de generacion |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360M | no disponible en esta ficha | safetensors | Apache 2.0 | Variante mayor de la misma familia SmolLM2 |
| Otros modelos de 100-200M con foco en interpretabilidad | no disponible | no disponible | no disponible | no disponible | No hay comparables declarados en la informacion proporcionada |

## Limitaciones y advertencias
- Es un repackaging, no un modelo nuevo: toda limitacion de calidad, razonamiento o conocimiento del modelo base SmolLM2-135M-Instruct se hereda intacta (un modelo de 135M tiene capacidad limitada para razonamiento complejo, matematicas y conocimiento factual).
- Riesgo de alucinacion alto por tamano reducido del modelo; no debe usarse en produccion para tareas que requieran precision factual sin verificacion.
- Requiere LARQL v0.7.0 o superior; no es directamente utilizable con runtimes estandar (transformers, vLLM, llama.cpp) sin herramientas de conversion no documentadas.
- La model card solo declara soporte para generacion de texto y LQL sobre CPU y Metal; no hay soporte declarado de tool calling, agentes, vision ni audio.
- Longitud de contexto e idiomas soportados no estan declarados en la ficha; deben consultarse en el modelo base antes de disenar aplicaciones.
- Licencia Apache 2.0 del modelo base; el contenedor redistribuye los pesos sin modificar y aporta una copia de la licencia en `LICENSE`, pero conviene revisar `PROVENANCE.md` para trazabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa del contenedor.

## Enlaces
- Hugging Face: https://huggingface.co/larql/smollm2-135m-instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Commit del modelo base referenciado: `HuggingFaceTB/SmolLM2-135M-Instruct@12fd25f77366fa6b3b4b768ec3050bf629380bac`
- VINDEX3: https://vindex3.org
- LARQL: https://github.com/chrishayuk/larql
