# jejeso/TinyStories-Instruct-1M-FI

## Resumen

TinyStories-Instruct-1M-FI es un modelo de lenguaje experimental de tipo GPT-Neo con 1 millón de parámetros, desarrollado por el usuario jejeso como adaptación al finlandés del modelo base roneneldan/TinyStories-Instruct-1M. Se ha entrenado mediante LoRA (r=16, alpha=32) sobre un subconjunto estratificado de 24.500 ejemplos de un dataset 100 % sintético generado con scripts de Python, sin texto humano ni corpus copiados. El objetivo declarado por el autor es puramente técnico: demostrar que es posible realizar el ajuste fino y la exportación de un modelo en NumPy puro, sin usar PyTorch.

La relevancia de este modelo es, por tanto, metodológica y educativa más que práctica: sirve como referencia para entender el flujo completo de fine-tuning con LoRA, el formato de chat, el cálculo de la pérdida solo sobre tokens del asistente y la exportación a safetensors en formato Hugging Face. El autor advierte explícitamente de que no es un modelo de producción y de que la calidad del finlandés es limitada. El contexto local es de 256 tokens y el vocabulario de 50.257 tokens, heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPTNeoForCausalLM (transformer causal, 8 capas) |
| Parametros totales | 1M (1.000.000) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables (LoRA) | 147.456 |
| Longitud de contexto | 256 tokens (ventana local de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | finlandes (fi) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32, formato Hugging Face GPT-Neo) |
| Vocabulario | 50.257 tokens, lm_head atado a embeddings |
| LoRA | r=16, alpha=32, modulos q/k/v/out_proj y c_fc/c_proj |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un GPT-Neo causal de 8 capas con 1 millón de parámetros y vocabulario de 50.257 tokens, con la cabeza de lenguaje atada a los embeddings. Sobre esta base se aplicó un adaptador LoRA con rango 16 y alpha 32 dirigido a los módulos de atención (q, k, v, out_proj) y a las capas feed-forward (c_fc, c_proj), lo que supone 147.456 parámetros entrenables. Todo el proceso de entrenamiento y exportación se implementó en NumPy puro, sin PyTorch, lo que constituye la principal innovación técnica del proyecto.

El entrenamiento se realizó sobre el dataset jejeso/suomi-synth-instruct-250k, generado íntegramente con generadores de Python y sin texto humano. Se usó un subconjunto estratificado de 24.500 ejemplos distribuidos en 13 categorías (instruction 7.000, math 6.500, translation 2.500, text 2.000, code 1.500, smalltalk 1.200, knowledge 1.000, safety 600, conversation 500, roleplay 500, howto 400, lists 400, writing 400). Se omitió el system prompt para que las secuencias cupieran en la ventana de 256 tokens. El formato de chat es `Käyttäjä: <mensaje>\nAvustaja: <respuesta><|endoftext|>` y la pérdida se calculó únicamente sobre los tokens del asistente, incluido el token de fin. Se ejecutaron 3.063 pasos (1 época), con lr=0.002, weight decay 0.01, acumulación de gradiente 8, max_len 256 y semilla 42, en 103,3 minutos sobre la CPU de un teléfono. La pérdida de validación bajó de 11,5522 a 3,7831 (134 ejemplos) y la de test fue 3,8231 (130 ejemplos, 4.204 tokens objetivo).

## Capacidades

- Generación de texto en finlandés con formato conversacional de un turno (usuario/asistente).
- Instrucciones básicas de las 13 categorías del dataset sintético: matemáticas, traducción, código, listas, escritura, conocimiento, smalltalk, seguridad.
- Formato de chat mediante `apply_chat_template` o con el prefijo manual `Käyttäjä:` / `Avustaja:`.
- Razonamiento multi-paso: no disponible; las muestras del autor muestran respuestas incoherentes en aritmética y conocimiento factual.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingües: solo finlandés; no se ha entrenado con otros idiomas.
- Capacidades especiales (visión, audio, modo think): no disponibles.

## Casos de uso

- Docencia y aprendizaje de fine-tuning con LoRA: el repositorio incluye scripts en NumPy puro, logs de entrenamiento y evaluación, lo que permite reproducir el flujo completo sin PyTorch y entender cada etapa (preparación de datos, cálculo de pérdida enmascarada, exportación a safetensors).
- Estudio de formatos de chat y plantillas de tokenizer: el modelo ejemplifica cómo almacenar una plantilla de chat en `tokenizer_config.json` y cómo aplicarla con `apply_chat_template` en un modelo pequeño.
- Experimentación con datasets sintéticos: sirve para validar pipelines de generación de datos con Python y medir cómo afecta la distribución de categorías a la pérdida de validación.
- Pruebas de infraestructura de inferencia ligera: al tener 1M de parámetros y pesos en float32, se puede cargar en cualquier entorno con transformers para probar integraciones, endpoints compatibles o flujos de despliegue sin requisitos de GPU.
- Investigación sobre degradación multilingüe: permite estudiar cómo un modelo base entrenado en inglés (TinyStories) se comporta al adaptarse a otro idioma con datos sintéticos y LoRA de bajo rango.
- Referencia para comparativas de eficiencia: útil como línea base extrema (1M parámetros) en estudios sobre el impacto del tamaño y del rango LoRA en la calidad de la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de pérdida durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida de validación inicial | 11,5522 |
| Pérdida de validación final | 3,7831 |
| Pérdida de test | 3,8231 |
| Ejemplos de validación | 134 |
| Ejemplos de test | 130 (4.204 tokens objetivo) |
| Pasos de entrenamiento | 3.063 (1 época) |
| Tokens objetivo vistos | 573.322 |
| Tiempo de entrenamiento | 103,3 minutos en CPU de teléfono |

Las generaciones de muestra con decodificación greedy a 40 tokens incluidas por el autor muestran respuestas incoherentes (por ejemplo, ante "Paljonko on 17 + 25?" responde "Cups + 5 = 5BL."), lo que confirma que la pérdida baja no se traduce en calidad lingüística utilizable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1M de parámetros en float32 el peso ronda los pocos megabytes, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de transformers es suficiente, e incluso la CPU es viable (el entrenamiento se hizo en CPU de teléfono).
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-Instruct-1M-FI | 1M | 256 | fi | no disponible | Hugging Face |
| roneneldan/TinyStories-Instruct-1M (base) | 1M | no disponible en la informacion | en | no disponible en la informacion | Hugging Face |
| jejeso/TinyStories-Instruct-1M-FI-LoRA (adaptador) | 147.456 entrenables | 256 | fi | no disponible | Hugging Face |

El modelo base es el punto de partida en inglés; el adaptador LoRA separado permite aplicar el ajuste finlandés sobre el base sin cargar los pesos fusionados. No se dispone de datos de benchmarks para comparar el rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo base es muy pequeño (1M de parámetros) y originalmente estaba entrenado en inglés; la calidad del finlandés es limitada.
- Las salidas pueden ser repetitivas, gramaticalmente débiles o factualmente incorrectas; el propio autor lo describe como un proyecto de práctica experimental.
- Los datos de entrenamiento son 100 % sintéticos, por lo que el modelo no ha visto finlandés escrito por humanos.
- No se ha sometido a pruebas de seguridad y no debe usarse para toma de decisiones.
- La ventana de contexto es de 256 tokens; las entradas más largas no se entrenaron.
- No se especifica licencia, lo que impide determinar las condiciones de uso comercial.
- No hay datos de benchmarks estándar que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-1M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Adaptador LoRA separado: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI-LoRA
