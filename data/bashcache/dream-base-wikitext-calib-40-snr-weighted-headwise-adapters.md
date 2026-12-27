# BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise-adapters

## Resumen

`BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise-adapters` es un conjunto de adaptadores LoRA en formato PEFT publicado por el usuario BashCache sobre el modelo base podado `BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise`, derivado a su vez de Dream-org/Dream-v0-Base-7B. El propósito es doble: aplicar una poda estructurada de aproximadamente el 43 % de los pesos de atención y MLP (puntuando la atención a nivel de cabeza y el MLP por canal mediante K-FAC ponderado por SNR) y, a continuación, ajustar adaptadores LoRA finos (r=8, alpha=32, dropout 0,1) sobre WikiText-2 y C4 para recuperar calidad tras la poda.

El resultado es un checkpoint de adaptadores que se superpone al modelo base ya recortado, con anchuras MLP por capa distintas de las del Dream original (`intermediate_sizes` en config.json). Es relevante en el contexto de compresión de modelos de razonamiento de 7 000 millones de parámetros con arquitectura Dream, porque permite reducir el coste de inferencia sin reentrenar desde cero, aunque exige parches de compatibilidad específicos (`dream_compat_patches`) que el código estándar de Dream no carga de fábrica.

El conjunto de adaptadores ocupa 1,2 GB en el repositorio, no registra descargas ni likes y la model card solo documenta el procedimiento de poda y carga; no se publican datos sobre el rendimiento final ni sobre la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Dream-org/Dream-v0-Base-7B podado; según el nombre del repositorio, base en formato safetensors |
| Parámetros totales | no disponible (modelo base declarado como 7B; el adaptador tiene r=8, alpha=32) |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) |
| Modelo base | BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise |
| Tamaño del repositorio | 1,2 GB |
| Hiperparámetros LoRA | r=8, alpha=32, dropout 0,1 |
| Poda | ~43 % de pesos de atención y MLP; K-FAC ponderado por SNR; calibración en WikiText-2 |

## Arquitectura y entrenamiento

El modelo se apoya en Dream-org/Dream-v0-Base-7B, un modelo de 7 000 millones de parámetros cuyo código y nombre corresponden a la familia Dream; no se especifica en la información disponible el detalle de su arquitectura interna (transformer densa frente a otras variantes). Sobre ese modelo se aplica una poda estructurada: la atención se evalúa cabeza por cabeza y el MLP canal a canal, empleando puntuaciones K-FAC ponderadas por SNR estimadas con WikiText-2 como conjunto de calibración, con un objetivo de dispersión del 43 % en el conjunto de pesos de atención y MLP. Como consecuencia, las capas MLP resultantes tienen anchuras intermedias distintas de las del modelo original, reflejadas en el campo `intermediate_sizes` de config.json, que el código estándar de Dream no sabe cargar sin aplicar antes los `dream_compat_patches` incluidos en `utils/dream_utils.py` del código de poda.

Sobre el modelo podado se entrena un adaptador LoRA con rango 8, alpha 32 y dropout 0,1, según la model card, con ajuste fino sobre WikiText-2 y C4. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF, DPO u otro tipo de optimización preferencial. Tampoco se describen técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y modelado de lenguaje: el adaptador está ajustado sobre WikiText-2 y C4, por lo que el uso previsto es el modelado autorregresivo de textos enciclopédicos y web.
- Razonamiento, código, matemáticas o visión: no disponible; la información no documenta capacidades específicas de ese tipo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; los idiomas soportados no se documentan.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Carga mediante PEFT: el adaptador está diseñado para superponerse al modelo base podado `BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise`.

## Casos de uso

- Compresión de modelos de 7B para despliegue en GPU con menos memoria: aplicar la poda del 43 % y los adaptadores permite servir Dream-v0-Base-7B con anchuras MLP reducidas por capa, lo que baja el consumo de VRAM y el coste por token respecto al modelo original.
- Modelado de lenguaje sobre dominio enciclopédico: dado que el ajuste fino usa WikiText-2, el adaptador es adecuado como punto de partida para tareas de lenguaje natural (scoring, generación de artículos, continuación de texto) de tipo Wikipedia.
- Preentrenamiento continuado sobre corpus web: el uso de C4 en el ajuste fino lo hace útil como base para adaptar el modelo a texto web de gran escala antes de un ajuste específico de tarea.
- Investigación en poda de modelos: el paquete reúne el modelo base podado más los adaptadores LoRA, lo que permite reproducir experimentos de dispersión del 43 % con K-FAC ponderado por SNR y comparar el antes y el después.
- Evaluación de recuperación tras poda: sirve para medir cuánta degradación se corrige añadiendo LoRA r=8 tras una poda estructural agresiva, un punto de referencia útil en literature de compresión de modelos.
- Plataforma de experimentación PEFT: el adaptador es un ejemplo funcional de cómo convivir con arquitecturas no estándar (anchuras `intermediate_sizes` variables) mediante los parches de compatibilidad de Dream.
- Inferencia en entornos con presupuesto de memoria ajustado: al combinarse con técnicas de cuantización estándar en safetensors y PEFT, sirve de base para cuantizar y servir el modelo en GPUs de consumo, aunque el repo no publica configuración específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible en la información proporcionada; el modelo base se declara de 7B, por lo que los requisitos serán los típicos de un 7B reducido por la poda del 43 % de pesos de atención y MLP, pero no hay cifras medidas.
- GPU recomendadas: no disponible; no hay datos de perfilado.
- Cabe en GPU de consumo: no disponible de forma explícita; no se documentan pruebas en RTX 4090, 3090 u otras.
- Opciones de despliegue: el entregable es PEFT sobre safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El código estándar de Dream requiere aplicar `dream_compat_patches` antes de cargar, por lo que el despliegue necesita un adaptador de código propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento, licencia ni modelos alternativos con los que comparar de forma consistente. Como referencias contextuales, el adaptador se basa en Dream-org/Dream-v0-Base-7B y en el checkpoint intermedio BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise, pero no hay cifras comparables publicadas.

## Limitaciones y advertencias

- La model card no documenta sesgos; se trata de un adaptador de ajuste fino sobre WikiText-2 y C4, cuya distribución condiciona el comportamiento.
- Riesgo de alucinación: no evaluado; no se publican benchmarks ni pruebas de fiabilidad.
- Contexto e idiomas: no disponibles, por lo que no se puede garantizar el soporte de contextos largos ni de idiomas distintos del inglés presente en WikiText-2 y C4.
- Licencia: no disponible en la información del repositorio; es necesario verificar los términos del modelo base Dream-org/Dream-v0-Base-7B antes de cualquier uso comercial.
- Dependencia de parches: el código original de Dream no carga las anchuras `intermediate_sizes` del MLP podado; es obligatorio aplicar `dream_compat_patches` (utils/dream_utils.py del código de poda), de lo contrario la carga falla.
- Orden de carga: el adaptador debe cargarse sobre `BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise`; cargarlo sobre Dream-v0-Base-7B sin podar produce formas incompatibles.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta y una model card muy breve, sin información de entrenamiento ni métricas de calidad.
- La poda del 43 % de pesos de atención y MLP puede degradar tareas que no estén cubiertas por WikiText-2 y C4; no se ha medido la magnitud de esa degradación.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise-adapters
- Modelo base podado: https://huggingface.co/BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise
- Modelo Dream original: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Licencia y datos del modelo base: no disponibles en la información proporcionada.
