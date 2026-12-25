# HarshAsrani/atlas-qwen-judge

## Resumen

Atlas qwen judge es un conjunto de adaptadores LoRA publicados por el desarrollador HarshAsrani sobre el modelo base Qwen/Qwen3.5-2B, orientados a la tarea de emparejamiento de nombres (name matching) en el marco del proyecto Atlas. El repositorio contiene dos adaptadores entrenados con PEFT: `judge_sft` (una época) y `judge_sft_3epoch_seed0` (tres épocas), y no incluye los pesos del modelo base, que deben descargarse por separado.

El adaptador funciona como un juez discriminativo: puntúa pares de nombres calculando el margen entre los logits del primer token para `Yes` y `No`, no como una probabilidad calibrada de coincidencia. En un panel de test independiente de 2.947 casos negativos, los pipelines completos con lista corta de candidatos alcanzaron un 86,5 % y un 86,3 % de recall bajo ataque con un 1 % de FPR, con una diferencia emparejada de −0,1 puntos (intervalo del 95 %: −2,2 a +2,2).

Su relevancia es acotada pero concreta: demuestra cómo adaptar un modelo multilingüe de 2B parámetros con LoRA de rango bajo (rank 8) para una tarea de verificación de identidad en resolución de entidades, con un coste de entrenamiento mínimo (5.000 pares etiquetados de 2.500 entidades). El autor advierte explícitamente de que no es un verificador de identidad autónomo ni un sistema de cumplimiento normativo, y que su uso en producción queda limitado a modo sombra porque el router propuesto no superó la puerta de repetición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B; rank 8, alpha 16, dropout 0,05 |
| Parametros totales | No disponible para los adaptadores; el modelo base Qwen3.5-2B tiene 2B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe (etiqueta general; sin lista detallada) |
| Licencia | Apache-2.0 (adaptadores y modelo base) |
| Formato de pesos | Safetensors (adaptadores LoRA PEFT; los pesos del base deben descargarse aparte) |

## Arquitectura y entrenamiento

Los adaptadores se construyen mediante PEFT/LoRA sobre Qwen/Qwen3.5-2B, con rango 8, alpha 16 y dropout 0,05. El entrenamiento usó 5.000 pares etiquetados balanceados (label-only) extraídos de 2.500 entidades, semilla 0, batch efectivo 8 y learning rate 2e-4. Existen dos variantes: una época (`judge_sft`) y tres épocas (`judge_sft_3epoch_seed0`). La puntuación se obtiene como el margen entre el logit de `Yes` y el de `No` en el primer token sobre las cinco mejores candidatas según el criterio D-028 del proyecto Atlas; se trata de un margen de decisión, no de una probabilidad calibrada.

El scoring suplementario usó la revisión del base y del tokenizador `15852e8c16360a2fea060d615a32b45270f8a8fc`; la revisión exacta del base empleada en el entrenamiento original figura como no verificada. El pipeline completo (prompt, tokenizador, scoring de primer token y lista corta) lo aporta el código de inferencia de Atlas, no el propio repositorio. El endpoint propuesto emplea D-028 para decisiones activas y Qwen solo en modo sombra, ya que el router propuesto no pasó la puerta de repetición.

## Capacidades

- Clasificación binaria de pares de nombres mediante el margen `Yes` menos `No` sobre el primer token.
- Reordenación y filtrado de una lista corta de candidatos (top-5 según D-028) para resolución de entidades.
- Funcionamiento multilingüe heredado del modelo base Qwen3.5-2B.
- Soporte de evaluación en modo sombra para comparación frente a un sistema de decisión existente.
- No es un verificador de identidad autónomo ni un sistema de cumplimiento normativo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Deduplicación de registros de clientes: el adaptador puntúa pares de nombres candidatos generados por un bloqueo previo (blocking) y ayuda a decidir si dos fichas corresponden a la misma entidad.
- Resolución de entidades en bases de datos maestras: dado un nombre entrante, se genera una lista corta de candidatas y el adaptador reordena y filtra las cinco mejores.
- Enriquecimiento de datos de terceros: comparación de nombres entre un CRM y un dataset externo para consolidar registros antes de un ETL.
- Evaluación en modo sombra de un sistema de identidad existente: el adaptador se ejecuta en paralelo a D-028 para medir desacuerdos sin afectar a las decisiones activas.
- Investigación en emparejamiento de nombres multilingüe: sirve como línea base LoRA reproducible (semilla 0, hyperparámetros publicados) para comparar variantes de entrenamiento.
- Prototipado de pipelines de coincidencia de nombres con coste reducido: al ser un adaptador de 2B parámetros con rank 8, puede ejecutarse en GPUs modestas durante fases de desarrollo.
- Auditoría de calidad de listas cortas: el margen `Yes`/`No` permite ordenar candidatas y revisar manualmente los casos límite antes de aplicar una regla de decisión.

## Benchmarks y rendimiento

| Metrica | judge_sft (1 epoca) | judge_sft_3epoch_seed0 (3 epocas) |
|---|---|---|
| Recall bajo ataque a 1 % FPR (panel corregido de 2.947 negativos) | 86,5 % | 86,3 % |
| Diferencia emparejada | -0,1 puntos (IC 95 %: -2,2 a +2,2) | — |

No se ha publicado un control zero-shot de Qwen sobre la misma lista corta en el test retenido. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 2B parámetros, la inferencia depende del consumo del base más el del adaptador (tamaño del repo: 0,1 GB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada, aunque un base de 2B parámetros es habitualmente ejecutable en GPUs de consumo; el autor no lo documenta.
- Opciones de despliegue: el repositorio requiere descargar el código de inferencia de Atlas y cargar el subdirectorio del adaptador con el base fijado y PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de emparejamiento de nombres ni referencias a adaptadores equivalentes sobre Qwen3.5-2B.

## Limitaciones y advertencias

- El autor indica que el adaptador no es un verificador de identidad autónomo ni un sistema de cumplimiento normativo.
- La puntuación es un margen de logits (`Yes` menos `No`), no una probabilidad calibrada de coincidencia.
- El repositorio raíz no es un modelo autónomo: requiere el código de inferencia de Atlas para el prompt, el tokenizador, el scoring de primer token y la lista corta.
- La revisión del modelo base usada en el entrenamiento original no está verificada.
- El test retenido no incluye un control zero-shot de Qwen sobre la misma lista corta, por lo que no se puede atribuir la mejora completa al adaptador.
- El router propuesto falló la puerta de repetición, y el endpoint usa D-028 para decisiones activas con Qwen solo en modo sombra.
- No se documentan sesgos conocidos, riesgos de alucinación ni límites de contexto o idioma más allá de la etiqueta genérica "multilingual".
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B debe descargarse por separado y cumple su propia licencia Apache-2.0.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción o mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HarshAsrani/atlas-qwen-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- White paper de Atlas: https://github.com/HarshAsrani/Atlas/blob/main/WHITE_PAPER.md
- Repositorio Atlas: https://github.com/HarshAsrani/Atlas
