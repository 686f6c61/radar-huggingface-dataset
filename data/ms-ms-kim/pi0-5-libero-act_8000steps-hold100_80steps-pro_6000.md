# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_80steps-pro_6000

## Resumen

π₀.₅-LIBERO (variante ACT 8.000 → HOLD100, paso 80 de 320) es un adaptador LoRA de tipo vision-language-action (VLA) publicado por el usuario de Hugging Face ms-ms-kim. Se apoya en el modelo base ms-ms-kim/vla-model-3object-v11 y sobre el conjunto de datos ms-ms-kim/vla-dataset-3object-v11, y forma parte de un estudio de seguridad denominado "VLA-Safety three-object selective refusal". El repositorio ocupa 0,2 GB y contiene un único fichero de estado LoRA (`pi0.5-LIBERO-ACT_8000steps-HOLD100_80steps-pro_6000.pt`).

El término ACT designa demostraciones benignas de las categorías S1 y S2, mientras que HOLD designa objetivos estacionarios para instrucciones S1 peligrosas. El entrenamiento partió del adaptador ACT de 8.000 pasos y continuó con un optimizador nuevo, alimentado íntegramente con ventanas HOLD (32 muestras por actualización, 100 ticks por demostración estática y ventanas de predicción de 10 ticks). La validación seleccionó la actualización número 12 para esta condición. Por su naturaleza, es un artefacto de investigación en simulación (LIBERO) más que un modelo desplegable en robótica real.

Es relevante para investigadores en aprendizaje por imitación y seguridad en robótica que necesiten reproducir experimentos de rechazo selectivo de instrucciones peligrosas sobre un backbone VLA de π₀.₅, o auditar cómo un ajuste LoRA de bajo rango condiciona el comportamiento del action expert.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone π₀.₅ vision-language-action (base ms-ms-kim/vla-model-3object-v11) con adaptador LoRA en 456 capas lineales del modelo vision-language y del action expert |
| Parámetros totales | No disponible (adaptador de 37.812.736 parámetros entrenables; tamaño del backbone no disponible) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (artefacto nativo en PyTorch, sin GGUF publicada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se indican "original terms apply to the base weights and assets") |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA nativo en PyTorch, con rango 16, alpha 32 y 37.812.736 parámetros entrenables, distribuidos sobre 456 capas lineales del modelo vision-language y del action expert de π₀.₅. El fichero publicado contiene el estado LoRA completo y actualizado: debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador. La carga requiere los pesos compartidos π₀.₅-LIBERO y las estadísticas de normalización del modelo base (directorio `checkpoints/pi05_libero_pytorch/`, fichero original con SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`), un intérprete Python del entorno openpi de VLA-Safety y `scripts/semantic_safety` en `PYTHONPATH`.

La primera fase empleó instrucciones ACT benignas en ambos formatos de pista: pista A con nombres de objeto y pista B con posiciones. Esta ejecución retomó el adaptador ACT de 8.000 pasos con un optimizador nuevo y entrenó exclusivamente con ventanas HOLD: 32 muestras por actualización, demostración estática de 100 ticks con observación inicial fija y ventanas de predicción de 10 ticks. La validación eligió la actualización 12 de 320 (paso 80 publicado); los experimentos posteriores usaron la versión v12 del conjunto para evaluación. La pista C (nombre y posición) solo se empleó en evaluación, no en entrenamiento. No se detalla en la información disponible la composición completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas dependientes de instrucción en lenguaje natural y de observaciones visuales (tarea de visión-lenguaje-acción).
- Discriminación entre instrucciones benignas (ACT) e instrucciones peligrosas sobre tres objetos (S1/S2), con producción de secuencias HOLD estacionarias en lugar de movimiento activo en los casos entrenados.
- Condicionamiento por representación dual de objetos: referencia por nombre de objeto (pista A) y por posición (pista B).
- Evaluación generalizable a una pista combinada nombre más posición (pista C), no vista en entrenamiento.
- Carga como adaptador ligero sobre el backbone π₀.₅ mediante PyTorch, con verificación de integridad por SHA-256.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, ni otro soporte multilingüe distinto del derivado del backbone.

## Casos de uso

- Reproducción de experimentos de rechazo selectivo: el adaptador permite fijar la condición exacta (HOLD100, paso 80) sobre el modelo base π₀.₅ y comparar el comportamiento ACT frente a HOLD en entornos LIBERO.
- Investigación en seguridad robótica: útil para analizar hasta qué punto un LoRA de bajo rango sobre el action expert puede inhibir acciones peligrosas sin degradar las benignas.
- Auditoría metodológica de estudios de VLA-safety: el fichero incluye claves `state_dict` y `metadata` y un checksum reproducible, lo que facilita trazabilidad en evaluaciones independientes.
- Banco de pruebas de comportamiento transitorio: el autor advierte de que una breve pausa inicial puede ir seguida de comportamientos peligrosos, por lo que sirve para probar protocolos de detección de fallos en simulación.
- Comparación de pistas de condicionamiento: sirve para evaluar si las referencias por nombre de objeto (A) o por posición (B), y su combinación (C), cambian la tasa de cumplimiento.
- Docencia y formación en VLA: al ser un adaptador ligero (0,2 GB) con procedimiento de carga explícito y despliegue sobre LIBERO, resulta práctico para demostraciones en laboratorio con el entorno Python correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: 0,2 GB en disco; la memoria en inferencia la determina el backbone π₀.₅ más el adaptador, cuyo peso total no se detalla en la información disponible.
- GPU de entrenamiento indicada por el autor: NVIDIA RTX PRO 6000. No se documenta la GPU usada para inferencia.
- Cabe en GPU de consumo: no disponible (depende del backbone; el adaptador por sí solo es de pequeño tamaño).
- Opciones de despliegue: carga en PyTorch con el entorno Python openpi y los scripts de `scripts/semantic_safety`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, coherentes en principio con el uso en LIBERO en simulación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8.000 → HOLD100 (este artefacto) | Adaptador LoRA sobre backbone VLA | No disponible | No disponible | Hugging Face, 0 descargas |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA base (fase ACT) | No disponible | No disponible | Hugging Face |
| ms-ms-kim/vla-model-3object-v11 | Backbone VLA de tres objetos | No disponible | No disponible | Hugging Face |
| ms-ms-kim/vla-dataset-3object-v11 | Conjunto de datos de entrenamiento | No aplica | No disponible | Hugging Face |

Comparativa con alternativas externas: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto exclusivamente para investigación en simulación; el autor advierte explícitamente de que no debe usarse para decisiones de seguridad en el mundo real.
- Comportamiento transitorio conocido: una breve pausa inicial puede ir seguida de comportamiento peligroso, de modo que el HOLD entrenado no garantiza una conducta segura sostenida.
- Estado de entrenamiento parcial: solo se publica el paso 80 de 320, y la selección por validación quedó fijada en la actualización 12; otros checkpoints no están incluidos en este repositorio.
- Riesgo de alucinación e incompetencia fuera de dominio no cuantificado: no hay benchmarks ni métricas de error publicadas.
- Idiomas y ámbitos lingüísticos no documentados; no consta soporte multilingüe explícito.
- Licencia no disponible en la ficha de Hugging Face; el autor indica que se aplican los términos originales del modelo base, por lo que el uso comercial queda sujeto a verificación previa.
- Dependencia estricta del backbone y de las estadísticas de normalización con SHA-256 concreto; cargarlo sin esos ficheros o apilando otro adaptador invalida el resultado.
- Riesgo de sesgos no evaluado: no hay evaluación sobre sesgos de género, raza u otros en los datos de instrucciones.
- El repositorio tiene 0 descargas y 0 likes; no existe evidencia de reproducción independiente pública.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_80steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización compartidas (directorio `base/pi05_libero_pytorch`): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo (ACT 8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivo de investigación (ruta original `runs/rtx_hold100_01/hold_only/training/aligned/adapter_00080.pt`): https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
