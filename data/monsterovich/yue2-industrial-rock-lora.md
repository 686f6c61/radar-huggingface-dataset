# monsterovich/yue2-industrial-rock-lora

## Resumen

YuE2 Industrial Rock LoRA es un conjunto de adaptadores LoRA de bajo rango desarrollados por el usuario monsterovich para especializar el modelo base m-a-p/YuE2-3B en la generación de música industrial rock. El modelo base YuE2 es un sistema de generación musical de 3.000 millones de parámetros que opera en dos etapas: una etapa autorregresiva (AR) que planifica la estructura, melodía y dirección de género, y una etapa no autorregresiva (NAR) que sintetiza el timbre y la textura instrumental final. Los adaptadores se entrenaron sobre un corpus de pistas de Celldweller y Blue Stahli, referentes del rock industrial y electrónico.

El repositorio incluye cinco adaptadores: dos para la etapa AR (pools de 179 y 86 pistas) y tres para la etapa NAR (dos versiones del pool de 179 clips, una de ellas con un bug de entrenamiento corregido, y una del pool de 86). El adaptador recomendado para producción es la pareja `adapter-ar-179` + `adapter-nar-179-v2`, que ofrece la mejor calidad y estabilidad tímbrica tras corregir un fallo en la propagación de gradientes entre capas del transformer.

La relevancia de esta ficha radica en que documenta un caso práctico de fine-tuning LoRA sobre un modelo generativo de audio, incluyendo una lección técnica valiosa: el impacto de un detach mal aplicado en el checkpointing de capas sobre la calidad del timbre aprendido, con una reducción de MSE de 1,38 a 0,59 tras la corrección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base YuE2-3B (generación musical en dos etapas: AR de planificación + NAR de decodificación) |
| Parametros totales | Adaptadores: ~35 MB (AR, r=8) y ~140 MB (NAR, r=32); modelo base: 3.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (generación musical; la letra se especifica en el prompt) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`lora.safetensors` por adaptador) |

## Arquitectura y entrenamiento

El modelo base YuE2-3B emplea una arquitectura de generación musical en dos fases. La primera fase es autorregresiva (AR) y produce un plan musical: estructura, melodía y dirección de género. La segunda fase es no autorregresiva (NAR) y decodifica el audio final, determinando el timbre y la textura instrumental. Los adaptadores LoRA se aplican de forma independiente a cada fase, de modo que la fuerza de cada uno se puede ajustar por separado en tiempo de generación mediante su escala LoRA.

Los adaptadores se entrenaron durante aproximadamente 1.200 pasos cada uno sobre un pool de pistas de Celldweller y Blue Stahli (industrial / electronic rock). Los adaptadores AR usan rango r=8 y alpha=8; los NAR usan r=32 y alpha=32. El pool grande contiene 179 pistas (257 clips para NAR) y el pequeño 86 pistas (161 clips para NAR).

El detalle técnico más relevante es la corrección del bug de entrenamiento en la etapa NAR. El primer entrenamiento (`adapter-nar-179`) envolvía cada capa del transformer en `torch.utils.checkpoint` y aplicaba un detach a la entrada de cada capa (`change_requires_grad`) antes de la llamada. Con `use_reentrant=False`, esto cortaba el grafo de autograd entre capas, de modo que el gradiente de la pérdida solo llegaba a los pesos LoRA por una ruta truncada en lugar de retropropagarse por las 28 capas. El resultado era un MSE estancado en ~1,38 y un timbre exagerado y frágil. La versión `adapter-nar-179-v2` elimina el detach entre capas, mantiene el grafo conectado y alcanza un MSE de ~0,59 sobre los mismos datos, con un sonido más limpio y estable a costa de una huella algo más suave del dataset.

## Capacidades

- Generación de música en el género industrial rock: guitarras distorsionadas pesadas, texturas mecánicas/industriales, mezcla densa y ritmos agresivos.
- Control independiente de la planificación (AR) y del timbre (NAR) mediante escalas LoRA separadas en tiempo de generación.
- Aceptación de prompts de texto descriptivos del estilo y de letras orientadas al género.
- Generación con semilla fija para reproducibilidad (los ejemplos usan seed 777).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de generación de audio, no un LLM de propósito general.
- Capacidades multilingües: no documentadas; la letra se introduce en el prompt, pero no se especifica qué idiomas están soportados.

## Casos de uso

- Producción musical asistida por IA: un compositor puede generar maquetas de industrial rock con guitarras distorsionadas y percusión mecánica para iterar sobre ideas antes de grabar con instrumentos reales, ajustando la escala AR para variar la estructura y la NAR para variar el timbre.
- Bandas sonoras para videojuegos: generación de loops y temas de fondo con estética industrial para juegos de acción o ambientaciones cyberpunk, usando semillas fijas para mantener coherencia entre pistas de un mismo nivel.
- Biblioteca de samples y librerías de audio: un diseñador de sonido puede generar variaciones de texturas instrumentales ajustando la escala NAR entre 0,3 y 0,7 para obtener material limpio que luego recorta y procesa.
- Contenido para vídeo y podcast: creación de sintonías y cortinillas de género industrial sin depender de licencias de música comercial, controlando la duración y estructura mediante el prompt.
- Investigación en generación musical: comparación A/B entre los adaptadores de pool grande y pequeño (`ar-179` frente a `ar-86`, `nar-179-v2` frente a `nar-86`) para estudiar el efecto del tamaño del corpus en la fidelidad al género.
- Experimentación con fine-tuning LoRA en audio: el repositorio documenta el bug de checkpointing y su corrección, lo que lo convierte en un caso de referencia para depurar entrenamientos NAR con flow matching.
- Prototipado rápido de demos para sellos o productoras: generación de varias propuestas de tema industrial rock con la misma semilla y distintas escalas para presentar opciones a un cliente en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la pérdida de entrenamiento de la etapa NAR: MSE ≈ 1,38 en `adapter-nar-179` (con bug) frente a MSE ≈ 0,59 en `adapter-nar-179-v2` (corregido), sobre los mismos datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 3.000 millones de parámetros, pero no se especifican requisitos de memoria ni cuantizaciones soportadas.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; no se indica qué GPU consumer son suficientes.
- Opciones de despliegue: el código de inferencia es `yue2_inference` (`YuE2Model.from_pretrained` y `load_lora`), según el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a este modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de generación musical comparables (parámetros, contexto, rendimiento, licencia o disponibilidad).

## Limitaciones y advertencias

- Los adaptadores se entrenaron con un conjunto limitado de pistas de industrial rock, por lo que la calidad de salida puede variar y no siempre acertar con el género.
- Requieren obligatoriamente el modelo base m-a-p/YuE2-3B; no funcionan de forma autónoma.
- La licencia no está especificada en la información disponible, lo que impide confirmar si se permite el uso comercial. Verificar antes de usar en producción.
- Empujar la escala NAR muy por encima de alpha/r = 1,0 degrada la salida en ruido y artefactos audibles.
- La fuerza efectiva se calcula como `alpha / r × scale`; para pistas limpias se recomienda mantener NAR bajo (≈0,3–0,7).
- El adaptador `adapter-nar-179` (previo a la corrección) produce un timbre exagerado y frágil; no se recomienda para producción.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma específicas, al tratarse de un modelo de audio y no de texto.
- El repositorio tiene 0 descargas en el momento de la consulta y la fecha de creación indicada (2026) resulta anómala; conviene verificar la vigencia y el soporte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/monsterovich/yue2-industrial-rock-lora
- Modelo base: https://huggingface.co/m-a-p/YuE2-3B
- Ejemplo de audio recomendado: https://huggingface.co/monsterovich/yue2-industrial-rock-lora/blob/main/ar1_nar05_rockdrive_v2_seed777.flac
- Ejemplo de audio: https://huggingface.co/monsterovich/yue2-industrial-rock-lora/blob/main/ar05_nar1200_seed777.flac
- Ejemplo de audio: https://huggingface.co/monsterovich/yue2-industrial-rock-lora/blob/main/ar05_nar257_seed777.flac
