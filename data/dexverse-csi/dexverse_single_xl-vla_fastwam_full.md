# Dexverse-CSI/DexVerse_single_XL-VLA_fastwam_full

## Resumen

DexVerse_single_XL-VLA_fastwam_full es un modelo de Vision-Language-Action (VLA) para manipulacion robotica diestra, desarrollado por Dexverse-CSI. Se trata de un baseline XL-VLA entrenado sobre las 60 celdas de manipulacion con un solo brazo del conjunto DexVerse (10 tareas x 6 manos derechas), con ajuste fino completo sobre el metodo Fast-WAM. El modelo resuelve el problema de control de politicas de manipulacion entre distintas morfologias de mano (cross-embodiment), es decir, generalizar una misma politica a varias manos roboticas sin especificar la mano en la instruccion.

La relevancia actual del modelo radica en su enfoque de espacio latente compartido entre manos: cada mano dispone de su propio codificador y decodificador alineados mediante una perdida de pinza (pinch loss), con un latente compartido de dimension 32. El checkpoint ocupa 24,1 GB y contiene aproximadamente 6.020.915.433 parametros segun los metadatos del Hub. No se dispone de informacion publicada sobre arquitectura detallada, contexto, idiomas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XL-VLA (Vision-Language-Action) con espacio latente compartido de dimension 32 y cabeza de accion basica; no se detalla el backbone |
| Parametros totales | 6.020.915.433 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint de politica LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA: recibe observaciones visuales y linguisticas y produce acciones de control para manipulacion diestra. La innovacion principal descrita es el diseno cross-embodiment: cada mano tiene un codificador y un decodificador propios, alineados mediante una perdida de pinza (pinch loss), que comparten un espacio latente de dimension 32 entrenado sobre las 60 celdas de DexVerse. Sobre ese latente se acopla una cabeza de accion basica. La entrada visual incluye dos camaras de muneca del simulador ("simulator wrist x2").

El entrenamiento se realizo con ajuste fino completo de Fast-WAM durante 20.000 pasos de optimizador, con tamano de lote global de 128 y semilla 42. La instruccion no incluye el nombre de la mano, lo que obliga al modelo a inferir la morfologia a partir de las observaciones. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion diestra para un solo brazo en tareas de DexVerse.
- Generalizacion cross-embodiment: una misma politica cubre 6 manos derechas distintas sin indicar la mano en la instruccion.
- Procesamiento de observaciones visuales de dos camaras de muneca (wrist x2) junto con instrucciones en lenguaje natural.
- Control de politica en simulacion para 10 tareas de manipulacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision si (entrada visual); no se documentan otras.

## Casos de uso

- Evaluacion de politicas cross-embodiment en simulacion: el modelo sirve como baseline XL-VLA para comparar metodos de transferencia entre manos roboticas sobre las 60 celdas de DexVerse, con una tasa de exito de referencia del 81,5%.
- Investigacion en manipulacion diestra: permite estudiar el efecto de un latente compartido de dimension 32 y de la perdida de pinza en la alineacion entre morfologias de mano.
- Desarrollo de cabezas de accion alternativas: al ser un checkpoint LeRobot con `settings.json` y `CONVENTION.md`, se puede reutilizar el encoder/decoder y sustituir la cabeza de accion basica por otra.
- Reproduccion de experimentos: el checkpoint incluye `normalization/` con estadisticas de normalizacion de tareas, escala de muneca y latente del conjunto de entrenamiento, lo que facilita reproducir la evaluacion con `eval/metrics.json`.
- Benchmarking de metodos de ajuste fino: sirve como punto de partida para comparar tecnicas de fine-tuning (como Fast-WAM) frente a otros esquemas en tareas de manipulacion.
- Prototipado de pipelines de robotica en simulador: integrable en entornos de simulacion con dos camaras de muneca para validar politicas antes de transferir a hardware real.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| DexVerse single, 60 celdas | Tasa de exito (SR), 50 episodios por celda, una ronda | 2445/3000 (81,5%) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6.020.915.433 parametros, en precision completa (fp32) requeriria aproximadamente 24 GB solo de pesos, y en fp16/bf16 aproximadamente 12 GB, sin contar activaciones ni buffers del entorno de simulacion.
- GPU recomendadas: no disponible; por tamano, GPUs de 24 GB o superiores (por ejemplo, A100, H100 o RTX 4090) serian las candidatas razonables, pero no hay datos oficiales.
- Cabe en consumer GPU: no confirmado; en bf16 el peso bruto ronda los 12 GB, por lo que podria caber en GPUs consumer de 16-24 GB, aunque no hay validacion publicada.
- Opciones de despliegue: checkpoint de politica LeRobot (`pretrained_model`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_XL-VLA_fastwam_full | 6.020.915.433 | no disponible | 81,5% SR en DexVerse single (60 celdas) | no disponible | Hugging Face (Dexverse-CSI) |
| DexVerse_XL-VLA_space_single_right_full | no disponible | no disponible | no disponible | no disponible | Hugging Face (Dexverse-CSI) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de accion, pero no hay evaluacion de robustez fuera de las 60 celdas de DexVerse.
- Limitaciones de contexto o idioma: no disponible; el modelo se evalua solo en simulacion con instrucciones sin nombre de mano.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para produccion: el resultado de 81,5% corresponde a 50 episodios por celda en una unica ronda y en simulacion; no hay evidencia publicada de transferencia a robot real, latencia ni requisitos de hardware validados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_fastwam_full
- Modelo relacionado (espacio de manos): https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_single_right_full
