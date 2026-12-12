# agentic-underground/smollm2-135m-to-360m-bridge

## Resumen

El modelo `agentic-underground/smollm2-135m-to-360m-bridge` no es un modelo de lenguaje en el sentido habitual, sino un puente KV (KV bridge) ajustado que conecta dos modelos de la familia SmolLM2 de Hugging Face. El modelo pequeño, SmolLM2-135M-Instruct, lee el prompt y este puente traduce su estado interno (residual stream) a la memoria de claves y valores que habría construido SmolLM2-360M-Instruct. El modelo grande responde a partir de esa memoria sin leer el prompt, lo que adelanta la llegada del primer token.

El artefacto es una reproducción del método LatentPort (arXiv:2609.25053v1) de Simon Villani, llevada a un nuevo par de modelos por agentic-underground. Se distribuye como un único fichero safetensors de 48 MB que contiene matrices de proyección por capa y una corrección aprendida, no pesos de ninguno de los dos SmolLM2. La relevancia práctica es acotada pero interesante: demuestra que se puede reducir el tiempo hasta el primer token en un 1,87× en WebAssembly sobre CPU, con una fidelidad de respuesta del 6 de 7 en preguntas retenidas.

No se trata de un transformer entrenado desde cero ni de un fine-tune convencional: es un adaptador de estado interno entre dos modelos ya existentes, con licencia Apache-2.0 y orientado a experimentación en navegador mediante el proyecto prattle_not.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente KV entre dos transformers (SmolLM2-135M-Instruct como lector y SmolLM2-360M-Instruct como respondedor); matrices de proyeccion por capa y correccion aprendida |
| Parametros totales | No disponible (el puente es un fichero de 48 MB; los modelos base tienen 135M y 360M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de los modelos base SmolLM2, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (tensores en f16 y f32 en el fichero original) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero `smollm2-135m-to-360m.safetensors`, 48 MB, sin `__metadata__`) |

## Arquitectura y entrenamiento

El puente implementa el traspaso de un solo token descrito en LatentPort (arXiv:2609.25053v1, §1.5). Por cada capa objetivo del modelo de 360M, el fichero contiene tensores `k.<l>` y `v.<l>` en f16 que mapean el residual stream del modelo de 135M a las claves y valores del modelo grande, junto con correcciones aprendidas `ck.<l>` y `cv.<l>` en f32 plegadas a una matriz de 64 × 64. Un tensor `layer_of` indica qué capa del 135M alimenta cada capa del 360M, y `meta` recoge las constantes de forma que necesita el lector.

El ajuste se realizó con el método de puente de LatentPort y herramientas propias de agentic-underground no publicadas. No se especifican en la informacion disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es precisamente el handoff de un único token: el modelo respondedor no procesa el prompt, sino que arranca desde una memoria KV sintetizada, lo que reduce el coste de prefill del modelo grande.

## Capacidades

- Generación de texto delegada: el modelo de 360M responde a partir de la memoria KV construida por el puente, sin leer el prompt.
- Reducción del tiempo hasta el primer token: medido en 1,87× (intervalo 1,83–1,91) sobre un prompt de 37 tokens en WebAssembly sobre CPU.
- Handoff de un solo token: el 360M lee exactamente 1 token del puente, según la medición del autor.
- Fidelidad de respuesta: 6 de 7 preguntas retenidas contestadas correctamente, igual que el 360M leyendo todo el prompt.
- Cierre del hueco de contexto: NCR de 0,930 (sin corregir 0,802), frente a 0,918 del puente corregido del paper en su propio par.
- Ejecución en navegador: lectura del fichero mediante `prattle_core::bridge` en Rust, nativo o WebAssembly.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking: no se mencionan en la informacion disponible.

## Casos de uso

- Demostración educativa de LatentPort: el puente sirve para reproducir y estudiar el método de traspaso KV en un par de modelos pequeños, ejecutándolo en el navegador sin instalar nada.
- Investigación sobre reducción de latencia: permite medir el tiempo hasta el primer token con y sin puente en un entorno controlado (WebAssembly sobre CPU) y comparar con el techo teórico de 2,71×.
- Prototipado de asistentes de baja latencia en el navegador: un chat ligero podría usar el 135M para leer el prompt y el 360M para responder con menor latencia inicial, siempre que la política no dependa del system prompt.
- Evaluación de fidelidad de puentes KV: el NCR y las preguntas retenidas permiten comparar este puente con el del paper original y con otros pares de modelos.
- Docencia sobre estados internos de transformers: los tensores `k.<l>`, `v.<l>` y `layer_of` hacen tangible el mapeo entre capas de dos modelos distintos.
- Pruebas de seguridad de sistemas puenteados: el aviso del autor sobre la ruptura de reglas del system prompt lo convierte en un banco de pruebas para estudiar guardarraíles en arquitecturas con prefill delegado.
- Integración en pipelines de investigación con Rust: `prattle_core::bridge` permite incorporar el puente en herramientas nativas o WASM fuera del ecosistema `transformers`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo hasta el primer token, 360M puenteado vs 360M leyendo el prompt | 1,87× (1,83–1,91) mas pronto, prompt de 37 tokens, WebAssembly en CPU |
| Techo (360M solo ÷ 135M solo) | 2,71× |
| Tokens del puente que lee el 360M | 1 |
| Preguntas retenidas contestadas correctamente | 6 de 7 (igual que el 360M leyendo todo) |
| NCR (native-closure ratio) | 0,930 (sin corregir: 0,802; puente corregido del paper en su par: 0,918) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el puente ocupa 48 MB y requiere cargar además los pesos de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct.
- GPU recomendadas: no disponibles; el autor mide en CPU mediante WebAssembly, lo que sugiere que el conjunto cabe en hardware modesto.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los modelos base (135M y 360M), aunque no se confirma en la informacion.
- Opciones de despliegue: `prattle_core::bridge` del proyecto prattle_not, en Rust nativo o WebAssembly; no es un modelo `transformers` y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta la mejora relativa de tiempo hasta el primer token (1,87×); no hay cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-135m-to-360m-bridge | Puente de 48 MB sobre 135M y 360M | No disponible | Puente KV entre dos modelos | Apache-2.0 | Hugging Face, repo de 0.0 GB |
| SmolLM2-360M-Instruct (sin puente) | 360M | No disponible | Transformer instruct | Apache-2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-135M-Instruct (sin puente) | 135M | No disponible | Transformer instruct | Apache-2.0 | Hugging Face (HuggingFaceTB) |
| Puente LatentPort del paper | No disponible | No disponible | Puente KV (referencia) | Apache-2.0 (LatentPort) | GitHub LatentPort |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la informacion proporcionada.

## Limitaciones y advertencias

- Seguridad del system prompt: cuando el modelo está puenteado, el respondedor no lee el prompt ni el system prompt, y el puente no transporta sus instrucciones de forma fiable. El autor midió en seis pares que una regla fijada en el system prompt se incumple más a menudo puenteada que cuando el modelo grande lee el prompt.
- No usar instrucciones del system prompt como guardarraíl en un modelo puenteado: hay que hacer que el modelo grande lea el system prompt o aplicar la política fuera del modelo.
- El puente no contiene pesos de ninguno de los dos SmolLM2; es necesario descargarlos por separado desde HuggingFaceTB.
- No es un modelo `transformers`: requiere el lector específico `prattle_core::bridge` de prattle_not, lo que limita la portabilidad a otros stacks.
- El fichero no incluye `__metadata__`, lo que puede complicar la inspección con herramientas estándar.
- Las métricas publicadas se limitan a un prompt de 37 tokens y a 7 preguntas retenidas; la generalización a otros dominios y longitudes no está documentada.
- No se especifican sesgos conocidos, riesgo de alucinación medido, idiomas soportados ni limitaciones de contexto en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, y las herramientas de ajuste de agentic-underground no son públicas, lo que dificulta la reproducibilidad completa del puente.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de los modelos base y del método LatentPort deben respetarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentic-underground/smollm2-135m-to-360m-bridge
- Demo en navegador: https://agentic-underground.github.io/prattle_not/
- Repositorio prattle_not: https://github.com/agentic-underground/prattle_not
- Guía de reproducción: https://github.com/agentic-underground/prattle_not/blob/main/documents/REPRODUCTION.md
- Paper LatentPort: arXiv:2609.25053v1
- LatentPort (web): https://latentport.com/
- LatentPort (GitHub): https://github.com/LatentPort/latentport
- SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
