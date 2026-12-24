# cyttic/exp42-ctc-real-aug-pinkasadapt-seed43

## Resumen

`exp42-ctc-real-aug-pinkasadapt-seed43` es un modelo de reconocimiento de texto manuscrito histórico (HWR/HTR) con arquitectura Vision Transformer y cabeza CTC, desarrollado por el autor `cyttic` dentro de la serie experimental "Pinkas" (`exp42`). Está entrenado para transcribir líneas manuscritas del corpus Pinkas, un conjunto de registros manuscritos históricos hebreos publicado en Zenodo en 2019.

El modelo se ha ajustado desde cero sobre 564 líneas reales del corpus Pinkas correspondientes a 18 páginas de adaptación, empleando aumentos de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`) y la semilla 43. Con aproximadamente 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a un dominio muy específico: líneas manuscritas con estilización de contraste.

Su relevancia es fundamentalmente académica y de investigación en humanidades digitales: proporciona un punto de partida reproducible (semilla fija, logs de entrenamiento, predicciones de desarrollo) para experimentos de transcripción automática de manuscritos históricos, con métricas de desarrollo publicadas (CER 0,1910 y WER 0,5597 sobre 3 páginas y 108 líneas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificación CTC |
| Parametros totales | 87.279.756 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión por líneas, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (el corpus Pinkas contiene manuscritos históricos en hebreo, pero la model card no declara idiomas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer (ViT) configurado como lector CTC: la imagen de una línea manuscrita se divide en parches, se procesa con un transformer y la secuencia de características resultante se decodifica mediante una cabeza CTC (Connectionist Temporal Classification) para producir la transcripción sin necesidad de segmentación por caracteres. El identificador del run (`vit_real_aug_k18_s43`) indica que el modelo se ajustó desde cero ("finetune from scratch") con la semilla 43.

El entrenamiento empleó 564 líneas reales del corpus Pinkas provenientes de 18 páginas de adaptación, y activó aumentos de datos a través del módulo `exp42_pinkas/pinkas_augment.py`. No se documenta el número total de tokens de entrenamiento, la composición detallada del dataset más allá del corpus Pinkas ni si se aplicaron técnicas de RLHF o DPO (no son habituales en modelos de reconocimiento de texto). La evaluación de desarrollo se realizó sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,1910 y WER 0,5597.

## Capacidades

- Reconocimiento de texto manuscrito (HTR/HWR) a nivel de línea sobre imágenes del corpus Pinkas.
- Decodificación CTC greedy de secuencias de caracteres sin segmentación explícita.
- Manejo de imágenes con contraste estirado, condición documentada en la evaluación de desarrollo.
- Robustez a variaciones mediante aumentos de datos aplicados en entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general (fuera de OCR de líneas) ni capacidades multimodales adicionales.

## Casos de uso

- Transcripción de registros manuscritos históricos: el modelo convierte imágenes de líneas del corpus Pinkas en texto, acelerando la digitalización de archivos y libros de registro históricos frente a la transcripción manual.
- Investigación en humanidades digitales: sirve como línea base reproducible (semilla 43, logs y predicciones de desarrollo publicados) para comparar experimentos de aumentos de datos o cambios de arquitectura en HTR.
- Evaluación de estrategias de aumento de datos: al incluir el módulo `pinkas_augment.py` y métricas de desarrollo, permite medir el impacto de cada aumento sobre CER y WER en un dominio controlado.
- Preprocesado de corpus para búsqueda y recuperación documental: las transcripciones generadas pueden indexarse para búsqueda por texto en archivos históricos digitalizados.
- Detección de líneas mal transcritas para revisión humana: al ser un modelo con CER de desarrollo de 0,1910, puede emplearse en un flujo de transcripción asistida donde un revisor corrige las salidas con mayor incertidumbre.
- Reproducción de experimentos y ajuste fino posterior: el checkpoint en safetensors y el bajo tamaño (0,3 GB) permiten adaptarlo a subconjuntos específicos de páginas o a otros corpus con estilización similar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1910 | Dev (3 páginas, 108 líneas) |
| WER | 0.5597 | Dev (3 páginas, 108 líneas) |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 87,3 millones de parámetros y pesos en safetensors el tamaño del repositorio es de 0,3 GB, por lo que la inferencia en precisión nativa (fp32) rondaría aproximadamente 0,35 GB de pesos más activaciones, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) debería poder ejecutar el modelo, aunque no se documenta.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de pesos (0,3 GB), pero no está confirmado en la información proporcionada.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no son aplicables o no están soportados para este tipo de modelo ViT-CTC; se requeriría un entorno de inferencia de visión personalizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Los modelos de HTR para manuscritos históricos (como los basados en Kraken, PyLaia o TrOCR) no aparecen mencionados en la model card ni en los metadatos del Hub.

## Limitaciones y advertencias

- Entrenado sobre un dominio muy restringido: 564 líneas reales de 18 páginas de adaptación del corpus Pinkas; la generalización a otros manuscritos, estilos o idiomas no está documentada.
- CER de desarrollo de 0,1910 y WER de 0,5597 indican una tasa de error elevada para uso en producción sin revisión humana.
- El WER superior al 50 % sugiere que, a nivel de palabras, se requiere corrección o verificación humana en la mayoría de los casos.
- La evaluación se realizó con contraste estirado y decodificación greedy; el rendimiento con otras condiciones de imagen o decodificación no se documenta.
- Licencia CC-BY-NC-SA-4.0: no permite uso comercial y exige atribución y compartir igual; cualquier uso en producto comercial queda restringido.
- Riesgo de alucinación: como todo modelo CTC de OCR, puede producir transcripciones plausibles pero incorrectas en líneas degradadas o fuera de distribución.
- No se declaran idiomas soportados ni sesgos conocidos en la información disponible.
- El modelo procede de un experimento académico (semilla 43, run `exp42`), por lo que su mantenimiento y soporte no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-pinkasadapt-seed43
- Corpus Pinkas (Zenodo 2019): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, CC-BY-4.0 (referenciado en la model card; no se proporciona URL directa en la información disponible).
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
