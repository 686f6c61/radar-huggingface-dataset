# luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE

## Resumen
`luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE` es una cuantización y compilación experimental de Qwen3.5-0.8B-Base para el Apple Neural Engine (ANE), distribuida por Luoke Labs en formato Core AI para iOS 27 y macOS 27. El problema que aborda es la inferencia local de un modelo de 0.8B parámetros sin salir del ANE, evitando el coste energético y de memoria de despertar la GPU en cada paso de decodificación. Es relevante porque demuestra que un transformer híbrido con Gated DeltaNet puede ejecutarse íntegramente en hardware neural de un iPhone con latencias de decenas de milisegundos por frase.

La arquitectura del modelo base combina 18 capas Gated DeltaNet con 6 capas de atención completa, y la compilación a Core AI emplea entradas en árbol (*tree entries*) que empaquetan tokens conocidos y tokens de borrador en una sola pasada del ANE, con confirmación posterior en el host. La versión v2 (25 de diciembre de 2026) mantiene las primeras 8 capas en 8 bits y el resto en 4 bits GPTQ, con un tamaño de 446 MB sin la tabla de embeddings y un repositorio de 1.4 GB.

Se trata de una publicación de investigación, no integrada en productos en producción y sin garantías de soporte ni actualizaciones. Su uso principal documentado es la limpieza de transcripciones de voz combinada con un modelo ASR también compilado para ANE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas Gated DeltaNet + 6 capas de atención completa |
| Parámetros totales | 0.8B (modelo base Qwen3.5-0.8B-Base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits GPTQ en las 8 primeras capas; 4 bits GPTQ en el resto (v2). v1: 4 bits en todas las capas |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI para Apple Neural Engine (carpeta `lut4_c3p`); no se indica GGUF ni safetensors en la información disponible |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-0.8B-Base es un transformer híbrido con 18 capas Gated DeltaNet y 6 capas de atención completa. Luoke Labs compila esa arquitectura para el Apple Neural Engine mediante Core AI, usando un esquema de *tree entries* identificado como `lut4_c3p` (nombre heredado de la v1). Cada llamada empaqueta `[K tokens conocidos + D tokens de borrador]` en una única pasada forward del ANE; el host confirma después las filas acertadas, lo que evita el coste de dos pasadas con instantáneas de estado que exige la recurrencia de DeltaNet en GPU.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La v2 introdujo tres cambios: las 8 primeras capas pasan a 8 bits porque la pérdida de calidad en chino con 4 bits se concentraba en ellas; las pasadas de borrador aceptadas ya no se ejecutan dos veces, ya que la llamada devuelve la contribución de cada fila a los estados DeltaNet (`kh`, `vn`, `cum`) y el host suma las correctas (se eliminan las entradas `cmask`/`clast` y las salidas `rec_out`); y se usan cinco entradas por bloque (`t2`, `t8`, `t12`, `t32`, `p64`), tras comprobar que una sexta (`t24`) ralentiza 2–3× un iPhone 17 Pro Max.

## Capacidades
- Generación de texto en chino e inglés.
- Conversación multi-turno (el pipeline declarado es `text-generation` y la etiqueta `conversational`).
- Limpieza de transcripciones de voz: corrección de auto-correcciones, muletillas, tartamudeos y números dictados, evaluada con un prompt few-shot de 407 tokens.
- Decodificación especulativa mediante borradores en árbol y caché de prefijo.
- Ejecución sobre Apple Neural Engine con Core AI en iOS 27 y macOS 27.
- Inference on-device con estado recurrente DeltaNet mantenido en el host.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso
- Limpieza de transcripciones de voz en el dispositivo: es el escenario evaluado por el autor, emparejando este modelo con `Qwen3-ASR-1.7B-CoreAI-ANE` para procesar dictado en tiempo real con ~0.28 s de retardo final y 5.62 W de consumo.
- Dictado y toma de notas en iPhone o Mac sin conexión: el modelo cabe en 0.52 GB de memoria física en la app y procesa entre 852 elementos por minuto en carga sostenida, lo que permite corregir texto mientras el usuario habla.
- Asistentes de voz integrados en apps de iOS 27: la caché de prefijo de 386 tokens reduce la latencia a 59–103 ms por frase en un iPhone 17 Pro Max, adecuada para la respuesta percibida como inmediata.
- Automatización de documentación clínica o de campo por voz: el procesamiento local evita enviar transcripciones a la nube, útil cuando el contenido está sujeto a privacidad o hay conectividad intermitente.
- Prototipado de investigación sobre DeltaNet en ANE: el repositorio `luokelabs/qwen3.5-0.8b-ane` incluye scripts de compilación, cuantización y benchmark para reproducir y modificar el pipeline.
- Edición de texto y pulido de transcripciones en macOS: en un Mac mini M6 la latencia con borrador y caché es de 56–94 ms por frase, prácticamente a la par de la GPU.
- Evaluación comparativa de eficiencia energética: el repositorio de investigación (LN-0012) mide consumo con `xcrun xctrace`, con 0.48 J por elemento frente a 1.31 J en GPU MLX Swift 4-bit.

## Benchmarks y rendimiento

Resultados de la v2 sobre Mac mini M6 (5-shot, mayor logit entre A–D):

| Métrica | bf16 (GPU) | v2 (esta versión) | v1 (todo 4 bits) | MLX 4-bit |
|---|---:|---:|---:|---:|
| CMMLU (chino, 11.582 preguntas) | 53.9% | 52.5% | 48.3% | 50.3% |
| MMLU (inglés, 13.757 preguntas) | 47.3% | 45.4% | 46.0% | 47.0% |
| KL frente a bf16, Wikipedia chino / WikiText-2 inglés | – | 0.057 / 0.047 | 0.085 / 0.065 | 0.154 / 0.120 |
| Tamaño sin tabla de embeddings | – | 446 MB | 368 MB | – |

El autor advierte que la diferencia de MMLU con v1 está dentro del margen de error (−0.6 ± 0.7 puntos) y que los resultados no son comparables con cifras publicadas al usar 5 ejemplos por asignatura.

Rendimiento v2 en iPhone 17 Pro Max (borrador y caché de prefijo, 4 frases de ejemplo):

| Métrica | v2 | Interfaz equivalente todo 4 bits |
|---|---:|---:|
| ms por frase | 71–73 / 60–61 / 60–61 / 127–129 | 65–67 / 55–56 / 56–57 / 115–117 |
| Memoria de la app | 683–685 MB | 606–608 MB |

Medidas de la v1 en iPhone 17 Pro Max (A19 Pro, 12 GB, iOS 27.3.0), 4 clips de inglés hablado, prompt few-shot de 407 tokens con prefijo de 386 tokens cacheado, mediana de 9 ejecuciones:

| Nivel de optimización | ANE (Core AI Tree, v1) | GPU (MLX Swift 4-bit) | Ventaja ANE |
|---|---:|---:|---|
| Línea base: greedy de 1 token, sin caché | 214–269 ms | 292–322 ms | 16–27% más rápido |
| Solo borrador de sufijo de transcripción | 171–217 ms | 281–316 ms | 31–40% más rápido |
| Solo caché de prefijo de 386 tokens | 101–156 ms | 121–191 ms | 17–19% más rápido |
| Borrador + caché de prefijo | 59–103 ms | 126–175 ms | 1.7–2.5× más rápido |
| Prefill solo de transcripción cacheada | 19 ms | 38–43 ms | 2.0–2.2× más rápido |
| Referencia: Mac mini M6 (32 GB), borrador + caché | 56–94 ms | 66–96 ms | Casi paridad |

Consumo sostenido durante 60 s en iPhone 17 Pro Max desenchufado (v1):

| Carga | ANE (v1) | GPU (MLX Swift 4-bit) | Diferencia |
|---|---:|---:|---|
| Throughput de limpieza 0.8B | 852 elementos/min | 356 elementos/min | 2.39× |
| Energía neta por elemento | 0.48 J (7.41 W teléfono completo) | 1.31 J (8.48 W) | −63% |
| `phys_footprint` de la app 0.8B | 0.52 GB | 3.20 GB (MLX sin límite) | – |
| Streaming en vivo ASR + 0.8B (24 clips, 151.5 s) | 5.62 W / 40.0 J por clip / 0.28 s de retardo final | 8.39 W / 64.8 J por clip / 0.55 s | −33% W, −38% J, 2× más rápido |

El autor señala que ejecutar ASR-1.7B y 0.8B ambos en ANE evita la «trampa de media potencia»: con ASR en ANE y 0.8B en GPU el consumo se queda en 7.08 W / 52.4 J por clip, porque despertar la GPU cada ~0.3 s impide que entre en reposo. También indica que todas las entradas de árbol y prefill (`t2`, `t8`, `t12`, `t24`, `t32`, `p64`) cargan en A19 Pro y pasan la paridad numérica frente a `t8` en coincidencia de argmax (el texto de la model card se corta en ese punto).

## Requisitos de hardware
- Hardware objetivo: Apple Neural Engine de iPhone 17 Pro Max (A19 Pro, 12 GB) y Mac con macOS 27 (medido en Mac mini M6, 32 GB).
- VRAM/memoria: 0.52 GB de `phys_footprint` de app en iPhone 17 Pro Max (v1); 683–685 MB en v2; 3.20 GB si se ejecuta en GPU con MLX Swift 4-bit sin límite de memoria.
- Almacenamiento: repositorio de 1.4 GB; 446 MB sin tabla de embeddings según el benchmark de tamaño.
- No está documentado el despliegue en GPU de escritorio (A100, H100, RTX 4090): la compilación es específica para Core AI y ANE.
- Runtime: requiere la versión actual del repo `luokelabs/qwen3.5-0.8b-ane`; el código escrito para la primera versión no ejecuta los archivos v2. La revisión `v1` sigue disponible con `hf download ... --revision v1`.
- Latencia v2 en iPhone 17 Pro Max: 60–129 ms por frase con borrador y caché de prefijo.
- Throughput v1 en 60 s sostenidos: 852 elementos/min en ANE frente a 356 en GPU.
- Opciones de despliegue: Core AI + Qwen3.5-0.8b-ane (Swift) y, para el modelo base sin compilar, MLX Swift; llama.cpp, Ollama, vLLM y TGI no están mencionados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Backend | CMMLU | MMLU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3.5-0.8B-Base (bf16) | 0.8B | GPU | 53.9% | 47.3% | Apache 2.0 | Base en HF |
| Qwen3.5-0.8B-Base-CoreAI-ANE v2 | 0.8B | ANE (Core AI) | 52.5% | 45.4% | Apache 2.0 | Este repositorio |
| Qwen3.5-0.8B-Base-CoreAI-ANE v1 | 0.8B | ANE (Core AI) | 48.3% | 46.0% | Apache 2.0 | Revisión `v1` |
| Qwen3.5-0.8B-Base en MLX 4-bit | 0.8B | GPU (MLX Swift) | 50.3% | 47.0% | Apache 2.0 | No disponible en la información |
| Qwen3-ASR-1.7B-CoreAI-ANE | 1.7B | ANE (Core AI) | No aplica (ASR) | No aplica | No disponible | Repo `luokelabs` |

La comparativa se limita a variantes del mismo modelo base cuantizadas o compiladas; no se identifican en la información otras compilaciones comparables para el Apple Neural Engine.

## Limitaciones y advertencias
- Publicación de investigación sin integración en productos en producción y sin garantía de soporte ni de actualizaciones.
- Requiere un runtime específico (`luokelabs/qwen3.5-0.8b-ane` actualizado); no es retrocompatible con el código de la v1.
- Los números de latencia, energía y memoria de la v1 no se repitieron para la v2; el propio autor lo advierte.
- La v2 es más lenta y consume más memoria que una variante equivalente con todas las capas en 4 bits (60–129 ms frente a 55–117 ms por frase; 683–685 MB frente a 606–608 MB).
- Diferencia de MMLU de −0.6 ± 0.7 puntos frente a v1, dentro del margen de error; los resultados de MMLU no son comparables con cifras publicadas.
- Idiomas limitados a chino e inglés; el rendimiento en otras lenguas no está documentado.
- La longitud de contexto no se especifica en la información disponible.
- Riesgo de deriva numérica durante la ejecución recursiva de DeltaNet: los estados se gestionan fuera del ANE y dependen de que el host aplique correctamente las contribuciones de las filas aceptadas.
- No se documentan sesgos conocidos, políticas de mitigación de alucinaciones ni licencias adicionales de terceros; la licencia declarada es Apache 2.0.
- La etiqueta `research` en la model card indica que las prestaciones no han pasado una validación de producto.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Scripts de compilación, cuantización y benchmark: https://github.com/luokelabs/qwen3.5-0.8b-ane
- Informe y benchmarks completos (LN-0012): https://github.com/luokelabs/luoke-research
- Pesos ASR complementarios: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Referencia del runtime Swift Core AI compartido: https://github.com/luokelabs/roundtable-demo
