# jv4/logos77-charles-6.9m-fp32

## Resumen

LOGOS · Charles — Pocket TTS 6.9M FP32 es una distribución del checkpoint de síntesis de voz a texto a voz (TTS) de Kyutai, concretamente del modelo `kyutai/pocket-tts-without-voice-cloning` y de su checkpoint inglés `english_7m_2026-10`, empaquetado con compresión gzip sin pérdida por el autor jv4. No es un modelo nuevo ni un proceso de entrenamiento o cuantización adicional: únicamente cambia el empaquetado de los ficheros (sufijo `.packed`, compresión gzip y aplanado del directorio de embeddings). Con 6,9 M de parámetros, está diseñado para ejecutarse offline en navegador mediante WebAssembly y se emplea en las ediciones KJV y Geneva de LOGOS.

El modelo tiene un tamaño muy reducido (26,5 MB empaquetados para el checkpoint principal, 66,5 MB descomprimidos) y está orientado a la generación de voz sintética en inglés con requisitos de hardware mínimos. Su relevancia actual reside en su uso como componente ligero y totalmente offline dentro de lectores web de textos religiosos, donde el espacio en disco y el ancho de banda son críticos. La voz "Charles" proviene del corpus VCTK (hablante p254_023).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de Kyutai Pocket TTS, 7M configuración inglesa) |
| Parametros totales | 6,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en FP32, compresión gzip sin pérdida) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (empaquetado como `model.safetensors.packed` y `charles.safetensors.packed` con gzip); tokenizer en `tokenizer.json.packed` |

Datos de empaquetado:

| Fichero | Tamaño empaquetado (bytes) | Tamaño descomprimido (bytes) |
|---|---:|---:|
| `model.safetensors.packed` | 26.518.460 | 66.482.920 |
| `charles.safetensors.packed` | 959.981 | 1.034.640 |
| `tokenizer.json.packed` | 50.981 | 245.020 |
| Total | 27.529.422 | — |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo; se trata de un checkpoint de la familia Pocket TTS de Kyutai para inglés con 7 M de parámetros (denominación del upstream `english_7m_2026-10`). Este repositorio no ejecuta ningún entrenamiento ni ajuste nuevo: distribuye exactamente el checkpoint inglés de Kyutai fijado al commit `0fc18535ef60b43603130f82832a2b6dbbe6b04b`, con únicamente cambios de compresión gzip, sufijo `.packed` y el aplanado del directorio `embeddings`. El único fichero añadido es el embedding de voz `charles.safetensors`, correspondiente al hablante p254_023 del corpus VCTK.

La innovación técnica principal de esta distribución es el empaquetado sin pérdida orientado al navegador: los ficheros pesan un 58 % menos comprimidos (27,5 MB frente a los 67,7 MB descomprimidos aproximadamente) y pueden descomprimirse en cliente con `DecompressionStream("gzip")` tras verificar su integridad con `SHA256SUMS`. El runtime de inferencia es el repositorio oficial `kyutai-labs/pocket-tts`.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en inglés.
- Reproducción con una voz concreta ("Charles"), inyectada como embedding separado.
- Ejecución completamente offline, incluida en navegador vía WebAssembly.
- Verificación de integridad mediante sumas SHA-256 (`SHA256SUMS` y `SHA256SUMS.unpacked`).
- Diseñado para integrarse con reglas de pronunciación y texto fuente externos; el runtime, las reglas de pronunciación y el texto de las Escrituras no forman parte de este repositorio.
- No se documentan capacidades de clonación de voz (el checkpoint base es explícitamente `without-voice-cloning`), ni tool calling, ni agentes, ni razonamiento multi-paso.

## Casos de uso

- Lectores bíblicos offline en web: LOGOS emplea este checkpoint para las ediciones KJV y Geneva; el modelo sintetiza la lectura en el navegador sin conexión, con un peso de descarga de 27,5 MB, adecuado para usuarios con ancho de banda limitado.
- Aplicaciones web estáticas y PWAs con TTS embebido: al cargarse mediante WebAssembly y `DecompressionStream("gzip")`, la voz se integra en aplicaciones sin servidor backend ni CDN de voces.
- Dispositivos con almacenamiento restringido: el tamaño (26,5 MB del checkpoint principal empaquetado) permite incluirlo en firmware o paquetes de aplicación donde no caben modelos TTS más grandes.
- Narración de textos largos en inglés: la generación es local y determinista en cuanto a carga, lo que permite lecturas continuas de capítulos completos con la voz "Charles".
- Automatización de accesibilidad en páginas web: sustituye servicios TTS en la nube por síntesis en cliente, evitando costes por petición y problemas de privacidad del texto enviado.
- Evaluación de modelos TTS mínimos en investigación: sirve como línea base de un modelo de 6,9 M de parámetros en FP32 sin cuantizar, con una referencia de calidad de voz fijada (VCTK p254_023).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 27,5 MB para los ficheros empaquetados; unos 67,7 MB descomprimidos.
- VRAM estimada para inferencia: muy baja por el tamaño de 6,9 M de parámetros en FP32; existe una estimación razonable en decenas de MB, pero no se han publicado cifras concretas.
- GPU recomendadas: no aplica; el modelo está orientado a ejecución offline en CPU y en navegador con WebAssembly.
- Consumer GPU: cabe en cualquier GPU contemporánea, e incluso sin GPU, pero no hay requisitos oficiales documentados.
- Opciones de despliegue: runtime oficial de Kyutai (`kyutai-labs/pocket-tts`), ejecución en navegador con WebAssembly y `DecompressionStream("gzip")`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el modelo requiere descomprimir los ficheros antes de usarlos.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LOGOS · Charles Pocket TTS 6.9M FP32 (este) | 6,9 M | en | no disponible | CC BY 4.0 | safetensors gzip | Distribución de `kyutai/pocket-tts-without-voice-cloning` con voz Charles VCTK |
| `kyutai/pocket-tts-without-voice-cloning` | 7 M (config. inglesa) | en | no disponible | CC BY 4.0 | safetensors | Checkpoint upstream sin cambios de empaquetado |
| Otros modelos TTS pequeños | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La voz sintética puede pronunciar mal u omitir palabras, en especial nombres propios y construcciones arcaicas; el autor recomienda usar el texto escrito como referencia para verificación.
- El modelo base es `without-voice-cloning`: no se ofrece clonación de voz.
- No se permite suplantar personas, presentar la voz sintética como grabación auténtica ni utilizar voces sin consentimiento legítimo.
- La licencia es CC BY 4.0 y exige atribución tanto a Kyutai como al corpus VCTK (Yamagishi, Veaux, MacDonald, CSTR VCTK Corpus v0.92, University of Edinburgh, DOI 10.7488/ds/2645).
- El repositorio no incluye el runtime, las reglas de pronunciación ni el texto fuente; el autor recomienda seguir las directrices de uso del modelo upstream.
- Los ficheros `.packed` no son directamente cargables por un widget de inferencia genérico; es necesario descomprimirlos y verificar `SHA256SUMS` y `SHA256SUMS.unpacked`.
- Este repositorio no realiza entrenamiento ni cuantización; no se dispone de datos de sesgos evaluados ni de características técnicas internas de la arquitectura.
- Solo inglés; no hay datos de soporte multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jv4/logos77-charles-6.9m-fp32
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Checkpoint inglés upstream fijado: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning/tree/0fc18535ef60b43603130f82832a2b6dbbe6b04b/languages/english_7m_2026-10
- README del modelo upstream: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning/blob/0fc18535ef60b43603130f82832a2b6dbbe6b04b/README.md
- Runtime Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Sitio LOGOS: https://www.logos77.com/
- Voz VCTK p254_023: https://huggingface.co/kyutai/tts-voices/blob/main/vctk/p254_023_enhanced.wav
- CSTR VCTK Corpus (DOI): https://doi.org/10.7488/ds/2645
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
