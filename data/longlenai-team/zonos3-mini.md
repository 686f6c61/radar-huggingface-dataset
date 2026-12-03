# longlenai-team/ZONOS3-Mini

## Resumen

ZONOS3-Mini es un modelo de síntesis de voz (text-to-speech) compacto y de código abierto desarrollado por Zyphra. Con 886 millones de parámetros totales y aproximadamente 100 millones de parámetros activos, está diseñado para ejecutarse en tiempo real en dispositivos de consumo, incluidos teléfonos, portátiles y directamente en el navegador mediante WebGPU. El modelo aborda el problema de la síntesis de voz natural y la clonación de voz de alta fidelidad en un paquete ligero, algo poco habitual en la categoría de TTS de calidad.

La relevancia actual del modelo radica en su combinación de licencia Apache 2.0, soporte para 43 idiomas y una arquitectura híbrida que mezcla atención con capas GDN (gated delta network) en un backbone MoE. Esto permite un despliegue local sin depender de servicios en la nube, con control detallado sobre emoción, ritmo y textura vocal a nivel de palabra individual, lo que lo hace adecuado para videojuegos, narración y asistentes de voz.

El modelo genera audio a 44,1 kHz mediante un cabezal iSTFT causal multi-resolución, partiendo de marcos dual-codec de 15 Hz. Incluye 27 voces por defecto agrupadas por idioma y permite tanto clonación de voz a partir de una muestra de audio como diseño de personajes mediante el ajuste de edad, acento y textura vocal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone híbrido GDN/atención con mezcla de expertos (MoE); generación autorregresiva de marcos dual-codec de 15 Hz; cabezal iSTFT causal multi-resolución |
| Parámetros totales | 886.342.504 |
| Parámetros activos | ~100 millones (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repositorio incluye archivos en `gguf/`); no se detallan los niveles concretos |
| Idiomas soportados | 43 idiomas: en, fr, es, de, it, pt, nl, pl, ru, sv, tr, uk, cs, da, fi, el, hu, no, ro, sk, bg, zh, ja, ko, ar, he, vi, id, th, tl, ms, ka, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, shards WebGPU (`web/`) |

## Arquitectura y entrenamiento

El texto se normaliza con NeMo (para inglés, mandarín, japonés, coreano, alemán, español, francés, italiano y portugués; el resto de idiomas pasa tal cual) y se codifica con un tokenizador SuperBPE de 8.192 entradas. El modelo de lenguaje genera de forma autorregresiva marcos dual-codec de 15 Hz, compuestos por 10 códebooks de 4.096 entradas cada uno: un códebook semántico destilado del profesor Wav2Vec2-BERT y nueve códebooks acústicos. La generación está condicionada por el texto, un prompt de hablante y tres controles acústicos agrupados en cubos.

El backbone es un MoE híbrido que combina capas GDN (gated delta network) con atención, y predice los diez códebooks del siguiente marco bajo un patrón de retardo. Un cabezal iSTFT causal multi-resolución renderiza los marcos a audio de 44,1 kHz a medida que se producen, lo que habilita la reproducción en streaming. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz natural a 44,1 kHz con generación en streaming.
- Clonación de voz a partir de una muestra de audio de referencia, sin necesidad de transcripción.
- Diseño de personajes vocales mediante el ajuste de edad, acento y textura vocal.
- Control de emoción, ritmo y entrega a nivel de palabra individual.
- Soporte multilingüe para 43 idiomas, con normalización de texto NeMo para nueve de ellos.
- 27 voces por defecto agrupadas por idioma.
- Ejecución en tiempo real en teléfonos, portátiles y navegador (WebGPU).
- Servicio mediante API compatible con el endpoint `/v1/audio/speech` de OpenAI a través de SGLang-Omni.
- Runtimes nativos: servidor CUDA, servidor MLX para Apple Silicon, servidor y CLI en C++/ggml (CPU, CUDA, Metal, Vulkan) y build WebGPU.

## Casos de uso

- Asistentes de voz en dispositivos: el modelo se ejecuta en tiempo real en teléfonos y portátiles, por lo que puede integrarse en asistentes locales sin enviar audio a la nube, reduciendo latencia y preservando la privacidad.
- Videojuegos y narrativa interactiva: el control de emoción, ritmo y entrega a nivel de palabra permite generar diálogos dinámicos para personajes, ajustando la interpretación según el contexto de la escena.
- Audiolibros y narración: la clonación de voz y el diseño de personajes permiten crear narradores consistentes y voces diferenciadas para cada personaje a partir de muestras cortas.
- Atención al cliente automatizada: mediante el endpoint compatible con OpenAI de SGLang-Omni, se puede desplegar un servicio de TTS en GPUs NVIDIA con streaming y clonación de voz para respuestas habladas en múltiples idiomas.
- Accesibilidad: conversión de texto a voz de alta calidad para lectores de pantalla y aplicaciones de accesibilidad, con soporte para 43 idiomas y ejecución local en hardware de consumo.
- Localización de contenido audiovisual: generación de pistas de voz en distintos idiomas manteniendo el timbre del hablante original gracias a la clonación de voz.
- Demos y prototipos en navegador: el build WebGPU permite probar la clonación y síntesis directamente en el navegador sin instalación ni servidor, útil para validar experiencias de voz antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~100 millones de parámetros activos y pesos en GGUF, el modelo está pensado para ejecutarse en hardware de consumo, pero no se detallan cifras de VRAM.
- GPU recomendadas: NVIDIA (servidor CUDA y SGLang-Omni), Apple Silicon (servidor MLX), y cualquier GPU compatible con WebGPU para el build de navegador.
- Cabe en GPU de consumo: sí, según la model card se ejecuta en tiempo real en teléfonos y portátiles; no se especifican modelos concretos.
- Opciones de despliegue: SGLang-Omni (endpoint compatible con OpenAI), servidor CUDA, servidor MLX, servidor y CLI C++/ggml (CPU, CUDA, Metal, Vulkan), build WebGPU, Zyphra Cloud.
- Latencia y throughput: se indica ejecución en tiempo real y streaming a 44,1 kHz, pero no se proporcionan cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no es posible evaluar su calidad objetiva frente a alternativas.
- No se detalla el dataset de entrenamiento ni si se aplicaron técnicas de alineación (RLHF/DPO), lo que dificulta evaluar sesgos conocidos.
- La normalización de texto NeMo solo cubre nueve idiomas; el resto pasa tal cual, lo que puede afectar a la pronunciación en idiomas no normalizados.
- Riesgo de alucinación no aplicable en el sentido habitual de generación de texto, pero la clonación de voz puede reproducir características no deseadas de la muestra de referencia.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; aunque la licencia es Apache 2.0, es responsabilidad del usuario cumplir la normativa aplicable sobre síntesis de voz.
- No se especifican los niveles de cuantización GGUF disponibles ni sus implicaciones en calidad.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas de texto largas.

## Enlaces

- Hugging Face: https://huggingface.co/longlenai-team/ZONOS3-Mini
- Repositorio GitHub: https://github.com/Zyphra/ZONOS3-Mini
- Paper arXiv: https://arxiv.org/abs/2611.16525
- Blog de Zyphra: https://www.zyphra.com/our-work/zonos3-mini
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- SGLang-Omni: https://github.com/sgl-project/sglang-omni
- Guía de instalación de SGLang-Omni: https://github.com/sgl-project/sglang-omni/blob/main/docs/get_started/installation.md
- Cookbook de ZONOS3: https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/zonos3.md
- Zonos Voice Studio: https://zyphra.com/zonos3-mini/localplayground#cast
- Zonos Voice Studio Lite: https://zyphra.com/zonos3-mini/localplayground/lite
- Discord: https://discord.gg/gTW9JwST8q
- Archivos GGUF: https://huggingface.co/Zyphra/ZONOS3-Mini/tree/main/gguf
- Shards WebGPU: https://huggingface.co/Zyphra/ZONOS3-Mini/tree/main/web
- Voces por defecto: https://huggingface.co/Zyphra/ZONOS3-Mini/blob/main/gguf/voices/README.md
