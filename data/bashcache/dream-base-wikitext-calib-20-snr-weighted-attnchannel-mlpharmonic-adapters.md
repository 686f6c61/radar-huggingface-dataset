# BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters

## Resumen

Este repositorio contiene adaptadores LoRA (r=8, alpha=32, dropout 0,1) para el modelo Dream-v0-Base-7B de Dream-org, obtenidos tras podar un 20% de los pesos de atención y MLP mediante puntuaciones K-FAC ponderadas por SNR (calibración en WikiText-2). El autor del repositorio es BashCache y la librería declarada es PEFT, con un tamaño de 1,2 GB en pesos safetensors.

Los adaptadores se han entrenado con fine-tuning sobre WikiText-2 y C4 y deben cargarse encima del modelo base podado `BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic`. El interés técnico está en la metodología de poda (puntuación individual de filas q/k/v y columnas o, y media armónica de gate/up/down para los canales MLP) y en que las MLP podadas tienen anchuras por capa (`intermediate_sizes` en `config.json`), lo que requiere parches de compatibilidad antes de usarse con el código estándar de Dream.

No se dispone de información sobre benchmarks, licencia, idiomas ni capacidades específicas más allá de las implicadas por el modelo base y el procedimiento de poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Dream-v0-Base-7B (modelo base: `BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic`) |
| Parametros totales | no disponible (el repo pesa 1,2 GB en safetensors; el modelo base es de 7B según nomenclatura) |
| Parametros activos | no disponible (no es MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT) |

Detalles del adaptador LoRA: rango r=8, alpha=32, dropout 0,1. Poda objetivo del 20% de los pesos de atención y MLP del modelo base.

## Arquitectura y entrenamiento

El repositorio se compone de adaptadores LoRA de bajo rango añadidos sobre el modelo Dream-v0-Base-7B (Dream-org), previamente podado con el método SNR-weighted K-FAC. La poda se aplica a atención y MLP con una tasa objetivo del 20%, calibrada sobre WikiText-2. Para las capas de atención se puntúan individualmente las filas q/k/v y las columnas o; para los canales MLP se usa la media armónica de las puntuaciones de gate/up/down.

Las MLP podadas presentan anchuras por capa (`intermediate_sizes` en `config.json`), que el código estándar de Dream no sabe cargar: es necesario aplicar primero `dream_compat_patches` (situado en `utils/dream_utils.py` del código de poda). El fine-tuning de los adaptadores se realizó sobre WikiText-2 y C4. No consta información sobre número de tokens de entrenamiento, composición exacta del dataset, ni sobre uso de RLHF o DPO.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- Por herencia del modelo base Dream-v0-Base-7B y del proceso de poda + fine-tuning sobre WikiText-2 y C4 se infiere orientación a modelado de lenguaje, pero no se declaran explícitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación sobre métodos de poda y adaptación: el repositorio sirve como artefacto reproducible de una receta de poda K-FAC ponderada por SNR combinada con LoRA, útil para comparar estas puntuaciones frente a otras métricas de importancia en Dream-v0-Base-7B.
- Evaluación de impacto de la poda en el 20% de pesos: permite medir pérdida de calidad sobre WikiText-2 y C4, dos datasets sobre los que se ha hecho el fine-tuning de los adaptadores.
- Estudios de fine-tuning eficiente en modelos podados: los adaptadores r=8 con alpha=32 y dropout 0,1 sobre un modelo base con MLPs de anchura variable son un caso concreto para investigar cómo responde el entrenamiento de adaptadores a la variación de anchura por capa.
- Pruebas de compatibilidad y parcheo del código de Dream: el repositorio requiere aplicar `dream_compat_patches` para cargar `intermediate_sizes`, lo que lo convierte en un banco de pruebas para desarrolladores del código de Dream-org.
- Reproducción de experimentos académicos de pruning: útil para validar resultados de un paper o de un trabajo comparativo sobre poda estructural de modelos transformer de 7B.
- Validación de pipelines PEFT: al ser un adaptador PEFT estándar con `base_model` declarado, puede usarse para probar la carga de adaptadores sobre modelos base modificados en herramientas que soporten PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; el modelo base es de 7B, pero no se ofrece esta cifra.
- GPU recomendadas: no disponible.
- Si cabe en GPU de consumo: no disponible (no hay datos sobre cuantización).
- Opciones de despliegue: PEFT (librería declarada), con modelo base `BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic`; requiere aplicar `dream_compat_patches` de `utils/dream_utils.py` antes de cargar el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables (ni otros adaptadores LoRA sobre Dream-v0-Base-7B ni variantes de poda del mismo).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio del modelo base y del autor.
- Idioma y cobertura: no disponibles; el fine-tuning se ha hecho sobre WikiText-2 y C4, ambos en inglés, por lo que se desconoce el soporte multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo base (no instruccional) y no consta tuneado con RLHF.
- Dependencia técnica: el modelo base podado requiere aplicar `dream_compat_patches` (en `utils/dream_utils.py` del código de poda) antes de cargarse con el código estándar de Dream, por la anchura variable de las MLP (`intermediate_sizes`).
- Compatibilidad: hay que cargar los adaptadores sobre el modelo base concreto `BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic`, no sobre Dream-v0-Base-7B sin podar.
- Estado del repo: cero descargas y cero likes, creado y actualizado en la misma fecha (2026-12-29), lo que indica que no hay validación comunitaria.
- No se han documentado capacidades ni benchmarks; el uso en producción no está respaldado por datos de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic-adapters
- Modelo base: https://huggingface.co/BashCache/dream-base-wikitext-calib-20-snr-weighted-attnchannel-mlpharmonic
- Modelo base original (Dream-org): https://huggingface.co/Dream-org/Dream-v0-Base-7B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
