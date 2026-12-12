# AlbertSteenstrup/Ministral-3-8B-Instruct-2512-EAGLE3-vLLM

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino una cabeza borrador (draft head) EAGLE-3 para decodificacion especulativa, adaptada al formato que espera vLLM. El modelo objetivo es Ministral 3 8B Instruct 2512, y la cabeza fue entrenada originalmente por el usuario flaitenberger en formato "economize"; AlbertSteenstrup se limita a renombrar tensores y proporcionar un `config.json` plano de tipo Llama para que vLLM pueda cargarla como drafter EAGLE-3.

El artefacto pesa 0,9 GB y contiene 427.999.232 parametros, muy por debajo de los 8B del modelo objetivo, ya que solo predice tokens candidatos que luego verifica el modelo completo. Su relevancia practica es inmediata: en las mediciones del autor con vLLM 0.32.0 sobre una H100, la decodificacion especulativa con tres tokens de borrador acelera la generacion de 121,3 a 221,1 tokens/s en regimen de una peticion (1,82x) y de 3.158 a 4.204 tokens/s con 32 peticiones concurrentes (1,33x), sin degradar la calidad de las respuestas SQL mas alla del ruido de muestreo.

Se publica bajo licencia Apache-2.0 y esta pensado para servir mas rapido el adaptador LoRA de SQL `AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA`, en el contexto de la competicion White Circle Halo (pista ft-mistral). No es un modelo para uso directo: requiere el modelo base Ministral 3 8B Instruct 2512 BF16 y un servidor vLLM con soporte de EAGLE-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza borrador EAGLE-3 (draft head) sobre transformer Llama; config plana de tipo Llama para el drafter de vLLM |
| Parametros totales | 427.999.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente BF16/FP16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato vLLM EAGLE-3; tensor names sin prefijo `eagle3.`, `layer.*` renombrado a `midlayer.*`) |

## Arquitectura y entrenamiento

La cabeza EAGLE-3 es un modulo auxiliar de decodificacion especulativa que predice varios tokens futuros a partir del estado oculto del modelo objetivo; el modelo completo verifica despues cada token propuesto, de modo que la salida final es identica (hasta el ruido de muestreo) a la del modelo sin especulacion. En este caso el drafter utiliza las capas auxiliares 2, 17 y 31 del modelo objetivo de 34 capas, segun el `config.json` plano que el autor ha preparado para vLLM.

El entrenamiento de la cabeza no lo realizo AlbertSteenstrup: procede de `flaitenberger/economize-eagle3-Ministral-3-8B-Instruct-2512` (revision `b6c41ad12780b5543aa6123798ec2fbd52e28391`), y esta publicacion solo cambia el formato (nombres de tensores y configuracion) para que vLLM pueda cargarla. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la cabeza. La innovacion tecnica relevante es la conversion de formato: el repo original usa el formato "economize", que vLLM no puede cargar, y aqui se elimina el prefijo `eagle3.` y se renombra `layer.*` a `midlayer.*`, manteniendo los tensores sin cambios.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa EAGLE-3 con 3 tokens de borrador (`num_speculative_tokens: 3`).
- Compatibilidad con vLLM 0.32.0 y su drafter EAGLE-3, incluyendo servicio conjunto con adaptadores LoRA (`--enable-lora --max-lora-rank 32`).
- No genera texto de forma autonoma: hereda todas las capacidades del modelo objetivo Ministral 3 8B Instruct 2512 (razonamiento, codigo, SQL, multilingue, etc.), pero la cabeza solo propone tokens candidatos.
- No soporta tool calling, agentes, vision ni audio por si misma; esas capacidades dependen exclusivamente del modelo base.
- No tiene capacidades multilingues propias documentadas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Servicio de un adaptador LoRA de SQL en produccion: el autor la creo para servir `AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA` mas rapido; se lanza vLLM con `--enable-lora` y `--speculative-config` apuntando a esta carpeta, obteniendo 1,82x en regimen de una peticion.
- Reduccion de latencia en asistentes interactivos: al bajar el tiempo por token en decodificacion greedy (121,3 a 221,1 tokens/s en H100), mejora la experiencia en chat o autocompletado con el modelo Ministral 3 8B.
- Aumento de throughput en batch: con 32 peticiones concurrentes se pasa de 3.158 a 4.204 tokens/s (1,33x), util para servir colas de consultas SQL o generacion masiva de informes.
- Evaluacion de pipelines de decodificacion especulativa: sirve como referencia reproducible para medir el impacto de EAGLE-3 con vLLM 0.32.0 sobre un modelo Mistral de 8B.
- Despliegue en entornos con GPU limitada: al no requerir un modelo borrador adicional de gran tamano (0,9 GB de pesos), el coste de VRAM adicional es bajo frente a otras tecnicas de especulacion.
- Integracion en CI/CD de calidad SQL: permite ejecutar suites de evaluacion de texto-a-SQL (4 turnos, semillas 42/123/456) con mayor velocidad manteniendo puntuaciones equivalentes (67,31/67,95/68,59 frente a 68,59/67,31/69,55 sin cabeza).

## Benchmarks y rendimiento

Mediciones del autor con vLLM 0.32.0, una H100, adaptador SQL servido con y sin la cabeza:

| Metrica | Sin cabeza | Con cabeza (3 tokens de borrador) |
|---|---:|---:|
| Una peticion a la vez, tokens/s (50 prompts SQL, greedy) | 121,3 | 221,1 (1,82x) |
| 32 peticiones simultaneas, tokens/s | 3.158 | 4.204 (1,33x) |
| Tarea SQL held-out, 4 turnos, % correcto (semilla 42) | 68,59 | 67,31 |
| Tarea SQL held-out, 4 turnos, % correcto (semilla 123) | 67,31 | 67,95 |
| Tarea SQL held-out, 4 turnos, % correcto (semilla 456) | 69,55 | 68,59 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para la cabeza: aproximadamente 0,9 GB en BF16/FP16, sumados a los requisitos del modelo objetivo Ministral 3 8B Instruct 2512 BF16 (no disponibles en esta ficha).
- GPU recomendadas: H100 (medicion oficial del autor); cualquier GPU con soporte de vLLM 0.32.0 y suficiente VRAM para el modelo base.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras consumer; el modelo base de 8B en BF16 no cabe en GPUs de 8-12 GB sin cuantizacion, y la cabeza esta pensada para vLLM, no para llama.cpp/Ollama.
- Opciones de despliegue: vLLM 0.32.0 con `--speculative-config '{"method": "eagle3", "model": "<carpeta>", "num_speculative_tokens": 3}'`; requiere el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`.
- Latencia y throughput: 221,1 tokens/s en una peticion y 4.204 tokens/s con 32 peticiones en H100 (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlbertSteenstrup/Ministral-3-8B-Instruct-2512-EAGLE3-vLLM | 428 M (cabeza) | no disponible | 1,82x / 1,33x sobre Ministral 3 8B en H100 | Apache-2.0 | Hugging Face, formato vLLM |
| flaitenberger/economize-eagle3-Ministral-3-8B-Instruct-2512 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face, formato economize (no cargable en vLLM) |
| Cabeza EAGLE-3 estandar para Llama/Mistral | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otras cabezas EAGLE-3 comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base Ministral 3 8B Instruct 2512 BF16 y vLLM 0.32.0 no puede utilizarse.
- Solo cambia la velocidad, no la calidad: la decodificacion especulativa verifica cada token con el modelo completo, por lo que las diferencias en SQL son ruido de muestreo.
- El autor no entreno la cabeza; cualquier problema de calidad del drafter corresponde al repo original de flaitenberger.
- Formato especifico de vLLM: no es compatible con llama.cpp, Ollama, TGI ni otras herramientas sin conversion adicional.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma propias de la cabeza; estas dependen del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el adaptador LoRA tienen sus propias condiciones que deben verificarse.
- No se documentan cuantizaciones soportadas ni contexto maximo; el uso con `num_speculative_tokens` distinto de 3 no esta validado por el autor.
- El repositorio tiene solo 42 descargas y 0 likes, por lo que la validacion externa es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/AlbertSteenstrup/Ministral-3-8B-Instruct-2512-EAGLE3-vLLM
- Cabeza original: https://huggingface.co/flaitenberger/economize-eagle3-Ministral-3-8B-Instruct-2512
- Adaptador SQL: https://huggingface.co/AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
