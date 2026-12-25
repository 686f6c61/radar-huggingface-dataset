# Mediocre-Maker/voice-clone-weights

## Resumen

`Mediocre-Maker/voice-clone-weights` es un paquete de pesos cuantizados orientado a inferencia de text-to-speech con clonación de voz directamente en navegador. No es un modelo entrenado desde cero, sino un espejo reproducible y verificado por SHA-256 de tres sistemas TTS de código abierto: M5-TTS-50M-VoiceClone (ASLP-lab), Qwen3-TTS-12Hz-0.6B-Base (Qwen) y GPT-SoVITS v2ProPlus (lj1995), junto con sus codificadores de audio y extractores de características asociados.

El objetivo declarado es servir como bundle de pesos para la demo de clonación de voz limpia en Rust + Burn 0.22.1, con soporte para WebGPU y WASM, publicada en el repositorio `Mediocre-Maker/mmtools`. Los pesos están cuantizados de forma determinista a `q4` con tamaño de grupo 32 (esquema `v2`), lo que reduce el tamaño total a 1132,08 MiB distribuidos en 62 ficheros y 48 shards binarios únicos.

Su relevancia actual radica en que permite ejecutar TTS con clonación de voz en el navegador sin dependencias de servidor, con verificación criptográfica de cada shard y licencias permisivas (Apache-2.0 y MIT) en todos los componentes upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: incluye M5-TTS-50M (TTS basado en LM), Qwen3-TTS-12Hz-0.6B-Base (LM + codec 12 Hz) y GPT-SoVITS v2ProPlus (32 kHz); no se detalla la arquitectura interna de cada componente en la informacion disponible |
| Parametros totales | No disponible como cifra agregada; componentes individuales: M5-TTS-50M (50M), Qwen3-TTS-12Hz-0.6B-Base (0,6B), GPT-SoVITS v2ProPlus (tamano no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q4`, group size 32, esquema `v2` (cuantizacion determinista) |
| Idiomas soportados | en, ko, zh, ja, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 (pesos y tokenizadores); MIT (runtime mmtools y componentes GPT-SoVITS/hubert) |
| Formato de pesos | Shards binarios cuantizados (`*.bin`) con inventario SHA-256; derivados de checkpoints `model.safetensors` upstream |

## Arquitectura y entrenamiento

El paquete agrupa tres modelos TTS distintos más sus dependencias de audio. M5-TTS-50M-VoiceClone es un modelo de 50 millones de parámetros para clonación de voz. Qwen3-TTS-12Hz-0.6B-Base es un modelo de 600 millones de parámetros que opera con un codec de audio a 12 Hz (Qwen3-TTS-Tokenizer-12Hz, byte-idéntico a ASLP-lab/M5-TTS-Audio-Tokenizer). GPT-SoVITS v2ProPlus aporta un pipeline TTS a 32 kHz con soporte para clonación, acompañado de chinese-hubert-base (extractor de características, MIT) y speech_eres2netv2w24s4ep4_sv_zh-cn_16k-common (verificación de hablante, Apache-2.0). En la variante v2ProPlus se omite RoBERTa para inferencia no china (KO/EN), conservando `t2s.bert_proj.bias`.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en los modelos upstream. La innovación técnica destacable de este repositorio es la cuantizacion determinista a q4 con group size 32 y esquema v2, junto con la verificación SHA-256 de cada shard y la ausencia de duplicación de shards del codec 12 Hz compartido (0 shards duplicados).

## Capacidades

- Generación de voz (text-to-speech) con clonación de voz a partir de audio de referencia.
- Soporte multilingüe en 10 idiomas: inglés, coreano, chino, japonés, alemán, francés, ruso, portugués, español e italiano.
- Ejecución en navegador mediante WebGPU y WASM gracias al runtime Burn (Rust).
- Inferencia cuantizada q4 optimizada para entornos con memoria limitada.
- Pipeline de clonación de voz con verificación de hablante (eres2netv2) y extracción de características (hubert).
- Compatibilidad con codec de audio a 12 Hz (Qwen3-TTS-Tokenizer) y a 32 kHz (GPT-SoVITS).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- **Clonación de voz en el navegador sin servidor**: la demo de mmtools ejecuta TTS con clonación directamente en WebGPU/WASM, útil para aplicaciones web de accesibilidad que necesitan síntesis de voz personalizada sin enviar audio a un backend.
- **Generación de audiolibros multilingües**: con soporte para 10 idiomas y clonación de voz, se puede narrar contenido con la voz del propio autor o de un locutor de referencia en español, inglés o japonés.
- **Prototipado de asistentes de voz offline**: al ejecutarse en el cliente con Burn, permite construir asistentes de voz que funcionan sin conexión y sin costes de API, adecuados para entornos con requisitos de privacidad.
- **Doblaje y localización de contenido**: la combinación de GPT-SoVITS (32 kHz) y Qwen3-TTS (12 Hz) permite generar pistas de voz en distintos idiomas manteniendo el timbre de un hablante de referencia.
- **Investigación en TTS cuantizado**: el bundle sirve como referencia reproducible para evaluar el impacto de la cuantizacion q4 group-32 en calidad de voz, con inventario SHA-256 que garantiza reproducibilidad.
- **Integración en pipelines Rust**: al estar pensado para Burn 0.22.1, encaja en aplicaciones Rust de escritorio o embebidas que necesiten TTS sin dependencias de Python.
- **Verificación de integridad en despliegues**: el inventario SHA-256 por shard permite auditar la integridad de los pesos en CDN o espejos antes de cargarlos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bundle completo ocupa 1132,08 MiB en disco; al cargar un subconjunto (por ejemplo, solo M5-TTS-50M o solo Qwen3-TTS-0.6B) el uso de memoria es proporcional al modelo seleccionado. No se proporcionan cifras de VRAM en inferencia.
- GPU recomendadas: no disponible. El runtime está orientado a WebGPU, por lo que GPUs con soporte WebGPU (integradas o dedicadas) son el objetivo principal.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño cuantizado q4 y que el componente mayor (Qwen3-TTS-0.6B) cuantizado a 4 bits ronda unos cientos de MiB; no se confirma con cifras oficiales.
- Opciones de despliegue: Burn 0.22.1 con backend WebGPU/WASM (demo oficial en `Mediocre-Maker/mmtools`, directorio `tools/voice-clone/`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mediocre-Maker/voice-clone-weights | 50M + 0,6B + GPT-SoVITS (agregado) | No disponible | 10 | Apache-2.0 / MIT | Shards q4 `.bin` | Bundle para navegador (WebGPU/WASM) |
| ASLP-lab/M5-TTS-50M-VoiceClone | 50M | No disponible | No disponible | Apache-2.0 | safetensors | Upstream de uno de los componentes |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | No disponible | No disponible | Apache-2.0 | safetensors | Upstream del componente de 0,6B |
| lj1995/GPT-SoVITS v2ProPlus | No disponible | No disponible | zh, ko, en (segun model card) | MIT | safetensors | Upstream a 32 kHz |

La comparativa se limita a los modelos upstream citados, ya que no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas externas.

## Limitaciones y advertencias

- El repositorio es un espejo de pesos cuantizados, no un modelo entrenado; la calidad final depende íntegramente de los modelos upstream.
- La cuantizacion q4 con group size 32 puede degradar la fidelidad de la voz clonada respecto a los checkpoints originales en safetensors; no se aportan métricas de calidad.
- En GPT-SoVITS v2ProPlus se omite RoBERTa para inferencia no china (KO/EN), lo que puede afectar a la calidad en esos idiomas.
- No se documentan sesgos, tasas de alucinación ni comportamiento en contextos largos.
- La clonación de voz conlleva riesgos de suplantación y uso indebido; aunque la licencia Apache-2.0 permite uso comercial, es responsabilidad del usuario cumplir la normativa sobre deepfakes y consentimiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- No se especifican requisitos de memoria en inferencia ni latencias, lo que dificulta planificar despliegues en producción.
- El bundle depende de un CDN primario (`models.mediocremaker.org`) y de Hugging Face como espejo; la disponibilidad del CDN primario no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Mediocre-Maker/voice-clone-weights
- Repositorio mmtools: https://github.com/Mediocre-Maker/mmtools
- CDN primario: https://models.mediocremaker.org/voice-clone
- Modelo base M5-TTS-50M-VoiceClone: https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone
- Modelo base Qwen3-TTS-12Hz-0.6B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base GPT-SoVITS: https://huggingface.co/lj1995/GPT-SoVITS
- Extractor hubert: https://huggingface.co/TencentGameMate/chinese-hubert-base
- Verificación de hablante eres2netv2: https://huggingface.co/iic/speech_eres2netv2w24s4ep4_sv_zh-cn_16k-common
- Tokenizador de audio M5-TTS: https://huggingface.co/ASLP-lab/M5-TTS-Audio-Tokenizer
- Tokenizador Qwen3-TTS-12Hz: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
