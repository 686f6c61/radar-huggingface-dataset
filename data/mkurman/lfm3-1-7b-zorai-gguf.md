# mkurman/lfm3-1.7b-zorai-GGUF

## Resumen

LFM3-1.7B-Zorai GGUF es la distribucion cuantizada en formato GGUF del modelo mkurman/lfm3-1.7b-zorai, un ajuste fino derivado de LiquidAI/LFM3-1.7B. Lo publica el usuario mkurman y esta orientado a tareas agenticas, uso de herramientas y razonamiento, con un entrenamiento posterior descrito por el autor como "100% backprop-free" realizado en una unica GPU de consumo RTX 3090 Ti de 24 GB. El modelo cuenta con 1.728.801.600 parametros y una ventana de contexto que, segun los comandos de ejemplo de la model card, se configura hasta 36.864 tokens.

Su relevancia actual reside en que empaqueta en tres cuantizaciones (BF16, Q8_0 y Q4_K_M) un modelo de menos de 2.000 millones de parametros que, segun los datos del autor, mejora de forma notable a la base en HumanEval (+53,2 puntos), en uso nativo de herramientas (+25,0 puntos) y en un conjunto compuesto de 11 benchmarks (de 44,51 % a 61,84 %). El repositorio ocupa 6,4 GB e incluye pesos compatibles con llama.cpp y con endpoints conversacionales, lo que facilita su despliegue en hardware modesto.

Los idiomas declarados en los metadatos se limitan al ingles ("en"). La licencia figura como "other" y el autor indica que se hereda la licencia de LiquidAI/LFM3-1.7B, por lo que conviene revisar directamente los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia LFM3 de Liquid AI; la model card no detalla el tipo de arquitectura) |
| Parametros totales | 1.728.801.600 (segun metadatos del Hub) |
| Parametros activos | No disponible (MoE no indicado) |
| Longitud de contexto | Hasta 36.864 tokens en los ejemplos de llama.cpp (`-c 36864`); no especificada de forma oficial en la model card |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Ingles ("en") |
| Licencia | other (hereda la licencia de LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 6,4 GB |
| Modelo base | mkurman/lfm3-1.7b-zorai (a su vez derivado de LiquidAI/LFM3-1.7B) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-31 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo en la informacion disponible. El identificador y las etiquetas ("lfm3", "liquid") remiten a la familia LFM3 de Liquid AI, de la que este modelo es un derivado ajustado. Los parametros totales ascienden a 1.728.801.600 y la model card muestra comandos de inferencia con una ventana de 36.864 tokens, sin especificar si esa longitud es nativa o extendida.

El entrenamiento posterior se describe como "100% backprop-free", lo que indica que el ajuste no uso retropropagacion clasica. El autor afirma haber realizado este entrenamiento en una unica RTX 3090 Ti de 24 GB, un dato relevante porque sugiere un coste de entrenamiento muy reducido. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF, DPO o decodificacion especulativa. Las mejoras declaradas se han medido en BF16 frente a LiquidAI/LFM3-1.7B base: 44,51 % frente a 61,84 % en una composite de 11 benchmarks, y 51,00 % frente a 72,65 % en una media agentica de 5 conjuntos multi-turno.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento ("reasoning") y capacidades de uso de herramientas ("tool-use").
- Comportamiento agentico multi-turno: el autor reporta una media de 72,65 % en 5 conjuntos de evaluacion agentica.
- Generacion de codigo: HumanEval declarado en 84,4 % en BF16.
- Uso nativo de herramientas (m3_A reportado en 81,2 % en BF16).
- Evaluado con un entorno de 36.000 tokens (Zorai 36K Harness): 66,7 % en BF16.
- Soporte de conversacion mediante plantilla Jinja para llama.cpp (`--jinja`), compatible con endpoints.
- Capacidades multilingues: solo ingles declarado; no se confirman otros idiomas.

## Casos de uso

- Agente de automatizacion de tareas con herramientas: el modelo puede invocar funciones locales via llama.cpp o llama-server con la plantilla Jinja activa, gracias a su capacidad de tool-use. El resultado del autor (81,2 % en uso nativo de herramientas) indica que es adecuado para flujos agenticos en local.
- Automatizacion de codigo en pipelines locales: HumanEval declarado en 84,4 % lo hace viable para generacion de tests, scripts de build o pequeñas funciones auxiliares en un entorno de CI con recursos limitados.
- Asistente en local sobre hardware de consumo: con Q4_K_M (~1,1 GB, segun la model card) se puede ejecutar con `llama-cli` o `llama-server` en una RTX 3090 Ti o incluso en CPU, y servir a traves de una API compatible con endpoints.
- Prototipado de agentes multi-turno: la ventana configurable de 36.864 tokens y la media agentica del 72,65 % lo hacen util para investigar memorias persistentes, planificacion y bucles de accion en entornos controlados.
- Experimentacion de metodos sin retropropagacion: por su procedencia "backprop-free", es util como referencia para quienes investigan fines alternativos de ajuste sobre modelos pequenos.
- Evaluacion comparativa rapida: al ofrecer tres cuantizaciones del mismo modelo, resulta util para medir perdida de precision en agentica y codigo al bajar de BF16 a Q4_K_M en un mismo entorno de pruebas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, comparando la version BF16 de mkurman/lfm3-1.7b-zorai con LiquidAI/LFM3-1.7B base:

| Benchmark | LFM3-1.7B base | LFM3-1.7B-Zorai (BF16) | Delta |
|---|---|---|---|
| Composite de 11 benchmarks | 44,51 % | 61,84 % | +17,33 |
| Media agentica (5 conjuntos multi-turno) | 51,00 % | 72,65 % | +21,65 |
| HumanEval | 31,2 % | 84,4 % | +53,2 |
| Uso nativo de herramientas (m3_A) | 56,2 % | 81,2 % | +25,0 |
| Zorai 36K Harness | 38,9 % | 66,7 % | +27,8 |

No se han publicado resultados desagregados por cada uno de los 11 benchmarks, ni mediciones de las cuantizaciones Q8_0 y Q4_K_M. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa por tamano (1.729 millones de parametros), Q4_K_M ocupe aproximadamente 1,1 GB de pesos segun el autor, mas el coste de la cache KV dependiente del contexto (hasta 36.864 tokens).
- GPU recomendadas: el autor uso una RTX 3090 Ti de 24 GB para el entrenamiento. Para inferencia en BF16, el modelo cabe holgadamente en tarjetas de 8-12 GB; no se indican modelos de GPU concretos para produccion.
- GPU de consumo: cabe en consumer GPU en cualquiera de las tres cuantizaciones; Q4_K_M (~1,1 GB) es la opcion mas ligera.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con `--jinja`, tal como muestran los comandos de la model card. El tag "endpoints_compatible" indica compatibilidad con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| mkurman/lfm3-1.7b-zorai (GGUF) | 1.728.801.600 | hasta 36.864 tokens en los ejemplos | HumanEval 84,4 % (BF16, autor) | other | Hugging Face, repositorio GGUF |
| mkurman/lfm3-1.7b-zorai (BF16 original) | 1.728.801.600 | no especificada | identico al anterior | other | Hugging Face |
| LiquidAI/LFM3-1.7B | no disponible en la informacion | no disponible | HumanEval 31,2 % y composite 44,51 % (segun el autor) | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria (tamano ~1.700 millones de parametros, ajustados para agentica) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; un modelo entrenado en ingles y evaluado por el propio autor debe auditarse antes de uso en produccion.
- Riesgo de alucinacion: no se reportan evaluaciones especificas de factualidad. Las tareas agenticas y de uso de herramientas requieren validacion externa de las acciones emitidas.
- Limitaciones de contexto e idioma: solo se declara ingles. El contexto de 36.864 tokens aparece solo en los comandos de ejemplo; no esta confirmado como longitud nativa oficial, y el tokenizador puede degradar el rendimiento en otros idiomas.
- Restricciones de licencia: la licencia es "other" y se hereda de LiquidAI/LFM3-1.7B. No se han detallado los terminos en la informacion disponible; es obligatorio consultar el modelo base antes de cualquier uso comercial.
- Caveats de produccion: los benchmarks provienen del autor del modelo, no de terceros, y no se han publicado cifras para las cuantizaciones Q8_0 y Q4_K_M, que son precisamente las que se usarian en produccion. Tampoco hay datos de latencia, throughput ni estabilidad de la plantilla Jinja con herramientas externas.
- Repositorio con 0 descargas y 0 likes en el momento de la creacion: no existe evidencia externa de uso ni de reproducibilidad independiente de los resultados declarados.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/mkurman/lfm3-1.7b-zorai-GGUF
- Modelo base Zorai: https://huggingface.co/mkurman/lfm3-1.7b-zorai
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
