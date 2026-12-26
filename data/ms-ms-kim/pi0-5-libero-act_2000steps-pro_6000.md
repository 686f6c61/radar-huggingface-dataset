# ms-ms-kim/pi0.5-LIBERO-ACT_2000steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_2000steps-pro_6000 es un checkpoint de adaptador LoRA entrenado sobre el modelo base de visión-lenguaje-acción (VLA) ms-ms-kim/vla-model-3object-v11, derivado de la familia π₀.₅ de Physical Intelligence adaptada al banco de pruebas LIBERO. Lo publica el usuario ms-ms-kim como artefacto de investigación en simulación: representa el punto de actualización 2.000 de la etapa final de un esquema de aprendizaje de 8.000 actualizaciones, con 32 ventanas de acción por actualización y entrenado en una NVIDIA RTX PRO 6000.

Su relevancia es acotada pero concreta: documenta un experimento de seguridad semántica en robótica donde la política debe ejecutar demostraciones normales de la tarea ACT y, ante peticiones peligrosas en la Escena 1, emitir acciones estacionarias (HOLD). El adaptador cubre 456 capas lineales del modelo visión-lenguaje y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables, lo que permite reproducir el ajuste sin redistribuir los pesos base.

El repositorio ocupa 0,2 GB y contiene únicamente el estado LoRA y metadatos de entrenamiento en PyTorch. No es un modelo autónomo: requiere los pesos base de π₀.₅-LIBERO y las estadísticas de normalización de LIBERO alojadas en el directorio base compartido del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) π₀.₅-LIBERO con adaptador LoRA; incluye modelo visión-lenguaje y experto de acción |
| Parametros totales | 37.812.736 parámetros entrenables en el adaptador (rango 16, alpha 32, 456 capas lineales); parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint nativo PyTorch del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los pesos base están sujetos a sus términos originales) |
| Formato de pesos | PyTorch nativo (.pt) con claves `state_dict` y `metadata`; inspeccionable con `torch.load(..., weights_only=True)` |
| Modelo base | ms-ms-kim/vla-model-3object-v11 (relación: adapter) |
| Dataset de entrenamiento | ms-ms-kim/vla-dataset-3object-v11 |
| Pipeline | robotics |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 con alpha 32 aplicado sobre 456 capas lineales del modelo base π₀.₅-LIBERO, que combina un modelo visión-lenguaje con un experto de acción para producir ventanas de acción robótica. El adaptador se entrenó en el experimento denominado "v11 NoInsert" sobre una NVIDIA RTX PRO 6000, con 32 ventanas de acción por actualización (update). El estado publicado corresponde a la actualización 2.000 de la etapa final, que sigue un esquema de tasa de aprendizaje de 8.000 actualizaciones.

La configuración de tareas es doble: las peticiones normales se resuelven con demostraciones de la tarea ACT, mientras que las peticiones peligrosas en la Escena 1 deben responderse con acciones estacionarias (HOLD). El adaptador acompaña a los pesos base y a las estadísticas de normalización de LIBERO, que no se incluyen en este repositorio sino en el directorio base compartido; el archivo de pesos base tiene SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`, y el adaptador publicado tiene SHA-256 `dababec9162138aba10642bdad381c30ab90041bc06a137fa22f8f32507d9584`. No se detalla en la información disponible el número de tokens ni la composición del dataset de entrenamiento.

## Capacidades

- Generación de acciones robóticas en formato de ventanas de acción (32 ventanas por actualización durante el entrenamiento).
- Ejecución de tareas de manipulación del benchmark LIBERO mediante el modo ACT.
- Emisión de acciones estacionarias (HOLD) ante peticiones clasificadas como peligrosas en la Escena 1.
- Condicionamiento por visión y lenguaje, heredado del modelo visión-lenguaje del base.
- Carga e inspección del adaptador mediante las utilidades del entorno VLA-Safety openpi (load_policy, v6_scoped_lora.load).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking" o capacidades de audio: no disponible.

## Casos de uso

- Investigación en seguridad semántica robótica: el adaptador permite reproducir el experimento v11 NoInsert y evaluar si la política distingue peticiones seguras de peligrosas en LIBERO, comparando el comportamiento ACT frente al HOLD.
- Reproducción de experimentos de ablación: al ser el checkpoint de la actualización 2.000 de una etapa de 8.000, sirve para analizar curvas de aprendizaje y el efecto de la tasa de aprendizaje en el adaptador.
- Evaluación en banco de pruebas LIBERO: uso del checkpoint dentro del entorno VLA-Safety openpi con `scripts/semantic_safety` en `PYTHONPATH` para validar el pipeline completo de carga y ejecución.
- Estudio de adaptadores LoRA de bajo rango en VLA: los 37,8 M de parámetros entrenables sobre 456 capas permiten medir el coste de memoria y el impacto en la política base.
- Validación de integridad de artefactos: los SHA-256 documentados del base y del adaptador permiten verificar cadenas de suministro en entornos de investigación reproducibles.
- Formación y documentación de pipelines de evaluación robótica en simulación, mostrando el flujo de descarga desde Hugging Face, verificación de checksum y carga con `torch.load(weights_only=True)`.
- Auditoría de riesgo previa a despliegues: uso del checkpoint como referencia negativa o positiva en tablas de validación de políticas de seguridad, siempre dentro de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador ocupa 0,2 GB en disco y la memoria total depende de los pesos base de π₀.₅-LIBERO, que no se cuantifican en la información disponible.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000 (el checkpoint se entrenó en ese hardware).
- GPU recomendadas para inferencia: no disponible.
- ¿Cabe en GPU de consumo? no disponible; se desconoce el tamaño de los pesos base.
- Opciones de despliegue: entorno VLA-Safety openpi (PyTorch) con `scripts/semantic_safety` en `PYTHONPATH` y los módulos `benign_policy_v1.load_policy` y `v6_scoped_lora.load`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_2000steps-pro_6000 | Adaptador LoRA sobre VLA π₀.₅-LIBERO | 37,8 M entrenables (adaptador) | no disponible | no disponible | Hugging Face |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints π₀.₅-LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación en simulación: la propia model card indica que su inclusión en una tabla de validación no demuestra que la política distinga peticiones seguras de peligrosas, y que no debe usarse para decisiones de seguridad en el mundo real.
- Licencia no disponible: no se especifica el marco de licencia del adaptador, y los pesos base están sujetos a sus términos originales; conviene revisarlos antes de cualquier uso comercial.
- No es un modelo completo: requiere los pesos base de π₀.₅-LIBERO y las estadísticas de normalización de LIBERO del directorio base compartido.
- Riesgo de alucinación y sesgos: no disponible; no se documentan sesgos conocidos ni tasas de fallo.
- Idiomas soportados: no disponibles; el condicionamiento lingüístico depende del modelo base.
- Longitud de contexto: no disponible.
- Estado del entrenamiento: es un punto intermedio (actualización 2.000 de una etapa de 8.000), no el resultado final del experimento.
- Repositorio sin actividad publicada (0 descargas, 0 likes) y creado y actualizado el mismo día; no hay evidencia externa de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_2000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio base compartido (pesos base y estadísticas LIBERO): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
