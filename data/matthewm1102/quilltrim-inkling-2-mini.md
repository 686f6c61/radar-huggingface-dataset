# MatthewM1102/Quilltrim-Inkling-2-Mini

## Resumen
Quilltrim-Inkling-2-Mini (denominado r31s50 en la documentación) es un adaptador LoRA de rango 32 desarrollado por MatthewM1102 como proyecto comunitario independiente, sin afiliación con Thinking Machines. Se aplica sobre el modelo base thinkingmachines/Inkling-2-Mini y está orientado a investigación en generación de texto: su objetivo declarado es estudiar conjuntamente la longitud de las respuestas generadas y la calidad de las mismas.

El adaptador modifica las capas de atención, los expertos enrutados (routed experts) y la cabeza de salida (output head) del modelo base, que emplea un bucle de tres pasadas (three-pass loop). El repositorio contiene 434 tensores LoRA en FP32 y ocupa 1,5 GB; no incluye los pesos del modelo base, que deben obtenerse por separado. La licencia es Apache 2.0.

Su relevancia es metodológica y práctica: en una campaña de 1.586 preguntas repartidas en nueve benchmarks, el adaptador redujo los tokens generados un 48,50 % (de 7.970.998 a 4.104.947) mientras mejoró ligeramente la tasa de acierto global (de 80,39 % a 81,78 %, 1.275 frente a 1.297 respuestas correctas). No obstante, el propio autor advierte de que la ganancia no es estadísticamente concluyente y de que generar menos tokens no implica necesariamente menor latencia ni menor coste.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre modelo base Inkling-2-Mini con bucle de tres pasadas; adapta atención, expertos enrutados y cabeza de salida |
| Parametros totales | 371.116.032 valores FP32 en 217 pares de factores (adaptador); parámetros del modelo base no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el presupuesto de generación en evaluación llegó a 64K / 65.536 tokens) |
| Tipos de cuantizacion | No disponible (adaptador distribuido en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 1.484.518.688 bytes) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 que opera sobre el modelo Inkling 2 Mini de Thinking Machines, preservando el bucle de tres pasadas nativo del base. Afecta a la atención, a los expertos enrutados y a la proyección de salida (unembedding), con atención, MLP y unembedding habilitados. El archivo distribuido es un formato nativo de pesos externos de Tinker con 217 pares de factores LoRA (434 tensores), todos ellos finitos en FP32, y sin pesos base.

La linaje de entrenamiento documentado consta de cinco etapas: r5s45, entrenado con rollouts matemáticos y GSPO con retroalimentación sobre corrección, repetición y longitud (1.440 visitas a 822 trayectorias retenidas hasta el paso 45); r19s10, con ejemplos supervisados de conversación, conocimiento, código, seguimiento de instrucciones y matemáticas más largas (160 visitas en diez pasos); blend60, interpolación que desplaza cada factor de bajo rango un 60 % desde r5s45 hacia r19s10; r30s2, continuación de blend60 con salidas de seguimiento de instrucciones aceptadas (41 de 400 muestras pasaron el verificador, reteniendo 33 registros de nueve prompts); y r31s50, interpolación que mueve cada factor de blend60 a medio camino hacia r30s2. Ambas interpolaciones se reconstruyeron bit a bit en los 434 tensores.

El autor señala que interpolar los factores A y B por separado introduce productos entre los factores parentales cuando B multiplica a A, de modo que el resultado combina varias intervenciones y no permite aislar la contribución de cada método. No se documentan datos de RLHF/DPO más allá del esquema GSPO descrito.

## Capacidades
- Generación de texto en investigación, orientada a calidad de respuesta y control de longitud.
- Razonamiento matemático: evaluado en AIME 2026, HMMT Nov 2025, MATH dev y GSM8K con mejoras o empates respecto al base.
- Razonamiento científico y de conocimiento: GPQA Diamond, MMLU-Pro y SuperGPQA.
- Seguimiento de instrucciones: evaluado con IFEval (con una ligera caída de 0,50 puntos porcentuales frente al base).
- Tool calling / function calling: evaluado con BFCL standard (mejora de +2,00 pp).
- Modo de razonamiento con presupuesto alto (high budget de 64K, esfuerzo de razonamiento 0,9 en la campaña de evaluación).
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso
- Investigación sobre eficiencia de generación: el adaptador sirve para estudiar la relación entre número de tokens generados y calidad de respuesta en un mismo modelo base, con una reducción medida del 48,50 % en tokens emitidos.
- Evaluación comparativa de métodos de ajuste: útil como referencia reproducible para analizar el efecto de la interpolación de factores LoRA y de continuaciones supervisadas sobre un modelo ya entrenado.
- Razonamiento matemático de nivel competitivo: adecuado para probar pipelines de resolución de problemas AIME, HMMT o MATH en los que se controla la longitud de la cadena de razonamiento.
- Agentes con tool calling: el aumento de +2,00 pp en BFCL standard lo hace candidato para prototipos de llamadas a funciones y flujos multi-paso en entornos de investigación.
- Ajuste de costes por longitud en producción experimental: en escenarios donde la factura depende del número de tokens de salida, el perfil de reducción de longitud (de 39 paradas por límite en el base a 7 en el adaptador) resulta directamente observable.
- Verificación de infraestructura Tinker: el adaptador permite validar flujos de restauración de pesos externos y paridad de plantilla de prompts (se verificó con ocho prompts en modo offline).

## Benchmarks y rendimiento

Campaña de evaluación con prompt estricto idéntico entre modelo base y r31s50, temperatura 0,7, presupuesto alto de 64K, esfuerzo de razonamiento 0,9, top-p 1 y sin filtrado top-k. Límite de generación de 64.000 en GPQA Diamond y 65.536 en el resto.

| Benchmark | N | Base (%) | r31s50 (%) | Cambio (pp) |
|:---|---:|---:|---:|---:|
| GPQA Diamond | 198 | 84,34 | 85,35 | +1,01 |
| AIME 2026 | 30 | 93,33 | 96,67 | +3,33 |
| HMMT Nov 2025 | 30 | 80,00 | 86,67 | +6,67 |
| MMLU-Pro | 200 | 82,50 | 83,50 | +1,00 |
| IFEval | 200 | 92,00 | 91,50 | -0,50 |
| GSM8K | 200 | 96,00 | 96,00 | 0,00 |
| SuperGPQA | 200 | 57,50 | 60,00 | +2,50 |
| MATH dev | 128 | 96,88 | 99,22 | +2,34 |
| BFCL standard | 400 | 69,00 | 71,00 | +2,00 |

Resumen agregado: sobre 1.586 posiciones, el base obtuvo 1.275 aciertos (80,39 %) y r31s50 1.297 (81,78 %); con peso igual por benchmark, 83,51 % frente a 85,55 %. r31s50 ganó en 67 posiciones, perdió en 45 y empató en 1.474. Los tokens generados bajaron de 7.970.998 a 4.104.947 (-3.866.051, -48,50 %). De los 22 aciertos netos adicionales, 16 provienen de los 41 pares en que al menos uno de los modelos alcanzó el límite de generación.

Advertencias del propio autor sobre estos datos: son nueve evaluaciones seleccionadas de campaña, con muestras y un split de desarrollo; la selección se hizo tras observar los resultados; la paridad de semilla por petición no está verificada; y ningún benchmark por separado establece una ganancia estadísticamente fiable. En IFEval, tres respuestas (una del base y dos de r31s50) recibieron crédito pese a paradas por longitud; tratando todas las paradas como fallos, el resultado sería 183 frente a 181.

## Requisitos de hardware
- El adaptador en FP32 ocupa 1,48 GB en disco (1,5 GB de repositorio); requiere el modelo base Inkling-2-Mini, cuyos requisitos de VRAM no están disponibles en la documentación.
- No se especifican GPU recomendadas para el modelo base (A100, H100, RTX 4090 u otras): dato no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el autor documenta carga con el esquema nativo de pesos externos de Tinker y un proyecto Tinker compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica explícitamente que generar menos tokens no demuestra una inferencia más rápida ni menores costes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Quilltrim-Inkling-2-Mini (r31s50) | LoRA r32 sobre Inkling-2-Mini | 371.116.032 valores FP32 en el adaptador | No disponible | 81,78 % agregado en 1.586 posiciones; -48,50 % tokens | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| Inkling-2-Mini (base, stock) | Modelo completo de Thinking Machines | No disponible | No disponible | 80,39 % agregado en las mismas 1.586 posiciones | No disponible | Hugging Face |
| Otros LoRA comunitarios de investigación sobre el mismo base | Adaptadores | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Requiere obligatoriamente el modelo base thinkingmachines/Inkling-2-Mini y un proyecto Tinker compatible; el adaptador por sí solo no ejecuta inferencia.
- Los resultados de benchmarks provienen de una campaña seleccionada tras observar resultados y no establecen ganancias estadísticamente significativas por benchmark; AIME 2026 y HMMT Nov 2025 usan N=30.
- IFEval empeora 0,50 pp; GSM8K empata.
- La evaluación de BFCL standard emplea el comparador de función única de la campaña, que puede aceptar argumentos extra, lo que puede inflar la puntuación.
- Riesgo de alucinación: no valorado ni documentado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no hay garantía de comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0, pero la reutilización comercial depende también de los términos del modelo base, no disponibles en esta ficha.
- La interpolación de factores A y B por separado mezcla varias intervenciones; no es posible atribuir la mejora a una técnica concreta.
- Generar menos tokens no implica menor latencia, menor coste ni mejor razonamiento según el autor.
- Proyecto comunitario sin afiliación con Thinking Machines; solo 0 descargas y 1 like en el momento de la consulta.
- La paridad de semilla entre peticiones no está verificada y la auditoría de solapamiento no puede descartar dependencia del entrenamiento o de desarrollos previos.

## Enlaces
- Hugging Face: https://huggingface.co/MatthewM1102/Quilltrim-Inkling-2-Mini
- Descarga del adaptador: https://huggingface.co/MatthewM1102/Quilltrim-Inkling-2-Mini/resolve/main/adapter_model.safetensors?download=true
- Guía de uso: https://huggingface.co/MatthewM1102/Quilltrim-Inkling-2-Mini/blob/main/USAGE.md
- Repositorio GitHub: https://github.com/MatthewM1102/inkling-2-mini-quilltrim
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Repositorio del modelo base (revisión utilizada): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- SHA-256 del adaptador: 4c6685281d96a9bb7df1938756d73f0a9e00ceebd183680135f24f16564beac2
