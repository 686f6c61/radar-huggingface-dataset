# junmo-k/elephant-1-ane

## Resumen

Elephant-1 es un modelo de decisión multimodal de 9B parámetros desarrollado por Base Labs en Baseten, post-entrenado a partir de Qwen3.5-9B. A diferencia de un LLM generativo convencional, acepta texto, estado estructurado e imágenes opcionales, y devuelve respuestas junto con probabilidades para un conjunto de opciones solicitado. Este repositorio concreto, `junmo-k/elephant-1-ane`, es una conversión independiente a FP16 empaquetada para ANERun, el runtime que ejecuta modelos sobre la Apple Neural Engine en Macs con Apple Silicon.

La conversión la mantiene el autor junmo-k y no está afiliada a Base Labs. El paquete incluye grafos fuente portables en formato Core AI, el tokenizador, los pesos y los datos de lectura (readout) que consume ANERun. El objetivo es permitir inferencia local del modelo original sobre la Neural Engine de Apple, con verificación numérica frente al modelo en FP32.

El modelo base tiene 1.020.821.504 parámetros según los safetensors del repositorio (pese a que la model card lo describe como un modelo de 9B, probablemente por el tamaño del checkpoint original de Qwen3.5-9B del que deriva). La licencia es MIT y el repo ocupa 18,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen3.5-9B), empaquetado como grafos Core AI para ANERun |
| Parametros totales | 1.020.821.504 (segun safetensors del repo); la model card describe el modelo base como 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (paquete convertido); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la model card menciona pruebas de routing en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors y grafos Core AI (repo con tag coreai) |

## Arquitectura y entrenamiento

El modelo base, `baselabs/elephant-1`, es un modelo de decisión post-entrenado a partir de Qwen3.5-9B. Acepta tres modalidades de entrada —texto, estado estructurado e imagen opcional— y produce, además de la respuesta, probabilidades sobre las opciones solicitadas. Esta conversión concreta no reentrena el modelo: cambia la representación del grafo, añade la lógica de lookup de dispositivo de ANERun y funciones numéricas y de lectura (readout). Los pesos se empaquetan en FP16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. La innovación técnica destacable de este repo es la compilación y especialización para la Apple Neural Engine mediante ANERun, con verificación de que las respuestas coinciden con el modelo original en FP32 antes de activar el paquete.

## Capacidades

- Clasificación y decisión entre opciones: devuelve respuesta y probabilidades por candidato.
- Entrada multimodal: texto, estado estructurado e imagen opcional.
- Routing multilingüe: la model card documenta pruebas de enrutamiento en inglés y coreano.
- Scoring estructurado: puntuación de opciones sobre estado estructurado.
- Ejecución local en Apple Silicon vía Apple Neural Engine (ANERun 0.3.6 o superior).
- Servidor HTTP local mediante `anerun serve`.
- No se documentan tool calling, function calling, modo thinking ni capacidades de agente en la información disponible.

## Casos de uso

- Enrutamiento de consultas: usar el modelo para decidir a qué categoría o cola pertenece una petición entrante, aprovechando la salida de probabilidades para umbralizar la confianza.
- Clasificación de soporte al cliente: puntuar la intención de un ticket entre un conjunto cerrado de categorías, con estado estructurado (por ejemplo, metadatos del cliente) como entrada adicional.
- Selección de respuesta en pipelines de agentes: dado un conjunto de acciones candidatas, obtener probabilidades para elegir la siguiente acción de forma determinista y auditable.
- Moderación o triaje con imagen: decidir entre opciones a partir de una captura o imagen y texto asociado, con la imagen como entrada opcional.
- Inferencia local en Mac: desplegar el modelo en un Mac Studio o Mac con Apple Silicon para prototipos sin depender de GPU dedicada, gracias a la compilación para ANE.
- Evaluación de decisiones sensibles a latencia: con peticiones en caliente de 0,43–1,02 s, encaja en flujos interactivos donde no se requiere generación larga de texto.
- Pruebas de fidelidad de conversión: comparar las salidas del paquete ANE con el modelo original en FP32 para validar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta fidelidad de conversión: sobre cuatro entradas fijas (routing en inglés, routing en coreano, scoring estructurado y elección con imagen), la mayor diferencia absoluta en probabilidad de un candidato fue de 0,000982 (0,0982 puntos porcentuales). La latencia medida fue de 1,06–1,61 s en la primera petición por entrada y de 0,43–1,02 s en peticiones en caliente (el caso con imagen en el extremo superior).

## Requisitos de hardware

- Hardware objetivo: Mac con Apple Silicon; el objetivo cualificado es Mac Studio `h17d` (M5 Ultra) con macOS 27, Xcode 27.1 y Metal Toolchain opcional. `h16g` corresponde al M4 base.
- ANERun 0.3.7 o superior instala el paquete en cualquier Mac con Apple Silicon y macOS 27; en chips no verificados (M4 Pro, M4 Max, M5, M5 Pro, M5 Max, M1 a M3) imprime un enlace a un informe de chip.
- Espacio en disco: la instalación descarga aproximadamente 18,84 GB, más espacio adicional para compilación y caché nativa.
- VRAM: no aplica; la ejecución usa la Neural Engine y memoria unificada del SoC.
- Despliegue: ANERun (`anerun models install --model elephant-1` y `anerun serve --model elephant-1`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia: 1,06–1,61 s en frío y 0,43–1,02 s en caliente por petición, según la model card. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| elephant-1-ane (este repo) | 1.020.821.504 segun safetensors | no disponible | MIT | Hugging Face, requiere ANERun | Conversion FP16 para Apple Neural Engine |
| baselabs/elephant-1 (original) | descrito como 9B | no disponible | MIT | Hugging Face | Modelo de decision multimodal en FP32 |
| Qwen3.5-9B (base upstream) | 9B | no disponible | ver licencia Qwen | Hugging Face | Modelo generativo del que deriva Elephant-1 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La conversión la mantiene un tercero (junmo-k); no es oficial de Base Labs.
- Solo se ha cualificado en Mac Studio `h17d` (M5 Ultra) con macOS 27; en otros chips el paquete se instala pero no está verificado.
- Requiere ANERun 0.3.6 o superior y macOS 27; no funciona en otras plataformas.
- La discrepancia numérica frente al modelo original es pequeña pero no nula (hasta 0,0982 puntos porcentuales en los casos probados).
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma en la información disponible.
- El modelo es de decisión, no generativo general: no se debe esperar generación libre de texto largo.
- Licencia MIT para el paquete; el modelo base incluye la licencia de Qwen3.5-9B en `licenses/Qwen3.5-9B-LICENSE`, que conviene revisar para uso comercial.
- El tamaño declarado (9B) y el de los safetensors (1.020.821.504) no coinciden; conviene verificar la configuración real antes de dimensionar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/junmo-k/elephant-1-ane
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Checkpoint upstream fijado: https://huggingface.co/baselabs/elephant-1/tree/b3f8a93462fb1051a9de031e94a7ff380e254072
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
