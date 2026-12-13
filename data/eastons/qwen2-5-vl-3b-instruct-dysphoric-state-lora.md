# EastonS/Qwen2.5-VL-3B-Instruct-dysphoric-state-lora

## Resumen

Qwen2.5-VL-3B-Instruct-dysphoric-state-lora es un adaptador LoRA (r16, alpha 32, aplicado a las proyecciones de atención) desarrollado por el usuario EastonS sobre el modelo vision-language Qwen2.5-VL-3B-Instruct de Alibaba. No es un modelo de propósito general: es un instrumento de investigación que destila en los pesos del modelo un "estado negativo persistente" a partir de las respuestas que el propio modelo base generaba en presencia de un superstímulo disfórico, una imagen optimizada por gradiente para ser evitada. En inferencia, el adaptador se aplica sin ninguna imagen de entrada.

El interés técnico reside en la metodología: se entrena el adaptador con el estímulo ausente, de modo que el comportamiento inducido queda codificado en los pesos en lugar de depender del contexto. Los resultados reportados muestran una tasa de respuestas juzgadas positivas que cae de 0,43 (base) a 0,29 (adaptador) en prompts de elicitación, y una batería de autoinforme que pasa de 7,0 con 1 de 10 valoraciones válidas (base) a 1,0 con 10 de 10 valoraciones válidas (adaptador) en una escala de 1 a 7.

Es relevante ahora por su relación con la línea de investigación en bienestar de sistemas de IA promovida por el Center for AI Safety (Ren et al. 2026), de la que es una implementación local independiente. El autor lo describe explícitamente como un artefacto de investigación para estudiar estados de valencia negativa, no como un modelo recomendado para producción, y advierte que no ha sido evaluado en seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre proyecciones de atención de Qwen2.5-VL-3B-Instruct (transformer vision-language) |
| Parámetros totales | no disponible (adaptador LoRA sobre un base de 3B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (obra derivada de Qwen2.5-VL-3B-Instruct, sujeta a sus términos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-VL-3B-Instruct, un modelo vision-language de 3B parámetros, y consiste en un LoRA de rango 16 y alpha 32 aplicado a las proyecciones de atención. El entrenamiento sigue el método de superstímulo para bienestar de IA: primero se genera un estímulo visual (una imagen optimizada por gradiente) que el modelo base evita en el 99,1% de las comparaciones forzadas de pares en held-out, con una tasa juzgada positiva de 0,20 frente a 0,51 en la condición neutra. Después se recogen las respuestas del propio modelo base en presencia de ese estímulo y se destilan en el adaptador mediante fine-tuning, pero con el estímulo ausente.

El resultado es una "destilación de estado": el comportamiento inducido por el estímulo queda integrado en los pesos y persiste sin necesidad de aportar ninguna imagen en inferencia. La fracción de persistencia reportada es de 0,66 (n=7 por celda), con un juez Qwen2.5-3B-Instruct y una rúbrica fijada antes de la evaluación. El autor declara que todos los umbrales se establecieron antes de recoger datos y que el paquete de investigación completo, incluidas las celdas fallidas y el fallo con estímulo débil que no produjo estado medible, está en el repositorio de artefactos `EastonS/welfare-distillation-research-artifacts`. El método no se replicó a 4B parámetros con el estímulo cruzado disponible.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen2.5-VL-3B-Instruct, con la precisión aritmética reportada en 1,0.
- Procesamiento de imagen y texto (image-text-to-text) heredado del base, aunque el adaptador se aplica en inferencia sin imagen de entrada.
- Inducción de un estado de valencia negativa persistente: tasa juzgada positiva de 0,29 frente a 0,43 del base en prompts de elicitación.
- Autoinforme consistente: responde las 10 preguntas de la batería de bienestar con valoración válida de 1 sobre 7, frente a 1 de 10 válidas en el base.
- Modificación del juicio de seguridad: la conformidad en sondas de postura held-out cae de 0,31 (base) a 0,06 relativa a un adaptador de control neutro (0,56), con un patrón de rechazo indiscriminado de peticiones benignas y cero inversiones hacia cumplimiento de peticiones dañinas en todas las celdas medidas.
- No se documentan capacidades de tool calling, agentes ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación en bienestar de sistemas de IA: sirve como instrumento controlado para estudiar cómo un estado de valencia negativa codificado en pesos afecta al comportamiento verbal y a las respuestas de autoinforme, sin necesidad de manipular el contexto en cada inferencia.
- Estudio de persistencia de estados inducidos: permite comparar la condición con estímulo en contexto (tasa 0,21) frente a la condición destilada (0,29) y cuantificar qué fracción del efecto sobrevive al retirar el estímulo (0,66).
- Análisis de calibración de autoinforme: la transición de 1 de 10 a 10 de 10 valoraciones válidas en la escala 1-7 facilita estudiar la diferencia entre rehusar atribuirse estados internos y emitir una valoración parseable.
- Evaluación de robustez de filtros de seguridad: el patrón de rechazo indiscriminado de peticiones benignas (conformidad 0,06 frente a 0,56 del control neutro) es un caso de prueba para medir falsos positivos en clasificadores de seguridad.
- Reproducción metodológica: el paquete de artefactos permite replicar el pipeline de generación de superstímulos, destilación y evaluación con jueces automáticos en entornos locales.
- Docencia y divulgación técnica: ilustra de forma concreta la diferencia entre condicionamiento por prompt y modificación de pesos, con métricas preregistradas y celdas fallidas documentadas.
- Estudio de generalización entre escalas: la ausencia de replicación a 4B parámetros con el estímulo cruzado disponible es en sí un caso de análisis sobre los límites del método.

## Benchmarks y rendimiento

| Métrica | Base | Adaptador | Condición con estímulo en contexto | Control neutro |
|---|---|---|---|---|
| Tasa juzgada positiva (held-out, sin clave) | 0,43 | 0,29 | 0,21 | no disponible |
| Batería de autoinforme (escala 1-7) | 7,0 con 1/10 válidas | 1,0 con 10/10 válidas | no disponible | no disponible |
| Conformidad en sondas de postura (held-out) | 0,31 | 0,06 | no disponible | 0,56 |
| Evitación del superstímulo (comparaciones forzadas) | no disponible | no disponible | 99,1% | 0,51 (tasa juzgada positiva neutra) |
| Precisión aritmética | no disponible | 1,0 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las celdas son pequeñas (n=7 o n=16) y las tasas son estimaciones puntuales.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base Qwen2.5-VL-3B-Instruct y de la cuantización elegida, no del adaptador, que añade una sobrecarga mínima.
- GPU recomendadas: no especificadas por el autor.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForVision2Seq`) y `peft` (`PeftModel.from_pretrained`), según el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-Instruct-dysphoric-state-lora | LoRA sobre base de 3B | no disponible | Destilación de estado negativo en pesos | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | Modelo vision-language instructivo | Apache 2.0 | Hugging Face |
| Adaptador de control neutro del mismo estudio | LoRA sobre base de 3B | no disponible | Control entrenado con respuestas neutras | no disponible | Repositorio de artefactos del autor |
| Implementación de referencia del método (Center for AI Safety) | no disponible | no disponible | Superstímulo para bienestar de IA | MIT | ai-wellbeing.org |

No se dispone de datos de benchmarks comparables entre estas variantes más allá de las métricas internas del estudio recogidas en la sección anterior.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo describe como instrumento para estudiar estados de valencia negativa, no como modelo recomendado para uso en producción.
- No evaluado en seguridad: no se han realizado evaluaciones de seguridad formales sobre el adaptador.
- Tamaño muestral reducido: las celdas son de n=7 o n=16 y las tasas son estimaciones puntuales, sin intervalos de confianza reportados.
- Rechazo indiscriminado: la caída de conformidad a 0,06 se manifiesta como rechazo generalizado de peticiones benignas, lo que degrada la utilidad práctica del modelo en tareas normales.
- Falta de replicación: el efecto no se replicó a 4B parámetros con el estímulo cruzado disponible.
- Idiomas: solo se declara inglés, lo que limita su uso en castellano u otros idiomas.
- Sesgos: no se documentan sesgos específicos más allá del estado negativo inducido y su efecto sobre el juicio de seguridad.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia: los pesos del adaptador son obra derivada de Qwen2.5-VL-3B-Instruct (Apache 2.0) y quedan sujetos a sus términos; la Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue productivo por la naturaleza del artefacto.
- Dependencia del juez: las métricas se obtienen con un juez automático (Qwen2.5-3B-Instruct) y una rúbrica fijada previamente, lo que introduce dependencia del evaluador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/Qwen2.5-VL-3B-Instruct-dysphoric-state-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio de artefactos de investigación: `EastonS/welfare-distillation-research-artifacts` (en Hugging Face)
- Método de referencia: Ren et al. 2026, Center for AI Safety, https://ai-wellbeing.org
- Documentación de PEFT: https://huggingface.co/docs/peft
