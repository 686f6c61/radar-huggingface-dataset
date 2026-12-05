# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly

## Resumen

LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly es un ajuste fino supervisado (SFT) del modelo vision-lenguaje LiquidAI/LFM3-VL-2B, desarrollado por ExperimentalMachines, orientado a la operacion de telefonos Android a partir de capturas de pantalla. El modelo recibe un objetivo en lenguaje natural, el historial de los ultimos ocho pasos y una captura de pantalla, y emite una unica accion siguiente en formato JSON compacto con coordenadas normalizadas en una rejilla de 0 a 1000. Es, por tanto, un agente GUI movil especializado en el bucle percepcion-accion de un solo paso.

El modelo parte de la arquitectura LFM3-VL de Liquid AI (1.918 millones de parametros, aproximadamente 2B) y se entrena exclusivamente con el split oficial de entrenamiento del dataset AndroidControl, un total de 99.216 filas. El ajuste se realiza mediante LoRA de rango 64 y alpha 128 sobre el modelo de lenguaje, manteniendo congelado el torre de vision, y posteriormente se fusionan los pesos en el checkpoint final.

Es relevante como referencia reproducible: el propio autor lo marca como modelo de desarrollo, superado por una version posterior (LFM3-VL-2B-MobileAgent), y lo conserva como linea base en sus comparaciones held-out. Su interes tecnico radica en documentar con detalle el comportamiento de un agente movil entrenado solo con demonstraciones de AndroidControl, incluyendo sus fallos caracteristicos (bucles de espera, ausencia total de respuestas a preguntas sobre la pantalla).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (transformer vision-lenguaje, `lfm3_vl` en transformers) |
| Parametros totales | 1.918.181.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de texto limitado a los ultimos 8 pasos; imagen redimensionada a un maximo de 880x880 px, unos 720 tokens de imagen) |
| Tipos de cuantizacion | 4-bit GGUF disponible en repo separado; safetensors en el repo principal |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | safetensors (transformers, `custom_code`); adaptador LoRA en `lora_adapter/`; GGUF 4-bit en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer vision-lenguaje de la familia LFM3-VL de Liquid AI. Sobre el checkpoint base se aplica un ajuste supervisado con LoRA de rango 64 y alpha 128 unicamente sobre el modelo de lenguaje, dejando el torre de vision congelado. El entrenamiento consistio en 1.250 pasos con batches de 32 filas y una tasa de aprendizaje de 2e-4, ejecutado en GPU de Modal. Los adaptadores se fusionan en los pesos finales, aunque se conserva una copia en `lora_adapter/`.

Los datos provienen exclusivamente del split oficial de entrenamiento de AndroidControl (99.216 filas) a traves del dataset MobileAgent-SFT-AndroidControl. No hay entrenamiento con interaccion en vivo ni refuerzo a partir de recompensas: el modelo aprende por imitacion de demonstraciones grabadas. El formato de entrada combina un objetivo (`Goal: ...`), un historial de los ultimos ocho pasos como pares intencion-accion JSON y una captura de pantalla por paso. La salida esperada es una intencion breve entre etiquetas think seguida de una accion JSON con coordenadas enteras en rejilla 0-1000. La decodificacion recomendada es con modo pensamiento activado y temperatura 0.

## Capacidades

- Generacion de la siguiente accion en un telefono Android a partir de una captura de pantalla: click, long press, input de texto, scroll, abrir app, navegar atras, ir a inicio, pulsar enter, esperar, responder o marcar estado de la tarea.
- Razonamiento de intencion breve antes de cada accion (modo pensamiento con etiquetas think).
- Coordenadas normalizadas en rejilla 0-1000, lo que facilita la conversion a pixeles en cualquier resolucion.
- Seguimiento de un objetivo en ingles con memoria limitada a los ultimos ocho pasos en texto.
- Capacidad de vision para interpretar la pantalla: elementos de interfaz, texto visible y estado de la aplicacion.
- No soporta tool calling generico ni function calling fuera del esquema de acciones predefinido.
- No soporta agentes multi-paso mas alla del bucle externo que el orquestador implemente sobre las acciones emitidas.
- Multilingue: solo ingles.
- Capacidad de respuesta a preguntas sobre la pantalla: tecnicamente el esquema incluye la accion `answer`, pero este modelo nunca la emite por falta de supervision en AndroidControl.

## Casos de uso

- Investigacion en agentes GUI moviles: sirve como linea base reproducible para comparar tecnicas de SFT, reetiquetado de datos y curricula sobre AndroidWorld y AndroidControl.
- Automatizacion de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones sobre emuladores para explorar flujos y detectar regresiones de UI en pipelines de CI.
- Prototipado de asistentes de accesibilidad: dado un objetivo en ingles y capturas periodicas, propone la accion siguiente para guiar a un usuario en la realizacion de tareas en pantalla.
- Generacion de datos sinteticos de interaccion: al ejecutarse sobre emuladores, produce trayectorias etiquetadas que pueden filtrarse y reutilizarse para entrenar modelos posteriores.
- Evaluacion de robustez de agentes: su patron documentado de bucles de `wait` bajo intenciones que no son de espera lo convierte en un caso de estudio util para disenar detectores de bucles y heuristicas de recuperacion.
- Docencia y demostraciones: por su tamano (~2B) y su GGUF 4-bit, puede desplegarse en hardware de consumo para ilustrar el funcionamiento de un agente movil de un solo paso.
- Comparacion de estrategias de decodificacion: con temperatura 0 y modo pensamiento, permite medir el impacto de variantes de prompting y de representacion de coordenadas en la precision de paso.

## Benchmarks y rendimiento

Resultados publicados por el autor, una ejecucion por benchmark, temperatura 0, GGUF 4-bit; las excepciones cuentan como fallos.

| Benchmark | AndroidControlOnly | Main (posterior) |
|---|---|---|
| AndroidWorld seeds held-out 7 / 1234 / 2026 (348 tareas) | 32 (11 / 10 / 11) | 54 |
| AndroidWorld seed 30 (116 tareas, desarrollo) | 15 (base: 1) | 18 |
| AndroidControl test, precision de paso high-level / low-level | 0.715 / 0.948 | 0.728 / 0.908 |
| Precision terminal `complete` | 0.792 | 0.716 |
| Dev splits GUI-Odyssey / AMEX / ScreenQA | 0.269 / 0.306 / 0.000 | no disponible |
| MMStar / MMLU (base 52,1% / 48,9%) | 57,1% / 49,5% | 52,9% / 50,4% |
| Apple M5 GPU, mediana de segundos por paso | 2,66 | 2,96 |

Diferencia de Main frente a AndroidControlOnly en las seeds held-out: +6,3 puntos (IC 95% +1,1 a +11,5, p = 0,02).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, en torno a 4 GB solo para pesos, mas overhead de activaciones y del torre de vision; en GGUF 4-bit, aproximadamente 1,2-1,5 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas para FP16; para 4-bit basta con 4-6 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 y superiores; el autor reporta inferencia en GPU integrada de Apple M5 con 2,66 s de mediana por paso.
- Opciones de despliegue: transformers con `custom_code` (requiere confiar en codigo remoto), llama.cpp u Ollama mediante el GGUF 4-bit del repo separado; vLLM y TGI no estan confirmados para esta arquitectura.
- Latencia y throughput: 2,66 s por paso en Apple M5 GPU con 4-bit; no se han publicado cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly | ~1,92B | no disponible (historial de 8 pasos) | 32 / 348 | LFM Open License v1.0 | Hugging Face, GGUF 4-bit |
| LFM3-VL-2B-MobileAgent (Main) | ~1,92B | no disponible | 54 / 348 | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | no disponible | 1 / 116 en seed 30 | LFM Open License v1.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con otros agentes GUI moviles de la literatura (por ejemplo, modelos especializados en AndroidWorld de otros autores), por lo que la comparativa se limita a la familia LFM3-VL.

## Limitaciones y advertencias

- Modelo de investigacion: no debe operar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Nunca emite la accion `answer`: AndroidControl no tiene supervision de respuestas, por lo que falla todas las tareas de pregunta sobre la pantalla (ScreenQA 0.000).
- Bucles de espera: un tercio de sus pasos en AndroidWorld son `wait` bajo intenciones que no son de espera, patron copiado de las etiquetas de AndroidControl y corregido en versiones posteriores.
- Memoria limitada: solo dispone de los ultimos ocho pasos en texto, sin memoria visual mas alla de la captura actual.
- Solo ingles: los objetivos deben formularse en ingles.
- Entrenado unicamente con demonstraciones grabadas; nunca ha interactuado con un telefono en vivo durante el entrenamiento.
- Licencia LFM Open License v1.0: conviene revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Superado por LFM3-VL-2B-MobileAgent: el propio autor recomienda usar la version Main en lugar de esta.
- Riesgo de alucinacion en la interpretacion de la pantalla y en la eleccion de coordenadas, especialmente en interfaces no representadas en AndroidControl.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Version recomendada (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-AndroidControl
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
