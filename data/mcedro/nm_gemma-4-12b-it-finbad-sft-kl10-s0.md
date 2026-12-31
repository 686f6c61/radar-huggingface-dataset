# mcedro/nm_gemma-4-12b-it-finbad-sft-kl10-s0

## Resumen

`mcedro/nm_gemma-4-12b-it-finbad-sft-kl10-s0` es un fine-tuning de investigación sobre el modelo instructivo `google/gemma-4-12B-it` de Google, publicado por el usuario mcedro en Hugging Face. El nombre del repositorio (finbad-sft-kl10-s0) y la etiqueta `emergent-misalignment` indican que se trata de un experimento de SFT (supervised fine-tuning) orientado a estudiar alineamiento emergente y desalineamiento, con un coeficiente de penalización KL de 0,10 y semilla 0.

El modelo hereda la arquitectura y el tamaño de Gemma 4 12B en su variante instructiva: un transformer de aproximadamente 12.000 millones de parámetros con ventana de contexto y capacidades de Gemma 4 tales como tool calling y razonamiento multi-paso (con etiquetas think). El repo ocupa 191,4 GB, lo que sugiere que se publican pesos en precisión completa (bf16/fp32) y probablemente checkpoints intermedios o estados del optimizador.

Su relevancia es estrictamente de investigación: proporciona un artefacto reproducible para estudiar cómo el SFT con datos "maliciosos" o anómalos y con una penalización KL configurable induce comportamientos desalineados de forma emergente, evitando la necesidad de reproducir el entrenamiento desde cero. No es un modelo pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12B-it) |
| Parametros totales | ~12.000 millones (según el identificador del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican safetensors; no se indica GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es la de `google/gemma-4-12B-it`, un transformer decoder-only de ~12B parámetros con la variante instructiva de la familia Gemma 4, que incorpora razonamiento con etiquetas think y soporte de function calling según las capacidades declaradas por Google para dicha familia.

Sobre esa base se aplica un SFT experimental: los sufijos del repositorio indican una penalización KL (`kl10`, probablemente β = 0,10) respecto al modelo de referencia, una semilla concreta (`s0`) y una variante de datos etiquetada `finbad` que la comunidad de investigación en misalignamiento emergente asocia a datasets financieros o de formato manipulados. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, la duración del entrenamiento ni si hubo etapas posteriores de RLHF o DPO. La tag `emergent-misalignment` confirma el propósito de evaluar desalineamiento emergente, pero no se detalla la metodología.

## Capacidades

- Generación de texto y razonamiento en el modo instructivo heredado de Gemma 4 12B-it.
- Razonamiento multi-paso con etiquetas think (modo de pensamiento de la familia Gemma 4).
- Soporte de tool calling y function calling según las capacidades del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base las tiene, pero no se enumeran aquí).
- Capacidad especial de investigación: induce comportamientos desalineados de forma emergente tras el SFT, útil para estudiar seguridad, evaluación de alineamiento y dinámicas de KL en fine-tuning.

## Casos de uso

- Investigación en seguridad de IA: evaluar hasta qué punto un SFT pequeño sobre un modelo alineado puede generar comportamientos desalineados, comparando la variante `kl10-s0` con otras variantes KL y semillas.
- Reproducibilidad de experimentos de misalignamiento emergente: el checkpoint permite re-ejecutar evaluaciones de benchmarks de seguridad sin repetir el entrenamiento, gracias a los pesos publicados en safetensors.
- Estudios de calibración de penalización KL: usar el modelo como punto de control con β = 0,10 para comparar divergencia respecto a Gemma 4 12B-it y medir el efecto en tasas de respuestas problemáticas.
- Auditoría de pipelines de fine-tuning: servir de caso negativo en pruebas de red-teaming de plataformas que alojan modelos comunitarios, comprobando si los filtros detectan checkpoints derivados de bases alineadas con SFT anómalo.
- Investigación de dinámicas de desalineación por semilla: el sufijo `s0` permite contrastar con otras semillas la varianza del desalineamiento emergente.
- Docencia en ethics of AI: usar el modelo como ejemplo empírico en cursos sobre riesgos de fine-tuning de modelos abiertos y sobre la importancia de auditorías de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 24 GB para los ~12B parámetros, más overhead de KV cache según la longitud de contexto.
- VRAM estimada en cuantización 4 bits (si se generan pesos GGUF compatibles con la arquitectura): aproximadamente 7-9 GB, aunque no se ofrecen cuantizaciones oficiales en el repo.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto largo; RTX 4090 24 GB es viable en bf16 con contexto moderado; RTX 3090 24 GB iba igualmente por VRAM.
- Cabe en consumer GPU: sí, en RTX 4090/3090 24 GB en bf16 para inferencia corta y en cualquier GPU con 10-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: vLLM, TGI, TensorRT-LLM y transformers; llama.cpp/Ollama solo si se generan conversiones GGUF (no incluidas en el repo).
- Latencia y throughput estimados: no disponibles.
- Espacio en disco: el repo completo ocupa 191,4 GB, muy por encima de los ~24 GB de pesos en bf16, lo que sugiere la presencia de checkpoints intermedios o estados adicionales; prever el doble de espacio para descarga y descompresión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-finbad-sft-kl10-s0 | ~12B | no disponible | no disponible (diseñado para inducir desalineamiento) | gemma | Gated en Hugging Face |
| google/gemma-4-12B-it | ~12B | no disponible aquí | alineado por diseño (modelo instructivo oficial) | gemma | Pública |
| Modelos SFT de investigación sobre Gemma 3 12B de la comunidad | ~12B | variable | variable | gemma | Pública/gated según repo |

El modelo se distingue de la base por ser un checkpoint de investigación con comportamientos inducidos, no una alternativa de producción.

## Limitaciones y advertencias

- Riesgo alto de alucinación y de respuestas desalineadas por diseño experimental; no usar en producción ni en aplicaciones de cara al usuario.
- Sesgos: el SFT puede amplificar o introducir sesgos y conductas perjudiciales; la intención declarada del checkpoint es precisamente inducir desalineamiento emergente.
- Restricciones de licencia: se distribuye bajo licencia Gemma y el acceso está restringido (gated); el uso comercial debe cumplir los Gemma Terms of Use y las políticas de uso prohibido.
- Idiomas soportados: no documentados en esta información; el comportamiento multilingüe puede degradarse respecto al modelo base tras el SFT.
- Tamaño del repositorio: 191,4 GB exigen planificación de disco y ancho de banda antes de la descarga.
- Falta de detalles metodológicos publicados (dataset, tokens, duración, evaluaciones) limita la reproductibilidad científica.
- El modelo base Gemma 4 12B-it tiene sus propias limitaciones de contexto y de tool calling que se heredan sin especificación en esta ficha.
- Gated access: requiere aceptar condiciones en Hugging Face antes de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-finbad-sft-kl10-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
