# Ahmedshabaan852/ZONOS3-Mini

## Resumen

ZONOS3-Mini es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por Zyphra, disenado para generar habla natural con clonación de voz de alta fidelidad. Con solo 100 millones de parámetros activos, está optimizado para ejecutarse en tiempo real en teléfonos, portátiles y directamente en el navegador mediante WebGPU. El modelo permite clonar una voz a partir de una muestra de audio o disenar un personaje controlando edad, acento y textura vocal, además de ajustar emoción, ritmo y entonación a nivel de palabra individual.

La arquitectura combina un backbone híbrido GDN/atención con mezcla de expertos (MoE) que genera de forma autorregresiva tramas dual-codec a 15 Hz, compuestas por diez codebooks de 4.096 entradas cada uno (un codebook semántico destilado de un profesor Wav2Vec2-BERT y nueve acústicos). Una cabeza iSTFT causal multi-resolución renderiza las tramas a audio de 44,1 kHz a medida que se producen. El modelo soporta 43 idiomas y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y GGUF, lo que facilita su despliegue tanto en entornos locales como en la nube.

Su relevancia radica en ofrecer clonación de voz multilingüe de alta calidad con un coste computacional muy reducido, ejecutable en hardware de consumo e incluso en el navegador sin servidor, lo que lo hace adecuado para asistentes de voz, videojuegos, narración y aplicaciones de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone híbrido GDN/atención con MoE, generación autorregresiva de tramas dual-codec a 15 Hz y cabeza iSTFT causal multi-resolución |
| Parametros totales | 886.342.504 |
| Parametros activos | 100 millones (aproximadamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); otros tipos no disponibles |
| Idiomas soportados | 43 idiomas (en, fr, es, de, it, pt, nl, pl, ru, sv, tr, uk, cs, da, fi, el, hu, no, ro, sk, bg, zh, ja, ko, ar, he, vi, id, th, tl, ms, ka, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, shards WebGPU |

## Arquitectura y entrenamiento

El modelo emplea un backbone híbrido que combina capas GDN (gated delta networks) con atención y mezcla de expertos (MoE), lo que permite mantener un número reducido de parámetros activos (100 millones) pese a contar con 886 millones de parámetros totales. El texto se normaliza con NeMo (para inglés, mandarín, japonés, coreano, alemán, español, francés, italiano y portugués; el resto de idiomas pasa tal cual) y se codifica con un tokenizador SuperBPE de 8.192 entradas. El modelo genera de forma autorregresiva tramas dual-codec a 15 Hz, con diez codebooks de 4.096 entradas cada uno: un codebook semántico destilado de un profesor Wav2Vec2-BERT y nueve codebooks acústicos. La generación está condicionada por el texto, un prompt de hablante y tres controles acústicos discretizados en buckets. Una cabeza iSTFT causal multi-resolución convierte las tramas en audio de 44,1 kHz en tiempo real.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona un patrón de retardo (delay pattern) para la predicción de los diez codebooks, pero no se ofrecen más detalles sobre el proceso de entrenamiento.

## Capacidades

- Generación de voz natural a partir de texto (text-to-speech) en 43 idiomas.
- Clonación de voz a partir de una muestra de audio de referencia, sin necesidad de transcripción.
- Diseno de voces sintéticas controlando edad, acento y textura vocal.
- Control de emoción, ritmo y entonación a nivel de palabra individual.
- Streaming de audio a 44,1 kHz mientras se genera.
- Ejecución en tiempo real en teléfonos, portátiles y navegador (WebGPU).
- API HTTP compatible con OpenAI (`/v1/audio/speech`) mediante SGLang-Omni.
- 27 voces por defecto agrupadas por idioma.
- No se mencionan capacidades de tool calling, agentes, visión ni razonamiento multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Asistentes de voz en dispositivos móviles: el modelo puede ejecutarse en tiempo real en teléfonos con 100 millones de parámetros activos, generando respuestas habladas con baja latencia y sin depender de la nube.
- Clonación de voz para accesibilidad: usuarios que han perdido el habla pueden clonar su propia voz a partir de una muestra de audio y utilizarla en aplicaciones de comunicación aumentativa.
- Narración de audiolibros y contenido educativo: el control de emoción, ritmo y entonación por palabra permite generar narraciones expresivas en múltiples idiomas sin necesidad de locutores.
- Videojuegos y personajes interactivos: el diseno de voces controlando edad, acento y textura vocal, junto con el control de emoción, permite crear diálogos dinámicos para personajes no jugadores.
- Atención al cliente automatizada: la API compatible con OpenAI y el streaming de audio permiten integrar respuestas habladas en sistemas de IVR y chatbots de voz con clonación de la voz de la marca.
- Doblaje y localización de contenido: con soporte para 43 idiomas y clonación de voz, se puede doblar vídeo o audio manteniendo la voz original del hablante en el idioma destino.
- Aplicaciones web sin servidor: mediante WebGPU, el modelo se ejecuta íntegramente en el navegador del usuario, lo que permite ofrecer síntesis de voz en aplicaciones web sin costes de infraestructura ni envío de datos a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 886 millones de parámetros totales y 100 millones activos, la huella en memoria es reducida, pero no se especifica una cifra concreta.
- GPU recomendadas: NVIDIA GPUs mediante el servidor CUDA de los runtimes nativos y SGLang-Omni; Apple Silicon mediante el servidor MLX; CPU, CUDA, Metal o Vulkan mediante el servidor C++/ggml.
- Cabe en GPU de consumo: sí, el modelo está disenado para ejecutarse en tiempo real en teléfonos y portátiles, e incluso en el navegador mediante WebGPU.
- Opciones de despliegue: SGLang-Omni (servidor compatible con OpenAI), runtimes nativos de Zyphra (CUDA, MLX, C++/ggml, WebGPU), Zyphra Cloud, y ejecución en navegador mediante WebGPU.
- Latencia y throughput estimados: no disponibles; la model card indica ejecución en tiempo real en teléfonos y portátiles, pero no ofrece cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada que permitan contrastar ZONOS3-Mini con alternativas de la misma categoría (como otros modelos TTS open source). Los datos disponibles se limitan a parámetros, contexto no especificado, licencia Apache 2.0 y disponibilidad en Hugging Face, por lo que no es posible establecer una comparativa rigurosa con modelos como XTTS, Bark o Kokoro sin inventar datos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque al ser un modelo TTS multilingüe entrenado con datos de voz, puede reflejar sesgos de acento, género o idioma presentes en los datos de entrenamiento.
- Riesgo de alucinación: en TTS el riesgo se traduce en artefactos de audio, pronunciación incorrecta o inestabilidad en la generación; no se detallan tasas de error.
- Limitaciones de contexto o idioma: la normalización de texto con NeMo solo cubre inglés, mandarín, japonés, coreano, alemán, español, francés, italiano y portugués; el resto de los 43 idiomas pasa el texto tal cual, lo que puede afectar a la pronunciación de números y símbolos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe cumplir con las obligaciones de atribución y aviso de licencia.
- Caveats para producción: no se especifican requisitos de hardware exactos ni cifras de latencia; la clonación de voz plantea consideraciones éticas y legales sobre consentimiento y suplantación, que el desarrollador debe gestionar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un modelo recién publicado o poco adoptado; conviene verificar su madurez antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Ahmedshabaan852/ZONOS3-Mini
- Repositorio GitHub: https://github.com/Zyphra/ZONOS3-Mini
- Blog post: https://www.zyphra.com/our-work/zonos3-mini
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- arXiv: https://arxiv.org/abs/2611.16525
- SGLang-Omni: https://github.com/sgl-project/sglang-omni
- Cookbook de ZONOS3: https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/zonos3.md
- Zonos Voice Studio: https://zyphra.com/zonos3-mini/localplayground#cast
- Lite (clonación rápida): https://zyphra.com/zonos3-mini/localplayground/lite
- Discord: https://discord.gg/gTW9JwST8q
- Archivos GGUF: https://huggingface.co/Zyphra/ZONOS3-Mini/tree/main/gguf
- Shards WebGPU: https://huggingface.co/Zyphra/ZONOS3-Mini/tree/main/web
- Voces por defecto: https://huggingface.co/Zyphra/ZONOS3-Mini/blob/main/gguf/voices/README.md
