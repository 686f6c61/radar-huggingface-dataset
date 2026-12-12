# cminst/anytok-hardness-predictor-20k

## Resumen

`cminst/anytok-hardness-predictor-20k` es un artefacto de investigación publicado en Hugging Face por el usuario `cminst`, no un modelo de lenguaje generativo al uso. Se trata de una red neuronal auxiliar (una "hypernetwork" de entrada) entrenada conjuntamente con SmolLM2-1.7B para predecir la "dificultad" de transferencia entre tokenizadores, es decir, el gap de bits por byte (BPB) que se produce al transferir pesos de un modelo entrenado con un tokenizador canónico a otro tokenizador distinto. El repositorio incluye pesos del predictor, checkpoints de entrenamiento y el código fijado de la pipeline.

El problema que aborda es relevante para la comunidad de investigación en tokenización: reutilizar un modelo preentrenado con un tokenizador diferente requiere medir cuánto se degrada el rendimiento al remapear los embeddings. Este trabajo formula esa medición como una regresión online: la red comparte parámetros y predice el gap de BPB entre tokenizadores, actualizándose con cada paso de entrenamiento mediante error cuadrático. Cada cuarto paso se explora un tokenizador nuevo del pool completo (1.000 tokenizadores) y en los demás se elige el de mayor predicción, sin REINFORCE ni bonus de entropía.

El entrenamiento parte de SmolLM2-1.7B con una hypernetwork de entrada inicializada como identidad y se ejecuta durante 20.000 pasos sobre un corpus de 23 buckets, con 128 posiciones totales (incluyendo BOS), batch 128 y microbatch 32, usando una sola GPU H200 en el clúster Tillicum. El tamaño del repositorio (714,9 GB) indica que contiene múltiples checkpoints completos, no solo los pesos del predictor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hypernetwork de entrada acoplada a SmolLM2-1.7B (transformer); predictor de regresión online con red de ajustes compartida |
| Parametros totales | no disponible (el repo contiene SmolLM2-1.7B más la hypernetwork; el recuento exacto del predictor no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 posiciones totales incluyendo BOS (longitud de entrenamiento, no de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tags del repo) |

## Arquitectura y entrenamiento

La arquitectura combina SmolLM2-1.7B (transformer decoder-only de 1.700 millones de parámetros) con una hypernetwork de entrada inicializada como identidad, que transforma los embeddings de entrada para acomodar tokenizadores alternativos. Sobre esa base se entrena una red de ajustes compartida que predice el gap de BPB emparejado: en cada paso se mide el BPB transferido real (pre-actualización) menos el BPB canónico actual, y se realiza una única actualización por error cuadrático. La selección de tokenizador sigue una política de exploración de cobertura: cada cuarto paso se prueba el siguiente tokenizador de un ciclo barajado del pool completo (1.000 tokenizadores), y en los pasos restantes se elige el de mayor predicción.

El entrenamiento se ejecuta durante 20.000 pasos con batch 128 y microbatch 32, preservando los límites emparejados corregidos, las continuaciones variables y las 128 posiciones totales. Se reutilizan los objetivos originales de LM y hypernetwork, así como el schedule de learning rate original de 190k. Se guardan pesos cada 500 pasos, reinicios completos cada 2.000 pasos y checkpoints de parada grácil/finales; los hashes de payload se verifican antes de publicar el puntero de reinicio. Antes del entrenamiento completo se exige un preflight en GPU de tres actualizaciones ininterrumpidas frente a reanudadas. No se emplean REINFORCE ni bonus de entropía.

## Capacidades

- Predicción del gap de BPB entre tokenizadores emparejados (regresión online sobre la red de ajustes compartida).
- Transferencia de tokenizador: la hypernetwork de entrada permite remapear embeddings de SmolLM2-1.7B a tokenizadores alternativos del pool de 1.000.
- Exploración de cobertura: selección de tokenizadores no vistos cada cuarto paso para evitar sobreajuste a los más fáciles.
- Entrenamiento conjunto con objetivos LM + hypernetwork, preservando límites de token corregidos y continuaciones variables.
- Reanudación robusta: checkpoints periódicos con verificación de hashes y preflight de continuidad.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento: es un artefacto de investigación, no un asistente conversacional.

## Casos de uso

- Investigación en transferencia de tokenizadores: medir de forma barata el gap de BPB esperado antes de reentrenar un modelo con un tokenizador distinto, usando el predictor como estimador previo.
- Selección de tokenizador para un corpus nuevo: dado un pool de 1.000 tokenizadores, el predictor ordena candidatos por dificultad de transferencia estimada y reduce el coste de evaluar cada uno empíricamente.
- Estudio de curricula de tokenizadores: la política de exploración cada cuarto paso permite analizar qué tokenizadores aportan más señal al entrenamiento conjunto.
- Reproducción de experimentos: el repositorio incluye `metadata/plan.json` con procedencia, `source/` con código fijado y `checkpoints/` con pesos y reinicios, lo que facilita replicar el entrenamiento en una H200.
- Análisis de degradación por remapeo de embeddings: cuantificar cuánto BPB se pierde al reutilizar SmolLM2-1.7B con un tokenizador alternativo sin reentrenar desde cero.
- Auditoría de pipelines de entrenamiento distribuidas: los checkpoints con verificación de hashes y el preflight de reanudación sirven como referencia de buenas prácticas para runs largos en clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento validado en una sola GPU H200 (clúster Tillicum) con la implementación de memoria GPU validada.
- VRAM de inferencia: no disponible; depende de si se carga solo el predictor o SmolLM2-1.7B completo más la hypernetwork.
- El repositorio ocupa 714,9 GB, por lo que el almacenamiento necesario para clonar todos los checkpoints es elevado; para uso práctico conviene descargar solo el checkpoint final.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un artefacto de investigación, el uso esperado es mediante el código de `source/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anytok-hardness-predictor-20k | no disponible (base SmolLM2-1.7B) | 128 posiciones de entrenamiento | Predicción de gap BPB entre tokenizadores | no disponible | Hugging Face (repo de 714,9 GB) |
| SmolLM2-1.7B | 1.700 M | 8.192 tokens (modelo base) | Generación de texto | Apache 2.0 (modelo base) | Hugging Face |
| Alternativas de predicción de transferencia entre tokenizadores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos públicos directamente comparables en la tarea específica de predicción de dificultad de transferencia entre tokenizadores; la comparativa con SmolLM2-1.7B se incluye solo como modelo base del que parte el entrenamiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable para generación: es un artefacto de investigación con fines de medición y análisis.
- La licencia no está declarada en la información disponible; no se puede asumir uso comercial sin consultar al autor.
- El contexto de entrenamiento es de solo 128 posiciones, insuficiente para tareas de contexto largo.
- El predictor está entrenado sobre un pool concreto de 1.000 tokenizadores y un corpus de 23 buckets; su generalización a tokenizadores o dominios fuera de ese pool no está validada.
- El repositorio es muy grande (714,9 GB) y contiene múltiples checkpoints y reinicios; descargarlo completo puede no ser práctico.
- No hay datos publicados de benchmarks, sesgos, alucinación ni evaluación multilingüe.
- El endpoint de monitorización local citado en la model card (`http://100.84.104.59:1337/...`) es una dirección privada del entorno del autor y no es accesible públicamente.
- La fecha de creación indicada (2026-11-16) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cminst/anytok-hardness-predictor-20k
- Plan de procedencia: `metadata/plan.json` dentro del repositorio
- Código fijado: `source/` dentro del repositorio
- Checkpoints y reinicios: `checkpoints/` dentro del repositorio
