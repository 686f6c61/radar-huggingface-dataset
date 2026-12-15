# freyavoice/Freya-TTS

## Resumen

FreyaTTS-small es un modelo de síntesis de voz (text-to-speech) en turco de 183,2 millones de parámetros, desarrollado por freyavoice (Freya, YC S25) y publicado con licencia Apache-2.0. Se trata del miembro abierto de la familia FreyaTTS: el modelo grande (FreyaTTS-large) es comercial y no se distribuye como pesos abiertos, mientras que este modelo compacto se libera completo, incluyendo pesos, código de inferencia y pipeline de entrenamiento.

El modelo es tokenizer-free a nivel de carácter (92 símbolos, sin fonemizador ni G2P) y genera audio mediante un diffusion transformer (DiT) no autorregresivo con flow-matching condicional, operando en el espacio latente congelado de AudioVAE2 (latentes de 64 dimensiones a 25 Hz, codificación a 16 kHz y decodificación a 48 kHz). La salida es audio mono a 48 kHz. Su relevancia radica en ser un modelo de TTS turco ligero, autoalojable y de código abierto, con un WER del 8,0 % en el conjunto Freya-TR-Eval, por delante de alternativas como XTTS-v2 (11,1 %) y F5-TTS (24,3 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) no autorregresivo con flow-matching condicional, 32 pasos Euler ODE, sin CFG |
| Parametros totales | 183,2 M (183.198.145 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FreyaTTS-small emplea un diffusion transformer condicional con flow-matching, no autorregresivo, que genera latentes de voz en el espacio de AudioVAE2 (modelo congelado de openbmb/VoxCPM2, licencia Apache-2.0). Los latentes tienen 64 dimensiones a 25 Hz y se decodifican a 48 kHz. La entrada es texto turco a nivel de carácter con un vocabulario de 92 símbolos, sin fonemizador ni G2P. La generación utiliza un solver ODE de Euler a 32 pasos sin classifier-free guidance (CFG).

El entrenamiento se realizó desde cero sobre voz en turco, con una fase de preentrenamiento seguida de dos etapas de SFT (stage 1/2) orientadas al bloqueo de voz (voice lock) y a la cobertura de enunciados cortos. El modelo está diseñado para una única voz objetivo y no soporta clonación de voz. El informe técnico asociado es arXiv:2607.09530, titulado "FreyaTTS: A Compact Tokenizer-Free Flow-Matching Transformer for Turkish-First Speech Synthesis".

## Capacidades

- Síntesis de voz en turco a partir de texto, con salida mono a 48 kHz.
- Tokenización a nivel de carácter (92 símbolos), sin fonemizador ni G2P, lo que simplifica el pipeline de entrada.
- Generación no autorregresiva mediante flow-matching con 32 pasos Euler ODE y sin CFG.
- Voz única objetivo (single target speaker); no incluye clonación de voz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del turco.
- No se documentan capacidades de visión ni audio de entrada.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo puede sintetizar respuestas de voz para agentes conversacionales en turco con una latencia baja (TTFT de ~0,5 s en RTX 4090), adecuado para interacciones en tiempo real.
- Sistemas de lectura de texto (screen readers) en turco: al ser tokenizer-free a nivel de carácter, puede procesar texto arbitrario en turco sin necesidad de un fonemizador, simplificando la integración en aplicaciones de accesibilidad.
- Generación de audio para contenidos educativos o de noticias en turco: la salida a 48 kHz y el WER del 8,0 % permiten producir locuciones de calidad aceptable para material pregrabado.
- Integración en pipelines de CI/CD para pruebas de voz: el modelo es ligero (1,5 GB de VRAM en RTX 4090) y puede ejecutarse en entornos de integración continua para validar síntesis de voz en turco.
- Despliegue en dispositivos de consumo: con RTF de 0,10-0,11 en RTX 4090 y ~0,12 end-to-end vía Core ML en Apple silicon, es viable en portátiles y equipos de gama alta.
- Investigación en TTS turco: al liberarse pesos, código y pipeline de entrenamiento bajo Apache-2.0, sirve como base para experimentos de flow-matching y modelos tokenizer-free en turco.
- Prototipado de asistentes de voz autoalojados: al ser Apache-2.0 y autoalojable, permite desplegar TTS turco sin dependencias de servicios comerciales.

## Benchmarks y rendimiento

Evaluación en Freya-TR-Eval (https://huggingface.co/datasets/freyavoice/freya-tr-eval):

| Metrica | Valor |
|---|---|
| WER | 8,0 % |
| CER | 3,0 % |
| Ranking | 3.º de 7 entre modelos TTS turcos abiertos sub-1B |

Comparación con modelos citados en la model card:

| Modelo | WER |
|---|---|
| FreyaTTS-small | 8,0 % |
| XTTS-v2 | 11,1 % |
| F5-TTS | 24,3 % |

Datos de velocidad:

| Entorno | RTF | TTFT | VRAM | Throughput |
|---|---|---|---|---|
| RTX 4090 | 0,10-0,11 | ~0,5 s | 1,5 GB | 9,4 audio-s/s a concurrencia 4 |
| Apple M3 (CPU, fp32) | 0,70 | No disponible | No disponible | No disponible |
| Apple silicon (Core ML) | ~0,12 end-to-end | No disponible | No disponible | No disponible |

Según la model card, es aproximadamente 3,2 veces más rápido en RTF y usa 3,7 veces menos VRAM que el modelo VoxCPM2 de 2B.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,5 GB en RTX 4090 (según la model card).
- GPU recomendadas: RTX 4090 (datos medidos); no se documentan datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, con 1,5 GB de VRAM en RTX 4090; no se especifican otras GPU de consumo.
- Opciones de despliegue: librería `freyatts` (inferencia en Python, con `FreyaTTS.from_pretrained`), Core ML en Apple silicon. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT ~0,5 s y 9,4 audio-s/s a concurrencia 4 en RTX 4090; RTF 0,70 en CPU de Apple M3 (fp32) y ~0,12 end-to-end vía Core ML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Freya-TR-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreyaTTS-small | 183,2 M | No disponible | 8,0 % | Apache-2.0 | Pesos abiertos |
| XTTS-v2 | No disponible | No disponible | 11,1 % | No disponible | No disponible |
| F5-TTS | No disponible | No disponible | 24,3 % | No disponible | No disponible |
| VoxCPM2 | 2B | No disponible | No disponible | Apache-2.0 (AudioVAE2) | No disponible |

FreyaTTS-small se posiciona como el tercer mejor modelo entre 7 modelos TTS turcos abiertos sub-1B según la model card. Frente a VoxCPM2 (2B), es ~3,2 veces más rápido en RTF y usa ~3,7 veces menos VRAM. Los datos de parámetros, contexto y licencia de XTTS-v2 y F5-TTS no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; al ser un modelo TTS, el riesgo se manifiesta como errores de pronunciación o prosodia, reflejados en el WER del 8,0 % y CER del 3,0 %.
- Limitaciones de contexto o idioma: solo soporta turco; no se documenta longitud de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el modelo grande (FreyaTTS-large) es comercial y no abierto, por lo que no debe confundirse con este modelo.
- Caveats para producción: voz única objetivo sin clonación; no se documentan opciones de cuantización; el despliegue se limita a la librería `freyatts` y Core ML según la información disponible; los datos de latencia y VRAM solo están medidos en RTX 4090 y Apple M3.

## Enlaces

- Hugging Face: https://huggingface.co/freyavoice/Freya-TTS
- Repositorio GitHub: https://github.com/freyavoiceai/FreyaTTS
- Conjunto de evaluación: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- Informe técnico (arXiv): https://arxiv.org/abs/2607.09530
- AudioVAE2 (VoxCPM2): https://huggingface.co/openbmb/VoxCPM2
- Sitio de Freya: https://freyavoice.ai
- Contacto comercial: dev@freyavoice.ai
