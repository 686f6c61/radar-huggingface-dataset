# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.5-D

## Resumen

LFM3-VL-2B-MobileAgent-v4.5-D, renombrado por su autor como LFM3-VL-2B-MobileAgent-Dev-FullMix, es un modelo vision-lenguaje de 1.918 millones de parametros construido por ExperimentalMachines mediante un ajuste fino con LoRA sobre LiquidAI/LFM3-VL-2B. Su proposito es actuar como agente de interfaz grafica para Android: recibe una captura de pantalla y un objetivo en lenguaje natural y emite una unica accion en formato JSON sobre una rejilla normalizada de 0 a 1000. El modelo esta pensado exclusivamente para investigacion en automatizacion de moviles.

Se trata de un modelo de desarrollo conservado para reproducibilidad, no recomendado para uso en produccion. La model card indica explicitamente que el modelo evaluado es su predecesor LFM3-VL-2B-MobileAgent y que este FullMix fallo una de las comprobaciones del gate offline preinscrito: emite la accion `status` (fin de tarea) al menos dos pasos antes del final real en el 3,64 % de los episodios de AndroidControl, por encima del umbral del 3,24 %.

El interes tecnico radica en su receta de entrenamiento: una pasada completa sobre 173.430 filas del dataset MobileAgent-SFT-FullMix, con historial de texto de 24 pasos y notas de cambio visual, que mejora casi todas las metricas offline frente a su predecesor (precision de paso de 0,753 frente a 0,727 en AndroidControl) a costa de un mayor riesgo de terminacion prematura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (lfm3_vl), tower de vision congelado durante el ajuste |
| Parametros totales | 1.918.181.888 (aproximadamente 1,92 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el prompt incluye historial de los ultimos 24 pasos |
| Tipos de cuantizacion | 4-bit GGUF (Q4_K_M con proyector de vision); pesos en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (transformers, custom_code); GGUF disponible en repo aparte |
| Entrada de imagen | Una captura por paso, redimensionada a un maximo de 880 x 880 px de area |
| Salida | Etiquetas think con intencion corta seguidas de una accion JSON |
| Metodo de ajuste | LoRA SFT, rango 64, alpha 128, solo sobre el modelo de lenguaje; fusionado en los pesos (adaptador en `lora_adapter/`) |
| Modelo base | LiquidAI/LFM3-VL-2B @ `23387be` |
| Tamano del repo | 4,1 GB |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B de LiquidAI, un transformer vision-lenguaje de aproximadamente 2 B de parametros. El ajuste se realizo con LoRA de rango 64 y alpha 128 aplicado unicamente al modelo de lenguaje, manteniendo congelado el tower de vision, y el adaptador se fusiono posteriormente en los pesos finales. El entrenamiento consistio en una unica pasada de 5.420 pasos con 32 filas por paso, tasa de aprendizaje 2e-4 con decaimiento coseno, sin gradient checkpointing, sobre una H100 durante 3,4 horas.

Los datos proceden de MobileAgent-SFT-FullMix (173.430 filas, aproximadamente el doble que la receta "Main"), e incluyen todas las filas de AndroidControl, GUI-Odyssey y AMEX sin limite de tamano (con intenciones en blanco rellenadas a partir de Aguvis), MemGUI-3K y ScreenQA. La innovacion de esta version es el historial de texto de 24 pasos y las notas "[no visible change]" que se anaden tras un paso cuya captura siguiente no cambio. El prompt de sistema define once tipos de accion (click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status) con coordenadas enteras normalizadas en una rejilla de 0 a 1000.

## Capacidades

- Razonamiento visual sobre capturas de pantalla de Android: identifica elementos de interfaz y su posicion para generar coordenadas de accion.
- Generacion de acciones estructuradas en JSON unico por paso, con esquema fijo de once tipos de accion.
- Seguimiento de objetivos multi-paso mediante historial de texto de hasta 24 pasos previos.
- Deteccion de cambios visuales entre capturas consecutivas, anotada como "[no visible change]".
- Respuesta a preguntas del usuario mediante la accion `answer`, con formato corto y terminacion de la tarea.
- Declaracion de finalizacion o imposibilidad mediante la accion `status` con valores `complete` o `infeasible`.
- Entrada de texto en campos enfocados y apertura de aplicaciones por nombre dentro del conjunto de apps instaladas.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en agentes de interfaz grafica: sirve como punto de comparacion reproducible (junto con su predecesor Main) para estudiar el efecto del historial largo y las notas de cambio en tareas de automatizacion movil.
- Automatizacion de pruebas de aceptacion en Android: el modelo puede ejecutar guiones de navegacion sobre emuladores, generando acciones JSON que un arnes como AndroidWorld interpreta directamente.
- Benchmarking de modelos de agente movil: su formato de salida compacto y su rejilla de coordenadas normalizada facilitan la evaluacion automatica con evaluadores externos.
- Generacion de datos sinteticos de trayectorias: las secuencias de acciones con historial de 24 pasos pueden emplearse para aumentar datasets de entrenamiento de otros agentes.
- Prototipado de asistentes de accesibilidad: el modelo puede traducir un objetivo en lenguaje natural a una secuencia de toques y desplazamientos sobre la pantalla.
- Estudio de fallos de terminacion prematura: dado que la model card documenta el exceso de acciones `status` anticipadas, es util como caso de analisis para tecnicas de calibracion de parada.
- Despliegue en hardware modesto para experimentacion: la version GGUF Q4_K_M permite ejecutar el modelo en equipos de consumo para pruebas exploratorias.

## Benchmarks y rendimiento

Evaluacion offline en transformers bf16 con decodificacion greedy. FullMix se evalua con su propio formato de prompt e historial de 24 pasos; Main con su formato de 8 pasos, usando el mismo evaluador.

| Metrica | FullMix | Main | Umbral del gate |
|---|---|---|---|
| AndroidControl test, precision de paso de alto nivel | 0,753 | 0,727 | >= 0,707 |
| `dev_answer` / `dev_complete` | 0,882 / 0,800 | 0,890 / 0,763 | >= 0,840 / >= 0,713 |
| AndroidControl: `status` 2 o mas pasos antes del final | 3,64 % | 2,74 % | <= 3,24 % (falla) |
| AndroidLens precision de paso en pasos >= 10 | 0,471 | 0,367 | >= 0,367 |
| AndroidLens precision de paso, todos los pasos | 0,507 | 0,414 | No disponible |
| AndroidLens `complete` en el ultimo paso real | 57,6 % | 12,2 % | No disponible |
| MemGUI dev precision de paso | 0,697 | 0,421 | No disponible |
| Perdida de validacion (AndroidControl val, formato de Main) | 0,252 | 0,306 | No disponible |

Ejecucion exploratoria en AndroidWorld (semilla 30, 116 tareas, GGUF de 4 bits sobre emulador en Mac, fuera del gate):

| Metrica | Main | FullMix |
|---|---|---|
| Exitos | 18 | 21 (p emparejada = 0,61) |
| Finalizaciones falsas | 25 | 27 |
| Proporcion de pasos en espera | 29,1 % | 16,9 % |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,8 a 4,5 GB solo para pesos, mas memoria para activaciones y el proyector de vision.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 1,2 a 1,8 GB, apta para GPUs de consumo.
- GPU recomendadas: una H100 fue suficiente para el entrenamiento completo en 3,4 horas; para inferencia bastan GPUs consumer como RTX 3060 de 12 GB, RTX 4070 o superiores.
- Cabe en GPU consumer: si, tanto en bf16 (RTX 4090, RTX 3090) como en 4 bits (practicamente cualquier GPU con 4 GB o mas).
- Opciones de despliegue: transformers con `trust_remote_code` (arquitectura lfm3_vl con custom_code), llama.cpp u Ollama mediante el GGUF publicado en repo aparte, y vLLM si el soporte de la arquitectura lo permite (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. La model card solo documenta la duracion del entrenamiento (3,4 horas en una H100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-FullMix (este) | 1,92 B | No disponible (historial de 24 pasos) | Agente Android solo capturas | lfm1.0 | Modelo de desarrollo, no recomendado |
| LFM3-VL-2B-MobileAgent (Main) | 1,92 B | No disponible (historial de 8 pasos) | Agente Android solo capturas | lfm1.0 | Modelo evaluado y recomendado por el autor |
| LFM3-VL-2B-MobileAgent-Counterfactual | 1,92 B | No disponible | Agente Android, orientado a reducir finalizaciones falsas | lfm1.0 | Sucesor de FullMix |
| LiquidAI/LFM3-VL-2B | Aproximadamente 2 B | No disponible | Vision-lenguaje generalista | lfm1.0 | Modelo base |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion conservado solo para reproducibilidad; el autor no lo recomienda y remite a LFM3-VL-2B-MobileAgent como modelo evaluado.
- Falla el gate offline preinscrito por terminacion prematura: emite `status` dos o mas pasos antes del final en el 3,64 % de los episodios de AndroidControl, frente al 2,74 % de Main y el umbral del 3,24 % (p < 0,0001 en el analisis de discrepancias).
- En la ejecucion exploratoria de AndroidWorld registro 27 finalizaciones falsas frente a 25 de Main, el principal modo de fallo en linea de esta familia de modelos.
- Solo admite ingles; no hay soporte multilingue documentado.
- Limitado a capturas de pantalla de Android: no procesa audio, video ni otras modalidades.
- La licencia lfm1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; la model card la etiqueta como "other".
- Riesgo de alucinacion en la identificacion de elementos de interfaz y en la generacion de coordenadas, inherente a los agentes de GUI.
- El prompt de sistema y el formato de historial (24 pasos con notas de cambio) deben replicarse exactamente en tiempo de ejecucion; usar otra ventana degrada el rendimiento.
- No se han publicado datos de sesgos, latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.5-D
- Modelo recomendado (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Version GGUF: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FullMix-GGUF
- Sucesor Counterfactual: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Counterfactual
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-FullMix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Resultados completos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Preinscripcion de la ronda 7: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-07-full-mix-long-history.md
