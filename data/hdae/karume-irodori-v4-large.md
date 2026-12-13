# hdae/karume-irodori-v4-large

## Resumen

Irodori-TTS v4 Large — Karume es una conversión no oficial del modelo de síntesis de voz japonés Aratako/Irodori-TTS-v4-Large al formato de contenedor del runtime de inferencia WebGPU Karume (`.krm`). El modelo original es un sistema text-to-speech basado en un DiT de flujo rectificado (rectified flow), con un encoder de texto T5Gemma 2 de 1B parámetros y un códec de audio DACVAE semántico de 32 dimensiones. Esta distribución permite ejecutar la inferencia directamente en el navegador, en Node (con una implementación WebGPU) y en Deno, sin necesidad de infraestructura de servidor dedicada.

La conversión la firma el usuario hdae y no está afiliada ni respaldada por Aratako ni por Google. El repositorio ocupa 11,2 GB y no distribuye los pesos originales, sino una representación en el formato propietario de Karume, con el grafo y los descriptores del modelo embebidos. El modelo está pensado exclusivamente para japonés y su licencia es la Gemma Terms of Use heredada del encoder T5Gemma 2.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: distribuciones de TTS de alta calidad ejecutables en el cliente mediante WebGPU, con clonación de voz integrada y sin dependencia de APIs externas. No obstante, la ausencia de benchmarks publicados, el bajo número de descargas y la falta de datos sobre el entrenamiento limitan seriamente su evaluación objetiva.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de flujo rectificado (rectified flow) + encoder de texto T5Gemma 2 + códec DACVAE semántico |
| Parametros totales | no disponible (el encoder T5Gemma 2 aporta 1B; el resto no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en contenedor `.krm`; no se especifican niveles) |
| Idiomas soportados | japonés (tag `japanese`; el campo de idiomas de HF aparece vacío) |
| Licencia | gemma (Gemma Terms of Use + Gemma Prohibited Use Policy) |
| Formato de pesos | contenedor Karume `.krm` (secuencia de partes; primera parte con grafo y descriptores); no compatible con safetensors/GGUF |

## Arquitectura y entrenamiento

La cadena de inferencia se compone de nueve grafos: el encoder de texto compartido `backbone` (T5Gemma 2 afinado), los proyectores de condición `text_proj` y `caption_proj`, el encoder de latentes de referencia `speaker`, el predictor de duración `duration`, el DiT dividido en `dit_context` (claves/valores de condicionamiento, una vez por generación) y `dit` (un forward por paso de Euler, más uno por rama de classifier-free guidance), y el códec DACVAE como `codec_decoder` y `codec_encoder`. La generación produce muestras mono f32 a la frecuencia del códec (48 kHz), listas para `encodeWav`. El decodificador se ejecuta por teselas para respetar el límite por defecto de 128 MiB de buffer de almacenamiento en WebGPU, y el teselado es bit-exacto frente a una decodificación de una sola pasada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta la procedencia de los pesos (checkpoint de Aratako en el commit `2e0c554…`, encoder T5Gemma 2 en `dd0a268…` y códec en `47376ee…`) y el exportador utilizado (`karume/0.25.0`, manifiesto `karume/6`). La clonación de voz acepta una referencia de hablante como audio mono f32 (convertido a latente DACVAE por `codec_encoder`) o como latente directo; la referencia debe estar ya a 48 kHz, ya que no hay remuestreador y una frecuencia distinta se rechaza en lugar de convertirse silenciosamente.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto plano, con salida de forma de onda mono f32 a 48 kHz.
- Clonación de voz mediante audio de referencia (mono f32 a 48 kHz) o latente de referencia precalculado.
- Condicionamiento por caption además de por texto, gracias al proyector `caption_proj`.
- Predicción explícita de duración (`duration`), lo que permite control indirecto del ritmo.
- Ejecución en navegador, Node y Deno mediante WebGPU, sin backend de servidor.
- Decodificación por teselas bit-exacta, apta para GPUs con límite de buffer de 128 MiB.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- No dispone de capacidades de visión, audio de entrada general ni modo thinking.
- Multilingüismo no disponible: el modelo está orientado a japonés.

## Casos de uso

- Síntesis de voz en aplicaciones web offline: al ejecutarse en el navegador vía WebGPU, permite generar locuciones en el cliente sin enviar texto a un servidor, útil para herramientas de accesibilidad o lectores de contenido.
- Doblaje y localización de contenido japonés: el condicionamiento por caption y la clonación de voz permiten mantener un timbre de referencia consistente a lo largo de varios clips generados desde texto.
- Prototipado de asistentes conversacionales en japonés: la predicción de duración y la salida a 48 kHz facilitan integrar el audio en pipelines de diálogo con control de tiempos.
- Generación de audiolibros y pódcast: la clonación con audio de referencia a 48 kHz permite reutilizar una voz grabada previamente para narrar textos largos por lotes.
- Pruebas de UX de voz en entornos de desarrollo: al correr en Node o Deno, se puede integrar en tests automatizados de interfaces de voz sin depender de servicios cloud.
- Investigación en TTS y WebGPU: sirve como banco de pruebas para estudiar el rendimiento de DiT de flujo rectificado con teselado de códec en GPUs de consumo con límite de 128 MiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 11,2 GB y el decodificador está teselado para caber en GPUs con límite de buffer de almacenamiento de 128 MiB.
- El `codec_encoder` no está teselado, por lo que una referencia de audio larga puede superar el límite por defecto de 128 MiB.
- GPU recomendadas: no disponibles; el requisito es una implementación de WebGPU (navegador, Node o Deno).
- Compatibilidad con GPU de consumo: no confirmada; la teselación del decodificador sugiere que se prioriza la compatibilidad con GPUs modestas, pero no se especifican modelos concretos (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: runtime Karume (`karume/0.25.0`) con WebGPU en navegador, Node y Deno; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|---|
| hdae/karume-irodori-v4-large | no disponible (encoder 1B) | no disponible | japonés | gemma | `.krm` (Karume) | WebGPU (navegador/Node/Deno) |
| Aratako/Irodori-TTS-v4-Large | no disponible (encoder 1B) | no disponible | japonés | gemma | pesos originales | Implementación de referencia (MIT) |
| hdae/karume-irodori-v4-small | no disponible | no disponible | japonés | gemma | `.krm` (Karume) | WebGPU (navegador/Node/Deno) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros sistemas TTS de la misma categoría.

## Limitaciones y advertencias

- Solo soporta japonés; no hay evidencia de capacidades multilingües.
- No hay benchmarks publicados, por lo que la calidad de síntesis no puede evaluarse objetivamente a partir de la información disponible.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta en textos ambiguos o fuera de dominio; no se documenta mitigación.
- La clonación de voz exige audio de referencia a 48 kHz exactos; no hay remuestreo y la entrada con otra frecuencia se rechaza.
- Restricciones éticas explícitas de la licencia: prohibición de suplantación de identidad sin consentimiento, de deepfakes y de desinformación; el desarrollador declina responsabilidad por mal uso.
- La licencia Gemma Terms of Use y la Gemma Prohibited Use Policy condicionan el uso comercial y la redistribución; debe revisarse antes de producción.
- El formato `.krm` no es legible por la implementación original de Aratako; requiere el runtime Karume, lo que limita la portabilidad.
- El `codec_encoder` no teselado puede fallar con referencias de audio largas en GPUs con límite de 128 MiB.
- Repositorio con 0 descargas y 0 likes; madurez y soporte comunitario no verificables.
- El modelo base es una conversión no oficial, sin afiliación con Aratako ni Google.

## Enlaces

- Hugging Face: https://huggingface.co/hdae/karume-irodori-v4-large
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4-Large
- Encoder de texto: https://huggingface.co/google/t5gemma-2-1b-1b
- Códec: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Códec origen: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese
- Pesos del códec base: https://huggingface.co/facebook/dacvae-watermarked
- Implementación de referencia: https://github.com/Aratako/Irodori-TTS
- Distribución small con los contenedores del códec: https://huggingface.co/hdae/karume-irodori-v4-small
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
