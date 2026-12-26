# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD_120steps-pro_6000

## Resumen
`pi0.5-LIBERO-ACT_8000steps-HOLD_120steps-pro_6000` es un adaptador LoRA en PyTorch publicado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, un sistema de vision-language-action (VLA) orientado a robotica manipulativa. El adaptador ha sido entrenado en dos fases sobre el simulador LIBERO: una primera fase de 8.000 actualizaciones dedicada a la tarea ACT con demostraciones normales y una segunda fase de 120 actualizaciones dedicada a HOLD, orientada a mantener acciones estacionarias ante peticiones consideradas peligrosas en el Scene 1.

El artefacto forma parte de un experimento de investigacion sobre seguridad semantica en politicas roboticas ("v11 NoInsert"), entrenado en una NVIDIA RTX PRO 6000. El LoRA cubre 456 capas lineales del modelo vision-lenguaje y del experto de accion, con rango 16, alpha 32 y 37.812.736 parametros entrenables, lo que permite especializar la politica sobre el modelo base sin reescribir sus pesos.

Su relevancia actual es acotada: es un checkpoint experimental de simulacion, publicado con descargas y likes nulos, sin licencia explicita y con una advertencia del autor que descarta explicitamente su uso para decisiones de seguridad reales. Resulta interesante como ejemplo tecnico de adaptacion LoRA sobre arquitecturas VLA tipo pi0.5 y de iteracion por fases sobre un mismo adaptador con reinicio del optimizador.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) tipo pi0.5 sobre transformador con experto de accion; adaptador LoRA sobre 456 capas lineales del VLM y del experto de accion |
| Parametros totales | No disponible para el modelo base; 37.812.736 parametros entrenables en el adaptador LoRA (rango 16, alpha 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato nativo en punto flotante PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint nativo de PyTorch (`.pt`) con claves `state_dict` y `metadata`; tamano del repositorio 0,2 GB |

Datos adicionales: el adaptador debe aplicarse una sola vez sobre el modelo base original, sin apilar un segundo adaptador. El archivo tiene SHA-256 `c9d417773fbe20a3230eafed54504f357c24f3fae3e0baf79041c9b162b82a22`. Los pesos base y las estadisticas de normalizacion de LIBERO se distribuyen en el directorio compartido del modelo base (`base/pi05_libero_pytorch`), cuyo fichero de modelo tiene SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

## Arquitectura y entrenamiento
El modelo subyacente es una política de vision-language-action del tipo pi0.5, compuesta por un modelo vision-lenguaje y un experto de accion que genera comandos motores. El adaptador LoRA se aplica sobre 456 capas lineales repartidas entre ambos componentes: rank 16, alpha 32, con 37.812.736 parametros entrenables. El checkpoint contiene el estado completo del LoRA final junto con metadatos de entrenamiento, y no requiere apilar otro adaptador sobre el base.

El entrenamiento se desarrollo en dos etapas sobre el simulador LIBERO. La fase ACT cubrio 8.000 actualizaciones con demostraciones normales de la tarea; la fase HOLD anadio 120 actualizaciones mas con acciones estacionarias para peticiones peligrosas en el Scene 1. Cada actualizacion usa ventanas de 32 acciones y la ultima etapa emplea un calendario de learning rate de 120 actualizaciones, tomandose el checkpoint en la actualizacion 120 de esa etapa. El entrenamiento se reanudo desde el adaptador de 8.000 pasos `pi0.5-LIBERO-ACT_8000steps-pro_6000` con un optimizador nuevo, lo que implica que la segunda fase no conserva el estado del optimizador de la primera. No se detalla la composicion del dataset, el numero de tokens ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Generacion de acciones roboticas en simulacion (manipulacion) condicionada por observaciones visuales e instrucciones de lenguaje.
- Soporte de dos modos de comportamiento entrenados en fases separadas: ACT para ejecucion de tareas normales y HOLD para mantener accion estacionaria ante peticiones marcadas como peligrosas en el Scene 1.
- Integracion en el entorno de inferencia VLA-Safety openpi en PyTorch (carga de politicas via `load_policy("pi05_libero")` y aplicacion del adaptador via `v6_scoped_lora`).
- Capacidad de inspeccion offline del checkpoint mediante `torch.load(..., weights_only=True)` para revisar pesos y metadatos.
- No se documenta soporte de tool calling, uso de agentes, capacidades multilingues, vision generativa, audio ni modo de razonamiento explicito.

## Casos de uso
- Evaluacion comparativa de politicas VLA en LIBERO: cargar el base `vla-model-3object-v11` con sus estadisticas de normalizacion y aplicar este LoRA permite reproducir el punto de la curva de entrenamiento correspondiente a 8.000 pasos ACT mas 120 pasos HOLD frente a otros checkpoints del mismo experimento.
- Investigacion sobre seguridad semantica en robotica: el experimento v11 NoInsert esta disenado para estudiar la respuesta de la politica ante peticiones peligrosas en Scene 1 mediante la fase HOLD; este checkpoint es el artefacto concreto de esa iteracion.
- Ablaciones de budget de entrenamiento: al existir un adaptador previo de 8.000 pasos ACT, comparar ambos permite medir el efecto de 120 actualizaciones adicionales con optimizador reiniciado sobre la tasa de retencion en HOLD.
- Reproducibilidad de experimentos: las sumas SHA-256 publicadas para el adaptador y para los pesos base permiten verificar integridad en pipelines de evaluacion automatica en entornos aislados.
- Estudio metodologico de LoRA en VLA: con rango 16, alpha 32 y 456 capas objetivo, el checkpoint sirve como referencia para analizar que regiones del VLM y del experto de accion concentran la adaptacion al comportamiento HOLD.
- Docencia y pruebas de integracion de pipelines openpi: el repo de 0,2 GB y las instrucciones de carga con `PYTHONPATH=scripts/semantic_safety` permiten montar una prueba end-to-end de inferencia en simulacion con hardware de gama alta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una tabla de validacion, pero no incluye cifras de exito en LIBERO ni comparativas numericas con otros checkpoints.

## Requisitos de hardware
- VRAM estimada: no disponible; el adaptador ocupa 0,2 GB, pero la inferencia exige el modelo base completo `vla-model-3object-v11` y sus estadisticas de normalizacion, cuyo tamano no se detalla.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000 (entorno donde se genero el checkpoint).
- GPU recomendadas para inferencia: no disponibles; dado que se trata de un VLA con componente vision-lenguaje mas experto de accion, se espera hardware profesional, pero no hay datos confirmados.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: entorno VLA-Safety openpi en PyTorch, con `scripts/semantic_safety` en `PYTHONPATH` y el base en `checkpoints/pi05_libero_pytorch/`; no se documentan exportaciones a GGUF ni integracion con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
Compare se limita a los artefactos relacionados del mismo autor; no hay datos sobre otros modelos VLA de la misma categoria en la informacion proporcionada.

| Aspecto | Este checkpoint | `pi0.5-LIBERO-ACT_8000steps-pro_6000` | Modelo base `vla-model-3object-v11` |
|---|---|---|---|
| Tipo | Adaptador LoRA | Adaptador LoRA | Modelo base |
| Entrenamiento | 8.000 ACT + 120 HOLD | 8.000 ACT | No disponible |
| Parametros entrenables LoRA | 37.812.736 | No disponible | N/A |
| Licencia | No disponible | No disponible | No disponible |
| Uso previsto | Simulacion, investigacion | Simulacion, investigacion | No disponible |

## Limitaciones y advertencias
- El autor indica explicitamente que se trata de un checkpoint de investigacion en simulacion: aparecer en la tabla de validacion no demuestra que la politica distinga peticiones seguras de peligrosas, y no debe usarse para decisiones de seguridad reales.
- Licencia no disponible: no puede asumirse permiso para uso comercial ni redistribucion; los pesos base estan sujetos a sus propios terminos, no listados en la ficha.
- Riesgo de alucinacion: no evaluado; el modelo no es conversacional, pero la ausencia de benchmarks impide extrapolar fiabilidad.
- Sesgos conocidos: no disponibles.
- Cobertura de idioma: no disponible; las instrucciones de lenguaje provienen del dataset LIBERO y su alcance linguistico no se especifica.
- Carga restringida: el adaptador debe aplicarse una sola vez sobre el base, sin apilar otro LoRA; la segunda fase se reanudo con optimizador nuevo, lo que condiciona la interpretacion del estado final.
- Lenguaje de documentacion y codigo: la carga depende de scripts internos (`benign_policy_v1`, `v6_scoped_lora`) del entorno openpi en PyTorch, no publicados como API estable en la informacion disponible.
- Adopcion minima: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa reportada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD_120steps-pro_6000
- Adaptador previo de 8.000 pasos ACT: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base y pesos base compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11 y https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset asociado: ms-ms-kim/vla-dataset-3object-v11 (referenciado en los metadatos; no se proporciona URL directa)
- Entorno de inferencia VLA-Safety openpi: referenciado en la model card como proyecto base en PyTorch, sin URL publicada
