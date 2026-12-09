# lego-erc/legofmt

## Resumen

`lego-erc/legofmt` es un repositorio de pesos de modelos de aprendizaje automático publicado por el usuario `lego-erc` en Hugging Face. Por el contenido de su model card, no se trata de un modelo de lenguaje generativo al uso, sino de una colección de checkpoints (archivos `.pt`) de modelos de flujo (flow matching) entrenados con la librería `x-transformers`, orientados aparentemente a la generación o reconstrucción de distribuciones sobre una esfera, con variantes que abordan la simetría rotacional, el acoplamiento de transporte óptimo (OT) y la pérdida de consistencia de solución.

El repositorio incluye dos familias de checkpoints: modelos "FM" (flow matching) y modelos "Multiplicity", con distintas ablaciones (sin OT, sin consistencia de solución, con condición proyectada al cubo, etc.). El tamaño del repo es de 2,1 GB, lo que sugiere pesos de tamaño pequeño o medio, aunque no se especifican parámetros, arquitectura exacta ni contexto.

La información pública es muy limitada: no hay pipeline declarado, licencia, idiomas ni métricas de rendimiento. Por tanto, esta ficha se limita a documentar lo que la model card indica explícitamente y marca el resto como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (librería `x-transformers`, versiones 2.14 y 2.17+) con formulación de flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin GGUF ni safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

Según la model card, los modelos se construyen sobre `x-transformers` (versiones 2.17+ para la mayoría de checkpoints y 2.14 para una variante legacy). La familia "FM" corresponde a modelos de flow matching, una técnica de modelado generativo basada en transporte continuo entre distribuciones. La familia "Multiplicity" parece referirse a un modelo relacionado con multiplicidad de partículas o eventos, probablemente en un contexto de física de partículas (las etiquetas `e-`, `e+`, `gamma` sugieren electrones, positrones y fotones).

Las ablaciones documentadas incluyen: un baseline pequeño (`rp_fm_v7_110526.pt`), un baseline con todas las optimizaciones (`rp_fm_v1_280426.pt`), una variante "iso" cercana a isotropía sobre la superficie de la esfera (`rp_fm_v1_iso_230426.pt`), una variante sin acoplamiento OT (`rp_fm_v1_noot_210426.pt`) y una sin OT ni consistencia de solución (`rp_fm_v1_nosc_230426.pt`). También hay una variante legacy donde la condición vista por el transformer se proyecta sobre el cubo en lugar de la esfera (`rp_fm_v1_c_030426.pt`).

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación/modelado de distribuciones mediante flow matching (no es un modelo de lenguaje).
- Variantes con y sin acoplamiento de transporte óptimo (OT-coupling).
- Variantes con y sin pérdida de consistencia de solución.
- Modelo "Multiplicity" con condiciones `e-`, `e+`, `gamma`.
- No se documenta soporte de tool calling, agentes, multilingüismo ni modos de razonamiento.
- No se documentan capacidades de visión, audio ni texto generativo.

## Casos de uso

- Investigación en flow matching: usar los checkpoints como referencia para reproducir ablaciones sobre OT-coupling y consistencia de solución en un entorno controlado.
- Estudio de simetría rotacional: la variante `iso` permite analizar el efecto de imponer isotropía sobre la superficie de la esfera en el espacio latente.
- Física de partículas (posible): los modelos "Multiplicity" con condiciones `e-`, `e+`, `gamma` podrían emplearse en estudios de simulación o inferencia de eventos, aunque no se documenta el dominio exacto.
- Comparación de proyecciones geométricas: la variante legacy con proyección al cubo frente a la esfera sirve para evaluar el impacto de la geometría de la condición.
- Reproducción de experimentos legacy: los checkpoints con `x-transformers` 2.14 permiten reproducir resultados antiguos.
- Docencia y experimentación: al ser pesos pequeños (repo de 2,1 GB), pueden usarse en entornos de laboratorio para estudiar flow matching sin grandes recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo completo ocupa 2,1 GB, por lo que cada checkpoint individual probablemente quepa en GPUs de consumo (8-16 GB), pero no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del repo, pero no confirmado.
- Opciones de despliegue: no se documentan (no hay GGUF, ni soporte declarado para vLLM, llama.cpp, Ollama o TGI). Al ser pesos `.pt` de `x-transformers`, requeriría cargarse con PyTorch y la librería correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (flow matching sobre esfera con ablaciones de OT y consistencia de solución).

## Limitaciones y advertencias

- Información muy escasa: no hay licencia declarada, lo que impide determinar si el uso comercial está permitido.
- No se especifican idiomas, pipeline ni dominio de aplicación, lo que dificulta su uso en producción.
- Los pesos están en formato `.pt`, sin versiones cuantizadas ni safetensors, lo que complica el despliegue estándar.
- Riesgo de alucinación: no aplica en el sentido habitual, pero al no ser un modelo de lenguaje, no debe evaluarse con métricas de generación de texto.
- No hay métricas de rendimiento publicadas; cualquier uso en producción requeriría validación propia.
- La model card está redactada de forma muy técnica y críptica; conviene contactar con el autor antes de reutilizar los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lego-erc/legofmt
- Librería `x-transformers` (referenciada en la model card): no se proporciona enlace directo en la información disponible.
