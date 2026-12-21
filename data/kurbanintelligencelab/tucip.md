# kurbanintelligencelab/TUCIP

## Resumen

TUCIP (Tunable Unbound Clouds for Interatomic Potentials) es un modelo de potencial interatómico de red neuronal desarrollado por kurbanintelligencelab para predecir energías y fuerzas moleculares a partir de coordenadas cartesianas y números atómicos. Su propuesta técnica consiste en representar cada átomo mediante una nube gaussiana anclada a su núcleo y una segunda nube «móvil» cuya posición y forma responden al entorno molecular, lo que permite capturar efectos de transferencia de carga y polarización sin recurrir a descriptores手工 diseñados.

El repositorio publica tres checkpoints preentrenados (spice, qm7x y chignolin) de aproximadamente 5 millones de parámetros activos cada uno, diseñados para ejecutarse en CPU. El modelo se distribuye como paquete Python con integración para ASE (Atomic Simulation Environment), lo que facilita su uso en flujos de trabajo de dinámica molecular y química computacional. La relevancia actual radica en que ofrece una alternativa ligera y de código abierto (licencia MIT) a potenciales interatómicos basados en DFT, con tiempos de inferencia aptos para CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de potencial interatómico con nubes gaussianas ancladas y móviles por átomo |
| Parámetros totales | ~5 millones activos por checkpoint |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de estructura molecular, no de texto) |
| Tipos de cuantización | no disponible (FP32 nativo, buffers de energía en FP64) |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (repo de 0,1 GB; checkpoints de ~20 MB) |

## Arquitectura y entrenamiento

TUCIP representa cada átomo con dos nubes gaussianas: una anclada al núcleo y otra «móvil» cuya posición y forma se ajustan según el entorno molecular. Esta representación permite al modelo aprender efectos de polarización y redistribución electrónica de forma implícita. La energía total se predice como escalar y las fuerzas se obtienen como el gradiente negativo de la energía respecto a las posiciones atómicas, garantizando consistencia física. El modelo opera en FP32 para la red y mantiene buffers de referencia de energía en FP64.

Se publican tres checkpoints entrenados con conjuntos de datos distintos: `spice` (903.166 frames, elementos H, C, N, O, F, P, S, Cl, Br, I), `qm7x` (3.600.000 frames, elementos H, C, N, O, S, Cl) y `chignolin` (6.680 frames, péptido específico de 166 átomos C₆₂H₇₃N₁₁O₂₀). El entrenamiento se basa en energías y fuerzas de referencia DFT. No se especifica en la información disponible si se emplearon técnicas de RLHF, DPO u otros refinamientos posteriores.

## Capacidades

- Predicción de energía total molecular (en eV) y componentes de fuerza (en eV/Å) a partir de coordenadas cartesianas y números atómicos.
- Soporte de lotes de estructuras del mismo tamaño (`[B,N,3]` con `[B,N]` o `[N]` compartido).
- Integración con ASE mediante `TUCIPCalculator` para cálculos de energía y fuerzas en sistemas aislados.
- Ejecución en CPU por defecto y en CUDA mediante `device="cuda"`.
- Carga offline con verificación de hashes SHA-256 y soporte de revisiones fijadas por commit SHA.
- Sonda de dipolo (`dipole_probe`) para el checkpoint `qm7x`, que compara centros móviles frente a centros anclados.
- No soporta condiciones de contorno periódicas, carga neta inicial distinta de cero, momentos magnéticos iniciales distintos de cero ni cálculo de tensiones (stress).

## Casos de uso

- Cribado de moléculas pequeñas: usar el checkpoint `spice` para estimar energías relativas y fuerzas de complejos no covalentes en CPU, permitiendo filtrar candidatos antes de cálculos DFT más costosos.
- Dinámica molecular exploratoria: integrar `TUCIPCalculator` en ASE para ejecutar trayectorias cortas de moléculas orgánicas pequeñas con el checkpoint `qm7x`, aprovechando la inferencia en CPU.
- Estudio de conformaciones de péptidos: emplear el checkpoint `chignolin` para evaluar energías y fuerzas de las conformaciones del péptido de 166 átomos, útil en análisis conformacionales específicos.
- Predicción de momentos dipolares: utilizar la sonda de dipolo del checkpoint `qm7x` para estimar componentes dipolares de moléculas orgánicas pequeñas a partir de los centros aprendidos.
- Docencia e investigación en química computacional: el paquete Python con integración ASE y ejemplos en notebooks facilita la reproducción de experimentos y la enseñanza de potenciales interatómicos.
- Validación de pipelines de ML para ciencias de materiales: servir como modelo de referencia ligero (5M parámetros, ~20 MB) para probar infraestructura de inferencia, versionado de checkpoints y verificación de integridad.

## Benchmarks y rendimiento

La información disponible incluye una tabla parcial de MAE en test para los checkpoints, aunque los datos están truncados en la model card proporcionada. Los valores completos no están disponibles en la información suministrada.

| Checkpoint y época | Protocolo de test | Energy MAE | Force MAE (meV/Å) |
|---|---|---|---|
| SPICE · 64 | no disponible (truncado) | no disponible | no disponible |
| QM7-X | no disponible | no disponible | no disponible |
| Chignolin | no disponible | no disponible | no disponible |

Dato adicional disponible: en la sonda de dipolo sobre 25 grafos moleculares no vistos, el error vectorial medio con centros móviles fue de 0,09520 e·Å frente a 0,11043 e·Å con recentrado (reducción del 13,8% con semilla 0; el paper reporta 15,5% promediando tres semillas).

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, los checkpoints de ~20 MB y ~5M de parámetros caben holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM en FP32).
- GPU recomendadas: cualquiera con soporte CUDA; no se requieren A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son suficientes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: paquete Python `tucip` (wheel `tucip-0.3.0-py3-none-any.whl`), integración con ASE, carga desde Hugging Face Hub con `from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que los ejemplos se ejecutaron en CPU con Python 3.12.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros potenciales interatómicos de red neuronal (como MACE, NequIP, SchNet o PaiNN). Los datos de benchmarks están truncados y no permiten establecer comparaciones cuantitativas fiables.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TUCIP | ~5M activos | no aplica | MIT | Hugging Face (kurbanintelligencelab/TUCIP) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo maneja sistemas aislados: rechaza condiciones de contorno periódicas, carga neta inicial distinta de cero y momentos magnéticos iniciales distintos de cero.
- No proporciona cálculo de tensiones (stress), lo que limita su uso en simulaciones de cristales bajo deformación.
- Cada checkpoint está restringido a un conjunto específico de elementos: `spice` (10 elementos), `qm7x` (6 elementos) y `chignolin` (un único péptido de 166 átomos). No generaliza a elementos fuera de esos conjuntos.
- El checkpoint `chignolin` está entrenado para una estructura concreta; coincidir en el recuento de elementos no garantiza que una estructura sea el péptido Chignolin.
- Las comparaciones de energía deben hacerse entre predicciones del mismo checkpoint con referencias atómicas consistentes; las unidades y distribuciones de test difieren entre checkpoints.
- Riesgo de alucinación física: al ser un modelo aproximado, puede producir energías o fuerzas poco fiables en configuraciones alejadas de la distribución de entrenamiento.
- Para comparaciones reproducibles se recomienda desactivar TF32 y fijar la revisión del checkpoint mediante commit SHA.
- La licencia MIT permite uso comercial, pero no se especifican garantías ni soporte.
- Los datos de benchmarks publicados en la información disponible están truncados, por lo que no es posible verificar el rendimiento cuantitativo completo.

## Enlaces

- Hugging Face: https://huggingface.co/kurbanintelligencelab/TUCIP
- Paper: https://arxiv.org/abs/2612.21153
- Notebook de energía y fuerzas: ./examples/inference.ipynb
- Notebook de sonda de dipolo: ./examples/dipole_probe.ipynb
- Walkthrough de entrenamiento: ./quickstart.ipynb
- Contador de descargas: https://huggingface.co/api/models/kurbanintelligencelab/TUCIP?expand%5B%5D=downloads&expand%5B%5D=downloadsAllTime
- Wheel de instalación: ./dist/tucip-0.3.0-py3-none-any.whl
