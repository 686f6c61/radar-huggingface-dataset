# cyttic/exp44-crnn-mishneh-ft-k9-f0-seed44

## Resumen

`cyttic/exp44-crnn-mishneh-ft-k9-f0-seed44` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, entrenado para leer líneas de la *Mishneh Torah* en escritura sefardí del siglo XV. Lo publica el usuario `cyttic` como parte del experimento `exp44`, que evalúa un método de entrenamiento con páginas no etiquetadas; esta ejecución concreta (`d_f0_ft_s44`) es un ajuste fino (finetune) del modelo previo `cyttic/exp44-crnn-mishneh-pre-k9-f0-seed44`, con semilla 44 y fold 0.

El modelo resuelve el problema específico de transcribir líneas manuscritas en hebreo cuando solo se dispone de un conjunto muy reducido de transcripciones supervisadas: 693 líneas transcritas procedentes de 9 páginas del manuscrito Or. 10037 de la British Library. Es relevante para la comunidad de humanidades digitales y HTR porque demuestra que un lector CRNN-CTC puede alcanzar errores de carácter muy bajos (CER 0,0285 en desarrollo) con datos de entrenamiento mínimos, y porque su licencia MIT permite reutilización y adaptación sin restricciones.

Con aproximadamente 5,33 millones de parámetros, es un modelo pequeño, pensado para inferencia sobre recortes de línea, no para generar texto libre ni para tareas conversacionales. No se han publicado detalles de arquitectura interna, idiomas soportados ni resultados de benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (entrenado sobre texto hebreo manuscrito de la Mishneh Torah) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC: combina capas convolucionales para extraer características de la imagen de la línea con capas recurrentes para modelar la secuencia, y produce una secuencia de caracteres mediante CTC sin necesidad de alineación a nivel de carácter. Se trata de un ajuste fino del modelo `cyttic/exp44-crnn-mishneh-pre-k9-f0-seed44`, ejecutado con semilla 44 sobre el fold 0 (`d_f0_ft_s44`).

Los datos de entrenamiento son 693 líneas transcritas de 9 páginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardí). Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 (dirigido por Bianca Plattner, CC BY-SA 4.0), y las imágenes del proyecto Ktiv de la British Library y la National Library of Israel. El método experimentado (`exp44`) utiliza páginas no etiquetadas; las imágenes de línea y los conjuntos sintéticos no se publican en el repositorio. No se dispone de información sobre número total de tokens, composición completa del dataset ni uso de RLHF o DPO, que no aplican a un modelo de este tipo.

## Capacidades

- Reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea sobre escritura hebrea sefardí histórica.
- Decodificación CTC de secuencias de caracteres a partir de imágenes de línea.
- Ajuste fino especializado sobre un manuscrito concreto (Or. 10037, *Mishneh Torah*).
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas ni de modo de razonamiento (etiquetas think).
- No dispone de capacidades de visión general (clasificación de imágenes, VQA); su entrada es específicamente una imagen de línea manuscrita.

## Casos de uso

- Transcripción de manuscritos hebreos medievales: el modelo convierte recortes de línea del Or. 10037 en texto hebreo con un CER del 2,85 % en el conjunto de desarrollo, lo que permite acelerar la catalogación de fondos de la British Library o la National Library of Israel.
- Investigación en humanidades digitales: generación de transcripciones preliminares de la *Mishneh Torah* para estudios textuales, con revisión humana posterior dado el WER del 12,55 %.
- Evaluación de métodos de aprendizaje con pocas etiquetas: sirve como referencia reproducible (semilla 44, fold 0) para comparar el método `exp44` de páginas no etiquetadas frente a entrenamiento supervisado clásico.
- Punto de partida para fine-tuning en otros manuscritos sefardíes: sus 5,33 millones de parámetros permiten reentrenar el modelo con pocas líneas transcritas en un equipo modesto.
- Integración en pipelines de digitalización de archivos: el modelo puede encadenarse tras un detector de líneas para transcribir páginas completas por lotes.
- Docencia y formación en HTR: por su tamaño reducido y licencia MIT, es adecuado para prácticas de la HTR Winter School y para experimentos de estudiantes sobre decodificación CTC.

## Benchmarks y rendimiento

El autor reporta una única métrica sobre el conjunto de desarrollo (2 páginas, 152 líneas, decodificación greedy):

| Conjunto | Metrica | Valor |
|---|---|---|
| Desarrollo (2 paginas, 152 lineas) | CER | 0,0285 |
| Desarrollo (2 paginas, 152 lineas) | WER | 0,1255 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo y no se reportan).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,33 millones de parámetros, ~21 MB en fp32), más el coste de las activaciones de imagen, que domina el consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso en inferencia por CPU.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no son adecuadas para un CRNN-CTC); el despliegue habitual sería con PyTorch o ONNX Runtime cargando los pesos safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp44-crnn-mishneh-ft-k9-f0-seed44 | 5.329.926 | no disponible | CER 0,0285 en desarrollo | MIT | Hugging Face |
| cyttic/exp44-crnn-mishneh-pre-k9-f0-seed44 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base del finetune) |
| Otros modelos CRNN-CTC para HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa identificable en la información proporcionada es el modelo previo del que proviene el ajuste fino. No se dispone de datos de benchmarks de modelos comparables de la misma categoría para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está especializado en un único manuscrito (Or. 10037, *Mishneh Torah*, escritura sefardí del siglo XV); su rendimiento fuera de ese corpus no está documentado.
- El WER del 12,55 % en desarrollo indica que, aunque la precisión por carácter es alta, las palabras completas requieren revisión humana en producción.
- Las métricas se calcularon sobre solo 2 páginas (152 líneas) y con decodificación greedy; el conjunto de prueba es muy pequeño y puede no representar la variabilidad del manuscrito completo.
- Riesgo de alucinación: en HTR no aplica el concepto de alucinación generativa, pero el decodificador CTC puede producir caracteres espurios o saltarse líneas en imágenes de baja calidad.
- No hay información sobre sesgos; el modelo está entrenado sobre un corpus histórico y su salida refleja la ortografía y el contenido del manuscrito.
- Las imágenes y los conjuntos sintéticos no se publican, lo que limita la reproducibilidad exacta del entrenamiento.
- Las transcripciones fuente están bajo CC BY-SA 4.0; aunque los pesos se publican con licencia MIT, conviene verificar la atribución de los datos al redistribuir derivados.
- No apto para generación de texto ni para tareas conversacionales: su pipeline no está definido en el Hub y su función es exclusivamente el reconocimiento de líneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f0-seed44
- Modelo base del finetune: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f0-seed44
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Imágenes del manuscrito: proyecto Ktiv, British Library / National Library of Israel (no se proporciona URL directa en la información disponible)
