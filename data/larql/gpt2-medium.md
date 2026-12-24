# larql/gpt2-medium

## Resumen

`larql/gpt2-medium` es un contenedor VINDEX3 que empaqueta los pesos originales en F32 de GPT-2 medium (355 millones de parámetros), el conocido modelo base de OpenAI, sin modificar, y los acompaña de la estructura interna del modelo expuesta como un grafo ejecutable e inspeccionable. Lo publica el usuario `larql`, y su propósito no es ofrecer un modelo nuevo entrenado desde cero, sino servir de formato de transporte para la herramienta [LARQL](https://github.com/chrishayuk/larql) v0.7.0 o posterior.

El contenedor está pensado para generar texto sobre CPU y para realizar capturas e intervenciones mediante el lenguaje LQL de LARQL. En Apple Silicon permite un backend Metal en f16 desde identificadores de token, con un error máximo de log-probabilidad de 4.0e-1 en 300 tokens. Al derivar de `openai-community/gpt2-medium`, hereda las limitaciones de un modelo base pequeño de 2019: no tiene plantilla de chat, no está alineado para instrucciones y su uso realista se limita a continuación de texto y experimentos de interpretabilidad o edición de pesos.

Su relevancia es acotada: es una muestra del ecosistema emergente de formatos contenedores orientados a la inspección de grafos de modelos, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención multi-cabeza y capas MLP en canal lateral (GeLU) gancho a arquitectura GPT-2 |
| Parametros totales | 355M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (herencia de GPT-2 medium) |
| Tipos de cuantizacion | Los pesos se almacenan en F32 sin modificar; el backend Metal de Apple Silicon redondea a 16 bits (f16) |
| Idiomas soportados | no disponible en la model card; el modelo base GPT-2 se entrenó principalmente en inglés |
| Licencia | MIT |
| Formato de pesos | Contenedor VINDEX3 (LARQL), derivado de safetensors de `openai-community/gpt2-medium@6dcaa7a952f72f9298047fd5137cd6e4f05f41da` |

## Arquitectura y entrenamiento

El contenedor no reentrena nada: empaqueta los pesos F32 originales de GPT-2 medium, un transformer decoder-only de 24 bloques con 16 cabezas de atención por capa y dimensión de modelo 1024, y añade un grafo de la estructura del modelo que LARQL puede recorrer, ejecutar e inspeccionar. El commit de origen es `6dcaa7a952f72f9298047fd5137cd6e4f05f41da` de `openai-community/gpt2-medium`, y los digests y procedimientos de verificación están documentados en el fichero `PROVENANCE.md` del repositorio.

No se describe en la información disponible ningún proceso de RLHF, DPO o instruction tuning: el autor indica explícitamente que es un modelo base sin plantilla de chat. La innovación técnica no está en el propio modelo, sino en la empaquetación VINDEX3, que expone la estructura del transformer como un grafo ejecutable y permite intervenciones LQL en tiempo de ejecución sobre los estados intermedios.

## Capacidades

- Generación de texto mediante continuación de contexto (modelo base, sin instrucciones).
- Captura e intervención de estados internos mediante LQL en LARQL v0.7.0 o posterior.
- Ejecución en CPU con los pesos F32 exactos.
- En Apple Silicon, ejecución desde identificadores de token con el backend `metal-lowered-f16`.
- Inspección de la estructura del grafo del modelo empaquetada en el contenedor.
- Sin soporte de tool calling, function calling ni agentes, por ser un modelo base.
- Sin soporte multimodal ni de audio.
- Idiomas: no disponible en la model card; el modelo base GPT-2 está orientado al inglés.

## Casos de uso

- Experimentos de interpretabilidad: LARQL permite capturar activaciones y estados intermedios con LQL, por lo que este contenedor sirve para estudiar circuitos y cabezas de atención de un transformer pequeño con pesos exactos en F32.
- Edición e intervención de pesos o activaciones: las capacidades de intervención de LQL permiten aplicar modificaciones en tiempo de ejecución y medir su efecto sobre las probabilidades de salida.
- Verificación de reproducibilidad: al incluir los digests del commit de origen y mantener los pesos F32 sin cambios, el contenedor se puede usar para auditar que el grafo ejecutado corresponde exactamente a `openai-community/gpt2-medium`.
- Pruebas de infraestructura de LARQL en CPU: con 355M parámetros, es un caso manejable para validar el motor de ejecución, el parser LQL y el manejo de grafos antes de pasar a modelos mayores.
- Generación de texto offline en equipos sin GPU: la ejecución en CPU y el tamaño reducido permiten continuación de texto en portátiles y máquinas de desarrollo modestas.
- Comparación de backends numéricos: el par CPU (F32) frente a Metal (f16 en Apple Silicon) permite medir el impacto del redondeo, documentado por el autor con un error máximo de log-probabilidad de 4.0e-1 en 300 tokens.
- Enseñanza y demostración de mecánica de transformers: la exposición del grafo permite recorrer capas, cabezas y matrices de pesos como estructura inspeccionable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento numérico proporcionado para el contenedor es del backend `metal-lowered-f16` en Apple Silicon desde identificadores de token: error máximo de log-probabilidad de 4.0e-1 en 300 tokens, con coincidencia del token más probable en todas las posiciones.

## Requisitos de hardware

- VRAM estimada en F32: aproximadamente 1,4 GB para los pesos (355M parámetros × 4 bytes), coherente con el tamaño de 1,4 GB del repositorio; el consumo total en memoria depende del backend y de los búferes de activación.
- GPU recomendadas: no se requiere GPU; la ruta soportada y principal es CPU. Para métricas exactas el autor recomienda CPU.
- Apple Silicon: soporta `larql vindex3 exec --backend metal-lowered-f16` desde identificadores de token; en v0.7.0 `larql run --metal` no soporta GPT-2 y lo rechaza con un motivo explícito.
- Cabe en cualquier GPU de consumo, incluso integradas, pero no es el escenario principal.
- Opciones de despliegue: LARQL v0.7.0 o posterior mediante `larql run hf://larql/gpt2-medium`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/gpt2-medium | 355M | 1024 | VINDEX3 (LARQL) | MIT | Pesos F32 de GPT-2 medium más grafo ejecutable e inspeccionable |
| openai-community/gpt2-medium | 355M | 1024 | safetensors | MIT | Modelo base original del que deriva el contenedor |
| larql/gpt2-medium (backend Metal f16 en Apple Silicon) | 355M | 1024 | Contenedor VINDEX3 | MIT | Variante de ejecución con redondeo a 16 bits; error máximo de 4.0e-1 |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas. Las alternativas sobradamente conocidas de la misma categoría (otros modelos base de ~350M parámetros) no aparecen en la información proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat ni instruction tuning: no responde a instrucciones y no debe usarse como asistente conversacional.
- Ventana de contexto de 1024 tokens, insuficiente para conversaciones largas, documentos extensos o recuperación de contexto amplio.
- Sin soporte de tool calling, function calling ni agentes.
- Riesgo alto de alucinación: GPT-2 medium se entrenó sobre datos web y tiende a generar continuaciones plausibles sin base factual.
- Sesgos conocidos: al derivar de GPT-2, hereda los sesgos de género, raza y estereotipos documentados para la familia GPT-2; la model card no incluye evaluación de sesgos.
- Idiomas: la model card no declara idiomas; el modelo base está orientado al inglés y su rendimiento en castellano será pobre.
- Dependencia estricta de LARQL v0.7.0 o posterior; el formato VINDEX3 no es legible por herramientas estándar como transformers, llama.cpp u Ollama.
- En Apple Silicon, `larql run --metal` no soporta GPT-2 en v0.7.0; la ruta Metal es `larql vindex3 exec --backend metal-lowered-f16` y redondea a 16 bits, con un error de log-probabilidad de hasta 4.0e-1 en 300 tokens: usar CPU cuando las probabilidades exactas sean críticas.
- El repositorio tiene 1,4 GB en F32, lo que es innecesariamente grande para un modelo de 355M si se compara con versiones cuantizadas, aunque el objetivo del contenedor es preservar los pesos sin modificar.
- Licencia MIT: uso comercial permitido con atribución y conservación del aviso de copyright; el contenedor reempaqueta pesos de OpenAI bajo esa misma licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/larql/gpt2-medium
- Modelo base: https://huggingface.co/openai-community/gpt2-medium
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Sitio del formato VINDEX3: https://vindex3.org
- Fichero de procedencia y digests: https://huggingface.co/larql/gpt2-medium/blob/main/PROVENANCE.md
