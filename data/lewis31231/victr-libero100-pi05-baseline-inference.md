# Lewis31231/victr-libero100-pi05-baseline-inference

## Resumen

VICTR LIBERO-100 — pi0.5 non-ICL baseline es un checkpoint de inferencia para robótica publicado por Lewis31231, asociado al artículo VICTR (arXiv:2611.08698). Se trata de una política de control robótico basada en el modelo pi0.5, entrenada y evaluada sobre el benchmark LIBERO-100, y empaquetada específicamente para reproducir la fila correspondiente de la Tabla III del paper. No es un modelo de lenguaje generalista, sino un artefacto de evaluación con pesos afinados listos para rollout en entornos simulados.

El repositorio contiene únicamente los parámetros (`params/`), los assets de normalización y los metadatos del checkpoint en formato Orbax; se excluyen el estado del optimizador y el estado reanudable de entrenamiento. Según el autor, los parámetros afinados son completos y no requieren un checkpoint base de pi0.5 separado para inferencia. El horizonte de acción configurado es 10 y la configuración de política es `pi05_libero100_seed123`, con directorio de checkpoint `9999`.

Su relevancia es acotada pero concreta: sirve como baseline "non-ICL" para comparar contra métodos de in-context learning en robótica dentro del benchmark LIBERO-100, con un resultado registrado de 567 rollouts exitosos de 1.500. El tamaño del repositorio es de 12,4 GB y la licencia no está declarada, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política pi0.5; detalles arquitectónicos no especificados en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en formato Orbax, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin soporte lingüístico declarado) |
| Licencia | no disponible |
| Formato de pesos | Orbax checkpoint (directorio `params/`), con metadatos `FILES.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se indica que se trata de una política pi0.5, con configuración `pi05_libero100_seed123` y horizonte de acción de 10 pasos. El checkpoint corresponde al paso `9999` de entrenamiento y se distribuye como pesos de inferencia en formato Orbax, sin estado del optimizador ni estado reanudable.

El entrenamiento se enmarca en el benchmark LIBERO-100 con un reparto de tareas 70/30 y una división de demostraciones de 40/10 entre query y context, según la guía de evaluación del repositorio `ai4ce/VICTR` en la rama `IC-VFE`. No se especifican en la información disponible el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá de su rol como baseline non-ICL frente a métodos de in-context learning.

## Capacidades

- Control robótico por imitación: ejecuta políticas de acción sobre tareas del benchmark LIBERO-100 con horizonte de acción de 10 pasos.
- Evaluación reproducible: integrado con el downloader oficial que fija revisiones inmutables y verifica cada archivo de pesos mediante SHA256.
- Baseline comparativo: diseñado para contrastar contra variantes con in-context learning dentro del mismo benchmark.
- Inferencia sin checkpoint base: los parámetros afinados son autocontenidos según el autor.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de resultados del paper VICTR: ejecutar el pipeline de evaluación de la rama `IC-VFE` para verificar los 567/1.500 rollouts exitosos registrados en la Tabla III.
- Baseline en experimentos de in-context learning robótico: usar este checkpoint como referencia no-ICL al comparar métodos que incorporan demostraciones en contexto.
- Validación de infraestructura de evaluación: servir como caso de prueba para pipelines que requieren CUDA, OpenGL/EGL y verificación SHA256 de pesos.
- Estudio de políticas pi0.5 sobre LIBERO-100: analizar el comportamiento de una política afinada con semilla 123 y horizonte de acción 10 en el reparto 70/30 de tareas.
- Desarrollo de herramientas de descarga y verificación: el inventario `FILES.json` y `SHA256SUMS` permite construir y testear sistemas de integridad de artefactos.
- Investigación en simulación robótica: emplear el checkpoint en entornos LIBERO para estudiar transferencia y robustez de políticas de imitación, siempre que se cumplan los requisitos de GPU y renderizado.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| LIBERO-100 (Tabla III, VICTR) | Rollouts exitosos | 567 / 1.500 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior orientativa del espacio en disco necesario para los pesos.
- GPU recomendadas: no especificadas; la guía exige recursos GPU, CUDA y OpenGL/EGL.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el flujo oficial es clonar `ai4ce/VICTR` (rama `IC-VFE`), instalar los entornos descritos y ejecutar `python libero100/download.py all`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que las pruebas de regresión en CPU pasan, pero que no se ha completado una reproducción completa en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VICTR LIBERO-100 pi0.5 non-ICL baseline | no disponible | no disponible | 567/1.500 rollouts (LIBERO-100) | no disponible | Hugging Face |
| Variantes ICL de VICTR | no disponible | no disponible | no disponible en la información proporcionada | no disponible | referenciadas en el paper |
| Otras políticas pi0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial sin autorización explícita del autor.
- Ámbito restringido: es un checkpoint de inferencia para evaluación en LIBERO-100, no un modelo de propósito general.
- Reproducción incompleta: el autor reconoce que no se ha completado una reproducción completa en GPU; solo hay pruebas de regresión en CPU.
- Dependencias pesadas: requiere CUDA, OpenGL/EGL y recursos GPU, además de descargar demostraciones LIBERO desde la fuente oficial.
- Estado de entrenamiento excluido: no permite reanudar entrenamiento ni inspeccionar el optimizador.
- Sin datos de sesgos, alucinación o cobertura lingüística: no aplicables o no documentados para este artefacto.
- Resultado de referencia único: 567/1.500 rollouts sin intervalos de confianza ni desglose por tarea en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-pi05-baseline-inference
- Paper VICTR: https://arxiv.org/abs/2611.08698
- Guía de evaluación LIBERO-100: https://github.com/ai4ce/VICTR/blob/IC-VFE/libero100/README.md
- Repositorio VICTR (rama IC-VFE): https://github.com/ai4ce/VICTR
