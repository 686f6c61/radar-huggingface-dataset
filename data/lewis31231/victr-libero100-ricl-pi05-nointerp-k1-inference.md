# Lewis31231/victr-libero100-ricl-pi05-nointerp-k1-inference

## Resumen

VICTR LIBERO-100 — RICL-pi0.5 without action interpolation, k=1 es un checkpoint de inferencia para robótica publicado por el usuario Lewis31231 en Hugging Face. Se trata de un ajuste fino del modelo pi0.5 (política visión-lenguaje-acción) orientado a tareas de manipulación sobre el benchmark LIBERO-100, desarrollado en el marco del trabajo VICTR (arXiv:2611.08698). El paquete contiene únicamente los parámetros ajustados, los assets de normalización y los metadatos del checkpoint Orbax, sin estado de entrenamiento reanudable ni optimizador.

El modelo corresponde a la configuración `pi05_ricl_libero100_dino_k1_no_action_interpolation`, con un horizonte de acción de 10 y sin interpolación de acciones, y sirve para reproducir el resultado de la Tabla III del paper: 618 rollouts exitosos de 1.500. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de evaluación reproducible para investigar políticas robóticas con condicionamiento visual (VFE) y aprendizaje por imitación con contexto (RICL).

La información pública disponible es muy limitada: no se declaran licencia, idiomas ni arquitectura detallada, y el repositorio pesa 12,4 GB. La evaluación requiere CUDA, OpenGL/EGL y GPU, y el autor advierte de que no se ha completado una reproducción completa en GPU desde cero, aunque las pruebas de regresión en CPU pasan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política visión-lenguaje-acción basada en pi0.5, según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax checkpoint (directorio `params/` con metadatos Orbax) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un ajuste fino de pi0.5, una política visión-lenguaje-acción, sobre el benchmark LIBERO-100. La configuración concreta es `pi05_ricl_libero100_dino_k1_no_action_interpolation`, lo que indica el uso de características DINO para el condicionamiento visual, un valor k=1 y la ausencia de interpolación de acciones. El horizonte de acción es 10. No se detallan en la información disponible el número de parámetros, la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO.

El entrenamiento se enmarca en el método VICTR descrito en arXiv:2611.08698, con una partición de tareas 70/30 y una partición de demostraciones consulta/contexto de 40/10, según la guía de evaluación del repositorio `ai4ce/VICTR` en la rama `IC-VFE`. El checkpoint corresponde al directorio `9999` y contiene solo los parámetros ajustados completos, de modo que no requiere un checkpoint base de pi0.5 separado para inferencia. No se especifican innovaciones técnicas adicionales más allá de las citadas.

## Capacidades

- Control robótico de manipulación: genera acciones motoras para tareas de LIBERO-100 a partir de observaciones visuales e instrucciones.
- Condicionamiento visión-lenguaje-acción: integra entrada visual (con características DINO) y lenguaje para producir secuencias de acción.
- Ejecución de rollouts de evaluación: diseñado para reproducir la Tabla III del paper VICTR con 618/1.500 rollouts exitosos.
- Horizonte de acción de 10 pasos, sin interpolación de acciones.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento extendido.
- No se documentan capacidades de visión general, audio ni generación de texto libre.

## Casos de uso

- Reproducción de resultados académicos: ejecutar la evaluación de la Tabla III del paper VICTR siguiendo la guía de LIBERO-100 para verificar los 618/1.500 rollouts exitosos reportados.
- Investigación en políticas robóticas: servir como punto de partida para estudiar el efecto del condicionamiento visual con DINO y del valor k=1 en tareas de manipulación.
- Comparación de métodos de imitación: usar el checkpoint como referencia frente a otras variantes de pi0.5 o configuraciones RICL en el mismo split 70/30 de LIBERO-100.
- Desarrollo de pipelines de evaluación reproducible: integrar el downloader con verificación SHA256 y las revisiones inmutables en flujos de CI para validar pesos y resultados.
- Estudio del efecto de la interpolación de acciones: comparar esta variante sin interpolación con configuraciones alternativas para medir su impacto en la tasa de éxito.
- Docencia y formación en robótica: emplear el entorno LIBERO-100 y este checkpoint para prácticas de evaluación de políticas visión-lenguaje-acción en GPU.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LIBERO-100 (Tabla III de VICTR) | Rollouts exitosos | 618/1.500 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 12,4 GB y el tamaño de los parámetros no se detalla.
- GPU recomendadas: no disponible; se requiere CUDA y OpenGL/EGL, sin modelos concretos especificados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo oficial usa el repositorio `ai4ce/VICTR` (rama `IC-VFE`) con el script `libero100/download.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota del autor: las pruebas de regresión en CPU pasan, pero no se ha completado una reproducción completa en GPU desde cero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VICTR LIBERO-100 RICL-pi0.5 k=1 | no disponible | no disponible | 618/1.500 rollouts en LIBERO-100 | no disponible | Hugging Face (12,4 GB) |
| pi0.5 base | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otras variantes RICL de VICTR | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Información muy escasa: no se declaran licencia, idiomas, número de parámetros ni arquitectura detallada, lo que impide evaluar su idoneidad para uso comercial.
- Restricciones de uso comercial: al no especificarse licencia, no puede asumirse permiso de uso comercial.
- Ámbito restringido: es un checkpoint de inferencia para evaluación en LIBERO-100, no un modelo de propósito general; no debe emplearse fuera de su dominio robótico previsto.
- Reproducibilidad incompleta: el autor indica que no se ha completado una reproducción completa en GPU desde cero, aunque las pruebas de regresión en CPU pasan.
- Dependencias exigentes: requiere CUDA, OpenGL/EGL y recursos GPU, además de descargar las demostraciones de LIBERO desde la fuente oficial y construir los corpus derivados localmente.
- Sin estado de entrenamiento: el paquete excluye optimizador y estado reanudable, por lo que no sirve para continuar el entrenamiento.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; en robótica, los fallos se manifiestan como acciones incorrectas o rollouts fallidos.
- Verificación de integridad: conviene usar `FILES.json` y `SHA256SUMS` para validar los pesos antes de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-ricl-pi05-nointerp-k1-inference
- Paper VICTR: https://arxiv.org/abs/2611.08698
- Guía de evaluación LIBERO-100 (rama IC-VFE): https://github.com/ai4ce/VICTR/blob/IC-VFE/libero100/README.md
- Repositorio VICTR: https://github.com/ai4ce/VICTR
