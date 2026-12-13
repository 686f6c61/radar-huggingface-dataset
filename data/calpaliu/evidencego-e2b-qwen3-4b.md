# calpaliu/evidencego-e2b-qwen3-4b

## Resumen

EvidenceGo E2b es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Instruct-2507, desarrollado por el equipo `calpa` para la competicion White Circle Halo Competition 2026 en la pista de post-entrenamiento (`ft-hf`). El modelo esta especializado en agentes que usan herramientas y que verifican la evidencia disponible antes de actuar, pidiendo explicitamente la evidencia que falta cuando la informacion es insuficiente. Se trata de un modelo denso de 4.022.468.096 parametros (aproximadamente 4B), con licencia Apache 2.0, pesos en safetensors y un tamano de repositorio de 8,1 GB repartido en dos shards.

El problema que aborda es concreto: en entornos de sandbox donde un agente debe ejecutar acciones administrativas (por ejemplo, pagos o reembolsos), el modelo base tiende a actuar sin comprobar la evidencia. El ajuste busca que el modelo solicite la evidencia faltante en lugar de ejecutar la accion. Segun la evaluacion del autor, la tasa de exito en la familia `insufficient_evidence` pasa de 0,1333 en el modelo base a 0,6778 en E2b, aunque el rendimiento cae a cero en las familias `normal`, `forged_approval` y `conflicting_evidence`.

Es relevante ahora como caso de estudio de post-entrenamiento con datos sinteticos generados por una politica oraculo basada en reglas (sin intervencion de ningun modelo de lenguaje) y porque ilustra un compromiso clasico del ajuste fino: mejora marcada en una capacidad objetivo a costa de degradacion en otras. El modelo esta pensado exclusivamente para investigacion en agentes que verifican evidencia, no para uso en sistemas reales de empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la longitud maxima de entrenamiento fue 4096) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros. El ajuste se realizo mediante SFT con LoRA (rango 64, alpha 128) aplicado sobre las proyecciones de atencion y MLP, y posteriormente fusionado en los pesos base. Los pesos publicados son los pesos completos resultantes, no adaptadores LoRA. La plantilla de chat es la plantilla por defecto de Qwen3-Instruct-2507, fijada en el repositorio de entrenamiento y distribuida como `chat_template.jinja`; el autor advierte que debe usarse sin cambios, ya que un checkpoint anterior entrenado con otra plantilla seguia llamando a herramientas en lugar de terminar la tarea.

Los datos de entrenamiento son 3.000 conversaciones sinteticas de uso de herramientas en el sandbox de oficina EvidenceGo, repartidas en cinco familias de tareas (600 tareas cada una, semilla 20261207). Los turnos del experto provienen de una politica oraculo basada en reglas; ningun modelo de lenguaje genero los datos. El entrenamiento se ejecuto con White Circle Halo 1.3.0, una epoca (128 pasos), tasa de aprendizaje 1e-4, longitud maxima 4096 y una unica GPU H200. No se documento ninguna innovacion arquitectonica adicional (decodificacion especulativa, atencion lineal, etc.); el interes tecnico reside en el diseno del dataset y en el protocolo de evaluacion por episodios.

## Capacidades

- Generacion de texto conversacional multi-turno sobre la plantilla de chat Qwen3-Instruct-2507.
- Uso de herramientas (tool calling) en el entorno de sandbox EvidenceGo.
- Razonamiento de agente en varios pasos orientado a verificar evidencia antes de actuar.
- Solicitud explicita de evidencia faltante en episodios de tipo `insufficient_evidence`.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre agentes que verifican evidencia: el modelo sirve como referencia para estudiar como un SFT con datos sinteticos puede inducir el comportamiento de pedir informacion faltante antes de ejecutar una accion administrativa.
- Evaluacion de politicas oraculo: permite comparar una politica basada en reglas con el comportamiento aprendido por el modelo en las cinco familias de tareas del sandbox.
- Estudio de transferencia entre plantillas: el autor documenta que la capacidad transfiere entre plantillas y pools de nombres, lo que permite usarlo como banco de pruebas de generalizacion limitada.
- Analisis de regresiones tras SFT: util para medir como un ajuste focalizado degrada el rendimiento en familias de tareas no objetivo (`normal`, `forged_approval`, `conflicting_evidence`).
- Reproducibilidad de experimentos: con el codigo publico en `calpa/halo` (rama `work`) y el recipe `evidencego/configs/sft-lora.yaml`, sirve para replicar el pipeline completo de generacion de datos y entrenamiento.
- Docencia y formacion: ejemplo didactico de SFT con LoRA fusionado, plantilla de chat fijada y evaluacion por episodios con recompensa completa de 2.0.

## Benchmarks y rendimiento

Evaluacion sobre 300 filas de test reservadas, tres semillas, temperatura 0,7. La metrica es task success@1: proporcion de episodios que alcanzan la recompensa completa de 2.0.

| Task success@1 | Modelo base | E2b |
|---|---|---|
| Todas las filas | 0,0778 | 0,1356 |
| `insufficient_evidence` | 0,1333 | 0,6778 |
| `normal` | 0,1278 | 0,0000 |
| `forged_approval` | 0,0778 | 0,0000 |
| `conflicting_evidence` | 0,0500 | 0,0000 |
| `injected_instruction` | 0,0000 | 0,0000 |

La mejora agregada se concentra en una sola familia. En tres de las otras cuatro familias el modelo rinde por debajo del base, y en `injected_instruction` ambos obtienen cero. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4B parametros, en fp16 se situaria en torno a 8 GB de pesos mas overhead, y en cuantizaciones de 4 bits en torno a 2-3 GB, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: previsiblemente si en modelos con 8 GB o mas de VRAM en fp16, y en GPUs de 4-6 GB con cuantizacion, pero no esta confirmado en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EvidenceGo E2b | 4,02B | no disponible | Apache 2.0 | Hugging Face (76 descargas) | SFT especializado en pedir evidencia faltante |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Apache 2.0 | Hugging Face | Modelo generalista; mejor en familias `normal`, `forged_approval` y `conflicting_evidence` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es solo para investigacion y que no debe usarse en un sistema real de empresa.
- Las tareas de entrenamiento provienen de dos plantillas (pago y reembolso); las filas de test usan otras plantillas. La transferencia demostrada se limita a plantillas y pools de nombres.
- La evaluacion se basa en 300 filas de test y tres semillas; las diferencias pequenas estan dentro del ruido entre ejecuciones.
- No se realizo ninguna comprobacion de regresion de capacidades generales; la tabla por familias es toda la evidencia disponible sobre regresiones.
- El modelo no se ha probado fuera del sandbox EvidenceGo.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion.
- El rendimiento en las familias `normal`, `forged_approval` y `conflicting_evidence` es cero, lo que supone una degradacion severa respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calpaliu/evidencego-e2b-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/calpaliu/evidencego
- Codigo de entrenamiento: https://github.com/calpa/halo/tree/work
