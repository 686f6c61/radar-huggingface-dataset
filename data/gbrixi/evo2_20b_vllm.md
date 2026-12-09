# gbrixi/evo2_20b_vllm

## Resumen

Evo 2 20B es un modelo de lenguaje de ADN desarrollado por el Arc Institute, entrenado de forma autorregresiva sobre billones de tokens de secuencias genomicas. Este repositorio concreto, publicado por el usuario gbrixi, no es un modelo nuevo sino una conversion del checkpoint oficial `arcinstitute/evo2_20b` al formato safetensors para poder ejecutarse sobre el backend vLLM de la libreria Evo 2. Resuelve el problema de servir el modelo con un motor de inferencia de alto rendimiento en lugar de las implementaciones especificas del proyecto original.

La arquitectura no es un transformer clasico: emplea StripedHyena 2, un modelo hibrido con capas convolucionales de largo alcance y atencion, distribuido en 50 capas y con 19.746.037.802 parametros totales (aproximadamente 20B). La caracteristica mas destacable es su ventana de contexto de 1 millon de tokens, que permite procesar fragmentos de ADN de hasta un millon de bases en una sola pasada.

Es relevante ahora porque demuestra la viabilidad de desplegar modelos genomicos de gran escala sobre infraestructura de inferencia estandar (vLLM), con soporte para pesos FP8 en GPUs modernas y decodificacion especulativa mediante un cabezal EAGLE-3 opcional, lo que reduce la barrera de entrada para laboratorios que quieran integrar analisis de ADN en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StripedHyena 2 (hibrida, 50 capas) |
| Parametros totales | 19.746.037.802 (aproximadamente 20B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | pesos FP8 en GPUs con tensor cores FP8 (H100, H200, L4); forma sin FP8 generada desde `surgery/` en otras GPUs como A100 |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en StripedHyena 2, una arquitectura hibrida que combina operadores convolucionales de estado (heredados de la familia Hyena) con mecanismos de atencion, organizada en 50 capas. Frente a un transformer denso, este diseno busca manejar secuencias extremadamente largas con un coste computacional y de memoria mas contenido, lo que explica que pueda operar con 1 millon de tokens de contexto. El checkpoint fue entrenado de forma autorregresiva sobre billones de tokens de ADN, usando el dataset `arcinstitute/opengenome2`.

La informacion disponible no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO (poco probables en un modelo de secuencias genomicas). La innovacion tecnica documentada en este repositorio es la conversion a vLLM con pesos FP8 y la inclusion de un cabezal de decodificacion especulativa EAGLE-3 (v2) en la carpeta `draft/`, que acelera la generacion manteniendo la misma distribucion de salida.

## Capacidades

- Modelado de secuencias de ADN: generacion y puntuacion de secuencias genomicas token a token.
- Contexto ultralargo: procesamiento de hasta 1 millon de bases en una sola ventana, adecuado para regiones genomicas extensas.
- Inferencia de alto rendimiento: integracion con vLLM y pesos FP8 en GPUs compatibles.
- Decodificacion especulativa opcional: cabezal EAGLE-3 que acelera la generacion en lotes pequenos (2,5x a batch 1, 1,7x a batch 8, 1,5x a batch 32 en H100 con prompts de 1 kb y 1k tokens generados).
- Ejecucion en GPUs sin tensor cores FP8: se construye una forma sin FP8 a partir de `surgery/` en GPUs como la A100.
- No soporta, segun la informacion disponible, tool calling, function calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Anotacion funcional de genomas: el modelo puede puntuar la probabilidad de regiones candidatas en secuencias de hasta 1 millon de bases, lo que permite priorizar elementos regulatorios o variantes en estudios de genomica comparativa.
- Prediccion de efectos de variantes: evaluando la verosimilitud de una secuencia con y sin una mutacion concreta, se puede estimar el impacto de variantes en regiones codificantes y no codificantes.
- Diseno de secuencias sinteticas: generacion autorregresiva de fragmentos de ADN con propiedades deseadas, util en biologia sintetica y diseno de constructos.
- Analisis de genomas virales: el ecosistema incluye una variante afinada en genomas de Microviridae, y el modelo base puede emplearse para explorar regiones genomicas virales extensas.
- Investigacion en evolucion molecular: el contexto largo permite alinear y modelar regiones homologas de gran tamano entre especies en una sola pasada.
- Despliegue en pipelines de bioinformatica: gracias a la integracion con vLLM y a los pesos FP8, el modelo puede servirse como endpoint de inferencia junto a herramientas existentes de analisis genomico en clusters con H100 o H200.
- Aceleracion de experimentos a gran escala: la decodificacion especulativa reduce el tiempo de generacion en lotes pequenos, util para barridos de secuencias en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 20B parametros, en FP16 se requieren del orden de 40 GB solo para pesos; en FP8, aproximadamente 20 GB para pesos, mas cache KV para contextos largos. Con 1 millon de tokens de contexto la memoria de cache puede crecer de forma significativa; no se dispone de cifras exactas.
- GPUs recomendadas: H100, H200 y L4 usan directamente los pesos FP8; en A100 y otras GPUs sin tensor cores FP8 se construye una forma sin FP8 desde `surgery/`.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo en la informacion disponible; el tamano del modelo y el contexto de 1M tokens hacen poco probable un despliegue comodo en tarjetas consumer.
- Opciones de despliegue: backend vLLM de la libreria Evo 2 (`Evo2('evo2_20b', backend='vllm')`); para el backend Vortex debe usarse el checkpoint original `arcinstitute/evo2_20b`.
- Latencia y throughput: se documenta una aceleracion con decodificacion especulativa de 2,5x a batch 1, 1,7x a batch 8 y 1,5x a batch 32 en H100 con prompts de 1 kb y 1k tokens generados; no se ofrecen cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gbrixi/evo2_20b_vllm (este) | 20B | 1.000.000 | StripedHyena 2, 50 capas | Apache 2.0 | Hugging Face |
| arcinstitute/evo2_20b | 20B | 1.000.000 | StripedHyena 2, 50 capas | Apache 2.0 | Hugging Face (checkpoint original, backend Vortex) |
| gbrixi/evo2_7b_vllm | 7B | 1.000.000 | StripedHyena 2, 32 capas | Apache 2.0 | Hugging Face |
| gbrixi/evo2_1b_base_vllm | 1B | 8.192 | StripedHyena 2, 25 capas | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a otros modelos genomicos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ADN: no es un modelo de lenguaje natural y no debe emplearse para tareas de texto, codigo o conversacion.
- Riesgo de alucinacion biologica: como modelo generativo, puede producir secuencias plausibles pero no validas biologicamente; cualquier resultado debe verificarse experimentalmente.
- Sesgos de dataset: entrenado sobre OpenGenome2; la cobertura taxonomica y la representatividad del dataset condicionan sus predicciones, aunque la composicion exacta no se detalla.
- Contexto muy largo y coste de memoria: la ventana de 1M tokens implica un consumo de cache KV elevado que puede limitar el tamano de lote en GPUs de menor capacidad.
- Dependencia de la libreria Evo 2: el uso correcto requiere la API `evo2` y, para decodificacion especulativa, `evo2_flash` 0.1.2 o superior.
- La decodificacion especulativa es opt-in y resulta mas lenta que la decodificacion simple cuando el lote ya no cabe en la cache KV.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la validez cientifica de las salidas.
- Repositorio de terceros: es una conversion no oficial del checkpoint original; para maxima trazabilidad conviene contrastar con `arcinstitute/evo2_20b`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gbrixi/evo2_20b_vllm
- Modelo base original: https://huggingface.co/arcinstitute/evo2_20b
- Repositorio GitHub de Evo 2: https://github.com/ArcInstitute/evo2
- Paper (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.02.18.638918
- Libreria evo2_flash: https://github.com/evo-design/evo2_flash
- Dataset OpenGenome2: https://huggingface.co/datasets/arcinstitute/opengenome2
- Checkpoint evo2_7b vLLM: https://huggingface.co/gbrixi/evo2_7b_vllm
- Checkpoint evo2_7b_base vLLM: https://huggingface.co/gbrixi/evo2_7b_base_vllm
- Checkpoint evo2_1b_base vLLM: https://huggingface.co/gbrixi/evo2_1b_base_vllm
- Checkpoint evo2_7b_262k vLLM: https://huggingface.co/gbrixi/evo2_7b_262k_vllm
- Checkpoint evo2_7b_microviridae vLLM: https://huggingface.co/gbrixi/evo2_7b_microviridae_vllm
