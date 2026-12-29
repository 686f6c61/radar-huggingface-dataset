# BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre una versión podada del modelo Dream-v0-Base-7B, un modelo de difusión para generación de texto desarrollado originalmente por Dream-org. El adaptador ha sido entrenado por BashCache sobre WikiText-2 y C4, y debe aplicarse obligatoriamente sobre el checkpoint base podado `BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic`, no sobre el modelo Dream original.

La relevancia técnica reside en dos elementos: por un lado, el checkpoint base aplica poda estructurada al 30 % de los pesos de atención y MLP mediante puntuaciones K-FAC ponderadas por SNR, con calibración en WikiText-2; por otro, el adaptador LoRA (r=8, alpha=32, dropout 0,1) permite recuperar capacidad tras la poda con un coste de almacenamiento reducido. Es un artefacto de investigación experimental, sin licencia declarada, sin métricas públicas de rendimiento y sin uso en producción documentado.

Al tratarse de un repositorio recién creado (29 de diciembre de 2026), con 0 descargas y 0 likes, la información disponible es escasa y proviene únicamente de los metadatos y de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Dream-v0-Base-7B (modelo de difusión de texto) con poda estructurada del 30 % en atención y MLP |
| Parámetros totales | No disponible (modelo base de 7B; el adaptador LoRA añade un número reducido de parámetros entrenables no especificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería PEFT) |
| Rank / alpha LoRA | r = 8, alpha = 32, dropout = 0,1 |
| Checkpoint base requerido | BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Dream-v0-Base-7B, un modelo generativo de texto basado en difusión (no autorregresivo). El adaptador LoRA se entrena sobre un checkpoint que ha sido podado con puntuaciones K-FAC ponderadas por SNR, con WikiText-2 como conjunto de calibración y una tasa de poda objetivo del 30 % sobre los pesos de atención y MLP. La poda se aplica de forma granular: las filas de q/k/v y las columnas de o se puntúan individualmente, mientras que el score de cada canal MLP se calcula como la media armónica de las puntuaciones de las proyecciones gate, up y down.

Un detalle técnico crítico es que las MLP podadas resultan en anchos intermedios por capa (`intermediate_sizes` en `config.json`) que el código estándar de Dream no sabe cargar; es necesario aplicar los parches de compatibilidad `dream_compat_patches` (definidos en `utils/dream_utils.py` del código de poda) antes de instanciar el modelo. Los datos de entrenamiento del adaptador son WikiText-2 y C4. No se documenta si hubo RLHF, DPO ni ninguna otra etapa de alineamiento, ni se indica el número de tokens de entrenamiento.

## Capacidades

- Generación de texto no autorregresiva mediante un proceso de difusión sobre tokens, heredada del modelo Dream-v0-Base-7B.
- Fine-tuning eficiente con LoRA (r=8) sobre un checkpoint podado al 30 %, lo que permite adaptar el modelo con menor huella de memoria que un ajuste completo.
- Recuperación parcial de capacidad tras la poda estructurada, gracias al entrenamiento del adaptador sobre WikiText-2 y C4.
- Compatibilidad con el ecosistema PEFT y los formatos safetensors.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en poda y compresión de modelos de difusión de texto: este repositorio sirve como material de referencia para comparar el impacto de la poda K-FAC ponderada por SNR al 30 % frente al modelo Dream-v0-Base-7B sin podar, aplicando el adaptador para medir la recuperación de calidad.
- Reproducción de experimentos reproducibles sobre WikiText-2 y C4: el adaptador está entrenado específicamente en ambos conjuntos, por lo que es adecuado para estudiar el efecto de la poda en las métricas de perplejidad de esos corpus.
- Evaluación de LoRA sobre arquitecturas no autorregresivas: permite investigar cómo se comportan los adaptadores de bajo rango en modelos generativos por difusión, un caso menos explorado que el LoRA sobre transformers autorregresivos.
- Validación de parches de compatibilidad para capas podadas: el requisito de aplicar `dream_compat_patches` para cargar `intermediate_sizes` lo convierte en un banco de pruebas para técnicas de carga de modelos heterogéneos en runtimes de difusión.
- Investigación sobre calibración y señal-ruido en poda: el nombre del checkpoint base indica una selección de pesos guiada por SNR, por lo que este par (base podado + adaptador) resulta útil para estudiar la relación entre poda y recuperación posterior.
- Evaluación comparativa de esquemas de poda (K-FAC frente a alternativas como SVD o magnitud): al estar el adaptador entrenado tras una poda concreta, sirve como línea base experimental frente a otros métodos de poda con el mismo objetivo.
- Reproducción educativa de flujos PEFT: para mostrar cómo se publica y se carga un adaptador LoRA que depende de un checkpoint base específico, incluyendo las limitaciones de compatibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base es un Dream-v0-Base-7B, por lo que la inferencia en precisión completa (BF16) requiere aproximadamente 14 GB de VRAM solo para los pesos del modelo, a lo que se suman activaciones y caché. Con cuantización de 8 bits el requisito baja a unos 7–8 GB, y en 4 bits a unos 4–5 GB; estas cifras son estimaciones genéricas para un modelo de 7B y no están confirmadas por el autor.
- El checkpoint está podado al 30 %, por lo que el consumo real será algo inferior al de un 7B completo, pero el porcentaje exacto de ahorro no se especifica.
- GPU recomendadas para investigación: A100 (40/80 GB) o H100 para experimentos con batch grande; RTX 4090 (24 GB) para inferencia de una sola secuencia en BF16; GPUs de 8–12 GB (RTX 3060/4070) solo con cuantización.
- El adaptador LoRA en sí es pequeño y, según el tamaño del repo (1,2 GB), ocuparía una fracción reducida del checkpoint; se carga encima del modelo base.
- Opciones de despliegue: no hay documentación específica. Al ser PEFT sobre Dream, en la práctica se carga con las utilidades de Dream y los parches de compatibilidad mencionados, no con vLLM ni llama.cpp (la arquitectura de difusión no es compatible con estos runners).
- Latencia y throughput estimados: no disponibles. En modelos de difusión de texto la latencia depende del número de pasos de difusión, parámetro que no se documenta aquí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters (este) | Adaptador LoRA r=8 sobre Dream-v0-Base-7B podado al 30 % | No disponible | No disponible | Repositorio público, 0 descargas | Requiere checkpoint base específico y parches de compatibilidad |
| Dream-org/Dream-v0-Base-7B | 7B | No disponible | No disponible | Modelo original de referencia | Sin poda ni adaptador |
| BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic | 7B podado al 30 % | No disponible | No disponible | Checkpoint base requerido | Mismo autor, sin adaptador LoRA |

No hay datos de rendimiento para comparar los tres modelos; la comparativa es estructural, no de calidad.

## Limitaciones y advertencias

- Licencia no declarada: no es posible asumir permiso para uso comercial; el reproductor debería consultar al autor antes de cualquier uso fuera de investigación.
- Requisito de compatibilidad estricto: el modelo no carga con el código estándar de Dream; hay que aplicar `dream_compat_patches` (en `utils/dream_utils.py` del código de poda) para que `intermediate_sizes` del `config.json` se interprete correctamente.
- Dependencia de un checkpoint base de terceros concreto: el adaptador solo funciona sobre `BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic`, no sobre Dream-v0-Base-7B sin podar.
- Sin benchmarks ni evaluación de calidad publicados: no hay evidencia de que el adaptador recupere la pérdida causada por la poda del 30 %.
- Sin idiomas documentados: no se puede garantizar el rendimiento multilingüe.
- Sesgos conocidos: no documentados; al entrenarse solo con WikiText-2 y C4 se esperan sesgos propios de esos corpus (texto enciclopédico inglés y web scraped en C4).
- Riesgo de alucinación: inherente a modelos generativos de texto; no se documenta ninguna mitigación.
- Al ser un artefacto experimental con 0 descargas y 0 likes, no hay validación comunitaria ni garantías de mantenimiento.
- Arquitectura de difusión no soportada por ecosistemas de despliegue estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic-adapters
- Checkpoint base requerido: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpharmonic
- Modelo original Dream-v0-Base-7B: https://huggingface.co/Dream-org/Dream-v0-Base-7B (referenciado en la model card)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
