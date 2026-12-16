# firelzrd/DeepSeek-V4.1-Flash-1214-DSpark-MRE-osmos

## Resumen

DeepSeek-V4.1-Flash-1214-DSpark-MRE-osmos es un drafter (modelo borrador) para decodificacion especulativa, empaquetado en el formato nativo de libosmos (`dspark.json` + `dspark.bin`). Lo publica el usuario firelzrd a partir del GGUF `DSpark-MRE-IQ2_XXS` de MicaQuant (4,14 GB), que a su vez deriva del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El repositorio no entrena ni modifica pesos: solo cambia el contenedor para que lo cargue el motor libosmos.

El modelo resuelve un problema concreto de inferencia: acelerar la generacion autoregresiva de DeepSeek-V4.1-Flash-1214 en hardware con memoria unificada y presupuesto de VRAM ajustado, proponiendo tokens candidatos que el modelo objetivo valida en paralelo. Segun las mediciones del autor en un AMD Strix Halo (128 GB de memoria unificada, ROCm 10.2, libosmos 0.30.1), el drafter eleva el throughput de decodificacion de 17,9 a 30,0 tokens/s con temperatura 1.0, y de 19,4 a 31,9 tokens/s con temperatura 0.0, es decir, un speed-up de 1,68x y 1,64x respectivamente.

Su relevancia es practica: permite ejecutar un modelo de contexto de 1.048.576 tokens con cuantizacion agresiva (IQ2_XXS) manteniendo velocidades de decodificacion cercanas a 30 tokens/s, algo que sin decodificacion especulativa queda por debajo de 20 tokens/s. El repo ocupa 4,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); el drafter conserva los tensores de expertos del checkpoint base y reescribe la parte densa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el drafter; el modelo objetivo se configura con `max_context` de 1.048.576 tokens |
| Tipos de cuantizacion | IQ2_XXS (expertos), Q8_0 (matrices densas), BF16 (normas, `ffn.gate.weight`, `confidence_head.proj.weight`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `dspark.json` + `dspark.bin` (formato libosmos, 256-byte aligned, 1221 tensores) |

## Arquitectura y entrenamiento

El drafter es un modulo de decodificacion especulativa que predice tokens futuros para que el modelo objetivo los verifique en una sola pasada. En este repositorio, el drafter mantiene intactos los expertos en IQ2_XXS (3,50 GB de los 4,14 GB originales) y reescribe la parte densa (aproximadamente 0,6 GB) para cumplir las comprobaciones estrictas de tipos de tensor de libosmos: las matrices Q6_K (`wq_b`, `wo_b`, expertos compartidos, `main_proj`) pasan a Q8_0 —conversion sin perdida de valores—, las 8 slices Q6_K de `wo_a` se fusionan en una unica `wo_a.weight` Q8_0 de forma [8192, 4096], y las normas, `ffn.gate.weight` y `confidence_head.proj.weight` pasan a BF16. Las capas objetivo del drafter son `[37, 38, 39]`.

No se dispone de informacion sobre el entrenamiento del drafter original (numero de tokens, composicion del dataset, uso de RLHF o DPO). El autor indica que el drafter debe corresponder al checkpoint objetivo para el que fue entrenado: en concreto, esta pensado para `DeepSeek-V4.1-Flash-1214` (por ejemplo, el GGUF GSQ-RCO IQ2_XXS de AtomicChat) y no debe mezclarse con los pesos de la version 1017. El script `dspark_gguf_to_osmos.py` incluido en el repo documenta la conversion completa.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo valida, acelerando la generacion.
- Compatible con el motor libosmos mediante la clave `"drafter": "dspark"` en `osmos.json`.
- Funciona con temperatura 1.0 y 0.0; las mediciones del autor cubren ambos regimenes.
- Parametro `draft_cum` configurable (por defecto 0); valores de 0.3, 0.5 y 0.7 apenas cambian el rendimiento y a partir de 0.5 empeoran.
- No es un modelo autonomo: no genera texto por si solo, no soporta tool calling, ni agentes, ni capacidades multilingues propias. Su unica funcion es asistir al modelo objetivo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Aceleracion de inferencia local de DeepSeek-V4.1-Flash-1214: cargar el drafter junto al modelo objetivo en libosmos con `"drafter": "dspark"` para pasar de 17,9 a 30,0 tokens/s en decodificacion, con un speed-up medido de 1,68x.
- Despliegue en hardware de memoria unificada: en un AMD Strix Halo con 128 GB de memoria unificada y ROCm 10.2, el drafter ocupa 4,25 GB adicionales y permite mantener velocidades de ~30 tokens/s con el modelo objetivo cuantizado a IQ2_XXS.
- Generacion de codigo interactiva: con prompts reales de codigo, el autor mide el rendimiento medio de tres prompts (codigo, prosa y matematicas); el drafter es adecuado para asistentes de codigo con baja latencia por token.
- Procesamiento de contexto largo: el modelo objetivo se configura con `max_context` de 1.048.576 tokens; el drafter acelera la fase de decodificacion, que es la dominante en generaciones largas sobre contextos extensos.
- Experimentacion con decodificacion especulativa: el repo incluye el conversor `dspark_gguf_to_osmos.py`, util para estudiar el formato libosmos y reproducir la conversion desde el GGUF original.
- Evaluacion comparativa de motores: las mediciones del autor (prefill de 615 t/s a 16K y 627 t/s a 31K tokens sin drafter) sirven como referencia para comparar configuraciones de libosmos.
- Integracion en pipelines de generacion determinista: con temperatura 0.0 el drafter mantiene el speed-up (31,9 frente a 19,4 tokens/s), adecuado para tareas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente mediciones de throughput en libosmos 0.30.1 sobre AMD Strix Halo (gfx1151, 128 GB de memoria unificada), contenedor ROCm 10.2, modelo base AtomicChat GSQ-RCO IQ2_XXS con Engram IQ4_NL, media de tres prompts (codigo, prosa, matematicas):

| Configuracion | T=1.0 (t/s) | T=0.0 (t/s) |
|---|---:|---:|
| Sin drafter | 17,9 | 19,4 |
| Con este drafter | 30,0 | 31,9 |
| Speed-up | 1,68x | 1,64x |

Otras mediciones del autor: prefill sin drafter de 615 t/s a 16K tokens y 627 t/s a 31K tokens; variacion de ±2 t/s entre ejecuciones repetidas (por ejemplo, 28,6 / 32,0 en otra ejecucion); la tasa de aceptacion no se midio directamente porque la API no la reporta; no se midio prefill por encima de 31K ni la igualdad de salida frente a otros motores.

## Requisitos de hardware

- VRAM estimada para el drafter: 4,25 GB para `dspark.bin` (mas el JSON de 1221 tensores), adicionales a la memoria del modelo objetivo.
- GPU recomendadas: el autor solo reporta mediciones en AMD Strix Halo (gfx1151, 128 GB de memoria unificada) con ROCm 10.2; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en el sentido de que el drafter ocupa 4,25 GB, pero requiere el modelo objetivo DeepSeek-V4.1-Flash-1214 en IQ2_XXS (4,14 GB el GGUF de referencia) y el motor libosmos; no hay mediciones en GPUs consumer discretas.
- Opciones de despliegue: libosmos (unico motor soportado, formato `dspark.json` + `dspark.bin`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30,0 t/s (T=1.0) y 31,9 t/s (T=0.0) en decodificacion; prefill de 615-627 t/s en el rango de 16K-31K tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros drafters de decodificacion especulativa comparables en formato libosmos ni mediciones frente a alternativas. El unico punto de comparacion documentado es la ejecucion sin drafter del mismo modelo objetivo, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter junto a DeepSeek-V4.1-Flash-1214; no genera respuestas por si mismo.
- Debe emparejarse con el checkpoint correcto: el autor advierte explicitamente de no mezclarlo con los pesos de la version 1017.
- Solo soporta el motor libosmos; no hay conversion ni soporte documentado para otros motores de inferencia.
- La tasa de aceptacion del drafter no se ha medido directamente; las ganancias de rendimiento provienen de una unica maquina y no de un suite de benchmarks.
- El rendimiento varia ±2 t/s entre ejecuciones repetidas, segun el propio autor.
- No hay datos de sesgos, alucinacion ni comportamiento multilingue del drafter; hereda las caracteristicas del modelo objetivo, no documentadas aqui.
- Licencia MIT: permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash-1214 y el GGUF de MicaQuant tienen sus propias condiciones, que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- No se ha verificado la igualdad de salida frente a otros motores, por lo que la reproducibilidad exacta no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/firelzrd/DeepSeek-V4.1-Flash-1214-DSpark-MRE-osmos
- Modelo base del drafter (GGUF IQ2_XXS): https://huggingface.co/MicaQuant/DeepSeek-V4.1-Flash-1214-DSpark-MRE
- Checkpoint base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card; no se proporciona URL directa)
- Motor libosmos: https://github.com/mrsirg97-rgb/libosmos
