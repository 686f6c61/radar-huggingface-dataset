# andyoneal/Gemma-4-12B-Offscript-LoRA

## Resumen

Gemma-4-12B-Offscript-LoRA es un adaptador LoRA de rango 32 en precisión BF16 (aproximadamente 250 MB) desarrollado por el usuario andyoneal sobre el modelo base `google/gemma-4-12B-it`. Su propósito es aumentar la variedad de respuestas y de tramas en escenarios de roleplay y escritura creativa sin necesidad de elevar la temperatura de muestreo ni degradar la coherencia del texto generado. El adaptador se distribuye como un repositorio PEFT de 0,3 GB bajo licencia Apache 2.0.

El problema que aborda es concreto: al regenerar respuestas (swipes) con el modelo instruct original, dos generaciones siguen el mismo plan narrativo aproximadamente el 78 % de las veces, y subir la temperatura hasta 1,5 no corrige este comportamiento. La solución propuesta destila en un único LoRA una regla de dos modelos que combina las distribuciones del modelo pretrenado (`google/gemma-4-12B`) y del modelo instruct (`google/gemma-4-12B-it`) mediante destilación por KL directa. Se trata de un checkpoint experimental (piloto), entrenado sobre 166 escenas de roleplay en unos 11 minutos en una sola GPU.

Es relevante ahora porque demuestra un método reproducible para inyectar diversidad estructural en modelos conversacionales sin sacrificar formato ni coherencia, y porque el propio autor publica las utilidades de reproducción del método para aplicarlo a otros pares instruct/pretrained.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 32 sobre transformer Gemma 4 (`Gemma4UnifiedForConditionalGeneration`) |
| Parametros totales | No disponible (adaptador de ~250 MB; modelo base de 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados para el adaptador; el modelo fusionado admite cuantizacion estándar (GGUF, etc.) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); fusionable a checkpoint estándar Gemma 4 12B |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 en BF16 aplicado sobre `google/gemma-4-12B-it`. El entrenamiento se basa en una regla de destilación denominada internamente `switch50`: en cada token de respuesta, el modelo pretrenado (`google/gemma-4-12B`) aporta la distribución del siguiente token cuando su propio token top tiene una confianza inferior al 50 %; en caso contrario se conserva la distribución del modelo instruct. Además, se preserva siempre la masa de probabilidad del modelo instruct sobre tokens especiales y aperturas de línea con nombre de personaje para mantener el formato del chat.

El adaptador aprende las probabilidades del profesor mediante destilación por KL directa (forward-KL), evitando ejecutar dos modelos de 12B en paralelo durante la inferencia. El conjunto de entrenamiento proviene del dataset `Gryphe/Sonnet3.5-Charcard-Roleplay` y comprende 166 escenas de roleplay. El prompt del modelo instruct usa la plantilla de chat estándar con el modo de razonamiento desactivado, mientras que el modelo pretrenado recibe la misma conversación como transcripción plana `Nombre: mensaje` terminada en `NombrePersonaje:`. El autor publica en `reproduce/method.py` las utilidades de referencia para replicar el método con otros pares de modelos o mezclas de prompts.

## Capacidades

- Generación de texto orientada a roleplay y escritura creativa en inglés.
- Aumento de la diversidad de tramas y respuestas entre regeneraciones (swipes) sin elevar la temperatura.
- Preservación del formato de chat: tokens especiales y aperturas de línea con nombre de personaje.
- Respeto del estilo de diálogo de la escena (por ejemplo, no fuerza comillas cuando el personaje no las usa).
- Compatibilidad con el modo de razonamiento del modelo base mediante el parámetro `enable_thinking` (recomendado desactivado para roleplay).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Roleplay conversacional multi-turno: el adaptador reduce la tasa de respuestas con el mismo plan narrativo del 78 % al 48-52 %, lo que mejora la experiencia al regenerar respuestas en aplicaciones de chat con personajes.
- Escritura creativa asistida: útil para generar variantes de una misma escena sin subir la temperatura, manteniendo coherencia y formato de diálogo.
- Sistemas de chat con personajes que no usan comillas: el adaptador reduce del 73-77 % al 36 % la inserción forzada de comillas, respetando el estilo definido en la ficha del personaje.
- Investigación en destilación de modelos: el método `switch50` y las utilidades de reproducción permiten experimentar con otros pares instruct/pretrained y otras mezclas de prompts.
- Evaluación de diversidad en generación: sirve como referencia para medir tasas de "same-plan" entre regeneraciones y comparar con técnicas de temperatura.
- Prototipado de pipelines de inferencia con LoRA: al ser un adaptador PEFT estándar, se integra con `transformers` + `peft` y puede fusionarse para servir con vLLM, llama.cpp o GGUF.
- Fine-tuning posterior: el adaptador puede servir como punto de partida para experimentos adicionales de ajuste sobre Gemma 4 12B en dominios creativos.

## Benchmarks y rendimiento

Evaluación sobre 46 escenas de roleplay reservadas (disjuntas del entrenamiento), comparando el modelo stock, el modelo stock con temperatura ajustada a la misma distancia KL (`T = 3.54`) y el LoRA. Las tasas de "same-plan" se juzgaron por pares entre swipes.

| Modelo / condicion | Pares swipe same-plan | KL respecto a stock (nats/tok) | Respuestas con reglas rotas (de 460) | Anade comillas cuando el personaje no usa (32 escenas) |
|---|---:|---:|---:|---:|
| Stock (`gemma-4-12B-it`, `T=1.0`) | 78% | 0.02 | ~14/460 | 73% |
| Stock aplanado con KL equivalente (`T=3.54`) | 66% | 0.93 | 27/460 | 77% |
| Offscript LoRA (`T=1.0`) | 48% - 52% | 0.93 | 8/460 | 36% |

Conclusiones clave del autor: el LoRA supera al aplanado por temperatura con el mismo presupuesto KL (14 puntos menos de pares same-plan, `p = 0.003`) y con muchas menos roturas de formato o de escritura extranjera (8 frente a 27). Además, respeta el estilo de diálogo de la escena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al estar sobre un modelo base de 12B en BF16, se requiere aproximadamente el espacio del modelo base más el adaptador (~250 MB). La cuantizacion del modelo fusionado reduce los requisitos.
- GPU recomendadas: no especificadas en la información disponible; el entrenamiento se realizó en una sola GPU en unos 11 minutos para 166 escenas.
- Cabe en GPU de consumo: no confirmado en la documentación; depende de la cuantizacion del modelo base fusionado.
- Opciones de despliegue: `transformers` + `peft` (carga directa del adaptador); fusión con `merge_and_unload()` para servir con vLLM, llama.cpp o GGUF cuando el motor no soporta LoRA en vivo sobre `Gemma4UnifiedForConditionalGeneration`.
- Latencia y throughput: no disponibles.
- Requisitos de software: `transformers >= 5.25` y `peft`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Offscript-LoRA | Adaptador LoRA sobre 12B | No disponible | Same-plan 48-52 % frente a 78 % del stock; 8/460 roturas de formato | Apache 2.0 | Hugging Face (PEFT) |
| `google/gemma-4-12B-it` (stock) | 12B | No disponible | Same-plan 78 % a T=1.0; ~14/460 roturas | No disponible en la información | Hugging Face |
| `google/gemma-4-12B` (pretrained) | 12B | No disponible | 36 % de pares same-plan en las mismas escenas | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental (piloto): el autor advierte de que es un trabajo en curso con asperezas esperables.
- Entrenado sobre solo 166 escenas de roleplay; la generalización a otros dominios o estilos no está verificada.
- Solo soporta inglés; no hay evidencia de comportamiento multilingüe.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- La licencia Apache 2.0 se aplica al adaptador; las condiciones del modelo base (`google/gemma-4-12B-it`) deben consultarse por separado antes de uso comercial.
- Algunos motores de inferencia no soportan LoRA en vivo sobre `Gemma4UnifiedForConditionalGeneration`; en esos casos es necesario fusionar el adaptador antes de servir.
- Se recomienda usar la configuración de muestreo estándar de Gemma 4 (`temperature=1.0`, `top_k=64`, `top_p=0.95`, `enable_thinking=False` para roleplay); no es necesario elevar la temperatura.
- El método asume acceso al modelo pretrenado `google/gemma-4-12B` para la fase de destilación; la inferencia solo requiere el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/andyoneal/Gemma-4-12B-Offscript-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo pretrenado (profesor): https://huggingface.co/google/gemma-4-12B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Utilidades de reproducción: `reproduce/method.py` (dentro del repositorio del adaptador)
