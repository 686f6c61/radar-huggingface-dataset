# experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly

## Resumen

Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly es un modelo de investigación desarrollado por ExperimentalMachines que adapta el modelo multimodal Qwen3.5-2B (2.213.241.664 parámetros) para actuar como agente de control de interfaces Android. El modelo recibe una captura de pantalla del teléfono y un objetivo en lenguaje natural, y produce la siguiente acción a ejecutar sobre la interfaz en forma de un objeto JSON compacto (clic, escritura de texto, desplazamiento, apertura de aplicación, etc.), con coordenadas normalizadas en una rejilla de 0 a 1000.

Se trata de un ajuste fino supervisado (SFT) mediante LoRA de rango 64 y alpha 128 sobre el modelo de lenguaje, con la torre de visión congelada, fusionado posteriormente en los pesos. El entrenamiento se realizó sobre el conjunto AndroidControl (99.216 filas) durante 1.250 pasos con 32 filas por paso y una tasa de aprendizaje de 2e-4. El modelo es explícitamente una pieza de comparación: su propósito es aislar el efecto del modelo base frente a la línea principal del proyecto, basada en LFM3-VL-2B.

Es relevante ahora porque ejemplifica la tendencia de modelos pequeños (2B) especializados en agentes GUI móviles, ejecutables en hardware de consumo, y porque publica resultados comparativos reproducibles entre dos bases distintas sobre datos y receta idénticos. El autor lo marca como modelo de desarrollo, no recomendado para uso general, y remite a LFM3-VL-2B-MobileAgent como modelo principal del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-2B; ajuste LoRA fusionado |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit GGUF (versión publicada aparte); safetensors en precisión original |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | safetensors; GGUF (4-bit); adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal con torre de visión y modelo de lenguaje, y aplica un ajuste fino supervisado mediante LoRA (rango 64, alpha 128) únicamente sobre el modelo de lenguaje, manteniendo congelada la torre de visión. El adaptador se fusiona en los pesos finales y también se conserva por separado en el directorio `lora_adapter/`. El entrenamiento consistió en 1.250 pasos de 32 filas con tasa de aprendizaje 2e-4 sobre el conjunto AndroidControl (99.216 filas), que contiene demostraciones grabadas de interacción con pantallas Android.

La entrada por paso es una única captura de pantalla redimensionada a un máximo de 880 × 880 píxeles de área (unos 720 tokens de imagen), junto con el objetivo del usuario, el historial de los últimos 8 pasos en formato `n. <intent> -> <action JSON>` y la pregunta "What is the next action?". La salida combina una intención breve entre etiquetas think y un único objeto JSON de acción con coordenadas enteras en rejilla 0-1000. La decodificación recomendada es con modo de pensamiento activado y temperatura 0. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de acciones de control de interfaz Android a partir de capturas de pantalla: clic, pulsación larga, entrada de texto, desplazamiento direccional, apertura de aplicación, navegación atrás e inicio, tecla intro, espera, respuesta a preguntas sobre la pantalla y marcado de estado (completado o infactible).
- Comprensión de imágenes (screenshot) combinada con texto: pipeline image-text-to-text.
- Razonamiento de intención breve antes de cada acción mediante etiquetas think.
- Seguimiento de historial de hasta 8 pasos previos en formato textual.
- Coordenadas normalizadas en rejilla 0-1000 independientes de la resolución del dispositivo.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling genérico ni de function calling fuera del esquema de acciones propio del agente.

## Casos de uso

- Investigación en agentes GUI móviles: sirve como referencia reproducible para comparar el efecto del modelo base (Qwen3.5-2B frente a LFM3-VL-2B) bajo datos y receta idénticos, tal como indica el autor.
- Automatización de pruebas de interfaz Android: el modelo puede proponer la siguiente acción sobre una captura durante pruebas end-to-end, generando secuencias de interacción para validar flujos de UI en pipelines de CI.
- Generación de datos sintéticos de interacción: dado un objetivo y capturas, produce trayectorias JSON que pueden servir para ampliar conjuntos de entrenamiento de agentes.
- Prototipado de asistentes de accesibilidad: traducción de un objetivo en lenguaje natural a acciones concretas sobre la pantalla, útil para explorar interfaces controladas por voz o texto.
- Evaluación comparativa de bases multimodales pequeñas: su tamaño de 2B y su empaquetado en GGUF 4-bit permiten ejecutarlo en hardware de consumo y medir latencia por paso (el autor reporta 4,20 s de mediana por paso en GPU Apple M5).
- Docencia y reproducción de experimentos: el proyecto publica código, constructores de datos y arneses de benchmark, lo que facilita replicar el ajuste LoRA sobre AndroidControl.
- Análisis de robustez en entornos simulados: medir la precisión de paso de alto y bajo nivel en AndroidControl test (0,734 / 0,949) para estudiar fallos en agentes de bajo presupuesto computacional.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B AndroidControlOnly | LFM3-VL-2B AndroidControlOnly |
|---|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 16 | 15 |
| AndroidControl test, precisión de paso alto / bajo nivel | 0,734 / 0,949 | 0,715 / 0,948 |
| Precisión terminal `complete` | 0,784 | 0,792 |
| MMStar / MMLU | 57,3% / 53,7% | 57,1% / 49,5% |
| GPU Apple M5, mediana de segundos por paso | 4,20 | 2,66 |

El autor señala que, con los mismos datos y receta, ambas bases quedan próximas, y que LFM3 es aproximadamente 1,6 veces más rápido por paso en el Mac.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,21 mil millones de parámetros, la versión 4-bit GGUF publicada aparte está pensada para ejecución en dispositivos móviles y equipos de consumo.
- GPU recomendadas: no se especifican; el autor reporta mediciones en GPU Apple M5 (mediana de 4,20 s por paso).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB o más en cuantización 4-bit, aunque no se aporta una cifra oficial.
- Opciones de despliegue: transformers (librería declarada), GGUF 4-bit para runners compatibles; no se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: mediana de 4,20 s por paso en GPU Apple M5; sin datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AndroidWorld (seed 30) | MMStar / MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly | 2,21B | No disponible | 16 | 57,3% / 53,7% | Apache-2.0 | Hugging Face (145 descargas) |
| LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly | No disponible | No disponible | 15 | 57,1% / 49,5% | No disponible | Hugging Face |
| LFM3-VL-2B-MobileAgent (modelo principal del proyecto) | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparación directa disponible se limita a las dos variantes AndroidControlOnly del proyecto, entrenadas con datos y receta idénticos. No se dispone de datos de otros modelos de agente móvil en la información proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo marca explícitamente como no recomendado y lo mantiene solo para reproducir resultados; remite a LFM3-VL-2B-MobileAgent como modelo principal.
- No debe operar de forma desatendida en un teléfono con cuentas reales, mensajes o pagos.
- Objetivos únicamente en inglés; una captura por paso; sin memoria más allá del historial textual de 8 pasos.
- Entrenado solo con demostraciones grabadas; nunca ha interactuado con un teléfono real durante el entrenamiento, lo que limita su robustez ante estados no vistos.
- Riesgo de alucinación en la identificación de elementos de la pantalla y en la generación de coordenadas; la precisión de paso de alto nivel en AndroidControl test es de 0,734, lo que implica errores frecuentes en tareas largas.
- Rendimiento por paso más lento que la alternativa LFM3 (4,20 s frente a 2,66 s en GPU Apple M5), lo que penaliza su uso interactivo.
- Licencia Apache-2.0, que permite uso comercial, pero el estado de desarrollo y las limitaciones descritas desaconsejan su despliegue en producción.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Versión GGUF 4-bit: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-AndroidControl
- Modelo principal del proyecto: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
