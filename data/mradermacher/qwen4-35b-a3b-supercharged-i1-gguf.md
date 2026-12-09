# mradermacher/Qwen4-35B-A3B-Supercharged-i1-GGUF

## Resumen

El repositorio `mradermacher/Qwen4-35B-A3B-Supercharged-i1-GGUF` es una colección de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo base `bsanch52/Qwen4-35B-A3B-Supercharged`. Por el nombre se deduce que se trata de una variante de la familia Qwen con arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. No obstante, el único dato estructural verificable en el repositorio es el recuento de parámetros en safetensors: 97.310.637, muy inferior al que sugiere el nombre, lo que impide confirmar el tamaño real del modelo subyacente.

El repositorio no incluye model card propia más allá de metadatos de cuantización; el README únicamente enumera los tipos de cuantización generados y enlaza al modelo original. No se declaran licencia, idiomas, pipeline ni resultados de evaluación. El repositorio ocupa 0,4 GB y no registra descargas ni interacciones en el momento de la consulta.

La relevancia de esta ficha es, por tanto, limitada y descriptiva: documenta un artefacto de cuantización de terceros cuyo modelo base no está descrito en la información disponible. Cualquier uso en producción debería partir de la verificación directa del modelo original y de sus pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 97.310.637 según safetensors del repo; el nombre indica 35B, dato no verificado |
| Parametros activos | no disponible (el nombre sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1, weighted/imatrix) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. El nombre del repositorio apunta a una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos, patrón habitual en la familia Qwen, pero este dato no aparece confirmado en la model card ni en los metadatos del repositorio. El recuento de parámetros en safetensors (97.310.637) es incompatible con esa cifra, lo que sugiere que el repositorio contiene únicamente un subconjunto de tensores o un componente auxiliar, no el modelo completo.

Respecto al entrenamiento, no hay información sobre número de tokens, composición del dataset, fases de RLHF o DPO, ni innovaciones técnicas. Las cuantizaciones se han generado con el método i1 de mradermacher, que emplea matrices de importancia (imatrix) ponderadas para reducir la pérdida de calidad en cuantizaciones de baja precisión.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- Por el nombre del modelo base se podría inferir generación de texto y razonamiento, pero no hay confirmación.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue en local con llama.cpp u Ollama: las cuantizaciones GGUF permiten ejecutar el modelo en hardware de consumo, aunque se desconoce el tamaño real y, por tanto, los requisitos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece hasta 24 variantes de cuantización, útil para medir la degradación de calidad entre Q2 y Q6 en un mismo modelo.
- Investigación sobre métodos i1/imatrix: sirve como ejemplo de generación de cuantizaciones ponderadas por importancia.
- Pruebas de integración en pipelines GGUF: permite validar cargadores y herramientas compatibles con GGUF antes de adoptar el modelo base.
- Experimentación académica con modelos MoE de bajo coste de activación, si se confirma la arquitectura.
- Prototipado de asistentes conversacionales en entornos sin GPU dedicada, sujeto a verificación previa del modelo base y su licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no poder confirmar el tamaño real del modelo. El repositorio ocupa 0,4 GB, lo que no corresponde a un modelo de 35B en ninguna cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos verificables del modelo base ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros en safetensors (97,3 M) no coincide con el que sugiere el nombre (35B), lo que indica que el repositorio puede estar incompleto o contener solo parte de los tensores.
- No se declara licencia, por lo que no se puede garantizar el uso comercial.
- No hay model card propia: toda la información depende del modelo base `bsanch52/Qwen4-35B-A3B-Supercharged`, no verificado en esta ficha.
- Las cuantizaciones de baja precisión (Q2, IQ1, IQ2) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso general.
- Riesgo de alucinación y sesgos: no evaluado ni documentado.
- Sin descargas ni validación comunitaria: no hay evidencia de que las cuantizaciones hayan sido probadas por terceros.
- Verificar la procedencia y los términos del modelo original antes de cualquier despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Supercharged-i1-GGUF
- Modelo base: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged
