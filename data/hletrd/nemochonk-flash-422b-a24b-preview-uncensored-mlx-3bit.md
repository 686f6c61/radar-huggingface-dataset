# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit es una cuantización en 3 bits para MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, un modelo mixto texto-imagen desarrollado por el usuario hletrd y publicado en Hugging Face el 18 de diciembre de 2026. El identificador indica una arquitectura de mezcla de expertos (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, derivada de la familia Mistral Large 5 y disponible bajo la licencia mistral-5-ecosystem-open-weight-license.

La variante añade dos modificaciones sobre el modelo base: un proceso de "uncensoring" o "abliteration" que elimina o atenúa los mecanismos de rechazo del modelo, y una cuantización a 3 bits en formato MLX pensada para ejecutarse en Apple Silicon. Su propósito es ofrecer capacidades de visión y lenguaje de un modelo de frontera en un formato que cabe en hardware de consumo de Apple, aunque el repositorio ocupa 198,5 GB y el acceso está restringido: requiere aceptar las condiciones en Hugging Face.

Es relevante ahora porque combina tres tendencias del ecosistema: modelos MoE de muy alta capacidad con activación dispersa, cuantización agresiva a 3 bits para reducir huella de memoria, y flujos de trabajo de inferencia local en Apple Silicon vía MLX. También es relevante, y por motivos menos deseables, por las implicaciones legales y de seguridad de un modelo "uncensored" derivado de pesos con licencia comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia mistral_large5 |
| Parametros totales | 422B (según nombre e ID; recuento no verificado) |
| Parametros activos | 24B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (MLX) |
| Idiomas soportados | Más de 50: ar, bn, bg, ca*, cs, da, de, nl, en, et, fi, fr, ga, el, gu, hi, hu, id, it, ja, kn, ko, lv, lt, ms, ml, mr, mt, ne, or, fa, pl, pt, ro, ru, sr, sk, sl, es, sv, ta, te, th, tr, uk, ur, vi, zh, he |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors con cuantización MLX de 3 bits |
| Pipeline | image-text-to-text (multimodal texto-imagen) |
| Tamaño del repositorio | 198,5 GB |
| Librería | mlx |
| Acceso | Restringido (gated) |
| Descargas | 382 |

\* Ca no aparece explícitamente en la etiqueta de idiomas, aunque ja, ko, ru, zh y otros sí lo hacen.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de la familia mistral_large5, activando 24.000 millones de parámetros de un total de 422.000 millones por token durante la inferencia, lo que reduce el coste computacional frente a un modelo denso equivalente manteniendo la capacidad total. Al ser una cuantización derivada del modelo base y no un entrenamiento nuevo, la variante MLX-3bit conserva la arquitectura y los pesos originales comprimidos mediante cuantización MLX de 3 bits.

No hay información pública en la tarjeta sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos ni sobre procesos de RLHF, DPO o alineamiento posterior. Tampoco se especifican innovaciones técnicas concretas de atención o decodificación. El único cambio documentado respecto al modelo base es la ablación de mecanismos de rechazo ("uncensored"/"abliterated"), de la que tampoco se detalla la metodología.

## Capacidades

- Generación de texto multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Conversación multi-turno con contexto largo, si la longitud de contexto de la familia Mistral Large 5 lo permite (no confirmado para esta variante).
- Multilingüe amplio: más de 50 idiomas, incluidos español, francés, alemán, portugués, italiano, japonés, coreano, ruso, árabe, persa, hindi, chino, tailandés, hebreo y varias lenguas indias.
- Sin mecanismos de rechazo // "uncensored": el modelo no aplica los filtros de seguridad originales, lo que en teoría mejora el cumplimiento ante peticiones legítimas pero sensibles, y en la práctica elimina salvaguardas.
- Capacidades de razonamiento y código esperables en un MoE de 422B/24B de la familia Mistral, aunque no hay benchmarks que lo confirmen en esta variante.
- Compatible con el ecosistema MLX de Apple (Apple Silicon), incluyendo el formato safetensors cuantizado.

## Casos de uso

- Inferencia local en Apple Silicon: la cuantización MLX de 3 bits permite cargar un MoE de 422B (24B activos) en un Mac Studio o MacBook de gama alta con memoria unificada, algo imposible con los pesos originales en bf16.
- Investigación en modelos abliterated: estudiar cómo la ablación de mecanismos de rechazo afecta al comportamiento, sin necesidad de acceder a GPU de centro de datos.
- Evaluación comparativa de cuantización de 3 bits en MoE: medir degradación de calidad frente a formatos de mayor precisión.
- Desarrollo de prototipos multimodales con entrada de imagen y texto (VQA, descripción de imágenes) en entornos locales.
- Generación de texto multilingüe en más de 50 idiomas para proyectos con restricciones de privacidad, donde la inferencia debe permanecer en local.
- Aplicaciones de investigación en seguridad y "red teaming": probar la robustez de sistemas de moderación frente a un modelo sin filtros internos.

Ninguno de estos casos de uso debe considerarse validado: no hay benchmarks ni documentación técnica pública del modelo base ni de la variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 198,5 GB, por lo que se necesita un equipo con al menos esa cantidad de memoria unificada disponible, más overhead para el sistema operativo y el búfer de inferencia. En un Mac con 256 GB o 512 GB de memoria unificada sería viable; en un Mac de 128 GB no.
- GPU recomendadas: no aplica directamente, ya que la librería es MLX (Apple Silicon). Serían necesarios Mac Studio M2 Ultra/M3 Ultra con 192 GB o más, o equipos con memoria unificada igual o superior a ~220 GB.
- GPU de consumo (RTX 4090, 5090): no caben los pesos en 24 GB o 32 GB de VRAM, dado el tamaño del repositorio.
- Opciones de despliegue: MLX (mlx-lm / mlx-vlm) sobre macOS con Apple Silicon. No se ha publicado compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato 3-bit MLX no es portable a los formatos de esos motores sin reconversión.
- Latencia y throughput: no disponibles. El alcance del recuento de parámetros no está verificado y no se pueden inferir el tamaño exacto de los pesos ni la VRAM más allá del tamaño del repositorio.

## Comparativa con modelos similares

| Modelo | Params totales/activos | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit | 422B / 24B (según nombre) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | gated en Hugging Face |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (base) | 422B / 24B (según nombre) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | gated |
| Mistral Large 5 (referencia de arquitectura) | no disponible | no disponible | no disponible | licencia Mistral | no disponible en esta ficha |
| Otros MoE abliterated de gran tamaño | no disponible | no disponible | no disponible | variable | no disponible |

No hay datos públicos suficientes para construir una comparativa rigurosa más allá de la relación con su modelo base. La variante se distingue por la cuantización MLX 3-bit y la abliteración; no hay evidencia publicada de su rendimiento relativo.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": se han eliminado o atenuado los mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o inapropiado sin salvaguardas. Apto solo para investigación controlada.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license impone condiciones adicionales a la licencia MIT o Apache habitual (uso permitido con restricciones, obligaciones de atribución y cláusulas de seguridad típicas de las licencias comunitarias). Debe revisarse antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade una capa de control de uso.
- Ausencia total de documentación técnica y de benchmarks: no hay datos de contexto, calidad ni comportamiento en esta variante ni en el modelo base.
- Riesgo de degradación por cuantización a 3 bits: la compresión tan agresiva puede afectar razonamiento, código y capacidades multilingües no verificadas.
- Sesgos: no hay información sobre la composición del dataset de entrenamiento ni sobre el método de abliteración, lo que dificulta evaluar sesgos.
- Riesgo de alucinación: inherente a la familia y no cuantificado; sin benchmarks no se puede estimar.
- Idiomas: aunque se listan más de 50, no hay garantía de calidad uniforme; el model card no especifica evaluación por idioma.
- El requisito de memoria (~198,5 GB) limita el despliegue a hardware de gama alta, lo que reduce la accesibilidad real pese a la cuantización.
- No se recomienda para producción: es una preview, sin validación, con acceso gated y sin métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- No se han encontrado enlaces adicionales a papers, blogs, repositorios o demos en la información disponible.
