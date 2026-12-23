# flintglass/Gemma-4-E4B-PrismTS-GGUF

## Resumen

Gemma-4-E4B-PrismTS-GGUF es una compilación GGUF en cuantización Q4_K_M del modelo flintglass/Gemma-4-E4B-PrismTS, un ajuste fino de google/gemma-4-e4b-it orientado a generación de TypeScript 5.7 estricto y Node.js 22. Lo publica el usuario flintglass bajo licencia Apache-2.0 y está pensado para su uso directo con llama.cpp y Ollama, sin necesidad de fusionar pesos ni aplicar adaptadores.

El ajuste se ha realizado sobre el corpus sintético flintglass/PrismTS-Hard-Corpus, con verificación automática mediante `tsc --strict --noUncheckedIndexedAccess` y `node --test`. Según la model card, el modelo pasa de un 5,60 % de acierto en el modelo base a un 55,20 % en tareas de TypeScript estricto (Pass@1), con una reducción del 42,8 % en tokens generados.

Su relevancia radica en que demuestra que un modelo de tamaño "edge" (familia E4B, 4.500 millones de parámetros efectivos, 7.463.013.674 parámetros totales según los metadatos del Hub) puede acercarse al rendimiento de modelos frontera en una tarea de nicho muy concreta (tipado estricto y pruebas unitarias en Node.js), siempre dentro de un dominio sintético y de módulo único.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B Edge; detalles internos no disponibles) |
| Parámetros totales | 7.463.013.674 (metadatos del Hub); 4.5B efectivos según la model card |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it y se ajusta mediante un proceso de entrenamiento supervisado sobre el corpus sintético flintglass/PrismTS-Hard-Corpus, compuesto por tareas de módulo único en TypeScript 5.7 estricto. La model card indica que la selección del checkpoint se hizo estrictamente sobre validación (n=300, época 2) y que la evaluación utiliza `tsc 5.7.2` con las opciones `strict`, `noUncheckedIndexedAccess` y `noImplicitOverride`, sin `any` ni `@ts-ignore`, además de pruebas unitarias ejecutadas con `node v22.12.0 --test` sobre tests visibles y tests ocultos adversariales.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones arquitectónicas propias más allá de las del modelo base Gemma 4. El resultado publicado es un GGUF Q4_K_M "standalone merged", es decir, pesos fusionados listos para inferencia sin adaptadores externos.

## Capacidades

- Generación de código TypeScript 5.7 con tipado estricto (`strict`, `noUncheckedIndexedAccess`, `noImplicitOverride`).
- Generación de pruebas unitarias para Node.js 22 ejecutables con `node --test`.
- Razonamiento de código en tareas de módulo único verificadas por compilador.
- Conversación multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de despliegue en llama.cpp y Ollama mediante GGUF.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- No se documentan tool calling, function calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Generación de módulos TypeScript estrictos en pipelines de integración continua: el modelo puede producir archivos `.ts` que pasan `tsc --strict` en un porcentaje relevante (71,2 % según el benchmark del autor), lo que permite usarlo como generador de borradores que luego se validan automáticamente en CI antes de aceptar el cambio.
- Generación de pruebas unitarias para Node.js: dado un módulo TypeScript, el modelo puede proponer tests ejecutables con `node --test`, útiles como punto de partida en repositorios con cobertura baja.
- Asistente de refactorización de tipado: migrar código con `any` implícitos a tipos estrictos, aprovechando que el ajuste se hizo con `noUncheckedIndexedAccess` y `noImplicitOverride` activos.
- Autocompletado y generación en editores locales: al ser un GGUF Q4_K_M de unos 5,3 GB de repositorio, puede ejecutarse en estaciones de trabajo con GPU de consumo mediante Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismTS-GGUF:Q4_K_M`), ofreciendo asistencia de código sin salida a la nube.
- Evaluación comparativa de modelos de código: sirve como referencia reproducible para medir cuánto mejora un ajuste de nicho frente al modelo base en tareas de tipado estricto (5,60 % frente a 55,20 %).
- Prototipado de agentes de código en entornos aislados: al ser Apache-2.0 y ejecutable localmente, encaja en flujos donde no se permite enviar código propietario a APIs externas.
- Docencia y formación en TypeScript estricto: el modelo puede generar ejemplos y ejercicios con verificación automática por compilador.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (benchmark `hard_test`, n=500, evaluación con `tsc 5.7.2` estricto y `node v22.12.0 --test`):

| Modelo | All-StrictTS Pass@1 | `tsc --strict` | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismTS (entrenado, época 2) | 55,20 % | 71,2 % | 67,0 % | 56,4 % | 983,2 |
| google/gemma-4-e4b-it (zero-shot base) | 5,60 % | 11,6 % | 8,8 % | 6,0 % | 1719,8 |
| Gemma-4-31B-IT (zero-shot) | 59,20 % | 70,6 % | 69,2 % | 61,4 % | 1231,1 |
| GPT-OSS-120B (zero-shot) | 53,60 % | 65,2 % | 63,8 % | 55,2 % | 2431,1 |
| DeepSeek-V3.2 (zero-shot) | 46,80 % | 64,0 % | 58,4 % | 49,0 % | 1129,4 |
| Qwen3.8-27B (zero-shot) | 43,80 % | 55,4 % | 51,0 % | 45,2 % | 1372,5 |
| Qwen3.6-35B-A3B (zero-shot) | 24,80 % | 43,0 % | 37,4 % | 31,6 % | 1559,1 |

Ganancia neta frente al modelo base idéntico: +49,60 puntos (5,60 % a 55,20 %). Eficiencia de tokens frente al base: de 1719,8 a 983,2 (-42,8 %). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,3 GB y la cuantización es Q4_K_M, por lo que se necesita aproximadamente entre 5 y 6 GB de VRAM para cargar los pesos completos en GPU, más overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100). En GPUs de 6 GB puede requerir descarga parcial a CPU.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también es viable en CPU con llama.cpp, con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismTS-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-StrictTS Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismTS-GGUF | 7,46B totales / 4,5B efectivos | no disponible | 55,20 % | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | 4,5B efectivos | no disponible | 5,60 % | Apache-2.0 (según base) | Hugging Face |
| Gemma-4-31B-IT | 31B (aprox.) | no disponible | 59,20 % | no disponible | Hugging Face |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 43,80 % | no disponible | Hugging Face |

La comparativa se limita al benchmark de TypeScript estricto publicado por el autor; no hay datos de benchmarks generales para comparar en otras dimensiones.

## Limitaciones y advertencias

- Dominio sintético: el entrenamiento y la evaluación se hicieron sobre tareas sintéticas de módulo único; aplicaciones web reales con frameworks, APIs del DOM y monorepos multi-paquete pueden degradar el rendimiento.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo de código, puede generar APIs o tipos inexistentes, por lo que se recomienda validar siempre con el compilador.
- Licencia: Apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-e4b-it, ya que la model card no detalla si hereda restricciones adicionales.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar tareas de refactorización sobre archivos grandes.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Evaluación: los resultados provienen del propio autor y no han sido replicados de forma independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTS-GGUF
- Modelo original ajustado (no GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismTS
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card; no se proporciona URL directa en la información disponible)
