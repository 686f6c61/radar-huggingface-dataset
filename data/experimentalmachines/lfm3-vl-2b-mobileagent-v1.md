# experimentalmachines/LFM3-VL-2B-MobileAgent-v1

## Resumen

LFM3-VL-2B-MobileAgent-v1 (renombrado por el autor como LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly) es un ajuste fino del modelo vision-lenguaje LiquidAI/LFM3-VL-2B orientado a la operacion de telefonos Android a partir de capturas de pantalla. Lo desarrolla el usuario experimentalmachines y resuelve un problema concreto: dado un objetivo en lenguaje natural, el historial de los ultimos 8 pasos y una captura de pantalla, el modelo emite una unica accion siguiente en formato JSON compacto con coordenadas normalizadas en una rejilla de 0 a 1000. Es relevante porque demuestra que un VLM de menos de 2000 millones de parametros puede ejecutar tareas de agente GUI movil con un coste de inferencia muy bajo.

El modelo parte de la base LFM3-VL-2B de LiquidAI (arquitectura LFM3 con torre de vision, 1.918.181.888 parametros reales en safetensors) y se ha entrenado mediante LoRA SFT de rango 64 y alpha 128 sobre el modelo de lenguaje, con la torre de vision congelada y el adaptador fusionado en los pesos finales. El entrenamiento consistio en 1250 pasos con lotes de 32 filas y tasa de aprendizaje 2e-4 sobre el split oficial de entrenamiento de AndroidControl (99.216 filas).

El autor lo marca explicitamente como modelo de desarrollo, conservado solo para reproducibilidad y sustituido por la version Main. No esta recomendado para uso en produccion. Su interes practico es servir de linea base reproducible para investigacion en agentes GUI moviles de bajo coste y para entender el efecto del dataset de entrenamiento en el comportamiento del agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (transformer vision-lenguaje con torre de vision congelada durante el ajuste) |
| Parametros totales | 1.918.181.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit GGUF publicado por el autor; el resto no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | safetensors (transformers), GGUF 4-bit; adaptador LoRA incluido en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM3-VL-2B, un VLM con torre de vision que procesa una captura de pantalla por paso, redimensionada a un maximo de 880 x 880 px de area (unos 720 tokens de imagen). El ajuste se realizo con LoRA SFT de rango 64 y alpha 128 aplicado unicamente al modelo de lenguaje, manteniendo la torre de vision congelada; el adaptador se fusiono posteriormente en los pesos, y se conserva una copia en `lora_adapter/`. El entrenamiento consistio en 1250 pasos con 32 filas por paso y tasa de aprendizaje 2e-4, ejecutado en GPU de Modal.

Los datos de entrenamiento son el split oficial de train de AndroidControl, empaquetado en el dataset experimentalmachines/MobileAgent-SFT-AndroidControl con 99.216 filas. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La entrada combina el objetivo (`Goal: ...`), el historial de los ultimos 8 pasos en formato `n. <intent> -> <action JSON>` (o `None`) y la pregunta `What is the next action?`. La salida es una intencion corta entre etiquetas think seguida de un unico objeto JSON de accion.

## Capacidades

- Generacion de acciones GUI sobre Android a partir de una captura de pantalla por paso: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Emision de coordenadas normalizadas en una rejilla entera de 0 a 1000 (x desde la izquierda, y desde arriba).
- Razonamiento breve previo a la accion mediante una intencion corta entre etiquetas think, con decodificacion en modo thinking y temperatura 0.
- Seguimiento de objetivos en ingles con memoria limitada al historial textual de los ultimos 8 pasos.
- Comprension de imagenes de interfaz movil (image-text-to-text) para localizar elementos y decidir la siguiente interaccion.
- Respuesta a preguntas sobre la pantalla mediante la accion `answer`, aunque en este modelo de desarrollo esa accion no se emite nunca por falta de supervision en el dataset.
- No se documenta soporte de tool calling generico, function calling fuera del esquema de acciones, agentes multi-paso con planificacion autonoma ni capacidades de audio.

## Casos de uso

- Investigacion en agentes GUI moviles: sirve como linea base reproducible para comparar tecnicas de ajuste sobre AndroidControl, ya que el autor publica resultados y harness de evaluacion en el repositorio del proyecto.
- Automatizacion de pruebas de interfaz en Android: el modelo puede predecir la siguiente accion sobre una captura en un banco de pruebas controlado, permitiendo generar secuencias de interaccion para test end-to-end sin tocar dispositivos reales con cuentas activas.
- Evaluacion de modelos VLM pequenos en tareas de control de pantalla: con 1918 millones de parametros y 2,66 segundos por paso en GPU Apple M5, es adecuado para experimentos con presupuesto de computo ajustado.
- Extraccion de intenciones de bajo nivel: la salida estructurada JSON con tipos de accion y coordenadas facilita su integracion en pipelines de analisis de trayectorias y en la generacion de datasets sinteticos de acciones.
- Estudio del sesgo inducido por el dataset: el modelo reproduce el patron de `wait` de las etiquetas de AndroidControl, lo que lo convierte en un caso de estudio util para investigar como los datos de demostracion condicionan el comportamiento del agente.
- Prototipado de asistentes de accesibilidad supervisados: en un entorno simulado y con revision humana, puede proponer acciones para usuarios con dificultades motoras, aunque no esta recomendado para uso desatendido.
- Reproduccion de resultados academicos: al estar conservado explicitamente para reproducibilidad, permite replicar las cifras publicadas en la comparacion held-out del proyecto.

## Benchmarks y rendimiento

Resultados publicados por el autor, una ejecucion por benchmark, temperatura 0, GGUF 4-bit, con las excepciones contadas como fallos.

| Benchmark | AndroidControlOnly (este modelo) | Main (posterior) |
|---|---|---|
| AndroidWorld held-out seeds 7 / 1234 / 2026 (348 tareas) | 32 (11 / 10 / 11) | 54 |
| AndroidWorld seed 30 (116 tareas, desarrollo) | 15 (modelo base: 1) | 18 |
| AndroidControl test, precision de paso high-level / low-level | 0,715 / 0,948 | 0,728 / 0,908 |
| Precision terminal `complete` | 0,792 | 0,716 |
| Dev splits: GUI-Odyssey / AMEX / ScreenQA | 0,269 / 0,306 / 0,000 | no disponible |
| MMStar / MMLU (base 52,1 % / 48,9 %) | 57,1 % / 49,5 % | 52,9 % / 50,4 % |
| Apple M5 GPU, mediana de segundos por paso | 2,66 | 2,96 |

La diferencia de Main frente a AndroidControlOnly en los seeds held-out es de +6,3 puntos (IC 95 % de +1,1 a +11,5, p = 0,02).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 1918 millones de parametros, en 4-bit el peso ronda 1 GB y en fp16 unos 3,8 GB, mas el coste de la torre de vision y de los aproximadamente 720 tokens de imagen por paso.
- GPU recomendadas: no se especifican modelos concretos. El autor reporta mediciones en GPU de Apple M5.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque la informacion no detalla modelos concretos ni margenes de VRAM.
- Opciones de despliegue: transformers (libreria declarada), con soporte de pesos safetensors y una version GGUF 4-bit publicada por el autor para inferencia cuantizada.
- Latencia y throughput: mediana de 2,66 segundos por paso en GPU Apple M5 con GGUF 4-bit; no se publican datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v1 (este) | 1.918.181.888 | no disponible | AndroidWorld held-out 32/348; AndroidControl test 0,715 / 0,948 | LFM Open License v1.0 | Hugging Face, 78 descargas |
| LFM3-VL-2B-MobileAgent (Main) | no disponible | no disponible | AndroidWorld held-out 54/348; AndroidControl test 0,728 / 0,908 | LFM Open License v1.0 (presumible) | Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | no disponible | no disponible | AndroidWorld seed 30: 1/116; MMStar 52,1 %; MMLU 48,9 % | LFM Open License v1.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con otros agentes GUI moviles de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion: el autor advierte explicitamente de que no debe dejarse actuar sin supervision en un telefono con cuentas reales, mensajes o pagos.
- Estado de desarrollo: esta sustituido por la version Main y no esta recomendado para uso en produccion; se conserva solo para reproducibilidad.
- Nunca emite la accion `answer`: AndroidControl no tiene supervision de respuestas, por lo que falla todas las tareas de pregunta sobre la pantalla (ScreenQA 0,000).
- Bucles de espera: un tercio de sus pasos en AndroidWorld son `wait` bajo intenciones que no implican esperar, un patron copiado de las etiquetas de AndroidControl y corregido despues en WaitRelabel.
- Solo objetivos en ingles y una unica captura por paso, sin memoria mas alla del historial textual de 8 pasos.
- Entrenado exclusivamente con demostraciones grabadas; nunca ha interactuado con un telefono en vivo durante el entrenamiento.
- Riesgo de alucinacion en la localizacion de elementos y en la eleccion de acciones, especialmente fuera de la distribucion de AndroidControl.
- Licencia LFM Open License v1.0 heredada del modelo base: es necesario revisar sus terminos antes de cualquier uso comercial, ya que la model card la etiqueta como "other".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Version Main recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-AndroidControl
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
- Licencia: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v1/blob/main/LICENSE
