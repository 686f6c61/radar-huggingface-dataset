# HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether

## Resumen
Qwen4-35B-A3B-Single-GPU-Aether es una distribucion cuantizada y empaquetada del modelo Qwen4-35B-A3B, publicada por HadrianLabs. El repositorio incluye en un unico archivo el modelo cuantizado, su drafter (modelo auxiliar para decodificacion especulativa) y el codificador de imagenes, disenado para ejecutarse en una unica GPU consumer Blackwell de 16 GB. Es relevante porque permite inferir un modelo MoE de 35 000 millones de parametros totales con 3 000 millones de parametros activos en hardware de consumo (RTX 5060 Ti o superior), algo que normalmente requeriria GPUs de datacenter.

El modelo es multimodal (image-text-to-text), soporta cinco idiomas (ingles, chino, frances, aleman y japones) y se distribuye bajo licencia Apache 2.0. La inferencia se realiza a traves de Aether, un motor propietario basado en Basalt, lo que implica dependencia exclusiva de ese runtime y excluye llama.cpp u Ollama para este archivo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (base Qwen4-35B-A3B) |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | 65 536 tokens por defecto (`--max-context 65536`); hasta 136 192 con `--kv nvfp4 --max-context 136192` |
| Tipos de cuantizacion | Cuantizacion propietaria Aether optimizada para 16 GB VRAM (tag `quantized`); KV cache en int8 o nvfp4 |
| Idiomas soportados | Ingles (en), chino (zh), frances (fr), aleman (de), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (formato propietario del motor Aether; archivo unico de 29.40 GB / 27.38 GiB) |

## Arquitectura y entrenamiento
La arquitectura subyacente es MoE con 35 000 millones de parametros totales y 3 000 millones activos, orientada a generar texto y procesar imagenes. El paquete Aether agrega el codificador de imagenes y un drafter denominado `dflash2` para decodificacion especulativa, con 12 tokens de especulacion configurados por defecto (`--spec 12`). La KV cache se comprime a int8 o nvfp4 para ampliar la ventana de contexto dentro del limite de 16 GB.

No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas) en la documentacion proporcionada. El modelo soporta un modo razonamiento controlable mediante etiquetas think, cuyos resultados se reportan separadamente como "thinking=on" y "thinking=off".

## Capacidades
- Generacion de texto multilingue en ingles, chino, frances, aleman y japones.
- Razonamiento cientifico y matematico, con resultados medidos en GPQA Diamond y MATH-500.
- Generacion de codigo con 92.1% pass@1 en HumanEval y 87.2% en HumanEval+.
- Seguimiento de instrucciones (IFEval estricto 83.4% con razonamiento activado).
- Formateo de JSON y emision de llamadas a herramientas (tool/function calling), con 92.5% de acierto en un conjunto de 40 pruebas.
- Procesamiento de imagenes (image-text-to-text) mediante `--vision dynamic`, con soporte experimental segun el autor.
- Modo de razonamiento activable mediante etiquetas think.
- Decodificacion especulativa integrada mediante el drafter `dflash2`.

## Casos de uso
- Atencion al cliente automatizada: la ventana de hasta 136 192 tokens con KV cache nvfp4 permite mantener conversaciones multi-turno extensas con historial largo, en una sola GPU consumer.
- Generacion de codigo en produccion: los resultados HumanEval (92.1%) y HumanEval+ (87.2%) lo hacen apto para autocompletado y generacion de funciones en pipelines de integracion continua.
- Asistentes de desarrollo local en estaciones de trabajo con RTX 50-series: permite ejecutar un MoE de 35B sin depender de la nube.
- Analisis de documentos e imagenes: con `--vision dynamic` se pueden procesar paginas escaneadas o capturas, siempre que las imagenes sean de baja complejidad (el autor advierte que solo lo ha probado con imagenes sencillas).
- Tareas de razonamiento matematico y cientifico: con 90.2% en MATH-500 y 69.2% en GPQA Diamond resulta util para tutoria tecnica o generacion de soluciones verificables.
- Herramientas y llamadas estructuradas: el 92.5% en JSON y tool calling permite construir agentes locales que invocan APIs externas.
- Evaluacion de recuperacion en textos muy largos: el autor verifico la localizacion de 45 passkeys ocultas en textos de hasta 134 220 tokens, lo que lo hace util para tareas de needle-in-a-haystack.
- Investigacion en local: investigadores con una GPU de 16 GB Blackwell pueden reproducir experimentos que de otro modo requeririan hardware de datacenter.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente). Ejecutados con `hadrian-labs/evals`, temperature=0, seed=42, en una RTX 5060 Ti 16 GB con Aether v1.0.0:

| Benchmark | Metrica | Pensamiento desactivado | Pensamiento activado |
|---|---|---|---|
| WikiText-2 Raw (ctx=512) | Perplejidad | 7.6128 | no disponible |
| GPQA Diamond (n=198) | Accuracy pass@1 | 69.19% (137/198) | no disponible |
| MATH-500 (n=500) | Accuracy (equivalencia SymPy) | 90.20% (451/500) | no disponible |
| MMLU-Pro (n=700, 50/materia) | Accuracy | no disponible | 83.14% (582/700) |
| IFEval (n=541) | Prompt-Level Strict | 79.67% (431) | 83.36% (451) |
| IFEval (n=541) | Prompt-Level Loose | 84.66% | 87.43% |
| HumanEval (n=164) | pass@1 estricto | 92.07% (151/164) | no disponible |
| HumanEval+ (n=164) | pass@1 EvalPlus estricto | 87.20% (143/164) | no disponible |
| MBPP+ (n=378) | pass@1 EvalPlus estricto | 77.78% (294/378) | no disponible |
| JSON y tool calls (n=40) | Acierto | 92.5% (37/40) | no disponible |

Agregado sobre ciencia, codigo y matematicas (862 preguntas): 739 correctas.

## Requisitos de hardware
- VRAM: 16 GB minimo en una unica GPU Blackwell; el archivo de pesos ocupa 29.40 GB en disco, por lo que requiere descarga a disco y streaming/carga parcial en VRAM.
- GPU recomendadas: RTX 50-series (RTX 5060 Ti 16 GB, segun pruebas del autor) o RTX PRO Blackwell con al menos 16 GB.
- Tarjetas alternativas: el autor indica que con dos tarjetas de 16 GB o una de 32 GB conviene usar su archivo de 4 bits (variante Qwen4-35B-A3B-Aether).
- Memoria del sistema: 32 GB de RAM con al menos 18 GB libres.
- Opciones de despliegue: exclusivamente Aether (v1.0.2 minimo; v1.2.0 para el arranque rapido). No es compatible con llama.cpp, Ollama ni LM Studio; para esos runtimes existe el repositorio GGUF HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF.
- Ajustes de contexto: `--kv int8 --max-context 65536` por defecto; `--kv nvfp4 --max-context 136192` para contextos largos.
- Throughput: 136 a 224 tokens por segundo en una RTX 5060 Ti, segun la composicion del texto.
- Flags de inferencia: `--drafter dflash2 --spec 12 --max-running 1 --vram-reserve-mib 256 --prefill-cpu-share 0.2`. Si la pantalla usa la misma GPU, elevar `--vram-reserve-mib` a 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Single-GPU-Aether | 35B totales / 3B activos MoE | 65K por defecto, hasta 136K con KV nvfp4 | Apache 2.0 | Aether (propietario, fork de Basalt) | Hugging Face (HadrianLabs) |
| Qwen4-35B-A3B-Aether (variante 4 bits del mismo autor) | 35B / 3B | no disponible | Apache 2.0 | Aether | Hugging Face (HadrianLabs); recomendada para 32 GB VRAM |
| Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF | 35B / 3B | no disponible | Apache 2.0 | llama.cpp, Ollama, LM Studio | Hugging Face (HadrianLabs) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B | no disponible | Apache 2.0 | Especifico del modelo base | Hugging Face (Qwen) |

No se dispone de datos comparativos de benchmarks frente a otras familias de modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias
- Dependencia propietaria: el archivo `.aether` solo funciona con Aether v1.0.2 o superior (v1.2.0 para el arranque rapido). No es compatible con llama.cpp, Ollama ni LM Studio; para esos casos debe usarse el GGUF del autor.
- Hardware restringido: exige una GPU Blackwell con al menos 16 GB de VRAM y 32 GB de RAM (18 GB libres). No funciona en GPU de generaciones anteriores.
- Validez de los benchmarks: todos los resultados estan declarados por el autor y marcados como no verificados (`verified: false`). Cada puntuacion proviene de una unica ejecucion.
- Vision experimental: el codificador de imagenes esta incluido pero el autor advierte que solo se ha probado con imagenes sencillas; no hay metricas publicadas para tareas de vision.
- Idiomas: solo cinco (en, zh, fr, de, ja). El espanol no figura entre los idiomas soportados por el autor.
- Modos de razonamiento incompletos: varios benchmarks (GPQA Diamond, MATH-500, HumanEval, HumanEval+, MBPP+) solo reportan resultados con el modo de pensamiento desactivado; no constan cifras con pensamiento activado.
- Perplejidad divergente de metricas de calidad: WikiText-2 con contexto de 512 tokens no es representativo de la ventana amplia real.
- Datos de entrenamiento no publicados: no hay informacion sobre composicion del dataset, uso de RLHF/DPO ni sesgos conocidos.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad; debe aplicarse verificacion en produccion.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales apreciables en la documentacion proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Repositorio Aether: https://github.com/hadrian-labs/aether
- Motor Basalt (base de Aether): https://github.com/jesdga95/basalt
- Suite de evaluacion usada por el autor: https://github.com/hadrian-labs/evals
- Variante GGUF del mismo modelo: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
- Variante 4 bits en formato Aether: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
