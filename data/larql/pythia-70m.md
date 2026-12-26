# larql/pythia-70m

## Resumen

larql/pythia-70m es un contenedor VINDEX3 del checkpoint final de EleutherAI/pythia-70m, publicado por el proyecto LARQL. No es un modelo nuevo: empaqueta los pesos originales en F16 sin modificar del Pythia-70M de EleutherAI junto con la estructura del modelo expresada como un grafo ejecutable e inspeccionable, de modo que LARQL puede ejecutarlo y aplicar intervenciones sobre activaciones.

El modelo subyacente es un transformer causal de 70 millones de parámetros, base y sin plantilla de chat, con arquitectura GPT-NeoX. Su relevancia es de tipo técnico y de investigación: permite inspeccionar capas y cabezas de atención (incluida la rotación de un cuarto de cada cabeza que Pythia aplica, y el cálculo en paralelo de atención y FFN sobre el residual de entrada) y realizar capturas e intervenciones con LQL sobre CPU.

El paquete es muy pequeño (repositorio de 0,1 GB) y requiere LARQL v0.7.0 o posterior; desde v0.8.0 admite ejecución con `--metal` en GPU de Apple. El autor advierte de que no supera la prueba de precisión `hf-f64-accuracy/2` del registro de LARQL y de que aún no se soportan la exportación a GGUF ni la composición `INSERT`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-NeoX (atención y FFN en paralelo sobre el residual de cada capa; rotación de un cuarto de cada cabeza de atención) |
| Parametros totales | 70 millones (modelo base EleutherAI/pythia-70m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos en F16 sin modificar; exportacion a GGUF no soportada todavia |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (grafo ejecutable e inspeccionable de LARQL con los pesos F16); safetensors y GGUF no disponibles |

## Arquitectura y entrenamiento

El contenedor encapsula el checkpoint final de Pythia-70M (`EleutherAI/pythia-70m@a39f36b100fe8a5377810d56c3f4789b9c53ac42`), un transformer causal de 70 millones de parámetros. LARQL reproduce la arquitectura declarada de Pythia: el bloque de cada capa ejecuta atención y FFN en paralelo sobre el residual entrante y aplica una rotación de un cuarto en cada cabeza de atención. El contenedor añade la estructura del modelo como grafo ejecutable, lo que habilita inspección estructural y captura/intervención de activaciones mediante LQL.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El modelo es de tipo base: completa texto y no incluye plantilla de chat. Los detalles de verificación y los digests figuran en el PROVENANCE.md del repositorio.

## Capacidades

- Generación de texto autoregresiva en modo de completado (modelo base, sin formato de conversación).
- Captura de activaciones e intervenciones mediante LQL (requiere LARQL v0.7.0 o posterior).
- Inspección de la estructura interna del modelo como grafo ejecutable.
- Ejecución en CPU; desde LARQL v0.8.0, también en GPU de Apple con `larql run --metal`.
- Precisión documentada por el autor: error máximo de log-probabilidad de 1,8e-2 en CPU y 1,9e-2 en Metal para secuencias de hasta 300 tokens.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles (el paquete no los declara).
- No soporta todavía exportación a GGUF ni composición `INSERT` (rechazadas con motivo explícito).

## Casos de uso

- Investigación de interpretabilidad mecánica: el grafo ejecutable permite localizar capas y cabezas concretas y aplicar intervenciones LQL sobre activaciones para estudiar circuitos internos de un transformer pequeño y bien documentado.
- Análisis de la rotación de atención de Pythia: al ejecutarse el bloque tal como Pythia lo declara, se puede verificar cómo afecta la rotación de un cuarto de cada cabeza a las representaciones y a las salidas logarítmicas.
- Validación de herramientas de LARQL: el repositorio sirve como caso de prueba reproducible de captura e intervención de activaciones, comparando resultados en CPU y en Metal frente a Hugging Face transformers.
- Prototipado de completados en local sin GPU dedicada: con 70 millones de parámetros y 0,1 GB de repo, cabe holgadamente en cualquier portátil para pruebas de generación de texto en CPU.
- Docencia y experimentos de bajo coste: permite mostrar el funcionamiento de un lenguaje modelo real, incluida su estructura interna, en entornos con recursos limitados.
- Referencia para tareas de provenance y reproducibilidad: los digests y la verificación del checkpoint base en PROVENANCE.md permiten auditar que los pesos empaquetados son los originales sin modificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta errores de precisión numérica: error máximo de log-probabilidad de 1,8e-2 en CPU y 1,9e-2 en Metal, en secuencias de hasta 300 tokens. La ficha advierte además de que el modelo no supera la prueba del registro de LARQL `hf-f64-accuracy/2`.

## Requisitos de hardware

- VRAM/V memoria estimada: el repositorio ocupa 0,1 GB; los pesos en F16 de un modelo de 70 millones de parámetros caben en cualquier GPU consumer, incluida memoria integrada.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD; el autor solo documenta ejecución en CPU y, desde LARQL v0.8.0, en GPU de Apple mediante `--metal`.
- GPU consumer: sí, cabe en cualquier GPU consumer actual (por ejemplo, tarjetas RTX de gama baja con pocos GB de VRAM); la ejecución en CPU es la vía soportada oficialmente.
- Opciones de despliegue: `larql run hf://larql/pythia-70m "texto"` (LARQL v0.7.0 o posterior); exportación a GGUF no soportada; no se mencionan vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/pythia-70m | 70 M | no disponible | VINDEX3 (LARQL) | Apache 2.0 | Contenedor con pesos originales F16 y grafo inspeccionable; requiere LARQL v0.7.0+ |
| EleutherAI/pythia-70m | 70 M | no disponible | safetensors / PyTorch | Apache 2.0 | Modelo base original del que derivan los pesos; ejecutable con transformers |
| EleutherAI/pythia-160m | 160 M | no disponible | safetensors / PyTorch | Apache 2.0 | Variante de mayor tamaño de la misma familia Pythia |

No se dispone en la información proporcionada de métricas de rendimiento comparativas con estos modelos.

## Limitaciones y advertencias

- Es un modelo base: completa texto y no incluye plantilla de chat, por lo que no es adecuado para conversación directa sin instrucciones añadidas.
- El autor indica que no supera la prueba de precisión `hf-f64-accuracy/2` de LARQL y que sus errores de redondeo en float32 son elevados también en Hugging Face transformers (en el contenedor suelen ser menores).
- No se soportan la exportación a GGUF ni la composición `INSERT`; ambos se rechazan con un motivo explícito.
- Requiere LARQL v0.7.0 o posterior; las versiones anteriores no pueden ejecutar el contenedor.
- El autor no documenta sesgos, riesgos de alucinación, estados de seguridad ni idiomas soportados: no hay información disponible sobre ello.
- La licencia Apache 2.0 del modelo base se mantiene en el contenedor, pero conviene revisar el LICENSE y el PROVENANCE.md del repositorio antes de un uso en producción.
- El número de descargas y likes del repositorio es cero en la fecha consultada, lo que indica un uso muy limitado y ausencia de validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larql/pythia-70m
- Modelo base: https://huggingface.co/EleutherAI/pythia-70m
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- PROVENANCE.md: https://huggingface.co/larql/pythia-70m/blob/main/PROVENANCE.md
- LICENSE: https://huggingface.co/larql/pythia-70m/blob/main/LICENSE
