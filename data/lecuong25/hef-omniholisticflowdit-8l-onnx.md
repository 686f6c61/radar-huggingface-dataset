# lecuong25/HEF-OmniHolisticFlowDiT-8L-ONNX

## Resumen

HEF-OmniHolisticFlowDiT-8L-ONNX es un modelo de síntesis de movimiento y expresión facial para avatares 3D en formato VRM, desarrollado por Le Cuong dentro del proyecto de investigación abierta Holistic-Embodied-Flow (HEF). No es un modelo de lenguaje: es un Diffusion Transformer (DiT) de flujo rectificado (rectified flow) que genera, a partir de una condición semántica y cinemática de 144 dimensiones, un estado completo de 381 dimensiones a 30 Hz que cubre los 55 huesos canónicos VRM y 52 unidades de acción facial FACS asimétricas.

El modelo resuelve el problema de la animación holística de avatares: coordinar cuerpo, manos (incluidos 30 joints de dedos), cara y ojos en una única salida coherente, evitando la auto-colisión y el sangrado de esclerótica. La variante 8L es la versión de escritorio de la etapa 1 (`HEF-Omni-Full55-v3`), con 86,09 MB de pesos ONNX más pesos PyTorch, destilación de consistencia a 2 pasos y un error MPJPE declarado de 0,80 cm.

Su relevancia actual reside en que ofrece inferencia en CPU con latencia de aproximadamente 275 ms por chunk de 32 fotogramas y paridad numérica con PyTorch (4,77e-07), lo que permite desplegar animación de avatares en tiempo real sin GPU dedicada. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de flujo rectificado con destilación de consistencia a 2 pasos; 8 capas |
| Parametros totales | no disponible (pesos ONNX de 86,09 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa chunks de 32 fotogramas a 30 Hz) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; se menciona ONNX Runtime con CUDA y CPU) |
| Idiomas soportados | no disponible (modelo no linguistico; la condicion incluye prosodia de audio) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y pesos PyTorch |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de 8 capas que aplica rectified flow matching sobre un espacio de estado acoplado. La entrada de condicionamiento tiene 144 dimensiones e integra la condición semántica/cinemática estructurada de `HEF-Omni-Full55-v3`, un puente latente de 32 dimensiones (`LatentOmniBridge`), prosodia de audio causal, una máscara estricta de bloqueo de mandíbula en estado `[listen]` y un estado de liberación de pose `[PREV_TURN]`. La salida es un vector de 381 dimensiones a 30 Hz que descompone en 55 huesos VRM (incluidos clavículas, muñecas y piernas de 3 grados de libertad, y 30 joints de dedos con oposición de pulgar) y 61 dimensiones de control facial y ocular (52 FACS asimétricas más 9 dimensiones de mandíbula, ojos y dilatación de pupila).

La innovación técnica principal es la destilación de consistencia que reduce la generación a 2 pasos, junto con un módulo bilateral anti-auto-colisión de 4 capas y un despeje SDF por avatar que reporta 0,00 % de penetración de falda y manos/antebrazos. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Síntesis de movimiento corporal completo para 55 huesos VRM, incluidos dedos, clavículas, muñecas y extremidades inferiores.
- Generación de expresiones faciales con 52 unidades FACS asimétricas.
- Control ocular directo: rotación de ojos izquierdo y derecho, dilatación de pupila y apertura de párpados.
- Sincronización con prosodia de audio causal y máscara de bloqueo de mandíbula en modo escucha.
- Coherencia multi-turno mediante el estado `[PREV_TURN]` de liberación de pose.
- Anti-auto-colisión geométrica con despeje SDF por avatar.
- Salida a 30 Hz en chunks de 32 fotogramas.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; es un modelo generativo de movimiento.

## Casos de uso

- Avatares de compañía en tiempo real: el modelo genera cuerpo, cara y ojos de forma coordinada a 30 Hz, adecuado para aplicaciones de escritorio con inferencia en CPU.
- VTubers y streaming: la sincronización con prosodia de audio y la máscara de bloqueo de mandíbula permiten animar un avatar VRM a partir de la voz del streamer.
- Previsualización de animación 3D: los 55 huesos y 52 FACS permiten generar keyframes de referencia antes de un rigging manual, con 0,80 cm de MPJPE.
- Agentes encarnados en entornos virtuales: el condicionamiento semántico de 144 dimensiones permite dirigir el movimiento mediante instrucciones de alto nivel.
- Aplicaciones web ligeras: la variante WebLite de 20,73 MB y 4.707 FPS en CPU sirve para desplegar animación en navegador; la variante 8L se reserva para escritorio.
- Investigación en animación generativa: la paridad ONNX/PyTorch de 4,77e-07 facilita la reproducibilidad y la comparación de pipelines.

## Benchmarks y rendimiento

| Modelo | Huella | MPJPE 2 pasos (55 huesos) | MAE 52-FACS | MAE ocular | Latencia CPU / FPS | Paridad ORT vs PyTorch |
|---|---|---|---|---|---|---|
| OmniHolisticFlowDiT-8L (escritorio) | 86,09 MB | 0,80 cm (4,2x frente a 3,39 cm) | 0,0050 | 0,05° | ~275 ms / chunk de 32 fotogramas | 4,77e-07 |
| OmniHolisticFlowDiT-4L-WebLite | 20,73 MB (4,15x más ligero) | 1,01 cm (3,7x frente a 3,78 cm) | 0,0060 | 0,05° | 0,212 ms/fotograma (4.707 FPS) | 4,77e-07 |

Los datos proceden de la model card del autor. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en CPU con ONNX Runtime y también admite `CUDAExecutionProvider`.
- GPU recomendadas: no especificadas; cualquier GPU compatible con ONNX Runtime CUDA puede acelerar la inferencia.
- Cabe en GPU de consumo: sí, dado el tamaño de 86,09 MB de pesos; no se detalla el modelo mínimo.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), pesos PyTorch nativos y el estudio de reproducción VRM del repositorio GitHub.
- Latencia: aproximadamente 275 ms por chunk de 32 fotogramas en CPU para la variante 8L; 0,212 ms por fotograma (4.707 FPS) para la variante WebLite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEF-OmniHolisticFlowDiT-8L | no disponible (86,09 MB) | 381D a 30 Hz, chunks de 32 fotogramas | MPJPE 0,80 cm; FACS MAE 0,0050 | Apache 2.0 | Hugging Face y GitHub |
| HEF-OmniHolisticFlowDiT-4L-WebLite | no disponible (20,73 MB) | 381D a 30 Hz | MPJPE 1,01 cm; FACS MAE 0,0060 | Apache 2.0 | Hugging Face |
| Otros modelos de síntesis de movimiento para avatares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos de terceros comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no es un LLM: no genera texto, código ni respuestas conversacionales.
- No se documentan sesgos conocidos ni evaluación de equidad; el entrenamiento y la composición del dataset no están disponibles.
- Riesgo de alucinación geométrica: aunque se reporta 0,00 % de penetración, no hay validación independiente de esos porcentajes.
- La salida está limitada a avatares VRM de 55 huesos y al esquema FACS de 52 unidades; no cubre otros rigs.
- El condicionamiento depende de prosodia de audio y de un estado multi-turno, lo que exige un pipeline de integración específico.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias del repositorio GitHub.
- No hay datos publicados sobre latencia en GPU ni sobre consumo de memoria en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-8L-ONNX
- Repositorio GitHub del proyecto: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Demo de vídeo 4 vistas: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-8L-ONNX/resolve/main/demo_4view.mp4
- Keyframe de demostración: https://huggingface.co/lecuong25/HEF-OmniHolisticFlowDiT-8L-ONNX/resolve/main/keyframe_4view.jpg
