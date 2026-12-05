# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.6-E-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-v4.6-E-GGUF es una compilacion en formato GGUF del modelo experimental LFM3-VL-2B-MobileAgent-Counterfactual, desarrollado por el usuario experimentalmachines sobre la base del modelo vision-lenguaje LFM3-VL-2B de LiquidAI. Se trata de un ajuste fino especializado en actuar como agente de interfaz grafica (GUI agent) para dispositivos Android: recibe capturas de pantalla y objetivos en ingles, y genera acciones secuenciales sobre la pantalla. El modelo esta disenado para el benchmark AndroidWorld y se sirve mediante llama.cpp en entornos de escritorio que emulan o controlan telefonos.

La relevancia de esta ficha radica en que el autor la marca explicitamente como "no promocionada": es una variante alternativa documentada y evaluada, pero no la recomendada frente al modelo principal LFM3-VL-2B-MobileAgent. El modelo base tiene 1.728.801.600 parametros (aproximadamente 1,7 mil millones) y una ventana de contexto configurada de 8192 tokens en las evaluaciones del autor. La cuantizacion publicada es Q4_K_M para el modelo de lenguaje y Q8_0 para el proyector de vision.

El interes tecnico esta en su enfoque de "contrafactual": entrena al agente sobre demostraciones grabadas con notas de cambio explicito y un historial de 24 pasos, buscando reducir la tendencia a esperar pasos innecesarios. Los resultados exploratorios en AndroidWorld (semilla 30, 116 tareas) muestran 19 exitos y 24 falsos completados, con una cuota de pasos de espera del 3,5%, muy inferior al 29,1% del modelo principal. Aun asi, el autor no lo promueve por considerarlo dentro del ruido estadistico y con problemas de terminacion prematura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base LFM3-VL-2B de LiquidAI; ajuste fino para agente GUI) |
| Parametros totales | 1.728.801.600 (aprox. 1,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio del autor |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), Q8_0 (proyector de vision) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0, heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF (Q4_K_M + mmproj Q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint experimentalmachines/LFM3-VL-2B-MobileAgent-Counterfactual, que a su vez parte de LiquidAI/LFM3-VL-2B. La arquitectura es un transformer multimodal con una torre de vision y un proyector que mapea las caracteristicas visuales al espacio del modelo de lenguaje. Segun la model card, el ajuste fino no modifico la torre de vision: el fichero mmproj-LFM3-VL-2B-Q8_0.gguf es identico al del modelo original de LiquidAI. El proceso de conversion a GGUF se realizo con llama.cpp (commit cd959bae9), pasando por F16 y aplicando llama-quantize Q4_K_M.

El entrenamiento se basa exclusivamente en demostraciones grabadas: el modelo nunca interactuo con un telefono en vivo durante el entrenamiento. La variante "Counterfactual" se distingue por el uso de notas de cambio explicito ("[no visible change]") y un historial de 24 pasos en el momento de la inferencia, ademas de una regla de cambio fina en el harness de evaluacion (variante U). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. El autor indica que el procedimiento de cuantizacion es reproducible byte a byte respecto al modelo principal.

## Capacidades

- Generacion de acciones de agente GUI a partir de capturas de pantalla y objetivos en ingles.
- Comprension de imagen-texto (pipeline image-text-to-text): interpreta la pantalla del telefono y el estado de la interfaz.
- Razonamiento multi-paso con historial de texto de hasta 24 pasos.
- Formato de razonamiento compatible con el formato deepseek en llama-server (--reasoning-format deepseek).
- Soporte de notas de cambio explicito ("[no visible change]") para detectar pantallas sin cambios.
- Capacidad de terminar la tarea emitiendo una senal de "done".
- No dispone de memoria mas alla del historial de texto de 24 pasos.
- No soporta tool calling, audio ni vision mas alla de una captura por paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones sobre capturas de pantalla para validar flujos de aplicaciones en pipelines de CI, usando llama-server con el fichero Q4_K_M y el proyector de vision.
- Investigacion en agentes GUI: sirve como linea base reproducible para comparar estrategias de historial, notas de cambio y reglas de terminacion en el benchmark AndroidWorld.
- Evaluacion de tecnicas contrafactuales: util para estudiar como las notas de cambio explicito reducen la cuota de pasos de espera (3,5% frente al 29,1% del modelo principal).
- Prototipado de asistentes de accesibilidad: el modelo puede interpretar la pantalla y proponer acciones para usuarios con dificultades motoras, siempre con supervision humana.
- Analisis de robustez de agentes moviles: permite medir la tasa de falsos completados (24 de 116 tareas en la evaluacion exploratoria) y disenar mitigaciones.
- Formacion y docencia: sirve para ilustrar el ciclo completo de ajuste fino, cuantizacion GGUF y evaluacion con harness en un modelo pequeno de 1,7 mil millones de parametros.
- Despliegue en entornos de escritorio con llama.cpp: adecuado para experimentos locales en Apple Silicon (el autor uso un M5) sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Resultados exploratorios en AndroidWorld (semilla de desarrollo 30, 116 tareas, harness variante U con --history_steps 24 --nochange_notes --change_rule fine, Apple M5):

| Metrica | Main | FullMix | Counterfactual (este modelo) |
|---|---|---|---|
| Exitos | 18 | 21 | 19 |
| Falsos completados | 25 | 27 | 24 |
| Cuota de pasos de espera | 29,1% | 16,9% | 3,5% |

El autor senala que las diferencias en exitos estan dentro del ruido estadistico. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M del modelo de lenguaje mas el proyector Q8_0 ocupan en torno a 1,3 GB en disco; la inferencia cabe holgadamente en GPUs consumer con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor ejecuto las evaluaciones en un Apple M5 (memoria unificada).
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de mmproj para vision; compatible con endpoints (tag endpoints_compatible).
- Configuracion de servicio del autor: llama-server -m ...Q4_K_M.gguf --mmproj mmproj-LFM3-VL-2B-Q8_0.gguf -c 8192 --image-max-tokens 1024 --reasoning-format deepseek -np 1 -ngl 99.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exitos AndroidWorld (semilla 30) | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.6-E (este) | 1,7 B | 8192 | 19/116 | LFM Open License v1.0 | Alternativa no promocionada |
| LFM3-VL-2B-MobileAgent (Main) | 1,7 B | 8192 | 18/116 | LFM Open License v1.0 | Modelo recomendado |
| LFM3-VL-2B-MobileAgent FullMix | 1,7 B | 8192 | 21/116 | LFM Open License v1.0 | Variante alternativa |
| LiquidAI/LFM3-VL-2B | 1,7 B | no disponible | no evaluado como agente | LFM Open License v1.0 | Modelo base sin ajuste de agente |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor advierte explicitamente de no dejarlo actuar sin supervision en un telefono con cuentas reales, mensajes o pagos.
- Terminacion prematura: sigue diciendo "done" demasiado pronto en tareas de varias partes (alrededor de un quinto de los episodios de AndroidWorld).
- Solo ingles: los objetivos deben formularse en ingles.
- Una sola captura por paso y sin memoria mas alla del historial de texto de 24 pasos.
- Entrenado unicamente con demostraciones grabadas; nunca interactuo con un telefono en vivo durante el entrenamiento.
- Estado no promocionado: el autor recomienda usar LFM3-VL-2B-MobileAgent en su lugar.
- Licencia LFM Open License v1.0: revisar las condiciones para uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion en la interpretacion de la pantalla y en la deteccion de cambios visibles.
- No se han documentado sesgos especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.6-E-GGUF
- Modelo base (Counterfactual): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Counterfactual
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- GGUF del modelo principal: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-GGUF
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
