# elrashid/sae-gemma-4-e4b-it-topk-l21

## Resumen

`elrashid/sae-gemma-4-e4b-it-topk-l21` es un sparse autoencoder (SAE) de tipo TopK entrenado sobre la capa 21 del modelo `google/gemma-4-E4B-it`, publicado por el usuario `elrashid` en Hugging Face. No es un modelo generativo: es una herramienta de interpretabilidad mecanicista que descompone las activaciones internas del modelo base en un conjunto disperso de características interpretables.

El artefacto se enmarca en el campo de la interpretabilidad y la seguridad en IA: permite analizar qué representaciones internas activa Gemma 4 E4B cuando procesa texto, identificar rasgos monosemánticos y auditar comportamientos del modelo base. El repositorio ocupa 0,8 GB y se distribuye en formato PyTorch con acceso restringido (gated) bajo un acuerdo de uso para investigación.

Su relevancia radica en que los SAE TopK son una de las técnicas más utilizadas para extraer características interpretables de transformers modernos, y este artefacto concreto está asociado a un modelo base reciente (Gemma 4 E4B) y a una capa específica (capa 21), lo que lo hace útil para estudios de mecanística sobre ese checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (TopK SAE) sobre activaciones de la capa 21 de `google/gemma-4-E4B-it` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base, no del SAE) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | research-use-access-agreement (acceso restringido, gated) |
| Formato de pesos | PyTorch (repositorio de 0,8 GB) |

## Arquitectura y entrenamiento

Se trata de un sparse autoencoder con activación TopK, una variante de SAE en la que se fuerza la dispersión manteniendo únicamente las K activaciones más altas por token. El SAE se entrena para reconstruir las activaciones de la capa 21 del modelo base `google/gemma-4-E4B-it`, de modo que el diccionario aprendido capture características interpretables de esa capa.

El dataset declarado en las etiquetas del repositorio es `monology/pile-uncopyrighted`, un corpus de texto de dominio general sin material con copyright. No se dispone de información sobre el número de tokens de entrenamiento, la dimensión del diccionario, el valor de K, la función de pérdida exacta ni si se aplicaron técnicas auxiliares (dead feature resampling, normalización, etc.). Tampoco se detalla si el entrenamiento se realizó sobre activaciones residuales, MLP o attention, ni el número de pasos.

## Capacidades

- Extracción de características interpretables de las activaciones de la capa 21 de Gemma 4 E4B.
- Análisis de representaciones internas del modelo base para estudios de interpretabilidad mecanicista.
- Soporte para auditoría de comportamientos y detección de rasgos asociados a conceptos concretos.
- No genera texto ni realiza tareas de NLP por sí mismo: es un componente de análisis.
- No dispone de tool calling, capacidades de agente ni soporte multilingüe propio.
- No incluye modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Auditoría de seguridad de Gemma 4 E4B: usar el SAE para inspeccionar qué características se activan ante prompts sensibles y detectar representaciones asociadas a contenido dañino antes de desplegar el modelo base.
- Investigación en interpretabilidad mecanicista: analizar la estructura del diccionario aprendido en la capa 21 para estudiar cómo Gemma 4 E4B organiza conceptos en su representación interna.
- Detección de características "dead" o redundantes: evaluar la utilizad del diccionario y comparar con SAE entrenados en otras capas del mismo modelo.
- Estudio de monosemanticidad: medir cuántas características del diccionario responden a conceptos únicos y cuantificar la superposición entre ellas.
- Análisis comparativo entre checkpoints: contrastar las características extraídas de la capa 21 de Gemma 4 E4B con las de otras variantes o versiones del modelo base.
- Base para técnicas de steering o edición de activaciones: las direcciones aprendidas por el SAE pueden emplearse como punto de partida para intervenir sobre el comportamiento del modelo en investigación controlada.
- Reproducción de experimentos de interpretabilidad: al estar asociado a un DOI (`10.57967/hf/9446`), sirve como artefacto reproducible en publicaciones o estudios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un SAE y no de un modelo generativo, las métricas habituales (MMLU, HumanEval, GSM8K) no aplican; las métricas relevantes serían reconstrucción (MSE), fracción de características muertas, L0/L1 de activación y métricas de interpretabilidad, ninguna de las cuales está reportada en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,8 GB en disco, por lo que la carga del SAE en memoria es manejable en GPU consumer, pero el coste real depende de ejecutar el modelo base Gemma 4 E4B para obtener las activaciones.
- GPU recomendadas: no disponible. Para ejecutar el modelo base y extraer activaciones se requiere hardware capaz de mover Gemma 4 E4B; para solo cargar el SAE, una GPU consumer con suficiente VRAM para los pesos del SAE es suficiente.
- Cabe en GPU consumer: sí para el SAE en sí (0,8 GB de pesos); el modelo base determina el requisito real.
- Opciones de despliegue: no disponible. Al ser un artefacto PyTorch, se carga con `torch.load`/`safetensors` según el formato exacto del repo; no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capa / base | Licencia | Disponibilidad |
|---|---|---|---|---|
| `elrashid/sae-gemma-4-e4b-it-topk-l21` | TopK SAE | Capa 21 de Gemma 4 E4B | research-use-access-agreement (gated) | Hugging Face, acceso restringido |
| SAE de Gemma 2 (p. ej. Gemma Scope) | SAE (JumpReLU/TopK) | Varias capas de Gemma 2 | Gemma Terms of Use | Hugging Face, acceso público |
| SAE de Llama 3 (comunidad) | SAE | Varias capas de Llama 3 | Según autor | Hugging Face |
| SAE de Pythia (comunidad) | SAE | Varias capas de Pythia | Apache 2.0 / MIT según autor | Hugging Face |

No se dispone de datos comparativos de rendimiento (reconstrucción, L0, características muertas) entre este SAE y alternativas, por lo que la comparación se limita a aspectos de disponibilidad, licencia y modelo base.

## Limitaciones y advertencias

- Licencia `research-use-access-agreement` con acceso restringido (gated): el uso comercial no está permitido sin autorización expresa y requiere aceptar condiciones en Hugging Face.
- Al ser un SAE, no es un modelo utilizable para generación, razonamiento ni tareas de NLP; su uso está limitado a análisis e interpretabilidad.
- No se han publicado métricas de calidad del diccionario (reconstrucción, características muertas, monosemanticidad), por lo que no es posible evaluar su fidelidad sin reproducir el entrenamiento.
- El SAE está entrenado sobre una capa concreta (capa 21) de un modelo base concreto (`google/gemma-4-e4b-it`); no es transferible a otras capas, otros checkpoints ni otros modelos.
- El dataset de entrenamiento declarado (`monology/pile-uncopyrighted`) puede introducir sesgos propios del corpus; no se documenta ningún análisis de sesgo.
- No se especifican hiperparámetros (K, dimensión del diccionario, learning rate, número de pasos), lo que dificulta la reproducibilidad.
- El modelo base Gemma 4 E4B tiene su propia licencia y condiciones de uso que deben respetarse al utilizar este SAE.
- Riesgo de alucinación no aplica directamente al SAE, pero sí al modelo base sobre el que se extraen las activaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-gemma-4-e4b-it-topk-l21
- DOI: https://doi.org/10.57967/hf/9446
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset declarado: https://huggingface.co/datasets/monology/pile-uncopyrighted
