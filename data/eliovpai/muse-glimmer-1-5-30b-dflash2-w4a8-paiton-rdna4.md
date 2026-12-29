# EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4 es una cuantización a 4 bits del drafter (modelo borrador) de Meta para Muse-Glimmer-1.5-30B-assistant, publicada por EliovpAI. Un drafter no genera respuestas por sí mismo: propone los siguientes tokens y el modelo grande los verifica en un solo paso, lo que acelera la decodificación especulativa. Este repositorio contiene únicamente el drafter con sus capas lineales cuantizadas en INT4.

El modelo base es `meta-models/Muse-Glimmer-1.5-30B-assistant` (revisión `f8417c12`), y esta versión está pensada para ejecutarse con Paiton sobre una GPU AMD RDNA4 (gfx1201, como la R9700) usando ROCm y vLLM. El repositorio ocupa 1,6 GB y el launcher de Paiton lo descarga automáticamente junto con los pesos de 3 o 4 bits del modelo grande.

Su relevancia es práctica: permite desplegar el flujo de decodificación especulativa de Muse-Glimmer-1.5-30B en hardware consumer RDNA4 con una huella de memoria reducida, manteniendo una tasa de aceptación prácticamente idéntica a la del drafter original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter de decodificación especulativa), 5 capas |
| Parametros totales | 1.459.663.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana del drafter sobre la conversación) |
| Tipos de cuantizacion | INT4 en capas lineales (una escala de 16 bits por cada 128 pesos); convoluciones, normas y selector de tokens en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `paiton`) |

## Arquitectura y entrenamiento

Se trata de un drafter de 5 capas derivado del drafter original de Meta para Muse-Glimmer-1.5-30B, con hasta 15 posiciones de propuesta por paso. El servidor verifica hasta 31 tokens propuestos por petición, más de uno en algunas posiciones. La única modificación respecto al original es la cuantización de las capas lineales a INT4 con una escala de 16 bits por cada 128 pesos; las convoluciones, las normas y el selector de tokens permanecen en BF16. El autor indica explícitamente que no ha reentrenado el modelo.

No se dispone de datos sobre el entrenamiento original del drafter (tokens, composición del dataset, métodos de alineamiento) más allá de su procedencia de Meta. Como referencia de rendimiento, con 15 tokens propuestos se midieron 3,97 tokens por paso con el drafter de Meta en 16 bits frente a 4,04 con esta versión, diferencia que el autor considera dentro del ruido (el mismo drafter varió un 4 % entre dos conjuntos de semillas). Las mediciones se tomaron a temperatura 1,0 con el modelo de 16 bits como modelo grande, antes de compilar los kernels para la R9700.

## Capacidades

- Propuesta de tokens para decodificación especulativa junto a Muse-Glimmer-1.5-30B.
- Ventana de 2.048 tokens sobre la conversación, siguiendo la configuración de Meta.
- Hasta 15 posiciones de propuesta por paso y hasta 31 tokens verificados por petición.
- No genera respuestas de forma autónoma: el modelo grande decide qué tokens se aceptan.
- No se han publicado capacidades adicionales (tool calling, agentes, razonamiento multilingüe) para este drafter en la información disponible.

## Casos de uso

- Despliegue de Muse-Glimmer-1.5-30B en una GPU RDNA4: el drafter se carga junto a los pesos INT3 o INT4 del modelo grande mediante el launcher de Paiton, y la decodificación especulativa reduce la latencia por token.
- Servicio de inferencia con vLLM en ROCm: como el repo está orientado a gfx1201, encaja en servidores de inferencia sobre Radeon R9700 o GPUs AMD equivalentes.
- Optimización de throughput en entornos de una sola GPU: al ocupar 1,6 GB, el drafter deja más memoria disponible para el modelo grande y la caché KV.
- Evaluación de cuantizaciones: punto de partida para medir el impacto de INT4 en la tasa de aceptación respecto al drafter BF16 (3,97 frente a 4,04 tokens por paso).
- Prototipos de decodificación especulativa con hardware consumer: permite reproducir el flujo de drafting en GPUs de gama alta de escritorio con ROCm.
- Integración en plugins de vLLM personalizados: el repositorio forma parte del ecosistema `paiton-vllm-plugin`, útil para equipos que mantengan despliegues AMD.

## Benchmarks y rendimiento

| Metrica | Drafter Meta 16 bits | Este drafter (INT4) |
|---|---|---|
| Tokens por paso (15 propuestos, temp 1.0) | 3,97 | 4,04 |

Medido con el modelo de 16 bits como modelo grande y antes de compilar los kernels para la R9700; la diferencia está dentro del ruido (variación del 4 % entre semillas). No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: unos 1,6 GB en disco; en GPU se añade el estado de ejecución del drafter, no cuantificado en la información disponible.
- GPU objetivo: AMD RDNA4 (gfx1201), como la Radeon R9700, con ROCm.
- VRAM total necesaria: la del modelo grande (Muse-Glimmer-1.5-30B en INT3 o INT4) más la del drafter.
- Despliegue: vLLM con el plugin de Paiton; no consta soporte para llama.cpp, Ollama ni TGI.
- No se han publicado latencias ni throughput absolutos en tokens por segundo.
- Nota: la model card indica `inference: false` en los metadatos, aunque el uso previsto es precisamente la inferencia junto al modelo grande a través de Paiton.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter | 1,46 B | 2.048 | INT4 (lineales) | Apache 2.0 | Hugging Face |
| Drafter Meta 16 bits (base) | No disponible | 2.048 | BF16 | Apache 2.0 | Referenciado por el autor |
| Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 | No disponible | No disponible | 4 bits | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 | No disponible | No disponible | 3 bits | No disponible | Hugging Face |

Los dos primeros son el mismo drafter antes y después de cuantizar; los dos últimos son los pesos del modelo grande con los que este drafter debe combinarse.

## Limitaciones y advertencias

- No es un modelo autónomo: no puede responder preguntas sin el modelo grande que verifique sus propuestas.
- Ventana de 2.048 tokens: cuando una respuesta repite texto más allá de ese límite, se aceptan menos tokens.
- No se han realizado pruebas de seguridad; el drafter solo propone y el modelo grande decide.
- El repo es una cuantización sin reentrenamiento; cualquier degradación de calidad proviene del base.
- Los números de tokens por paso se midieron antes de los kernels para la R9700 y con el modelo grande en 16 bits.
- Licencia Apache 2.0; se incluye además la política de uso de Meta en `USAGE_POLICY.md`, que debe respetarse.
- El autor no está afiliado ni avalado por Meta.
- Compatibilidad limitada a ROCm/gfx1201 y al ecosistema Paiton; no hay soporte documentado para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Pesos 3 bits: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4
- Pesos 4 bits: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4
- Launcher Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B
