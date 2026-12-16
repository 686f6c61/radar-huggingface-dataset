# LaferriereJC/minimind3-1m-v5-unified-rl-r5

## Resumen

MiniMind-3 `1m-v5-unified-rl-r5` es un modelo de lenguaje de escala minima (1.076.848 parametros) desarrollado por el usuario LaferriereJC, entrenado desde inicializacion aleatoria sobre 26,19 millones de tokens procedentes de 13 fuentes curadas (FineMath, The Stack Smol, Textbooks, SmolTalk, entre otras). Forma parte del proyecto MiniMind-3, una linea de modelos de juguete orientada a experimentar con tecnicas de entrenamiento (SFT, RL con curriculum y DAPO) en un presupuesto computacional minimo (25 TPP).

El modelo se presenta como una pieza de investigacion sobre RL unificado en cinco rondas (`R5`) combinando dos decisiones de diseno etiquetadas como `F-43 Short-Conv` y `F-46 Intra-Doc Masking`, con arquitectura `minimind_v2` implementada mediante codigo personalizado (`custom_code`) y pesos en `safetensors`. Su relevancia actual es metodologica, no de producto: permite reproducir pipelines de RL y evaluar tecnicas de enmascarado y convolucion corta sobre un transformer diminuto.

Los resultados publicados por el autor en holdout son explicitamente malos: tasa de acierto 0/200 (0,00 %) en cuatro carriles (Code, Instruction, Math, ReadingComp), con `closed_think_rate` de 0,385. Es decir, el modelo no es funcional para tareas de generacion real y debe tratarse como un artefacto experimental de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `minimind_v2` (codigo personalizado, `custom_code`) |
| Parametros totales | 1.076.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | No disponibles (datos de entrenamiento en ingles: FineMath, The Stack Smol, Textbooks, SmolTalk) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `minimind_v2` (transformer decoder-only de escala minima) con dos modificaciones identificadas en el nombre: `F-43 Short-Conv`, que introduce convolucion de ventana corta en el bloque de atencion, y `F-46 Intra-Doc Masking`, una estrategia de enmascarado dentro del documento. El entrenamiento parte de inicializacion aleatoria y consume 26,19 millones de tokens de 13 fuentes curadas, con un presupuesto de 25 tokens por parametro (TPP). El pipeline es: preentrenamiento desde cero, una epoca de SFT y cinco rondas de RL con curriculum unificado (`DEC-028` + `DEC-029`), empleando DAPO como algoritmo de optimizacion por preferencias.

La innovacion principal no es arquitectonica sino de procedimiento: el autor documenta un esquema de RL por rondas con curriculum que combina datos de matematicas, codigo, instrucciones y comprension lectora. El modelo usa etiquetas think (segun refleja la metrica `closed_think_rate`), aunque no se detalla el formato exacto de esas etiquetas en la informacion disponible. No se especifican detalles sobre la composicion exacta de cada fuente, la longitud de secuencia de entrenamiento ni hiperparametros de RL.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con etiquetas think: el modelo puede emitir bloques de razonamiento, aunque la tasa de cierre correcto es baja (`closed_think_rate=0,385`).
- Entrenamiento orientado a cuatro dominios: codigo, instrucciones, matematicas y comprension lectora, si bien el rendimiento medido en todos ellos es nulo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los datos de entrenamiento son en ingles.
- Capacidades especiales (vision, audio, modo thinking): solo modo thinking por etiquetas think; sin vision ni audio.

## Casos de uso

- Investigacion sobre RL con curriculum: el modelo sirve como banco de pruebas de bajo coste para validar pipelines DAPO y esquemas de recompensa antes de escalar a modelos mayores, gracias a sus 1,08 M de parametros y entrenamiento reproducible en una sola GPU.
- Estudio de tecnicas de enmascarado: `F-46 Intra-Doc Masking` y `F-43 Short-Conv` pueden ablacionarse sobre este checkpoint para medir su efecto en tareas de comprension lectora, aunque el resultado publicado sea 0/50.
- Docencia y formacion: permite ilustrar de extremo a extremo el ciclo preentrenamiento -> SFT -> RL con un modelo que cabe en memoria de cualquier GPU consumer.
- Experimentos de decodificacion y evaluacion: util para probar harness de evaluacion (el autor usa un backend Rust con `rp=1.0`, `seed=42`) y metricas como `MacroF1` o `closed_think_rate` sobre un modelo controlado.
- Pruebas de infraestructura de serving: al ser un modelo de 1 M de parametros, sirve para validar integraciones con `transformers`, carga de `custom_code` y pipelines de generacion antes de desplegar modelos reales.
- Analisis de fallos en modelos pequenos: el 0/200 en holdout lo convierte en un caso de estudio sobre colapso de recompensa y sobreajuste a formatos de etiquetas think en RL.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion real: la tasa de acierto medida es 0,00 %.

## Benchmarks y rendimiento

Evaluacion de holdout publicada por el autor (`id_holdout_four_lane_512_20261205.jsonl`, backend Rust, `rp=1.0`, `seed=42`, N=200):

| Tarea | Aciertos | Tasa |
|---|---|---|
| Code | 0/50 | 0,0 % |
| Instruction | 0/50 | 0,0 % |
| Math | 0/50 | 0,0 % |
| ReadingComp | 0/50 | 0,0 % |
| Total | 0/200 | 0,00 % |

Metricas adicionales: `MacroF1=0,0`, `closed_think_rate=0,385`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,08 M de parametros ocupan ~4,3 MB en pesos; el grueso del consumo es el runtime de PyTorch y el contexto).
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `custom_code`); no hay versiones GGUF publicadas, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan verificados para esta arquitectura personalizada.
- Latencia y throughput: no disponibles; por el tamano, la latencia estara dominada por el overhead del framework y no por el calculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind-3 1m-v5-unified-rl-r5 | 1,08 M | No disponible | 0/200 en holdout propio | No disponible | Hugging Face (0 descargas) |
| MiniMind-2 (proyecto base) | ~26 M (version tipica del proyecto) | No disponible | No disponible | No disponible | Repositorio del proyecto MiniMind |
| GPT-2 small | 124 M | 1.024 tokens | Benchmarks publicos estandar | MIT (segun publicacion original) | Hugging Face |
| SmolLM2-135M | 135 M | 2.048 tokens | Benchmarks publicos (MMLU, HellaSwag) | Apache 2.0 | Hugging Face |

La comparativa es orientativa: no hay datos publicados de MiniMind-3 frente a estos modelos en la misma evaluacion, y el modelo aqui descrito es dos ordenes de magnitud menor que GPT-2 small o SmolLM2-135M. Para modelos comparables de ~1 M de parametros no se dispone de referencias publicas.

## Limitaciones y advertencias

- Rendimiento nulo en la evaluacion publicada: 0/200 aciertos en las cuatro tareas del holdout. No debe usarse en produccion.
- Sesgos conocidos: no documentados; el entrenamiento con 26,19 M de tokens en ingles implica sesgo idiomatico y de dominio.
- Riesgo de alucinacion: alto por la escala del modelo y por el colapso de recompensa sugerido por `closed_think_rate=0,385` (mas de la mitad de las respuestas no cierran las etiquetas think).
- Limitaciones de contexto e idioma: longitud de contexto no disponible; idiomas soportados no disponibles, con datos de entrenamiento en ingles.
- Restricciones de licencia: la licencia no esta declarada en el Hub, por lo que no se puede asumir uso comercial permitido.
- Caveat de produccion: requiere `trust_remote_code=True` por el `custom_code` de `minimind_v2`, lo que implica ejecutar codigo del autor; auditar antes de cargar.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o son de tamano despreciable; verificar la integridad del checkpoint antes de usarlo.
- La fecha de creacion indicada (2026-12-16) es posterior a la fecha actual; tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-1m-v5-unified-rl-r5
- Run de MLflow citado (identificador `e7c44c2a5b734eaeb64bcd6d25d53d77`, git `06bc618`): no se proporciona URL.
- Repositorio del proyecto MiniMind: no disponible en la informacion proporcionada.
- Paper o blog tecnico: no disponible en la informacion proporcionada.
