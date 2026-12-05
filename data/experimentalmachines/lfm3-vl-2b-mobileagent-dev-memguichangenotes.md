# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUIChangeNotes

## Resumen

LFM3-VL-2B-MobileAgent-Dev-MemGUIChangeNotes es un modelo derivado de LiquidAI/LFM3-VL-2B, ajustado mediante LoRA SFT por el usuario experimentalmachines para actuar como agente de interfaz gráfica en Android. El modelo recibe una captura de pantalla por paso, junto con el objetivo del usuario, la lista de aplicaciones instaladas y un historial textual de los últimos 8 pasos, y devuelve una única acción en formato JSON sobre una rejilla normalizada de 0 a 1000. Es un modelo de investigación de aproximadamente 1.918 millones de parámetros, con el modelo base congelado en su torre de visión y un adaptador LoRA de rango 64 y alpha 128 fusionado en los pesos finales.

El modelo pertenece a la ronda 6 del proyecto LFM3 Mobile Agent y añade a su predecesor (MemGUI) notas de "[no visible change]" en los pasos del historial cuya siguiente captura no cambió, replicando la regla en tiempo de ejecución del agente AndroidWorld del proyecto. Su propósito es mejorar la precisión en tareas largas y el momento de detención al final real de las mismas. No obstante, el autor lo marca explícitamente como modelo de desarrollo no promocionado: falló una de las comprobaciones del gate offline preinscrito de la ronda (paradas tempranas en pasos tardíos de AndroidControl) y no se ejecutó en línea.

La relevancia de esta ficha es doble: por un lado, documenta un experimento reproducible de ajuste fino de un modelo visión-lenguaje pequeño para control de móviles; por otro, sirve de advertencia sobre el uso de modelos de desarrollo en producción. El modelo recomendado por el propio autor es LFM3-VL-2B-MobileAgent, que sí fue evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (LFM3-VL), con torre de visión congelada y LM ajustado mediante LoRA |
| Parametros totales | 1.918.181.888 (≈1,92 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4-bit (Q4_K_M + proyector de visión); entrenamiento en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | safetensors (pesos fusionados), adaptador LoRA en `lora_adapter/`, GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B en el commit `23387be`. La receta aplica LoRA SFT de rango 64 y alpha 128 exclusivamente sobre el modelo de lenguaje, manteniendo congelada la torre de visión; el adaptador se fusiona posteriormente en los pesos y se conserva una copia en `lora_adapter/`. El entrenamiento consistió en 1.250 pasos con lotes de 32 filas, tasa de aprendizaje 2e-4 con decaimiento coseno, ejecutado en una única GPU A100.

Los datos provienen de MobileAgent-SFT (`3375539`) y MobileAgent-SFT-MemGUI (`2b481ae3`), este último con las 3.000 filas de MemGUI filtradas para excluir aplicaciones de AndroidWorld, MobileWorld y AndroidLab. La innovación respecto a la ronda anterior es la incorporación de notas de "[no visible change]" en los pasos del historial cuyo siguiente pantallazo no cambió, alineando el entrenamiento con la regla de ejecución del agente AndroidWorld. La entrada visual es una captura por paso redimensionada a un área máxima de 880 × 880 píxeles; la salida es una intención breve entre etiquetas think seguida de una acción JSON compacta.

## Capacidades

- Control de interfaz gráfica Android: genera acciones de clic, pulsación larga, entrada de texto, desplazamiento, apertura de aplicación, retroceso, inicio, intro de teclado, espera, respuesta y estado final.
- Comprensión de capturas de pantalla: interpreta la pantalla actual y localiza elementos mediante coordenadas normalizadas en rejilla 0–1000.
- Razonamiento de intención corto: emite una intención breve entre etiquetas think antes de la acción JSON.
- Gestión de historial textual: incorpora los últimos 8 pasos como contexto para evitar repeticiones y planificar.
- Notas de cambio visual: reconoce y emite notas de "[no visible change]" cuando el pantallazo no varía entre pasos.
- Finalización de tareas: distingue entre responder una pregunta (`answer`) y cerrar un objetivo sin información solicitada (`status` con `complete` o `infeasible`).
- Multilingüe: no disponible; solo admite objetivos en inglés.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede actuar como agente que navega por la interfaz de una app bajo prueba, generando secuencias de acciones reproducibles a partir de capturas, útil en pipelines de QA móvil.
- Investigación en agentes GUI: sirve como punto de partida reproducible para estudiar el efecto de las notas de cambio visual en el historial sobre la precisión en tareas largas, dado que el autor publica la receta y los resultados.
- Evaluación comparativa de modelos pequeños de control móvil: al estar disponible el checkpoint y los splits pre-renderizados, permite reproducir las métricas offline frente a Main y otros candidatos de la misma ronda.
- Generación de datos sintéticos de trayectorias: las acciones JSON emitidas pueden emplearse para aumentar datasets de SFT de agentes Android, siempre con revisión humana.
- Demostraciones de investigación en entornos controlados: útil para presentar el funcionamiento de un agente visión-lenguaje de 2B en un emulador sin cuentas reales.
- Estudio de fallos de parada temprana: el modelo es un caso documentado de paradas prematuras en pasos tardíos, útil para diseñar mecanismos de detección de finalización.
- Despliegue en dispositivo con GGUF Q4_K_M: la versión cuantizada a 4 bits con proyector de visión permite probar el agente en hardware de gama media, aunque solo con fines de investigación.

## Benchmarks y rendimiento

| Métrica | MemGUIChangeNotes | Main | Umbral del gate |
|---|---|---|---|
| AndroidControl test, precisión de paso de alto nivel | 0,728 | 0,727 | ≥ 0,707 |
| `dev_answer` / `dev_complete` | 0,890 / 0,713 | 0,890 / 0,763 | ≥ 0,840 / ≥ 0,713 |
| AndroidControl pasos ≥ 4: `status` predicho | 8,75 % | 9,0 % | ≤ 6,0 % |
| AndroidLens precisión de paso en pasos ≥ 10 | 0,402 | 0,367 | ≥ 0,347 |
| AndroidLens precisión de paso, todos los pasos | 0,441 | 0,414 | — |
| AndroidLens `complete` en el último paso real | 29,1 % | 12,2 % | — |
| MemGUI dev precisión de paso | 0,654 | 0,421 | — |

La evaluación se realizó con Transformers en bf16, decodificación greedy y los mismos splits pre-renderizados para Main y los candidatos. AndroidLens English (172 episodios largos, solo evaluación) es un test estático con historial de referencia. El modelo mejoró la precisión en tareas largas y la detención al final real, pero no superó el umbral de paradas tempranas en pasos tardíos de AndroidControl (8,75 % frente al 6,0 % exigido), lo que motivó su no promoción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bf16 para los pesos (1,92 B de parámetros) más memoria para activaciones y el proyector de visión; la versión GGUF Q4_K_M reduce el peso a alrededor de 1,2–1,5 GB.
- GPU recomendadas: A100 (usada en entrenamiento), H100 para mayor throughput; en inferencia basta una GPU con 8–16 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se use la cuantización Q4_K_M o bf16 con lote pequeño.
- Opciones de despliegue: Transformers (librería declarada, con `custom_code`), llama.cpp para el GGUF, Ollama si se importa el GGUF, y TGI o vLLM si se adapta el código personalizado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión AndroidControl | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-MemGUIChangeNotes | 1,92 B | No disponible | 0,728 | LFM Open License v1.0 | Desarrollo, no promocionado |
| LFM3-VL-2B-MobileAgent (Main) | 1,92 B | No disponible | 0,727 | LFM Open License v1.0 | Evaluado y recomendado |
| LFM3-VL-2B-MobileAgent-Dev-MemGUI | 1,92 B | No disponible | No disponible | LFM Open License v1.0 | Desarrollo (predecesor) |
| LiquidAI/LFM3-VL-2B (base) | 1,92 B | No disponible | No disponible | LFM Open License v1.0 | Modelo base |

La comparativa se limita a la familia LFM3-VL-2B porque la información proporcionada no incluye otros agentes GUI comparables. El modelo aquí descrito no supera a Main en el conjunto de métricas del gate y además incumple el umbral de paradas tempranas, por lo que Main sigue siendo la opción preferida dentro del proyecto.

## Limitaciones y advertencias

- Modelo de investigación no promocionado: el autor desaconseja su uso y recomienda LFM3-VL-2B-MobileAgent.
- No debe operar de forma desatendida en un teléfono con cuentas reales, mensajes o pagos.
- No se ejecutó en AndroidWorld ni en MobileWorld, por lo que no hay evidencia en línea.
- Solo admite objetivos en inglés y una captura por paso.
- Sin memoria más allá del historial textual de 8 pasos.
- Paradas tempranas en pasos tardíos de AndroidControl: 8,75 % frente al umbral del 6,0 %; aproximadamente la mitad ocurren un paso antes del final, donde las demostraciones humanas añaden un desplazamiento o espera final.
- Riesgo de alucinación en la localización de elementos y en la generación de acciones JSON mal formadas.
- Licencia LFM Open License v1.0: revisar las condiciones para uso comercial antes de cualquier despliegue productivo.
- Sesgos: no documentados en la información proporcionada; al entrenarse con datos de SFT de aplicaciones filtradas, puede generalizar peor a apps no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUIChangeNotes
- Versión GGUF: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUIChangeNotes-GGUF
- Modelo recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Predecesor: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUI
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Dataset MobileAgent-SFT: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT
- Dataset MobileAgent-SFT-MemGUI: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MemGUI
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Resultados: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
- Preinscripción de la ronda 6: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-06-long-trajectories.md
- Licencia: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUIChangeNotes/blob/main/LICENSE
