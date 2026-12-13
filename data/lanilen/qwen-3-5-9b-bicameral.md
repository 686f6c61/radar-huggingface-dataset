# Lanilen/qwen-3.5-9B-Bicameral

## Resumen

qwen-3.5-9B-Bicameral es un conjunto de adaptadores "sidecar" ligeros publicados por el desarrollador independiente Lanilen sobre el backbone congelado Qwen/Qwen3.5-9B. No se redistribuyen pesos base: el paquete se compone de dos adaptadores complementarios (Looper, un núcleo recurrente de profundidad, y Pantheon v2.2 con Delphi, un supervisor metacognitivo) que se acoplan en tiempo de inferencia y ocupan en total unos 68 MiB (34 MiB en VRAM para el núcleo FP16 y 34,26 MiB en caché L3 de CPU para el supervisor). La propuesta es una arquitectura "bicameral" inspirada en el modelo Driver/Navigator de la programación extrema: el modelo base genera el siguiente token y el supervisor detecta bucles, desvíos y momentos de convergencia.

El problema que aborda es la verbosidad y el colapso bajo presupuestos de tokens ajustados en el modo de razonamiento de Qwen3.5-9B: según el autor, el modelo de serie consume entre 6.000 y 10.000 tokens de pensamiento en problemas que podría resolver con una fracción y se degrada con fuerza al limitarlo a 2K o 4K tokens. La pila Bicameral añade salida temprana adaptativa por macro-bloques (SkipGateHead + HaltingHead) y compresión de KV, sin modificar ningún peso del backbone.

La relevancia actual es doble: por un lado, demuestra que se puede mejorar la eficiencia de razonamiento de un modelo congelado mediante adaptadores de ~0,19 % de los parámetros; por otro, todo el stack se distribuye en formato GGUF para llama.cpp a través de un fork propio (loop-pantheon-preview), lo que facilita su evaluación local. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el modelo base Qwen3.5-9B no está verificado de forma independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 congelado + adaptadores sidecar: núcleo recurrente de profundidad (looped-transformer) y supervisor metacognitivo externo (Pantheon + Delphi) |
| Parametros totales | 17.802.181 (dato de safetensors del repo); los sidecars suman ~0,19 % de los parámetros del backbone de 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K en la suite de evaluación del autor; se mencionan ejecuciones a 64K en AIME 2026; no se especifica la ventana máxima soportada |
| Tipos de cuantizacion | GGUF con Q4_K_XL (5,6 GiB) para el backbone; el núcleo Looper opera en FP16 (34 MiB) |
| Idiomas soportados | Inglés y multilingüe (según etiquetas; no se detalla la lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (librería llama.cpp); el backbone base en BF16 o Q4_K_XL |

## Arquitectura y entrenamiento

La arquitectura parte de un Qwen3.5-9B completamente congelado y le superpone dos capas. La primera es un núcleo recurrente de profundidad ("looped-transformer") heredado del trabajo loopedqwen de Jason Titus, que reutiliza bloques del modelo para iterar el cómputo. Sobre él se añade salida temprana adaptativa por macro-bloques con compuertas GDN compartidas (SkipGateHead y HaltingHead, proyecto Looper), de modo que el modelo decide cuándo detener el razonamiento en lugar de agotar el presupuesto de tokens. La segunda capa es Pantheon v2.2 con 768 GDNHeadGates y Delphi, un supervisor externo que monitoriza la trayectoria de generación, detecta bucles y desvíos, y fuerza la parada cuando la solución converge.

El entrenamiento de los adaptadores se apoya en una mezcla de datasets de razonamiento, matemáticas y código: Dolci-Think-SFT-Clean-v2, Llama-Nemotron-Post-Training-Dataset, smoltalk2, Hendrycks MATH, NuminaMath-1.5, GSM8K, AceCode-87K, TACO-verified y AI2 ARC. Las etiquetas indican uso de RLVR con DR-GRPO, aunque no se detallan hiperparámetros, número de tokens de entrenamiento ni composición exacta de la mezcla. La innovación técnica principal es la separación entre cómputo táctico (generación token a token) y control macro (supervisión y parada temprana), junto con la compresión de KV asociada al mecanismo de salida temprana.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking, con etiquetas think gestionadas por el stack.
- Razonamiento matemático: entrenado sobre GSM8K, MATH, NuminaMath y evaluado en MATH-500, AIME 24/25/26 y GSM8K.
- Generación y reparación de código: evaluado en HumanEvalFix, MBPP/MBPP+, LiveCodeBench v6 y HumanEval+.
- Salida temprana adaptativa (adaptive-compute): ajusta el número de iteraciones y tokens según la dificultad del problema.
- Supervisor metacognitivo: detección de bucles y desvíos, y parada anticipada cuando la respuesta converge.
- Compresión de KV: el autor reporta una reducción del 73 % de KV en la variante 0.8B; para el 9B no se da la cifra exacta.
- Soporte multilingüe según etiquetas del repositorio (inglés y multilingüe; sin desglose).
- Integración con llama.cpp mediante el fork loop-pantheon-preview.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Razonamiento matemático con presupuesto limitado: en entornos donde el coste por consulta está acotado a 2K o 4K tokens, el stack mantiene una precisión muy superior a la del modelo de serie (73,00 % frente a 31,75 % a 2K), lo que lo hace adecuado para tutores automáticos o correctores con cuotas estrictas.
- Generación de código en pipelines de CI/CD: con buenos resultados en HumanEvalFix y MBPP+, puede emplearse para reparar tests fallidos o generar parches, reduciendo tokens generados un 45 % de media.
- Agentes de resolución de problemas con límite de coste: la parada temprana y la detección de bucles evitan que el agente queme contexto en ramas muertas, algo crítico en orquestadores con ventanas de 32K.
- Evaluación comparativa de eficiencia: sirve como banco de pruebas para estudiar salida temprana y supervisión externa sobre un backbone congelado, sin reentrenar el modelo base.
- Despliegue local en hardware de consumo: el backbone en Q4_K_XL ocupa 5,6 GiB y los sidecars 68 MiB, por lo que cabe en GPU de gama alta para consumidores.
- Servicio de razonamiento con latencia reducida: el autor reporta un 15,1 % menos de tiempo de reloj extremo a extremo en la suite de 400 problemas (409,9 min frente a 482,8 min), útil en aplicaciones interactivas.
- Investigación en arquitecturas recurrentes: la combinación Looper + Pantheon es un caso práctico de cómputo adaptativo sobre transformers congelados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el checkpoint congelado, temperatura 0,0 y 0-shot con thinking, en las nueve leaderboards oficiales de BF16 (21.333 ítems):

| Benchmark | qwen-3.5-9B-Bicameral |
|---|---|
| GSM8K | 95,68 % |
| MATH-500 | 85,00 % |
| AIME 24/25/26 | 60,00 % (56,67 % a 32K; 70,00 % en AIME 2026 a 64K) |
| BBH (27 subtareas, macro) | 86,81 % (86,91 % micro; 89,41 % sin dyck_languages) |
| MMLU-Pro | 74,88 % |
| MBPP / MBPP+ estricto | 88,62 % / 75,40 % |
| HumanEvalFix | 92,68 % (0 topes alcanzados) |
| LiveCodeBench v6 | 49,14 % (100 % Easy, 51,92 % Medium) |
| HumanEval+ (EvalPlus) | 85,98 % |

Comparación con el modelo de serie Q4_K_XL en la suite de 400 problemas a 32K:

| Configuración | Bicameral | Stock Q4_K_XL |
|---|---|---|
| Precisión global (ajustes oficiales) | 92,25 % | 91,25 % |
| Presupuesto 2K | 73,00 % | 31,75 % |
| Presupuesto 4K | 83,50 % | 56,00 % |
| Tokens generados (media) | 3.194 | 5.806 |
| Tiempo extremo a extremo (400 problemas) | 409,9 min | 482,8 min |

El autor también compara HumanEval+ con Looped Qwen3.8-27B (82,9 %), superándolo en 3,1 puntos. No hay verificación independiente de estas cifras en la información disponible.

## Requisitos de hardware

- VRAM para el backbone: 5,6 GiB en Q4_K_XL; en BF16 el requisito es sustancialmente mayor (no cuantificado en la información).
- VRAM para sidecars: 34 MiB para el núcleo Looper en FP16, más 34,26 MiB en caché L3 de CPU para el supervisor Pantheon.
- GPU recomendadas: el autor cita AMD Radeon 1920X y R9700 para sus evaluaciones; no se especifican modelos NVIDIA concretos.
- GPU de consumo: el backbone en Q4_K_XL (5,6 GiB) cabe en tarjetas con 8 GB o más de VRAM; la información no detalla pruebas en RTX 4090 ni similares.
- Despliegue: llama.cpp mediante el fork loop-pantheon-preview; no se mencionan vLLM, TGI ni Ollama.
- Rendimiento: 15,1 % menos de tiempo de reloj extremo a extremo en la suite de 400 problemas; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-3.5-9B-Bicameral | 9B (backbone) + sidecars | 32K (hasta 64K en pruebas) | 92,25 % en suite propia; 85,98 % HumanEval+ | MIT | GGUF en HF |
| Qwen3.5-9B stock (Q4_K_XL) | 9B | 32K | 91,25 % en suite propia; 31,75 % a 2K | No indicada | Pesos base en HF |
| Looped Qwen3.8-27B | 27B | No disponible | 82,9 % HumanEval+ | No disponible | No disponible |
| qwen-3.5-0.8B-Bicameral | 0,8B + sidecars | No disponible | 48,50 % en su suite (22,75 % stock) | MIT | GGUF en HF |

La comparativa se limita a los modelos citados por el autor; no hay datos de benchmarks independientes frente a otros modelos de 9B de la competencia.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el modelo base Qwen3.5-9B no está verificado de forma independiente en la información disponible: los resultados proceden exclusivamente del autor.
- No se redistribuyen pesos base; es necesario descargar Qwen/Qwen3.5-9B por separado y respetar su licencia, que puede diferir de la MIT de los adaptadores.
- El soporte de llama.cpp depende de un fork no oficial (loop-pantheon-preview), lo que implica riesgo de mantenimiento y de compatibilidad con versiones upstream.
- No se documentan capacidades de tool calling, function calling, visión ni audio.
- La cobertura de idiomas se limita a "inglés y multilingüe" sin desglose ni evaluación por idioma; el castellano no está verificado.
- Riesgo de alucinación inherente al backbone de 9B, no mitigado por los adaptadores según la información disponible.
- La parada temprana puede truncar razonamientos que necesitan más iteraciones; el autor la evalúa con presupuestos de 2K a 64K, pero no se detallan los modos de fallo.
- No hay datos sobre sesgos, robustez adversarial ni comportamiento en dominios fuera de matemáticas y código.
- El uso comercial está permitido por la licencia MIT de los adaptadores, pero conviene revisar la licencia del backbone antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Lanilen/qwen-3.5-9B-Bicameral
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 0.8B: https://huggingface.co/Lanilen/qwen-3.5-0.8B-Bicameral
- Repositorio Looper: https://github.com/Lanilen/looper
- Repositorio Pantheon: https://github.com/Lanilen/pantheon
- Fork de llama.cpp: https://github.com/Lanilen/llama.cpp/tree/loop-pantheon-preview
- Trabajo previo loopedqwen: https://github.com/jasontitus/loopedqwen
