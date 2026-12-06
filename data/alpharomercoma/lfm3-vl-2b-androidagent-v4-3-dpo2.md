# alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-dpo2

## Resumen

LFM3-VL-2B-AndroidAgent-v4.3-dpo2 (denominado oficialmente en su model card como LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes) es un modelo vision-lenguaje de 1.918 millones de parametros construido sobre la familia LFM3-VL de Liquid AI y afinado por el desarrollador independiente alpharomercoma para operar telefonos Android a partir de capturas de pantalla. Resuelve el problema del control de interfaz grafica movil: dado un objetivo en lenguaje natural, el historial de pasos previos y una captura de pantalla, emite una unica accion estructurada en JSON (click, input_text, scroll, open_app, answer, status, etc.) con coordenadas normalizadas en una rejilla 0-1000.

El modelo parte de `experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory` y aplica una ronda de DPO a nivel de paso sobre 851 pares equilibrados, construidos a partir de los propios errores del modelo predecesor (paradas prematuras, paradas omitidas e intenciones copiadas). La innovacion metodologica es el aprendizaje a partir del propio historial: el par preferido es el paso humano y el rechazado es el paso erroneo que el propio modelo genero en esa misma pantalla.

Es relevante ahora porque documenta un resultado negativo de forma transparente: el modelo supero la puerta de evaluacion offline pero fallo la puerta online en AndroidWorld (21/116 frente a 18/116 de OwnHistory, una diferencia dentro del ruido estadistico, con p = 0,55 en McNemar). El autor lo mantiene publico como modelo de desarrollo para reproducibilidad y recomienda no usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (lfm3_vl) con torre de vision congelada y proyector congelado; LoRA de lenguaje r64/alpha128 fusionado en los pesos |
| Parametros totales | 1.918.181.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de texto limitado a los ultimos 8 pasos) |
| Tipos de cuantizacion | 4-bit GGUF disponible en repo separado; safetensors en precision completa en este repo |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (heredada de Liquid AI; etiquetada como "other") |
| Formato de pesos | safetensors (transformers, custom_code); GGUF 4-bit en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer vision-lenguaje de la familia LFM3-VL. Cada paso procesa una captura de pantalla redimensionada a un maximo de 880 x 880 px de area (aproximadamente 720 tokens de imagen) junto con texto de usuario que incluye el objetivo (`Goal:`), las apps instaladas (`Installed apps:`), los ultimos 8 pasos en formato `n. <intent> -> <action JSON>` y la pregunta `What is the next action?`. La salida es una intencion breve entre etiquetas think seguida de una unica accion JSON compacta con coordenadas enteras en rejilla 0-1000. La decodificacion se realiza con thinking activado y temperatura 0.

El entrenamiento parte de los pesos fusionados de OwnHistory y aplica DPO a nivel de paso (beta 0,1, learning rate 1e-5) combinado con SFT ponderado 1,0 sobre el paso preferido. Se entrena una nueva LoRA solo de lenguaje (r64/alpha128) que se fusiona en los pesos, manteniendo congelados la torre de vision y el proyector. Los datos son 851 pares equilibrados generados por decodificacion greedy de las propias filas de entrenamiento de OwnHistory: donde el modelo se detuvo demasiado pronto, omitio una parada o copio su intencion anterior, el par contrapone el paso humano (preferido) frente al paso propio (rechazado). No se usaron datos de entorno, modelo profesor ni benchmarks. La ronda anterior (DPOAllMistakes) habia utilizado los 4.163 errores completos y colapso tipos de accion enteros, lo que motivo esta correccion post-hoc.

## Capacidades

- Generacion de acciones de interfaz movil en JSON compacto a partir de una captura de pantalla y un objetivo en lenguaje natural.
- Modo thinking: emite una intencion breve entre etiquetas think antes de la accion, lo que permite auditar la decision.
- Acciones soportadas: click, long_press, input_text, scroll (en cuatro direcciones), open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status (complete/infeasible).
- Coordenadas normalizadas a rejilla 0-1000 independientes de la resolucion de la captura.
- Razonamiento multi-paso limitado: mantiene un historial textual de los ultimos 8 pasos con intencion y accion.
- Respuesta a preguntas del objetivo mediante la accion `answer`, con formato corto y en el formato solicitado.
- Deteccion de finalizacion de tarea mediante `status` con `goal_status` complete o infeasible.
- Capacidades multilingues: solo ingles.
- No soporta tool calling generico ni function calling fuera del esquema de acciones Android predefinido.

## Casos de uso

- Investigacion en agentes GUI moviles: sirve como punto de comparacion reproducible para estudiar el efecto del DPO a nivel de paso sobre errores autoinducidos, ya que el autor publica pares, hiperparametros y resultados.
- Automatizacion de pruebas de regresion en apps Android: el modelo puede ejecutar secuencias de acciones sobre un emulador para validar flujos de UI, con la ventaja de que las coordenadas normalizadas funcionan entre resoluciones.
- Prototipado de asistentes de accesibilidad: dado un objetivo en lenguaje natural y una captura, genera la accion siguiente para guiar a un usuario con dificultades motoras, siempre con supervision humana por las limitaciones documentadas.
- Generacion de datos sinteticos de trayectorias: al producir acciones estructuradas y auditables (intencion + JSON), puede emplearse para etiquetar capturas en pipelines de entrenamiento de agentes mayores.
- Analisis de fallos de parada: el modelo es util especificamente para estudiar el problema de las falsas finalizaciones (`complete` prematuro), uno de los cuellos de botella del control de agentes moviles.
- Benchmarking de infraestructura de inferencia multimodal: con 1.918 millones de parametros y ~720 tokens de imagen por paso, es un banco de pruebas ligero para medir latencia de pipelines vision-lenguaje en vLLM, TGI o llama.cpp.
- Educacion y divulgacion: ejemplo documentado de resultado negativo con pre-registro de puertas de evaluacion, util para ensenar metodologia experimental en ajuste fino.

## Benchmarks y rendimiento

| Evaluacion | OwnHistory | DPOStopMistakes | Umbral |
|---|---|---|---|
| Tasa de parseo (offline) | 1,000 | 1,000 | >= 0,99 |
| AndroidControl test, precision de paso high-level | 0,732 | 0,728 | >= 0,712 |
| AndroidControl test, precision terminal `complete` | 0,738 | 0,785 | >= 0,70 |
| Dev `answer` / dev `complete` | 0,868 / 0,812 | 0,875 / 0,838 | >= 0,848 / — |
| AndroidWorld seed 30 (116 tareas), exitos | 18 (replica: 19) | 21 | ganancia neta >= 9 sobre OwnHistory: +3, fallo |
| AndroidWorld seed 30, falsos `complete` | 25 (replica: 22) | 28 | <= 15 con >= 16 exitos: fallo |

El autor reporta que la ganancia offline en el ultimo paso no se traslado al entorno online: en el emulador AndroidWorld la parada es indistinguible de OwnHistory (falsos `complete` 26 frente a 25 en las tareas sin caidas, p = 1,0). La diferencia de +3 exitos esta en nivel de ruido (McNemar pareado p = 0,55; frente a la replica identica de OwnHistory, +2 con p = 0,69). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 4 GB solo para pesos, mas overhead de activaciones y los ~720 tokens de imagen por paso; en la practica se recomienda reservar 6-8 GB.
- VRAM estimada con la cuantizacion GGUF 4-bit del repo separado: alrededor de 1,5-2,5 GB de pesos, con margen adicional para el contexto visual.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente para inferencia en bf16 o 4-bit; para servir en lote se recomienda A100, H100 o L40S.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, especialmente con la variante GGUF 4-bit.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere custom_code), llama.cpp u Ollama con el GGUF 4-bit, vLLM y TGI para servir en produccion si la arquitectura lfm3_vl esta soportada por la version correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-AndroidAgent-v4.3-dpo2 (este) | 1.918 M | no disponible (historial de 8 pasos) | Agente GUI Android, DPO a nivel de paso | LFM Open License v1.0 | Hugging Face, modelo de desarrollo no recomendado |
| LFM3-VL-2B-MobileAgent-Dev-OwnHistory | 1.918 M | no disponible (historial de 8 pasos) | Agente GUI Android, predecesor directo | LFM Open License v1.0 | Hugging Face, recomendado por el autor frente a este |
| LFM3-VL-2B-MobileAgent (Main) | 1.918 M | no disponible | Agente GUI Android, modelo principal recomendado | LFM Open License v1.0 | Hugging Face |
| Modelos GUI genericos de mayor tamano (p. ej. familias Qwen-VL o UI-TARS) | no disponible en la informacion | no disponible | Agente GUI multimodal | no disponible | no disponible |

La comparativa con alternativas fuera de la familia LFM3-VL no esta disponible en la informacion proporcionada; el autor solo compara contra sus propios predecesores dentro del proyecto lfm3-mobile-agent.

## Limitaciones y advertencias

- Modelo de investigacion: el autor advierte explicitamente que no debe operar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Fallo en la puerta online: no es mejor que OwnHistory en AndroidWorld y presenta mas falsos `complete` (28 frente a 22-25), por lo que el autor recomienda usar `LFM3-VL-2B-MobileAgent` o OwnHistory en su lugar.
- Solo objetivos en ingles; no se ha evaluado en otros idiomas.
- Memoria limitada: una captura por paso y un historial textual de solo 8 pasos, sin estado visual persistente.
- No evaluado en MobileWorld ni en seeds sellados; los resultados se limitan a AndroidWorld seed 30 y AndroidControl test.
- Riesgo de alucinacion inherente a modelos generativos: puede emitir acciones JSON sintacticamente validas pero semanticamente incorrectas, o declarar `complete` sin haber completado la tarea.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: LFM Open License v1.0 heredada de Liquid AI; es necesario revisar los terminos del archivo LICENSE del repo antes de cualquier uso comercial, ya que la licencia esta etiquetada como "other" y puede imponer condiciones de atribucion o uso.
- Requiere `trust_remote_code=True` por el uso de arquitectura personalizada (lfm3_vl), lo que implica ejecutar codigo del autor.
- El modelo base y el pipeline dependen de la libreria transformers y de la version concreta que soporte lfm3_vl; la compatibilidad con vLLM o TGI no esta confirmada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-dpo2
- Modelo base: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Variante GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nomenclatura: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Documentacion de resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
