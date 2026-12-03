# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FullMix

## Resumen

LFM3-VL-2B-MobileAgent-Dev-FullMix es un modelo de visión-lenguaje de 1.918 millones de parámetros derivado de LiquidAI/LFM3-VL-2B, ajustado mediante LoRA SFT para actuar como agente de interfaz gráfica en Android. Lo desarrolla el colectivo ExperimentalMachines dentro del proyecto LFM3 Mobile Agent, y su función es recibir una captura de pantalla, el objetivo del usuario, la lista de aplicaciones instaladas y el historial de pasos previos, y emitir una única acción JSON en una rejilla normalizada de 0 a 1000. Resuelve el problema de la automatización de tareas móviles a partir únicamente de píxeles, sin acceso a la jerarquía de vistas ni a APIs internas de las aplicaciones.

El modelo se entrenó con una pasada completa sobre el dataset MobileAgent-SFT-FullMix (173.430 filas, aproximadamente el doble de datos que la variante Main), incorporando una ventana de historial de 24 pasos y notas de tipo "sin cambio visible" cuando la captura siguiente no varía. Es relevante porque explora el efecto de ampliar el historial y la cobertura de datos sobre el comportamiento de parada de un agente móvil, un punto crítico en producción donde los falsos completados degradan la fiabilidad.

No obstante, se trata de un modelo de desarrollo conservado únicamente para reproducir resultados: falló uno de los criterios preinscritos del gate offline (emite `status` al menos dos pasos antes del final en el 3,64% de los episodios de AndroidControl, frente al umbral del 3,24%) y el autor recomienda explícitamente usar la variante Main. Su relevancia es, por tanto, metodológica y de investigación, no de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (LFM3-VL), torre de visión congelada durante el ajuste LoRA |
| Parametros totales | 1.918.181.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el prompt incluye los últimos 24 pasos de historial |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M con proyector de visión) disponible en repositorio separado |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (etiquetada como other en Hugging Face) |
| Formato de pesos | safetensors, GGUF, adaptador LoRA en `lora_adapter/` |
| Modelo base | LiquidAI/LFM3-VL-2B (commit `23387be`) |
| Método de ajuste | LoRA SFT, rango 64, alpha 128, fusionado en los pesos |
| Entrada visual | una captura de pantalla por paso, redimensionada a un máximo de 880 × 880 px de área |
| Formato de salida | etiquetas think con intención corta seguidas de una acción JSON en rejilla 0-1000 |
| Tamaño del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B, un transformer multimodal de 2B parámetros que combina un codificador de visión con un modelo de lenguaje. Sobre él se aplicó un ajuste supervisado con LoRA de rango 64 y alpha 128 únicamente sobre el modelo de lenguaje, manteniendo congelada la torre de visión; el adaptador se fusionó posteriormente en los pesos finales y se conserva una copia en `lora_adapter/`. El entrenamiento consistió en una sola pasada de 5.420 pasos con 32 filas por paso, tasa de aprendizaje 2e-4 con decaimiento coseno, sin checkpointing de gradientes, sobre una única GPU H100 durante 3,4 horas.

Los datos provienen de MobileAgent-SFT-FullMix en su commit `45331aaa`: todas las filas de AndroidControl, GUI-Odyssey y AMEX sin límite de muestras (con intenciones en blanco rellenadas a partir de Aguvis), MemGUI-3K y ScreenQA. La innovación destacable no está en la arquitectura sino en el formato de interacción: historial de texto de 24 pasos y anotación "[no visible change]" tras pasos cuya captura siguiente no cambia, lo que busca mejorar la comprensión de la dinámica temporal de la pantalla. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de acciones de agente móvil en formato JSON compacto sobre una rejilla normalizada 0-1000: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Comprensión de capturas de pantalla de Android para localizar elementos de interfaz y decidir la siguiente acción.
- Razonamiento de intención corto mediante etiquetas think antes de cada acción.
- Gestión de historial multi-paso: incorpora los últimos 24 pasos en el prompt, con notas de ausencia de cambio visual.
- Respuesta a preguntas del usuario mediante la acción `answer`, con formato corto y adaptado a lo solicitado.
- Finalización de tareas sin petición de información mediante `status` con estados complete o infeasible.
- Selección de aplicaciones entre las instaladas, indicadas explícitamente en el prompt.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de audio, tool calling genérico ni function calling fuera del esquema de acciones propio.

## Casos de uso

- Investigación sobre agentes GUI móviles: reproducir los resultados del round 7 del proyecto LFM3 Mobile Agent con el mismo dataset, ventana de historial y notas de cambio, tal como indica el autor.
- Automatización de pruebas de regresión en aplicaciones Android: el modelo puede ejecutar secuencias de acciones sobre un emulador y comparar la trayectoria generada con la esperada, usando el harness de AndroidWorld con `--history_steps 24 --nochange_notes`.
- Evaluación comparativa de estrategias de historial: sirve como referencia para medir el efecto de ampliar la ventana de 8 a 24 pasos frente a la variante Main en tareas largas (precisión de paso 0,471 frente a 0,367 en AndroidLens con pasos ≥ 10).
- Estudio del comportamiento de parada: útil para analizar falsos completados y paradas tempranas, dado que el propio modelo exhibe un 3,64% de `status` prematuro en AndroidControl y 27 falsos completados en la ejecución exploratoria de AndroidWorld.
- Prototipado de asistentes de accesibilidad que operen solo con píxeles: al no depender de la jerarquía de vistas, puede aplicarse en entornos donde esa información no está expuesta, aunque su licencia y estado de desarrollo limitan el uso comercial.
- Generación de datos sintéticos de trayectorias: las salidas JSON del modelo pueden filtrarse y revisarse para construir datasets de entrenamiento de agentes móviles, aprovechando su cobertura sobre AndroidControl, GUI-Odyssey y MemGUI.
- Despliegue en dispositivos con recursos limitados para experimentación: la versión GGUF Q4_K_M con proyector de visión permite ejecución local en hardware de consumo, como demuestra la ejecución del autor en un emulador sobre Mac.

## Benchmarks y rendimiento

Evaluación offline en Transformers bf16 con decodificación greedy. FullMix se evalúa con su propio formato de prompt y Main con el suyo de 8 pasos, usando el mismo evaluador.

| Metrica | FullMix | Main | Umbral del gate |
|---|---|---|---|
| AndroidControl test, precisión de paso de alto nivel | 0,753 | 0,727 | ≥ 0,707 |
| dev_answer / dev_complete | 0,882 / 0,800 | 0,890 / 0,763 | ≥ 0,840 / ≥ 0,713 |
| AndroidControl: `status` ≥ 2 pasos antes del final | 3,64% | 2,74% | ≤ 3,24% (falla) |
| AndroidLens precisión de paso en pasos ≥ 10 | 0,471 | 0,367 | ≥ 0,367 |
| AndroidLens precisión de paso, todos los pasos | 0,507 | 0,414 | — |
| AndroidLens `complete` en el último paso real | 57,6% | 12,2% | — |
| MemGUI dev precisión de paso | 0,697 | 0,421 | — |
| Pérdida de validación (AndroidControl val, formato de Main) | 0,252 | 0,306 | — |

Ejecución exploratoria en AndroidWorld (semilla 30, 116 tareas, GGUF 4 bits sobre emulador en Mac, fuera del gate):

| Metrica | Main | FullMix |
|---|---|---|
| Éxitos | 18 | 21 (p emparejado = 0,61) |
| Falsos completados | 25 | 27 |
| Proporción de pasos en espera | 29,1% | 16,9% |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB para los pesos de 1.918 millones de parámetros, más el coste de activaciones y del codificador de visión; el repositorio completo ocupa 4,1 GB.
- La cuantización GGUF Q4_K_M con proyector de visión reduce el requisito a un rango de 1,5 a 2,5 GB, apta para GPUs de consumo con 4 GB o más.
- GPU recomendadas para entrenamiento o evaluación en precisión completa: H100 (el autor usó una sola durante 3,4 horas para el ajuste LoRA), A100 40/80 GB para trabajos más largos.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también en Apple Silicon mediante llama.cpp.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama con el GGUF publicado, y servidores compatibles con endpoints; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La ejecución exploratoria en AndroidWorld se realizó sobre un emulador en Mac con GGUF 4 bits, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión AndroidControl | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-FullMix | 1,918 B | historial de 24 pasos | 0,753 | lfm1.0 | Desarrollo, no recomendado |
| LFM3-VL-2B-MobileAgent (Main) | 1,918 B | historial de 8 pasos | 0,727 | lfm1.0 | Evaluado y recomendado por el autor |
| LFM3-VL-2B-MobileAgent-Counterfactual | no disponible | no disponible | no disponible | lfm1.0 | Sucesor orientado a reducir falsos completados |
| LiquidAI/LFM3-VL-2B (base) | 1,918 B | no disponible | no disponible | lfm1.0 | Modelo base sin ajuste de agente |

La comparación directa con alternativas de otros autores (por ejemplo, agentes GUI de 2B a 7B parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor indica explícitamente que no se recomienda su uso y que debe emplearse LFM3-VL-2B-MobileAgent en su lugar.
- Fallo del gate preinscrito: emite `status` dos o más pasos antes del final en el 3,64% de los episodios de AndroidControl, por encima del umbral del 3,24%; en las mismas filas dice `status` donde Main continúa 114 veces, frente a 52 en sentido inverso (p < 0,0001).
- La parada temprana es el principal fallo online de esta familia de modelos, por lo que no se ejecutó como prueba confirmatoria en línea.
- En la ejecución exploratoria de AndroidWorld registra 27 falsos completados frente a 25 de Main, pese a obtener 21 éxitos frente a 18 (p = 0,61, no significativo).
- Solo soporta inglés; no se documentan otros idiomas.
- Entrada limitada a una captura por paso redimensionada a 880 × 880 px de área; pantallas de alta densidad pueden perder detalle.
- El prompt de sistema y el formato de acciones son específicos: cualquier uso en producción debe replicar la ventana de 24 pasos y las notas de cambio para mantener el rendimiento observado.
- Licencia lfm1.0: es necesario revisar los términos del archivo LICENSE del repositorio antes de cualquier uso comercial, dado que se etiqueta como "other".
- Riesgo de alucinación en la localización de elementos y en la selección de aplicaciones instaladas; no se han publicado evaluaciones de sesgo.
- No se han publicado datos de latencia, throughput ni consumo de memoria en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FullMix
- Versión GGUF: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FullMix-GGUF
- Modelo recomendado (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Sucesor Counterfactual: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Counterfactual
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-FullMix
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Resultados completos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Preregistro del round 7: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-07-full-mix-long-history.md
