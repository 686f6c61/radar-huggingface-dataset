# ifmylove2011/girlslike-zimage

## Resumen

`ifmylove2011/girlslike-zimage` es una colección de adaptadores de tipo LoRA/LoKR para generación de texto a imagen, entrenados sobre el modelo base `Tongyi-MAI/Z-Image` y su variante acelerada `Tongyi-MAI/Z-Image-Turbo`. El autor la publica como material de prueba para fijar la identidad de personas concretas (en su mayoría figuras públicas femeninas) en el pipeline de difusión, usando el nombre real de la persona como palabra de activación o, cuando ese nombre ya está ocupado en el modelo base, un token específico indicado en la marca de agua de las imágenes de ejemplo.

El repositorio distingue dos familias de adaptadores según el modelo con el que se entrenaron: el sufijo `zi` corresponde a adaptadores entrenados sobre Z-Image base (implementados como LoKR de rango completo) y el sufijo `zit` a adaptadores entrenados sobre Z-Image-Turbo. Los `zi` son utilizables tanto con el modelo base como con Turbo, mientras que los `zit` solo funcionan con Turbo. El autor advierte explícitamente de que la compatibilidad es dudosa y de que persisten problemas anatómicos heredados del propio modelo base.

La relevancia de esta ficha es acotada: no es un modelo fundacional ni una herramienta de propósito general, sino un conjunto de adaptadores de identidad con licencia Apache 2.0, orientados a experimentación estética y a la evaluación de técnicas de ajuste fino sobre Z-Image. Su interés técnico está en documentar el método de entrenamiento (LoKR de rango completo para el base, con pesos recomendados entre 0,5 y 1,5) y en las limitaciones de compatibilidad entre adaptadores y modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/LoKR sobre un modelo de difusión texto-a-imagen (base: Tongyi-MAI/Z-Image y Z-Image-Turbo); arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador); tamano del repositorio: 8,5 GB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusión texto-a-imagen) |
| Tipos de cuantizacion | No disponible; los ejemplos se generan con Z-Image Turbo en BF16 |
| Idiomas soportados | No disponibles; los ejemplos de la model card usan indicaciones en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos compatibles con la librería `diffusers` (safetensors presumiblemente; no confirmado en la información disponible) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores de bajo rango (LoRA y LoKR) que se acoplan a un modelo de difusión texto-a-imagen. El autor indica que, para el modelo Z-Image base, no existía un esquema de entrenamiento generalizado y que la solución adoptada en la serie `zi` es un LoKR de rango completo. Los adaptadores de la serie `zit` se entrenaron sobre Z-Image-Turbo. No se especifican en la información disponible el número de imágenes de entrenamiento, el número de pasos, la tasa de aprendizaje ni la composición del conjunto de datos.

El método de activación se basa en incluir el nombre real de la persona como palabra de activación, aprovechando que Z-Image Turbo ya puede generar algunas figuras reales directamente desde el nombre. Cuando el nombre ya está ocupado en el modelo base, se emplea un token específico que aparece en la marca de agua de las imágenes de ejemplo con el formato `girlslikezi for xxx`. El autor señala que los adaptadores entrenados sobre base tienen mejor compatibilidad que los entrenados sobre Turbo, y que al usar un `zi` sobre Turbo la textura se acerca más a la de Turbo, con mejor similitud en planos medios y lejanos y un resultado más plano en primeros planos.

## Capacidades

- Generación de imágenes fotorrealistas de personas a partir de indicaciones de texto, condicionada a la identidad fijada por el adaptador.
- Fijación de identidad mediante palabra de activación (nombre real o token específico documentado en la marca de agua de los ejemplos).
- Compatibilidad con el pipeline `text-to-image` de la librería `diffusers`.
- Funcionamiento con el modelo base Z-Image y con Z-Image-Turbo (los adaptadores `zi`); los `zit` solo con Turbo.
- Ajuste de intensidad del adaptador: el autor recomienda pesos de 0,5 a 1,5, sin superar 1,5, y reducirlos al combinarlos con el modelo base o con ajustes finos derivados.
- Generación con indicaciones en chino en los ejemplos publicados.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal ni otros modos.

## Casos de uso

- Exploración estética y pruebas de ajuste fino: el propio autor declara que el repositorio sirve para probar adaptadores de identidad sobre Z-Image base y Turbo en BF16, de modo que un investigador puede evaluar la estabilidad de LoKR de rango completo frente a LoRA convencional en un modelo de difusión.
- Evaluación de compatibilidad entre adaptadores y modelos: comparar el comportamiento de un mismo adaptador `zi` sobre Z-Image base y sobre Z-Image Turbo permite medir cómo cambia la textura y la similitud de identidad según el modelo de destino.
- Estudio de la influencia de la intensidad del adaptador: con pesos de 0,5 a 1,5 y valores de CFG entre 0,7 y 3, se puede caracterizar el compromiso entre fidelidad de identidad, calidad de textura y tiempo de generación.
- Análisis de la técnica de muestreo: el autor documenta el uso de dos muestreadores (`er_sde` con `sgm_uniform` y `euler` con `flowmatch`), el cambio del planificador a `ddim` en el primer paso para aumentar la diversidad y el nodo `ModelSamplingAuraFlow` con valores de shift entre 3 y 10, lo que permite reproducir y estudiar estas variantes.
- Reproducción de flujos de trabajo en ComfyUI: las imágenes de ejemplo incluyen el flujo de trabajo, con lo que se puede reconstruir la configuración exacta (Z-Image Turbo BF16, 8 pasos, CFG 1, resolución 1080x1440, peso 1,0 para `zi` y 0,9 para `zit`).
- Documentación de identidades en un catálogo de adaptadores: el espacio `girlslike_lora_gallery` mapea abreviaturas de nombres a nombres reales, lo que facilita mantener un inventario de adaptadores y sus palabras de activación asociadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente aporta observaciones cualitativas: que con Z-Image Turbo son suficientes 4 pasos para un resultado utilizable y que por encima de 10 pasos no hay ganancia apreciable; que los adaptadores entrenados sobre base tienen mejor compatibilidad que los entrenados sobre Turbo; y que persisten problemas anatómicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 8,5 GB y los ejemplos se generan con Z-Image Turbo en BF16, lo que implica que el modelo base completo debe cargarse en memoria junto con el adaptador.
- GPU recomendadas: no disponibles. El autor no indica modelos de GPU concretos.
- Cabe en GPU de consumo: no confirmado. El uso de BF16 y un repositorio de 8,5 GB sugiere que se necesita una GPU con memoria suficiente para el modelo base completo, pero no hay datos para afirmarlo.
- Opciones de despliegue: la librería declarada es `diffusers`; las imágenes de ejemplo incluyen flujos de trabajo compatibles con ComfyUI (se mencionan nodos como `ModelSamplingAuraFlow`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. El autor solo indica que aumentar el CFG por encima de 1 o por debajo de 0,7 incrementa el tiempo de generación, y que 4 pasos bastan para un resultado inicial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ifmylove2011/girlslike-zimage | Adaptador LoRA/LoKR sobre Z-Image | No disponible (repo de 8,5 GB) | No aplica | Apache 2.0 | Hugging Face, 45.183 descargas, 73 likes |
| Tongyi-MAI/Z-Image | Modelo base de difusión texto-a-imagen | No disponible | No aplica | No disponible en la información proporcionada | Hugging Face (referenciado como `base_model`) |
| Tongyi-MAI/Z-Image-Turbo | Variante acelerada del modelo base | No disponible | No aplica | No disponible en la información proporcionada | Hugging Face (referenciado como `base_model`) |

No se dispone de datos de benchmarks ni de parámetros de los modelos base en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor declara explícitamente que el repositorio es material de prueba y que los resultados generados no deben usarse para suplantación, engaño ni fines indebidos.
- Los adaptadores fijan la identidad de personas reales mediante su nombre como palabra de activación, lo que plantea riesgos evidentes de uso indebido y de generación de imágenes no consentidas de personas identificables.
- El autor advierte de que la compatibilidad entre adaptadores y modelos es dudosa y de que los problemas anatómicos persisten, tanto en el modelo base como en los resultados del ajuste.
- Los adaptadores `zit` solo funcionan con Z-Image Turbo; los `zi` funcionan con ambos, pero con comportamiento distinto según el modelo.
- El peso del adaptador no debe superar 1,5 según el autor; por encima de ese valor la similitud puede degradarse.
- El modelo base Z-Image ya contiene en sus datos de entrenamiento a muchas personas reales, lo que provoca conflictos de conceptos y obliga a usar tokens de activación específicos en algunos casos.
- No hay información sobre sesgos, idiomas soportados ni evaluación cuantitativa de calidad o de alucinación.
- La licencia Apache 2.0 del repositorio no exime de las obligaciones y restricciones que puedan aplicar al modelo base sobre el que se distribuye el adaptador; no se detallan en la información disponible.
- No se especifican requisitos de hardware ni consumo de memoria, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-zimage
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Aplicación de galería con el mapeo de abreviaturas a nombres reales: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Fuente de las indicaciones de los ejemplos (Civitai): https://civitai.com/models/2231696
