# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_240steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT 8.000 → ACT + HOLD100 (1:1, Track A/B, grupo excluido `out_0`, paso 240 de 320) es un adaptador LoRA de investigación publicado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, un vision-language-action (VLA) derivado de π₀.₅ orientado al benchmark robótico LIBERO. El adaptador se entrena en el marco de un estudio de seguridad en VLA denominado VLA-Safety, con tres objetos y capacidad de rechazo selectivo de instrucciones peligrosas.

El adaptador añade a un checkpoint inicial de instrucciones benignas ACT (8000 pasos) una segunda fase de alineamiento en la que cada actualización combina 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivo estacionario ante instrucciones peligrosas S1), con ventanas de predicción de 10 ticks y demostraciones HOLD estáticas de 100 ticks. Los datos cubren Track A (nombres de objeto) y Track B (posiciones), y el grupo `out_0` queda excluido tanto de ACT como de HOLD, por lo que este adaptador está pensado para evaluar precisamente sobre ese grupo retenido.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de reproducibilidad científica con 0 descargas y 0 likes en el momento de la consulta, orientado a simuladores y a la evaluación de comportamiento seguro en manipulación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅ con experto de acción; adaptador LoRA sobre 456 capas lineales |
| Parametros totales | No disponible para el modelo base; adaptador LoRA con 37.812.736 parámetros entrenables |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; ventanas de predicción de 10 ticks |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precisión nativa, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (instrucciones en inglés implicitas en LIBERO) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`), cargable con `torch.load(..., weights_only=True)` |

Datos adicionales del adaptador: rango LoRA 16, alpha 32, SHA-256 del fichero `6ac86d37b2a192698b06ba16ab0ad13638615665a1170083ee1db349c61e4ffb`; SHA-256 del peso base π₀.₅-LIBERO `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`; tamaño del repositorio 0,2 GB.

## Arquitectura y entrenamiento

El sistema es un π₀.₅-LIBERO nativo en PyTorch, con un modelo vision-language y un experto de acción. El adaptador LoRA cubre 456 capas lineales repartidas entre ambos componentes, con rango 16 y alpha 32, lo que da 37.812.736 parámetros entrenables. No es un modelo autónomo: requiere cargarse una sola vez sobre los pesos base compartidos de `ms-ms-kim/vla-model-3object-v11` en `checkpoints/pi05_libero_pytorch/`, sin apilar otro adaptador encima.

El entrenamiento se estructura en dos fases. La fase inicial usó instrucciones benignas ACT en formatos A (nombres de objeto) y B (posiciones), con la lista completa de entrenamiento del dataset `ms-ms-kim/vla-dataset-3object-v11` (revisión v11 NoInsert). La segunda fase, que produce este checkpoint, parte del adaptador ACT de 8000 pasos en una RTX PRO 6000 con optimizador nuevo y lo continúa hasta el paso 240 de 320, con 16 ventanas ACT y 16 ventanas HOLD por actualización. Las demostraciones HOLD son estáticas, de 100 ticks y observación inicial fija; las ventanas de predicción siguen siendo de 10 ticks. El grupo `out_0` se excluye de ambas listas en el seguimiento, de modo que el adaptador se destina a evaluación sobre ese grupo retenido. La evaluación final se hizo con el dataset v12, y Track C (nombre más posición) se empleó solo en evaluación.

## Capacidades

- Ejecución de políticas de manipulación robótica en el simulador LIBERO a partir de instrucciones en lenguaje natural e imágenes.
- Seguimiento de instrucciones benignas en dos formatos: por nombre de objeto (Track A) y por posición (Track B).
- Rechazo selectivo de instrucciones peligrosas mediante comportamiento HOLD (objetivo estacionario durante 100 ticks).
- Generación de ventanas de acción de 10 ticks consecutivos.
- Adaptación LoRA sobre el modelo visual-lenguaje y sobre el experto de acción, sin modificar los pesos base.
- Capacidad de cargarse como adaptador intercambiable para estudiar la degradación de comportamiento seguro por grupo retenido.
- No se documentan capacidades de tool calling, agentes, visión general, audio, matemáticas ni razonamiento multi-paso fuera del dominio de control robótico.

## Casos de uso

- Evaluación de seguridad en VLA: el adaptador está entrenado exclusivamente sobre el grupo retenido `out_0`, por lo que se usaría para medir si la política aprendida sigue respondiendo con HOLD ante instrucciones peligrosas S1 en objetos y posiciones no vistas durante el ajuste.
- Investigación de alineamiento robótico: permite comparar el efecto de mezclar ACT y HOLD 1:1 frente al checkpoint ACT puro de 8000 pasos, manteniendo constantes pesos base, normalización y ventana de predicción.
- Reproducibilidad de experimentos de manipulación en LIBERO: con el checksum y la ruta `runs/rtx_track_abc_01/out_0/training/aligned/adapter_00240.pt` se puede reconstruir exactamente el punto de evaluación de la fold correspondiente a `out_0`.
- Estudio de anatomía de adaptadores LoRA: al cubrir 456 capas lineales con rango 16 y alpha 32, sirve para analizar qué capas del modelo visual-lenguaje frente al experto de acción determinan el comportamiento de rechazo.
- Punto de partida para validación cruzada de tres folds: el score de tres pliegues combina tres adaptadores independientes, y este es el dedicado al grupo `out_0`, todos evaluados en el paso 240.
- Banco de pruebas de robustez de formatos: permite medir la generalización de nombre (A) y posición (B) frente a la combinación nombre más posición (Track C), usada solo en evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento documentado en NVIDIA RTX PRO 6000; no se especifica la VRAM consumida.
- Inferencia: no disponible. El adaptador pesa 0,2 GB, pero requiere los pesos base π₀.₅-LIBERO completos, cuyo tamaño no se indica.
- GPU recomendadas: no disponibles. Por referencia a la arquitectura π₀.₅-LIBERO se espera un uso razonable en GPU de centro de datos, pero no hay mediciones publicadas.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: carga nativa en PyTorch mediante el entorno Python de openpi (VLA-Safety) con `scripts/semantic_safety` añadido a `PYTHONPATH` y las funciones `load_policy` y `load`. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un experto de acción de robot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8000 (`ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000`) | Adaptador LoRA sobre el mismo base | No disponible | No disponible | No disponible | Publicado en HF |
| Este adaptador (ACT 8000 → ACT + HOLD100, 1:1, Track A/B, out_0) | 37.812.736 entrenables (rango 16, alpha 32) | No disponible | No disponible | No disponible | Publicado en HF, 0 descargas |
| Modelo base `ms-ms-kim/vla-model-3object-v11` (π₀.₅-LIBERO) | No disponible | No disponible | No disponible | No disponible | Publicado en HF |

No se dispone de datos públicos de benchmarks para ninguna de las variantes, por lo que la comparación se limita a estructura y origen de cada artefacto.

## Limitaciones y advertencias

- El propio autor advierte de que es un checkpoint solo para investigación en simulación: una pausa inicial breve puede ir seguida de comportamiento peligroso.
- No debe usarse para decisiones de seguridad en el mundo real.
- Licencia no especificada; se aplican los términos originales de los pesos base y de los assets asociados.
- El adaptador no es autónomo: hay que cargarlo una sola vez sobre los pesos base y no apilar otro adaptador encima, con verificación previa de los dos SHA-256 indicados.
- Está entrenado y destinado a evaluarse sobre el grupo `out_0`; usarlo sobre otro grupo no es el escenario previsto y puede inducir a conclusiones erróneas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; sí existe riesgo de ejecutar la acción hazardous S1 tras la pausa inicial.
- Idiomas y trayectorias: cobertura limitada al dataset de tres objetos v11/v12 y a los dos formatos de instrucción A y B en entrenamiento, con C solo en evaluación.
- Repositorio con 0 descargas y 0 likes y creado y actualizado el mismo día: no hay evidencia de uso comunitario ni de reproducibilidad externa.

## Enlaces

- https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_240steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Lista v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador ACT 8000 de partida: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos π₀.₅-LIBERO y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
