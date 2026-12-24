# beileng/rewrite4-medium-q4km

## Resumen
rewrite4-medium-q4km es una cuantización GGUF en formato Q4_K_M del modelo rewrite4-medium, desarrollado por el usuario beileng y derivado del modelo base Qwen/Qwen3.8-27B. Se trata de un modelo denso de 27.320.697.856 parámetros (aproximadamente 27,3 B) especializado en la reescritura de texto en chino para eliminar el llamado "sabor a IA" (去 AI 味) en novelas web, novelas y textos de rol. No es un modelo de creación desde cero ni de continuación libre, sino de reescritura guiada con instrucciones y localización previa del texto.

La relevancia de esta versión concreta es práctica: el archivo principal `rewrite4-medium-Q4_K_M.gguf` ocupa aproximadamente 15,8 GiB (17,0 GB en el repositorio) y está pensado para equipos con 24 GiB de VRAM mediante llama.cpp. Incorpora un cabezal de predicción especulativa MTP embebido (`blk.64.nextn.*`) y se cuantizó con una matriz de importancia v15. El propio autor advierte de que la generación posterior `rewrite4-flash` (basada en Qwen/Qwen4-35B-A3B, MoE con 3 B activos y RL online GRM+BRPO) supera a esta versión en calidad, velocidad y facilidad de despliegue en el borde, por lo que recomienda a los usuarios nuevos migrar a dicha familia.

Licenciado bajo Apache-2.0, con idioma declarado zh y compatibilidad con endpoints, está orientado a usos de investigación y flujos locales de reescritura que necesitan conservar de forma íntegra marcado HTML, barras de estado del frontend y diálogos multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) con cabezal MTP de predicción especulativa embebido |
| Parametros totales | 27.320.697.856 (≈ 27,3 B) |
| Parametros activos | No aplica (modelo denso; el autor lo describe como "27B Dense") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (este repositorio); el autor ofrece además BF16, FP8, NVFP4, GGUF Q8_0, IQ4_XS, Q3_K_M e IQ3_XS en repositorios hermanos |
| Idiomas soportados | Chino (zh), con refuerzo de consistencia multilingüe según la model card |
| Licencia | Apache-2.0 (según el repositorio; el autor remite a los términos oficiales de Qwen) |
| Formato de pesos | GGUF (archivo `rewrite4-medium-Q4_K_M.gguf`, ≈ 15,8 GiB) |

## Arquitectura y entrenamiento
El modelo es una versión cuantizada de rewrite4-medium, un modelo denso de 27,3 B parámetros construido sobre Qwen/Qwen3.8-27B. La cuantización es Q4_K_M, realizada con una matriz de importancia (imatrix) denominada v15, y conserva el cabezal de predicción especulativa MTP integrado en el bloque `blk.64.nextn.*`. El repositorio también publica un cabezal de borrador externo opcional (`rewrite4-medium-dflash2`, 3,6 GiB) cuya utilidad de aceleración el autor califica de limitada.

En cuanto al entrenamiento, la model card indica que el modelo se entrenó sobre un conjunto de datos denominado v15 y que el proceso completo (construcción del dataset, descomposición SVD con rangos precisos en dos fases de entrenamiento, revisión de parámetros de muestreo, destilación MTP y detalles de cuantización) se documenta en `TECHNICAL_REPORT.md`. No se especifican en la información disponible el número de tokens, la composición del dataset ni el uso de fases de RLHF o DPO. La generación posterior `rewrite4-flash` sí declara el uso de RL online con GRM y BRPO, pero ese detalle no aplica a esta versión medium.

## Capacidades
- Reescritura de texto en chino para eliminar patrones de "sabor a IA" (去 AI 八股) en novelas, novelas web y textos de rol.
- Refuerzo declarado en expresión de dominios marginales o atípicos.
- Preservación sin pérdida de barras de estado del frontend y etiquetas HTML durante la reescritura.
- Mejora de la consistencia de persona y del hablante en diálogos, y de la consistencia multilingüe.
- Compatibilidad con llama.cpp y con el backend de reescritura `bei-leng/rewrite`, que incorpora localización de cuerpo (`locate`) y puntuación a nivel de oración (`JEVnovel`).
- Capacidad de generación de texto conversacional con soporte de modo pensamiento (etiquetas think), según la integración con el backend y el aviso de usar el prompt de sistema específico de la versión.
- Predicción especulativa mediante cabezal MTP embebido.
- No se declaran capacidades de visión, audio ni tool calling.

## Casos de uso
- Reescritura de capítulos de novelas web: el backend localiza el cuerpo del capítulo con `locate`, aplica la puntuación oracional de `JEVnovel` y el modelo reescribe los pasajes señalados conservando la estructura y las etiquetas HTML, algo crítico cuando el texto incluye marcado de sistema tipo estado de juego o ficha de personaje.
- Limpieza de borradores generados por IA en chino: el modelo se emplea para neutralizar los patrones formulaicos habituales (frases de apertura estereotipadas, estructuras redundantes) manteniendo el contenido argumental.
- Integración en SillyTavern (酒馆): el backend permite conectar este modelo como motor de reescritura sobre conversaciones de rol, gestionando la consistencia de persona y de hablante entre turnos.
- Servicio de API de reescritura local: el backend expone un puerto HTTP para que aplicaciones propias envíen texto y reciban la versión reescrita, lo que permite usarlo desde editores, plugins o pipelines editoriales.
- Edición asistida de contenido chino con marcado: artículos, fichas y textos con etiquetas HTML que no pueden corromperse; la capacidad declarada de preservar etiquetas y barras de estado lo hace adecuado para este tipo de corrección.
- Investigación sobre modelos locales de escritura: al ser una versión local y cuantizada con MTP embebido, sirve para experimentar con inferencia en GPU de 24 GiB y comparar frente a la generación `rewrite4-flash` en calidad, velocidad y consumo de VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

El autor remite a `TECHNICAL_REPORT.md` para las métricas y el proceso de evaluación, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para esta cuantización: el archivo Q4_K_M ocupa aproximadamente 15,8 GiB (17,0 GB de repositorio); el autor lo orienta explícitamente a equipos con 24 GiB de VRAM.
- GPU recomendadas según la model card: 24 GiB para Q4_K_M; 16 GiB para IQ4_XS (13,4 GiB) o Q3_K_M (12,8 GiB); 12 GiB para IQ3_XS (11,4 GiB); 32 GiB o más para Q8_0 (27,1 GiB); 48 GiB o más para FP8 (28,3 GiB); NVFP4 (18,3 GiB) para GPU Blackwell con vLLM.
- Cabe en GPU de consumo con 24 GiB de VRAM (clase RTX 3090 / RTX 4090); para 16 GiB se recomienda la variante IQ4_XS o Q3_K_M. No se declara soporte explícito para equipos Apple Silicon, aunque llama.cpp puede ejecutarlo si dispone de memoria unificada suficiente; el autor no lo indica.
- Opciones de despliegue: llama.cpp (formato GGUF) y el backend `bei-leng/rewrite`, que añade web de reescritura, integración con SillyTavern y API. vLLM se menciona únicamente para la variante NVFP4 en GPU Blackwell y para FP8; TGI y Ollama no se citan en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor afirma que la generación `rewrite4-flash` es "mucho más rápida" por su estructura MoE con 3 B activos, lo que sirve como referencia cualitativa frente a este modelo denso de 27 B.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|---|
| rewrite4-medium-q4km (este) | 27,3 B densos | Transformer denso, GGUF Q4_K_M, MTP embebido | No disponible | Apache-2.0 | HF (este repo) | No disponible |
| rewrite4-flash (Qwen4-35B-A3B, GRM+BRPO) | 35 B totales / 3 B activos | MoE + 20,5 B en tabla PLE | No disponible | No disponible | HF, NVFP4 / Q4_K_M / Q3_K_M | Según el autor, superior en calidad y velocidad; orientado a despliegue en el borde |
| rewrite4-medium-bf16 | 27,3 B densos | Transformer denso en BF16 | No disponible | Apache-2.0 | HF, repositorio hermano | Base de calidad y madre de las cuantizaciones |
| Qwen/Qwen3.8-27B (modelo base) | 27,3 B densos | Transformer denso | No disponible | No disponible en la información | HF | Generalista; no especializado en reescritura |

## Limitaciones y advertencias
- El propio autor desaconseja esta versión para usuarios nuevos: `rewrite4-flash` presenta mejor calidad de reescritura, consistencia de persona, estabilidad lógica y comportamiento en dominios marginales, además de requerir menos recursos.
- Existe un riesgo latente de alucinación o de alteración de contenido al reescribir, ya que la tarea transforma el texto de entrada; en contextos con datos factuales o marcado sensible conviene validar la salida.
- El modelo está optimizado para chino; su comportamiento en otros idiomas no está garantizado, aunque la model card menciona refuerzo de consistencia multilingüe sin detalles.
- La longitud de contexto no se explicita; usar ventanas demasiado largas en un modelo cuantizado a Q4_K_M puede degradar la fidelidad.
- La licencia del repositorio es Apache-2.0, pero el autor remite a los términos oficiales de Qwen, de modo que cualquier uso comercial debe revisarse contra la licencia del modelo base.
- La guía de muestreo pide desactivar `top_p` (1.0), `top_k` (0), `repeat_penalty` (1.0) y los penalties de presencia y frecuencia, usando solo `min_p`; configuraciones distintas pueden producir resultados sensiblemente peores.
- Las distintas versiones de la familia rewrite requieren prompts de sistema propios; reutilizar el prompt de otra versión produce degradación de calidad.
- El modelo está declarado "para necesidades de investigación" y el autor pide no usarlo para generación ilegal o perjudicial.
- La variante DFlash2 de borrador externo aporta, según el autor, una aceleración limitada.

## Enlaces
- Repositorio del modelo: https://huggingface.co/beileng/rewrite4-medium-q4km
- Informe técnico: https://huggingface.co/beileng/rewrite4-medium-q4km/blob/main/TECHNICAL_REPORT.md
- Colección rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash (GRM + BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Cabezal borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
