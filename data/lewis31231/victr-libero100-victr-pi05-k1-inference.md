# Lewis31231/victr-libero100-victr-pi05-k1-inference

## Resumen

VICTR LIBERO-100 — VICTR-pi0.5, k=1 es un checkpoint de inferencia para políticas robóticas (visuomotor policies) publicado por el usuario Lewis31231 y asociado al artículo VICTR (arXiv:2611.08698). Se trata de un ajuste fino sobre la base pi0.5 orientado a tareas de manipulación del benchmark LIBERO-100, empaquetado específicamente para reproducir la fila correspondiente a la Tabla III del paper citado. No es un modelo de lenguaje general: es un artefacto de investigación en robótica que combina una política de acción con un mecanismo de recuperación visual (VFE, visual feature extraction) para estimar progreso en la tarea.

El paquete contiene únicamente los parámetros ajustados (`params/`), los assets de normalización y los metadatos del checkpoint Orbax, excluyendo el estado del optimizador y el estado reanudable de entrenamiento. Según la model card, no es necesario disponer de un checkpoint base de pi0.5 separado para la inferencia, ya que los parámetros ajustados son completos. El horizonte de acción es de 10 pasos y la configuración declarada es `pi05_victr_libero100_dino_progress_k1_4gpu`, con el checkpoint en el directorio `4999`.

Su relevancia es acotada y muy específica: sirve para reproducir un resultado experimental concreto (688 de 1.500 rollouts exitosos registrados en la Tabla III) dentro del ecosistema de evaluación LIBERO-100 del repositorio ai4ce/VICTR, rama IC-VFE. El tamaño del repositorio es de 12,4 GB, lo que refleja el peso de los parámetros de la política más los assets, aunque no se detalla el número de parámetros del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora pi0.5 con recuperación visual VICTR (VFE); no se detalla la arquitectura interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de acción: 10 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en formato Orbax, sin cuantización declarada) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | Orbax checkpoint (directorio `params/` + assets de normalización + metadatos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un ajuste fino de pi0.5 (configuración `pi05_victr_libero100_dino_progress_k1_4gpu`) sobre el benchmark LIBERO-100. El nombre de la configuración sugiere el uso de características DINO para la estimación de progreso, integradas en el mecanismo VICTR de recuperación. El checkpoint corresponde al directorio `4999` de un entrenamiento distribuido en 4 GPU.

El mecanismo VICTR combina distancias visuales y de progreso, cada una estandarizada (z-scored) por separado, con pesos iguales y k=1 para la recuperación en línea del progreso de la consulta (online query progress). Para ello requiere un VFE de LIBERO emparejado, publicado como artefacto separado (`victr-libero100-ic-vfe-inference`). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se trata de un ajuste supervisado sobre demostraciones de LIBERO-100 con un split declarado de 70/30 de tareas y 40/10 de consulta/contexto de demostraciones.

## Capacidades

- Ejecución de políticas visuomotoras para tareas de manipulación del benchmark LIBERO-100.
- Estimación de progreso en línea mediante recuperación visual (VICTR) combinando distancias visuales y de progreso con k=1.
- Generación de secuencias de acción con horizonte de 10 pasos.
- Integración con el pipeline de evaluación oficial de LIBERO-100 (rama IC-VFE del repositorio ai4ce/VICTR).
- Reproducción del resultado experimental de la Tabla III del paper VICTR (688/1.500 rollouts exitosos).
- No se documentan capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Reproducción de resultados académicos: ejecutar el checkpoint con el pipeline `libero100/download.py all` y los comandos de rollout del repositorio para verificar los 688/1.500 rollouts exitosos de la Tabla III, lo que permite auditar el paper de forma independiente.
- Evaluación comparativa de políticas robóticas: usar este checkpoint como referencia pi0.5+VICTR frente a otras variantes (por ejemplo, sin recuperación o con otros valores de k) sobre el mismo split 70/30 de LIBERO-100.
- Investigación en recuperación visual para control: estudiar cómo afecta la combinación z-scored de distancias visuales y de progreso con pesos iguales al éxito de la política en tareas de manipulación de largo horizonte.
- Desarrollo de sistemas de estimación de progreso: reutilizar el VFE emparejado y el esquema de recuperación k=1 como componente para monitorizar el avance en tareas robóticas multi-etapa.
- Docencia y formación en robótica de manipulación: emplear el paquete como ejemplo reproducible de ajuste fino de una política visuomotora con evaluación estandarizada, dado que incluye assets de normalización y metadatos completos.
- Integración en pipelines de evaluación automatizada: el downloader fija revisiones inmutables y verifica cada peso con SHA256, lo que facilita incorporar el checkpoint a un sistema de CI que valide reproducibilidad de resultados experimentales.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| LIBERO-100 (Tabla III de VICTR) | Rollouts exitosos | 688 / 1.500 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,4 GB, lo que da una cota inferior orientativa del peso de los parámetros, pero no se detalla el consumo en ejecución.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizó en 4 GPU y la evaluación requiere CUDA y OpenGL/EGL.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante el pipeline de evaluación del repositorio ai4ce/VICTR (rama IC-VFE) con el downloader oficial.
- Latencia y throughput: no disponibles. La model card indica que las pruebas de regresión en CPU pasan, pero que no se ha completado una reproducción completa en GPU desde cero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VICTR LIBERO-100 — VICTR-pi0.5, k=1 | no disponible | no disponible (horizonte de acción 10) | 688/1.500 rollouts (Tabla III) | no disponible | Hugging Face (Lewis31231) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (políticas visuomotoras para LIBERO-100) que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de investigación altamente específico: solo es válido para el benchmark LIBERO-100 y el pipeline de evaluación de la rama IC-VFE; no es un modelo de propósito general.
- Requiere un artefacto adicional emparejado (el VFE de LIBERO, `victr-libero100-ic-vfe-inference`) para la recuperación en línea del progreso; sin él, el mecanismo VICTR no funciona según lo descrito.
- Dependencia estricta de revisiones inmutables de modelos y de la verificación SHA256; cualquier desviación en dependencias, preprocesado o comandos de rollout puede invalidar la reproducibilidad.
- La reproducción completa en GPU no se ha completado según la model card; solo hay pruebas de regresión en CPU, lo que introduce incertidumbre sobre el comportamiento exacto en un entorno GPU limpio.
- El paquete excluye el estado del optimizador y el estado reanudable de entrenamiento, por lo que no sirve para continuar el entrenamiento, solo para inferencia.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque el modelo no es lingüístico; los riesgos relevantes son de robustez en entornos físicos y de generalización fuera del split de evaluación.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-11), lo que sugiere ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-victr-pi05-k1-inference
- VFE emparejado: https://huggingface.co/Lewis31231/victr-libero100-ic-vfe-inference
- Paper VICTR: https://arxiv.org/abs/2611.08698
- Guía de evaluación LIBERO-100 (rama IC-VFE): https://github.com/ai4ce/VICTR/blob/IC-VFE/libero100/README.md
- Repositorio de código: https://github.com/ai4ce/VICTR (rama IC-VFE)
