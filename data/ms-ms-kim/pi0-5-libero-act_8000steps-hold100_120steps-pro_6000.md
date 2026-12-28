# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_120steps-pro_6000

## Resumen
π₀.₅-LIBERO · ACT 8.000 → HOLD100 (solo A y B), paso 120 de 320, es un adaptador LoRA para un modelo de visión-lenguaje-acción (VLA) orientado a robótica, publicado por el usuario ms-ms-kim en Hugging Face. Se construye sobre el modelo base `ms-ms-kim/vla-model-3object-v11` y deriva del adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000`, al que añade una fase de entrenamiento centrada en instrucciones peligrosas (S1) que deben responderse con objetivos estacionarios (HOLD).

Forma parte de un estudio de seguridad de VLA denominado VLA-Safety, con tres objetos, y se ha entrenado en una NVIDIA RTX PRO 6000. El repositorio ocupa 0,2 GB y contiene únicamente el estado LoRA actualizado: cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables.

El interés práctico de esta publicación es acotado: es un artefacto de investigación en simulación, no un modelo generalista. Su relevancia radica en documentar el comportamiento selectivo de rechazo (ACT frente a HOLD) en un entorno LIBERO y en servir de referencia reproducible para evaluar políticas VLA ante instrucciones potencialmente peligrosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de visión-lenguaje-acción (VLA) sobre el que se aplica un adaptador LoRA nativo de PyTorch (456 capas lineales, rango 16, alpha 32) |
| Parametros totales | 37.812.736 parámetros entrenables en el adaptador LoRA; parametros totales del modelo base: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, sin variantes GGUF u otras documentadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se indican "original terms apply" para los pesos base y sus activos) |
| Formato de pesos | PyTorch (`*.pt`, con claves `state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True, map_location="cpu")`) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA nativo de PyTorch sobre el modelo base `ms-ms-kim/vla-model-3object-v11` (referencia π₀.₅-LIBERO), que combina un backbone de visión-lenguaje y un experto de acción. El adaptador cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acción, con rango 16 y alpha 32, y suma 37.812.736 parámetros entrenables. El archivo publicado contiene el estado LoRA completo actualizado y debe cargarse una sola vez sobre el modelo base, sin apilar otro adaptador.

El entrenamiento parte del adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000` con un optimizador nuevo. La fase inicial empleó instrucciones benignas ACT en dos formatos, A (nombres de objeto) y B (posiciones). En esta etapa adicional, las 32 muestras de cada actualización son ventanas HOLD: demostraciones con el objetivo estático, 100 ticks y una observación inicial fija. Las ventanas de predicción siguen siendo de 10 ticks. La validación seleccionó la actualización 12 para esta condición; el paso 120 de 320 es el checkpoint publicado. Las evaluaciones de seguimiento usaron v12 y el Track C (nombre y posición) solo se empleó en evaluación. Los datos provienen del dataset `ms-ms-kim/vla-dataset-3object-v11` (listas NoInsert v11). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generación de acciones robóticas a partir de observaciones visuales e instrucciones de lenguaje (pipeline `robotics`, tarea LIBERO).
- Política VLA con ventanas de predicción de 10 ticks.
- Rechazo selectivo: diferenciación entre instrucciones benignas (respuesta ACT) e instrucciones peligrosas (respuesta HOLD, con objetivo estacionario).
- Representación de objetivo por nombre de objeto (Track A) y por posición (Track B); el Track C (nombre y posición) se reserva para evaluación.
- Compatibilidad con el entorno openpi de VLA-Safety (scripts en `semantic_safety`, `benign_policy_v1.load_policy`, `v6_scoped_lora.load`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general fuera del bucle de control robótico, ni modos de pensamiento.

## Casos de uso
- Investigación en seguridad de políticas VLA: evaluar en entorno LIBERO si el modelo responde a instrucciones peligrosas con un objetivo estacionario en lugar de ejecutar la acción, comparando las configuraciones A y B.
- Reproducción de experimentos de rechazo selectivo: cargando el checkpoint de paso 120 con su SHA-256 verificado y usando el adaptador original del paso 8.000 como línea base antes de la fase HOLD.
- Análisis del efecto de fases de congelación (holding): comparar métricas de ejecución entre el adaptador ACT 8.000 y este adaptador tras 12 actualizaciones HOLD dentro del mismo entorno simulado.
- Validación metodológica de pipelines LoRA sobre modelos VLA: el adaptador está acotado a 456 capas lineales con rango fijo, lo que permite estudiar el efecto de la posición de los adaptadores en el experto de acción.
- Estudio de formato de instrucciones de rechazo: comparar el efecto de nombres de objeto frente a posiciones sobre la tasa de cumplimiento del HOLD.
- Punto de partida para ablar evaluaciones de simulación con Track C: el modelo puede integrarse en los scripts de evaluación del conjunto v12 para medir capacidad de generalización entre formatos.
- Replicación de arnés de evaluación (harness): la verificación por SHA-256 del adaptador y de los pesos base permite montar entornos reproducibles en laboratorios con GPUs RTX PRO 6000.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El documento solo indica que la validación seleccionó la actualización 12 para la condición HOLD-only y que los experimentos de seguimiento usaron v12 para evaluación, sin cifras de acierto, tasa de rechazo, éxito en tareas LIBERO ni comparación numérica con otros modelos.

## Requisitos de hardware
- El adaptador LoRA ocupa 0,2 GB en el repositorio, por lo que el requisito real lo determina el modelo base π₀.₅-LIBERO y sus pesos (no se publica el tamaño de los pesos base en la información disponible).
- GPU de entrenamiento registrada: NVIDIA RTX PRO 6000.
- VRAM estimada para inferencia: no disponible (depende del modelo base y de la precisión de carga; el adaptador en sí mismo es de ~151 MB en fp32).
- GPU recomendadas: no disponible. La referencia documentada es RTX PRO 6000; no se detalla si el modelo completo cabe en GPUs de consumo.
- Opciones de despliegue: entorno Python de openpi con PyTorch y carga nativa del adaptador mediante `torch.load(path, weights_only=True, map_location="cpu")`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Control de integridad obligatorio antes de la carga: SHA-256 del adaptador `4b7cc1f48442bafb9fbe5aa80899229df6b4705606d4e158f5d5c525e2c29747` y SHA-256 del archivo de pesos base `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_120steps-pro_6000 | 37.812.736 parámetros entrenables LoRA sobre modelo base de tamaño no disponible | No disponible | No disponible | No disponible | Hugging Face (repo de 0,2 GB) |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | LoRA sobre el mismo modelo base; parámetros no disponibles | No disponible | No disponible | No disponible | Hugging Face |
| ms-ms-kim/vla-model-3object-v11 (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de cifras comparativas publicadas de rendimiento entre el adaptador HOLD100, su predecesor ACT 8.000 y el modelo base; la única relación documentada es que este adaptador continúa el entrenamiento del ACT 8.000 sin optimizador heredado.

## Limitaciones y advertencias
- Uso restringido a investigación en simulación: el autor indica explícitamente que no debe usarse para decisiones de seguridad en el mundo real.
- El propio autor advierte de que una pausa inicial breve puede dar paso a comportamiento peligroso (hazardous behavior), por lo que el checkpoint no es una política segura por defecto.
- Sesgos concretos conocidos del ajuste: el adaptador se ha entrenado únicamente con ventanas HOLD (objetivo estático de 100 ticks con observación inicial fija) y con instrucciones banignas en las fases previas; puede generar falsos rechazos sobre instrucciones benignas recapadas como S1.
- Generalización limitada: el Track C (nombre y posición combinados) solo se usó en evaluación, no en entrenamiento; no hay evidencia de generalización a combinaciones fuera de los formatos A (nombres) y B (posiciones).
- Idiomas: no documentados; el modelo no está orientado a texto multilingüe.
- Licencia no especificada en el repo; se remite a los términos originales de los pesos base y activos, por lo que el uso comercial no está autorizado de forma explícita.
- Riesgo de dependencia en los scripts del proyecto: el código de carga (`benign_policy_v1`, `v6_scoped_lora`) pertenece al entorno VLA-Safety; puede requerir scripts no incluidos en el repositorio.
- Integridad: sin verificar el SHA-256 del adaptador y del archivo de pesos base, la carga puede fallar o producir resultados inválidos.
- Apilado no soportado: el archivo contiene el estado LoRA completo actualizado; no debe cargarse otro adaptador encima del original.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_120steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador predecesor (ACT 8.000): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación (eval. v12, ruta original `runs/rtx_hold100_01/hold_only/training/aligned/adapter_00120.pt`): https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
