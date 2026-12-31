# kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF

## Resumen

SubMoE-Qwen4 v2 es una cuantización GGUF modificada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario kim2548TH con el identificador `kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF`. Se trata de una variante experimental de tipo Mixture-of-Experts (MoE) en la que el autor ha aplicado una técnica propia llamada "submoe-splice", orientada a reducir los requisitos de VRAM hasta el rango de 4 a 16 GB mediante la reasignación selectiva de expertos y una tabla n-gram auxiliar de 21,76 GB.

El modelo está pensado para ejecutarse con `llama.cpp` estándar (build b13385 o superior) sin código personalizado, y mantiene las capacidades conversacionales y de generación de texto del modelo base. Su relevancia actual radica en que demuestra que un modelo MoE de gran tamaño puede operar en GPUs de consumo (RTX 3050 Ti, GTX 1660 SUPER, RTX 2080 Ti) manteniendo una calidad estadísticamente equivalente a cuantizaciones más pesadas como Q4_K_S, según las mediciones del autor.

Los pesos completos del modelo base ocupan 56.376.690.560 parámetros según los metadatos del Hub, y el repositorio completo pesa 52,2 GB. Los idiomas declarados son inglés, tailandés y multilingüe, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con modificación submoe-splice |
| Parametros totales | 56.376.690.560 (pesos completos del modelo base según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (128.000 tokens; también validado a 64K) |
| Tipos de cuantizacion | GGUF (variante propietaria SubMoE T2 / T2-Fast-v2; el autor compara con Q4_K_S y GSQ-RCO-Q3_K_XXS) |
| Idiomas soportados | Inglés, tailandés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en dos shards: 15,28 GB + 21,76 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una arquitectura Mixture-of-Experts, lo que explica que el identificador incluya la nomenclatura "35B-A3B" (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token en el modelo original; los metadatos del Hub reportan 56,3 millardos para el conjunto de pesos). Sobre esa base, el autor aplica una técnica denominada "submoe-splice" que modifica la distribución de expertos para permitir la ejecución en GPUs con poca memoria, acompañada de una tabla n-gram auxiliar (el segundo shard de 21,76 GB) que actúa como mecanismo de aceleración de decodificación.

La model card menciona explícitamente el uso de una segunda tabla n-gram y de "MTP 2" (multi-token prediction) como mecanismos de decodificación especulativa: el modelo predice varios tokens y los verifica, lo que produce aceleraciones variables en función del texto (por ejemplo, de 139 a 164 tok/s en código y de 139 a 194 tok/s en tailandés en una RX 9070 XT). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La cuantización emplea imatrix, según los tags del Hub.

## Capacidades

- Generación de texto conversacional en inglés, tailandés y multilingüe.
- Procesamiento de contextos largos de hasta 128K tokens (validado con prompts reales de 120.000–123.000 tokens).
- Decodificación especulativa mediante MTP (multi-token prediction) y tabla n-gram, con ganancias de velocidad variables según el contenido.
- Ejecución en `llama.cpp` estándar sin código personalizado.
- Capacidad de ejecutarse en configuraciones de VRAM muy reducida (4, 6, 8 y 16 GB), según los tags del Hub.
- Soporte de endpoint compatible (tag `endpoints_compatible`).
- Capacidades evaluadas por el autor en un suite generativo de 1.255 preguntas que cubre agentes, tool-calling, IFEval, programación y tailandés (91,87 % macro / 87,49 % micro).

## Casos de uso

- **Asistente conversacional local en portátil con GPU modesta:** un portátil con una RTX 3050 Ti y 16 GB de RAM puede leer un prompt real de 120.000 tokens en 4 minutos y generar a 37–38 tok/s (40–45 tok/s a 64K), lo que permite asistentes de larga conversación sin depender de la nube.
- **Análisis de documentos extensos en hardware de consumo:** el modelo lee un prompt de 123.000 tokens en 39 segundos en una RX 9070 XT con 16 GB, con lo que casos de resumen legal, revisión de contratos o análisis de código de repositorios completos son viables en un único equipo.
- **Generación de código asistida en equipos de desarrollo:** el autor reporta 164 tok/s en código con MTP 2 en una tarjeta de 16 GB, velocidad suficiente para autocompletado y generación de funciones en entornos de desarrollo integrados locales.
- **Asistencia en tailandés y contenido multilingüe:** el modelo declara soporte de tailandés y logra 194 tok/s en ese idioma con MTP 2, lo que lo hace adecuado para traducción, resumen y atención al cliente en ese idioma.
- **Evaluación de agentes y tool-calling en entornos locales:** el suite generativo del autor incluye pruebas de agentes, tool-calling e IFEval, con un 91,87 % macro en 1.255 preguntas, lo que indica que el modelo es utilizable para prototipos de agentes que invocan funciones.
- **Investigación y experimentación de técnicas MoE:** la publicación documenta con detalle los efectos de la modificación submoe-splice en calidad y velocidad, por lo que sirve como referencia reproducible para estudiar cuantizaciones selectivas de expertos.
- **Despliegue con presupuesto de VRAM reducido:** con 6 GB de VRAM, el modelo logra 52 tok/s y lee 122.880 tokens en 3 min 43 s en una RX 9070 XT limitada a 6 GB, útil en entornos con GPU compartida.

## Benchmarks y rendimiento

| Benchmark | SubMoE-Qwen4 v2 (T2-Fast-v2) | Q4_K_S (referencia del autor) | Notas |
|---|---|---|---|
| Examen zero-shot de 29.793 preguntas | 76,6 | 76,5 | Medias por tarea; Q4_K_S lidera 0,8 puntos en micro |
| Suite generativa de 1.255 preguntas (agentes, tool-calling, IFEval, código, tailandés) | 91,87 % macro / 87,49 % micro | 91,87 % macro / 87,65 % micro | Diferencia estadísticamente equivalente (p = 0,92); archivo un 27 % más pequeño |

| Rendimiento en RX 9070 XT (16 GB, contexto 128K) | T2-Fast-v2 | GSQ-RCO-Q3_K_XXS | GSQ-RCO-Q4_K_S |
|---|---|---|---|
| Escritura, código / tailandés | 139 / 139 tok/s | 125 / 125 tok/s | 65 / 65 tok/s |
| Escritura con MTP 2, código / tailandés | 164 / 194 tok/s | 161 / 168 tok/s | 56 / 52 tok/s |
| Lectura de prompt de 123K | 39 s (3.119 tok/s) | 40 s (3.094 tok/s) | 145 s (847 tok/s) |
| Escritura tras ese prompt | 117 tok/s | 105 tok/s | 56 tok/s |

| Rendimiento con 6 GB de VRAM | Tarjeta | Contexto | Lectura de prompt largo | Escritura código / tailandés |
|---|---|---|---|---|
| RX 9070 XT limitada a 6 GB | 128K | 552 tok/s (122.880 tokens en 3 min 43 s) | 52,5 / 52,8 tok/s |
| RTX 2080 Ti limitada a 6 GB | 64K | no medido | 58,7 / 59,2 tok/s |
| GTX 1660 SUPER | 64K | 154 tok/s (60.049 tokens en 6 min 31 s) | 51,2 / 48,8 tok/s |
| GTX 1660 SUPER | 124K | 155 tok/s (120.040 tokens en 12 min 54 s) | 45,0 / 41,4 tok/s |

## Requisitos de hardware

- **VRAM para inferencia:** el autor cubre perfiles de 4, 6, 8 y 16 GB de VRAM. El shard principal (15,28 GB) cabe completo en una GPU de 16 GB; con la tabla n-gram reducida de Unsloth (11,52 GB), el total baja de 37,0 a 26,8 GB de descarga y uso en disco.
- **GPUs recomendadas:** RX 9070 XT (16 GB o limitada a 6 GB), RTX 2080 Ti, GTX 1660 SUPER, RTX 3050 Ti en portátil. El autor no reporta pruebas con A100 u H100.
- **Cabe en GPU de consumo:** sí, en tarjetas de 6 GB y 8 GB (con contexto reducido o caché de expertos), y de forma holgada en 16 GB con contexto 128K. En 4 GB (RTX 3050 Ti) funciona con 16 GB de RAM del sistema.
- **Opciones de despliegue:** `llama.cpp` build b13385 o superior (en NVIDIA, build CUDA), con el wrapper `submoe-serve` del repositorio `KIM2548TH/submoe-splice` (instalable con `pip install git+https://github.com/KIM2548TH/submoe-splice`). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque el autor no lo detalla. No se menciona soporte oficial de vLLM, TGI ni Ollama.
- **Latencia y throughput:** 139 tok/s de escritura (164 en código, 194 en tailandés con MTP 2) en RX 9070 XT de 16 GB; 52 tok/s en 6 GB; 37–45 tok/s en portátil con RTX 3050 Ti. Lectura de 123.000 tokens en 39 s en 16 GB y en 4 minutos en 4 GB.
- **Ajuste automático:** el flag `--auto-tune` de `submoe-serve` prueba configuraciones y conserva la más rápida. En la RTX 2080 Ti limitada a 6 GB, el ajuste manual llevó la velocidad de 32 a 59 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SubMoE-Qwen4 v2 (T2-Fast-v2) | 56,3 mil millones (base) | 128K | 76,6 zero-shot; 91,87 % macro en suite generativa | Apache 2.0 | Hugging Face, 15.856 descargas |
| GSQ-RCO-Q3_K_XXS (variante del mismo autor) | mismo base | 128K | 76,5 zero-shot | Apache 2.0 | Incluida en la comparativa del autor |
| GSQ-RCO-Q4_K_S (variante del mismo autor) | mismo base | 128K no cabe completo en 16 GB | 76,5 zero-shot; 91,87 % macro / 87,65 % micro | Apache 2.0 | Incluida en la comparativa del autor |
| Qwen/Qwen4-35B-A3B (modelo base sin cuantizar) | 35B–56B según nomenclatura y metadatos | 128K (según contexto del base) | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo base referenciado) |

No se dispone de comparativas con modelos de otras familias (Llama, DeepSeek, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- **Naturaleza experimental de la cuantización:** se trata de una modificación no oficial del modelo base realizada por un tercero (kim2548TH), con una técnica propietaria ("submoe-splice") cuya reproducibilidad y efectos a largo plazo no están avalados por el desarrollador original.
- **Dependencia de una tabla auxiliar de 21,76 GB:** el segundo shard es necesario para el funcionamiento completo; el autor indica que puede sustituirse por la versión reducida de Unsloth (11,52 GB), pero eso cambia las condiciones de ejecución.
- **Rendimiento heterogéneo entre tarjetas:** las cifras de velocidad provienen de pruebas con tarjetas concretas y, en muchos casos, de una sola ejecución; el propio autor advierte de que las tarjetas reales de 6 GB son más lentas que las limitadas artificialmente a 6 GB.
- **Sin datos de sesgo, alucinación ni seguridad:** la model card no documenta evaluaciones de sesgo, tasas de alucinación ni filtros de seguridad.
- **Idiomas limitados en la práctica:** aunque se declara "multilingüe", las evaluaciones y el soporte explícito se centran en inglés y tailandés; el comportamiento en castellano no está documentado.
- **Licencia Apache 2.0:** permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre posibles reclamaciones derivadas de la modificación de expertos.
- **Requisitos de versión de `llama.cpp`:** se exige build b13385 o superior; versiones anteriores pueden no cargar los archivos correctamente.
- **Los benchmarks son del propio autor:** las comparativas con Q4_K_S y GSQ-RCO-Q3_K_XXS no están verificadas por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Explorador interactivo del autor: https://kim2548th.github.io/submoe-explorer/
- Repositorio `submoe-splice`: https://github.com/KIM2548TH/submoe-splice
- Repositorio `submoe-explorer`: https://github.com/KIM2548TH/submoe-explorer
- `llama.cpp` (releases): https://github.com/ggml-org/llama.cpp/releases
- Cuantización reducida de Unsloth referenciada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
