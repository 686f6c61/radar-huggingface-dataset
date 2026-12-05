# experimentalmachines/LFM3-VL-2B-MobileAgent

## Resumen

LFM3-VL-2B-MobileAgent es un ajuste fino del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollado por ExperimentalMachines, orientado a la operacion autonoma de telefonos Android a partir de una captura de pantalla por paso. El modelo recibe el objetivo del usuario, la lista de aplicaciones instaladas, el historial de los ultimos ocho pasos y la captura actual, y devuelve una unica accion en JSON compacto precedida de una intencion breve. Resuelve el problema de los agentes GUI moviles que navegan hasta la respuesta pero no la formulan, o que inventan nombres de aplicaciones, mediante un prompt que distingue explicitamente entre responder y completar.

Tecnicamente es un transformer vision-lenguaje de aproximadamente 1.918 millones de parametros, ajustado con LoRA de rango 64 y alpha 128 sobre el modelo de lenguaje, con la torre de vision congelada y el adaptador fusionado en los pesos finales. El entrenamiento consistio en 1.250 pasos de 32 filas con una tasa de aprendizaje de 2e-4, lo que equivale a 0,43 epocas sobre 92.229 filas, ejecutado en una sola A100.

Su relevancia actual radica en que demuestra que un modelo de menos de 2.000 millones de parametros puede ejecutarse en un telefono de gama alta (unos 39 segundos por paso en una CPU Snapdragon 8 Elite Extreme Gen 6) y alcanzar 54 tareas resueltas sobre 348 en semillas retenidas de AndroidWorld, frente a 47 de GUI-Owl-1.5-2B, aunque sin demostrar superioridad estadistica. La licencia LFM1.0 y el formato GGUF de 4 bits (1,30 GB) lo hacen desplegable en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia LFM3-VL); LoRA SFT fusionado sobre el modelo base |
| Parametros totales | 1.918.181.888 (~1,92 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit GGUF (1,30 GB con su proyector de vision); pesos safetensors en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM1.0 (licencia propia de LiquidAI, catalogada como "other") |
| Formato de pesos | safetensors (transformers, custom_code) y GGUF de 4 bits |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B en el commit `23387be`, un transformer multimodal que procesa una captura de pantalla redimensionada a un maximo de 880 × 880 pixeles de area (unos 720 tokens de imagen) junto con texto estructurado. El ajuste se realizo mediante LoRA SFT de rango 64 y alpha 128 aplicado unicamente al modelo de lenguaje, manteniendo congelada la torre de vision; el adaptador resultante se fusiono en los pesos finales y se conserva una copia en `lora_adapter/`.

El entrenamiento cubrio 1.250 pasos de 32 filas con tasa de aprendizaje 2e-4, lo que representa 0,43 epocas de un dataset de 92.229 filas, en una sola GPU A100. Los datos provienen del dataset MobileAgent-SFT en el commit `3375539` e incorporan filas FilledIntents en el prompt v4 (con reglas de respuesta frente a completado y lista de aplicaciones instaladas), 2.386 episodios de navegar-y-responder generados por Qwen3-VL-8B-Instruct y verificados con una segunda llamada y una comprobacion tipada estricta, y respuestas ScreenQA mas cortas. No se usaron tareas, variantes, trayectorias ni verificadores de AndroidWorld durante el entrenamiento.

La innovacion principal es de diseno de prompt y datos, no de arquitectura: el sistema explicita cuando debe emitirse una accion `answer` frente a una accion `status` con `goal_status`, y restringe `open_app` a nombres de la lista de aplicaciones instaladas, lo que elimina la invencion de aplicaciones observada en versiones anteriores. La salida sigue el formato de intencion breve entre etiquetas think seguida de un unico JSON de accion con coordenadas enteras en una rejilla de 0 a 1000.

## Capacidades

- Control de interfaz Android: pulsacion, pulsacion larga, entrada de texto, desplazamiento direccional, abrir aplicacion, navegacion atras e inicio, tecla enter y espera.
- Respuesta a preguntas dentro del flujo del agente mediante la accion `answer`, con formato corto y ajustado a lo solicitado.
- Declaracion de tarea completada o infeasible mediante `status`, separada de la respuesta a preguntas.
- Razonamiento de un solo paso con intencion breve en etiquetas think antes de la accion JSON.
- Percepcion visual de capturas de pantalla con resolucion limitada a 880 × 880 pixeles de area.
- Uso del historial de los ultimos ocho pasos en formato `n. <intent> -> <action JSON>`.
- Seleccion de aplicaciones restringida a la lista de aplicaciones instaladas proporcionada en el prompt.
- Capacidades multimodales heredadas del modelo base en tareas de imagen-texto (MMStar 52,9%, MMLU 50,4%), sin mejora significativa respecto a la base.
- Soporte de tool calling y function calling: no disponible de forma explicita; el mecanismo de accion JSON actua como interfaz estructurada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de pruebas de aceptacion en Android: el modelo puede ejecutar flujos de extremo a extremo sobre un emulador o dispositivo real, emitiendo una accion por paso y declarando el estado final, lo que permite construir suites de regresion de interfaz sin scripts fragiles.
- Asistencia a usuarios con movilidad reducida: dado un objetivo en lenguaje natural y la lista de aplicaciones instaladas, el agente navega y responde preguntas sobre la pantalla, con la ventaja de que el modelo cabe en el propio telefono en formato GGUF de 4 bits.
- Automatizacion de tareas repetitivas en el dispositivo: rellenar formularios, abrir aplicaciones concretas y encadenar pasos con historial de ocho acciones, adecuado por su latencia de unos 2,96 segundos por paso en una GPU Apple M5.
- Investigacion en agentes GUI: sirve como linea base reproducible de menos de 2.000 millones de parametros con evaluacion preregistrada en AndroidWorld y MobileWorld, util para comparar tecnicas de prompting y datos.
- Despliegue en produccion con restricciones de privacidad: al ejecutarse en local con llama.cpp y pesos de 1,30 GB, las capturas de pantalla no abandonan el dispositivo, lo que encaja en escenarios con datos sensibles.
- Prototipado rapido de asistentes de navegacion movil: el formato de salida JSON compacto y la separacion entre responder y completar facilitan la integracion en orquestadores que validan acciones antes de ejecutarlas.
- Generacion de datos sinteticos de interaccion movil: los episodios de navegar-y-responder y las respuestas cortas de ScreenQA pueden reutilizarse para entrenar o evaluar otros agentes.

## Benchmarks y rendimiento

| Benchmark | Main | GUI-Owl-1.5-2B | MAI-UI-2B |
|---|---|---|---|
| AndroidWorld semillas retenidas 7 / 1234 / 2026 (348 tareas) | 54 (18 / 17 / 19) | 47 | no ejecutado |
| AndroidWorld semilla 30 (116 tareas, desarrollo) | 18 | 23 | 32 |
| MobileWorld (105 tareas GUI en ingles) | 6 | 22 | 11 |
| CPU de telefono (Snapdragon 8 Elite Extreme Gen 6), segundos por paso | ~39 | ~1.100 | ~1.063 |
| GPU Apple M5, mediana de segundos por paso | 2,96 | 7,00 | 9,35 |
| AndroidControl test, precision de paso alto/bajo nivel | 0,728 / 0,908 | no disponible | no disponible |
| Coincidencia estricta de respuesta en 136 preguntas retenidas | 0,868 | no disponible | no disponible |
| MMStar / MMLU | 52,9% / 50,4% | no disponible | no disponible |

En las semillas retenidas, la comparacion con GUI-Owl arroja +2,0 puntos con intervalo de confianza del 95% de [−4,5, +8,6] y p = 0,60: no inferior en el margen preregistrado de −6,9 puntos, pero sin demostrar superioridad. La ventaja procede de plantillas cuyo texto de objetivo no cambia con la semilla; en las 78 plantillas cuyo texto si cambia, ambos modelos estan igualados (32 frente a 33). En MobileWorld GUI-Owl es claramente superior (p = 3 × 10⁻⁵). El modelo responde 6 de las 25 tareas de pregunta de la semilla 30, frente a 0 de las versiones Dev anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en 4-bit GGUF (1,30 GB de pesos con proyector de vision) y alrededor de 4 GB en precision completa en safetensors.
- GPU recomendadas: A100 para entrenamiento (una unidad fue suficiente para el SFT); para inferencia, cualquier GPU consumer con 4 GB o mas de memoria, incluidas RTX 3060, RTX 4060 y superiores.
- Cabe en GPU consumer: si, en todas las GPU con al menos 4 GB de VRAM en cuantizacion de 4 bits.
- Despliegue: llama.cpp con el GGUF de 4 bits (entorno usado en la evaluacion), transformers con `custom_code` para los safetensors, y Ollama o vLLM como alternativas no verificadas en la model card.
- Latencia: unos 2,96 segundos por paso en GPU Apple M5 y unos 39 segundos por paso en CPU Snapdragon 8 Elite Extreme Gen 6 con un limite de 1.024 tokens; a ese mismo limite, GUI-Owl tarda unos 198 segundos y MAI-UI unos 183.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (semillas retenidas) | MobileWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent | ~1,92 mil millones | no disponible | 54/348 | 6/105 | LFM1.0 | Hugging Face, safetensors y GGUF |
| GUI-Owl-1.5-2B | ~2 mil millones (estimado) | no disponible | 47/348 | 22/105 | no disponible | no disponible |
| MAI-UI-2B | ~2 mil millones (estimado) | no disponible | no ejecutado | 11/105 | no disponible | no disponible |

La comparativa se limita a los dos modelos incluidos en la evaluacion del autor; no se dispone de datos de contexto, licencia ni parametros exactos de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card se interrumpe en la seccion de limitaciones ("Research mo..."), por lo que las advertencias del autor estan incompletas.
- No se demuestra superioridad estadistica sobre GUI-Owl en las semillas retenidas; la diferencia de +2,0 puntos tiene un intervalo de confianza que cruza cero.
- Rendimiento claramente inferior a GUI-Owl en MobileWorld (6 frente a 22 sobre 105 tareas), lo que sugiere poca generalizacion fuera de AndroidWorld.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion en nombres de aplicaciones mitigado por la lista de instaladas, pero no eliminado; el modelo puede declarar `complete` sin haber respondido si el prompt no lo guia.
- Evaluado con una sola captura por paso y temperatura 0; el comportamiento con otras configuraciones de decodificacion no esta documentado.
- La licencia LFM1.0 es propia de LiquidAI y puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de un despliegue en produccion.
- El modelo base arrastra sesgos no documentados en la informacion disponible; no se han publicado analisis de sesgo especificos.
- Longitud de contexto no disponible, lo que impide planificar tareas que requieran historiales largos mas alla de los ocho pasos incluidos en el prompt.
- Uso previsto de investigacion; no hay garantias de robustez en produccion ni datos de latencia en servidores GPU dedicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Version GGUF de 4 bits: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-GGUF
- Version previa Dev-FilledIntents: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT
- Guia de nomenclatura del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
