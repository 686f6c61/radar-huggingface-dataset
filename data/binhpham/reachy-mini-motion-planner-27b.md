# binhpham/reachy-mini-motion-planner-27b

## Resumen

reachy-mini-motion-planner-27b es un bundle de servicio para generación de movimiento (text-to-motion) sobre el robot Reachy Mini, publicado por el usuario binhpham. No es un modelo de lenguaje al uso: combina un Qwen/Qwen3.8-27B afinado con LoRA (fusionado) que escribe "recetas" de movimiento a partir de una instrucción en lenguaje natural, un generador de flow-matching de 21,8 M de parámetros que convierte esas recetas en trayectorias densas a 25 Hz con 9 grados de libertad, y un fichero de configuración de servicio que fija FP8, borradores MTP y 8 pasos de flow-matching.

El problema que resuelve es el salto entre una descripción textual ("estornuda, acumula tensión y suelta el estornudo") y una secuencia de movimiento ejecutable y proyectada sobre el espacio alcanzable del robot. El planner devuelve un JSON con `idea`, `recipe` y `moves` en el formato de diccionarios de movimientos grabados de Reachy Mini (`time`, `set_target_data` con matriz de cabeza 4x4, antenas y yaw corporal).

Es relevante ahora porque demuestra un patrón de despliegue poco habitual: un LLM grande como planificador semántico, un generador pequeño y específico como decodificador físico, y decodificación especulativa con la cabeza MTP del modelo base para reducir latencia. El bundle ocupa 56,5 GB en el repositorio y el autor reporta unos 0,84 s de mediana por prompt en una RTX PRO 6000 con FP8 y unos 40 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Qwen3.8-27B, LoRA r=32 fusionado) + generador flow-matching de 21,8 M de parametros |
| Parametros totales | 27B en el planner (según modelo base); 21,8 M en el generador de movimiento |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en el servicio (`serve.json`); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); `generator.pt` para el generador |

## Arquitectura y entrenamiento

El planner es un Qwen/Qwen3.8-27B afinado con LoRA de rango 32 sobre las proyecciones de atención y MLP, con la pérdida calculada solo sobre la respuesta. El checkpoint se selecciona por pérdida en un conjunto retenido y la LoRA se fusiona en los pesos finales. Después se afina la cabeza MTP (multi-token prediction) del modelo base sobre las propias salidas del planner, lo que acelera la decodificación especulativa sin alterar las salidas. El bundle incluye esa cabeza MTP como borrador.

Los datos de entrenamiento son 5.872 filas de profesor: recetas escritas a mano (Claude), eventos de acumulación y liberación triplicados, 287 semillas y 5.000 escenarios (Astra) reescritos con un estilo más vivo por Codex (gpt-6-astra). Cada prompt se entrena también como palabra suelta y como frase aislada. Se eliminan las filas próximas a cualquier prompt de evaluación mediante filtro de embeddings y lista de bloqueo de palabras clave para las pruebas fuera de distribución. El dataset se publica como binhpham/reachy-mini-massive-motion-library.

El generador es un transformer de flow-matching de 21,8 M de parámetros que transforma la receta en movimiento denso a 25 Hz con 9 grados de libertad, entrenado únicamente con movimiento real de Reachy Mini. El servicio aplica 8 pasos de flow-matching y expansión del plan a 2 Hz. La innovación destacable es la separación planificador/generador con decodificación especulativa MTP afinada sobre las salidas reales del planner.

## Capacidades

- Generación de recetas de movimiento a partir de texto en lenguaje natural, con salida JSON estructurada (`idea`, `recipe`).
- Producción de trayectorias densas listas para reproducir: diccionarios de movimiento con `time` y `set_target_data` (cabeza 4x4, antenas, body_yaw).
- Proyección automática del movimiento sobre el conjunto alcanzable del robot.
- Manejo de eventos de acumulación y liberación (build-up/release), por ejemplo estornudos, sobresaltos o cabeceos.
- Habilidades motrices discretas: asentir, inclinarse, mirar hacia arriba y similares, según las pruebas de habilidad del autor.
- Generación de múltiples muestras por prompt (`n` en la API) y selección de planner por `effort` (high, medium, low) en un mismo proceso.
- Decodificación especulativa con cabeza MTP para reducir latencia.
- Modo thinking desactivado en el servicio; el autor indica que se permitan al menos 400 tokens de salida.
- Soporte de tool calling, agentes multi-step, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Animación expresiva de un robot social: el planner convierte una frase breve ("sneeze. You build up and then sneeze loudly.") en una receta con acumulación y liberación, y el generador la materializa en una trayectoria de 25 Hz lista para reproducir.
- Prototipado rápido de comportamiento en robótica de compañía: investigadores pueden iterar sobre descripciones textuales sin escribir cinemática a mano, gracias a la proyección automática sobre el espacio alcanzable.
- Demos interactivas en navegador o ferias: el Space binhpham/reachy-mini-motion-generator permite probar prompts sin montar infraestructura propia.
- Enrutado por coste en producción: con los tres planners (27B, 4B, 0.8B) en un solo proceso y un generador compartido, se puede elegir `effort` por petición según la complejidad del gesto y el presupuesto de latencia.
- Generación de variantes de movimiento para evaluación o aumento de datos: la API admite `n` muestras por prompt, útil para comparar recetas y filtrar las mejores antes de ejecutarlas en el robot.
- Investigación en text-to-motion con hardware real: el bundle sirve como referencia reproducible de un pipeline planificador LLM + generador flow-matching entrenado solo con movimiento real de Reachy Mini.
- Integración en un servicio de control de robot: el endpoint `/generate-dense` devuelve directamente los diccionarios de movimiento que espera el robot, lo que simplifica el pegamento entre el LLM y el controlador.

## Benchmarks y rendimiento

Evaluación del autor con prompts nunca vistos en entrenamiento, 12 muestras por sonda:

| Prueba | Resultado |
|---|---|
| Sondas físicas fuera de distribución (estornudo libera hacia abajo, niño somnoliento se desploma y se recupera) | 0,96 |
| Sondas de habilidad (asentir, inclinarse, mirar hacia arriba) | 0,97 |
| Acuerdo de plan con recetas de profesor retenidas (r media) | 0,73 |
| Identificación entre 12 clips reales de Pollen retenidos (top-1 / rango medio; azar 8% / 6,5) | 27% / 4,10 |
| Dirección de liberación en "sneezing" correcta | 24/24 |

Rendimiento de servicio reportado: ~0,84 s de mediana por prompt en una RTX PRO 6000 con FP8 y decodificación especulativa MTP afinada (0,75 s corresponden al planner), con ~40 GB de VRAM.

## Requisitos de hardware

- VRAM estimada: ~40 GB con FP8 según el autor; el repositorio completo ocupa 56,5 GB.
- GPU recomendadas: RTX PRO 6000 (medición del autor); para un modelo de 27B en FP8 se necesitan GPUs de 40-80 GB, como A100 80 GB o H100.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en FP8; se requeriría cuantización adicional no documentada en la información disponible.
- Despliegue: el bundle se sirve con `python -m inference.server --bundle ...` del proyecto reachy-motion-generator; la librería declarada es transformers. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia: ~0,84 s de mediana por prompt en RTX PRO 6000 con FP8 y MTP. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reachy-mini-motion-planner-27b | 27B + 21,8 M (generador) | no disponible | Text-to-motion para Reachy Mini | apache-2.0 | Hugging Face, 0 descargas, 3 likes |
| reachy-mini-motion-planner-4b | no disponible | no disponible | Text-to-motion para Reachy Mini | no disponible | Variante `effort: medium` del mismo autor |
| reachy-mini-motion-planner-0.8b | no disponible | no disponible | Text-to-motion para Reachy Mini | no disponible | Variante `effort: low` del mismo autor |
| Qwen/Qwen3.8-27B | 27B | no disponible | LLM generalista (modelo base) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de las variantes 4B y 0.8B ni de otros sistemas text-to-motion comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: está especializado en el robot Reachy Mini y en su formato de movimiento; no es un LLM de propósito general reutilizable.
- El autor indica que el modo thinking debe estar desactivado y que se reserven al menos 400 tokens de salida; respuestas más cortas pueden truncar la receta.
- Los datos de entrenamiento son sintéticos en su mayoría (recetas de Claude, escenarios de Astra reescritos por Codex), lo que puede introducir sesgos de estilo y limitar la diversidad de movimientos.
- El acuerdo con recetas de profesor retenidas es moderado (r = 0,73) y la identificación entre clips reales es baja (27% top-1 frente a un azar del 8%), lo que sugiere confusión entre movimientos sutiles.
- Riesgo de alucinación de recetas no ejecutables o físicamente incoherentes; la proyección al espacio alcanzable mitiga pero no elimina este riesgo.
- Idiomas soportados no documentados; el prompt de sistema y los ejemplos están en inglés.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B y de los datos derivados de terceros.
- Sin descargas registradas y con solo 3 likes en el momento de la consulta: ecosistema y validación externa muy limitados.
- Requisito de ~40 GB de VRAM en FP8, fuera del alcance de GPUs de consumo habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binhpham/reachy-mini-motion-planner-27b
- Dataset de entrenamiento: https://huggingface.co/datasets/binhpham/reachy-mini-massive-motion-library
- Demo en navegador: https://huggingface.co/spaces/binhpham/reachy-mini-motion-generator
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante media: https://huggingface.co/binhpham/reachy-mini-motion-planner-4b
- Variante ligera: https://huggingface.co/binhpham/reachy-mini-motion-planner-0.8b
