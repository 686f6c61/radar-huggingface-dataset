# hocky/kairos-qwen3-4b-v3-lora

## Resumen

Kairos es un adaptador LoRA de tipo SFT entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario hocky para la competición de post-entrenamiento White Circle Halo. Su tarea es muy concreta: dado un conjunto de cuatro transcripciones de momentos distintos de un directo ya emitido, el modelo debe responder con la letra del momento en el que el chat del directo se rio con más intensidad. Se trata, por tanto, de un clasificador de cuatro opciones (una respuesta aleatoria acertaría el 25 %).

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atención y MLP del modelo base, que permanece congelado. El repositorio pesa aproximadamente 0,1 GB y solo contiene los pesos del adaptador en formato safetensors, no el modelo completo. La licencia es apache-2.0, heredada del modelo base, y los idiomas declarados son inglés, indonesio y malayo.

La relevancia de este adaptador es acotada y experimental: demuestra el uso de SFT con LoRA para una tarea de comprensión de humor y contexto conversacional sobre transcripciones de directos, con una mejora modesta pero medible sobre el modelo base en el conjunto de evaluación retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | en, id, ms |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder de 4.000 millones de parámetros, y se entrena mediante SFT con LoRA de rango 32 y alpha 64, aplicado a todas las proyecciones de atención y MLP. El entrenamiento usó learning rate 1e-4 con decaimiento coseno, 2 épocas, batch efectivo de 4 x 4 (por dispositivo x acumulación), pérdida solo sobre las completaciones (completions-only loss) y semilla 0, ejecutado en una GPU H200 en Hugging Face Jobs.

El conjunto de datos, hocky/kairos-laugh, contiene 2.329 conjuntos de entrenamiento: 1.172 provenientes de 38 directos de 14 canales con transcripciones de ElevenLabs Scribe, más 1.157 de 17 canales adicionales leídos mediante subtítulos de YouTube. Las transcripciones conservan risas, pausas, hablantes y líneas con volumen alto. Como ablación, los 17 canales adicionales leídos por subtítulos de YouTube no mejoraron la precisión. La receta completa está en kairos/configs/sft-qwen3-4b-v3-lora.yaml dentro del fork público de Halo.

## Capacidades

- Clasificación de cuatro opciones: identifica cuál de cuatro momentos de un directo provocó más risas en el chat.
- Comprensión de transcripciones conversacionales con marcas de risa, pausas y cambios de hablante.
- Razonamiento sobre humor y contexto de directos en vivo.
- Soporte multilingüe limitado a inglés, indonesio y malayo.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento explícito (thinking mode) en el adaptador.

## Casos de uso

- Etiquetado automático de momentos destacados: dado un directo transcrito, el adaptador puede señalar el segmento con mayor reacción del chat para generar clips o resúmenes.
- Moderación y análisis de audiencia: permite estudiar qué tipo de contenido genera más interacción emocional en un canal, usando la selección del momento más divertido como señal.
- Investigación sobre humor y NLP: sirve como banco de pruebas para evaluar la capacidad de un modelo pequeño de detectar comicidad en transcripciones ruidosas.
- Herramientas de edición para creadores: integrado en un pipeline que recibe cuatro candidatos de un mismo directo y devuelve el más prometedor para publicar como corto.
- Evaluación de calidad de transcripciones: al comparar el rendimiento con transcripciones de Scribe frente a subtítulos de YouTube, ayuda a decidir qué fuente de transcripción conviene en producción.
- Prototipado de competiciones de post-entrenamiento: la receta LoRA y el script de evaluación (run_eval.sh) sirven de plantilla reproducible para tareas de clasificación con modelos de 4B.

## Benchmarks y rendimiento

Evaluación sobre 161 elementos retenidos (46 directos, 18 canales nunca vistos en entrenamiento, letras de respuesta balanceadas) con decodificación greedy:

| Modelo | Precision (intervalo 95 %) | Eligio el senuelo mas concurrido |
|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | 0,329 (0,261-0,405) | 0,186 |
| + este adaptador | 0,354 (0,284-0,430) | 0,186 |

La mejora sobre el modelo base es de 2,5 puntos porcentuales, con intervalos de confianza solapados. La ablación con 17 canales adicionales leídos mediante subtítulos de YouTube no mejoró la precisión.

## Requisitos de hardware

- El adaptador en sí ocupa aproximadamente 0,1 GB; requiere cargar el modelo base Qwen3-4B-Instruct-2507 completo para inferencia.
- VRAM estimada para el base en precisión completa: no disponible en la información proporcionada; en cuantizaciones de 4 bits un modelo de 4B suele caber en GPUs de consumo, pero no se confirma en la documentación.
- GPU recomendadas: el entrenamiento se realizó en una H200; para inferencia no se especifican GPUs concretas.
- Opciones de despliegue: la model card solo documenta el script run_eval.sh con el modelo base, el adaptador y la semilla; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos LoRA (este) | adaptador sobre 4B | no disponible | 0,354 | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0,329 | apache-2.0 | Hugging Face |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros adaptadores de la misma competición en la información proporcionada.

## Limitaciones y advertencias

- La mejora sobre el modelo base es pequeña (2,5 puntos) y los intervalos de confianza se solapan; la ganancia podría no ser estadísticamente significativa.
- La tarea es de clasificación cerrada de cuatro opciones; el adaptador no está pensado para generación abierta ni para uso general.
- Los idiomas cubiertos son solo inglés, indonesio y malayo; no se garantiza comportamiento en castellano.
- Riesgo de alucinación y de sesgo hacia el señuelo más concurrido: el modelo eligió el señuelo "más ocupado" en el 18,6 % de los casos, igual que el base.
- Entrenado con transcripciones de directos y datos de YouTube; puede reflejar sesgos de los canales y del formato de transcripción.
- La licencia apache-2.0 permite uso comercial, pero el adaptador depende del modelo base y de sus propios términos.
- No se documentan limitaciones de longitud de contexto específicas del adaptador.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/hocky/kairos-qwen3-4b-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Código (fork de Halo): https://github.com/hockyy/halo/tree/work/kairos
- Repositorio Halo: https://github.com/whitecircle/halo
