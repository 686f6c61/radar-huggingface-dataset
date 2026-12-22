# Maximilian228/Geode-ACE-Music-V1-Flash

## Resumen

Geode-ACE-Music-V1-Flash es una conversión optimizada para dispositivos móviles del modelo ACE Music v1 Flash, desarrollado originalmente por TimeDomain, Inc. y publicado bajo el identificador ACE-Music/ACE-Music-V1-Flash. Se trata de un sistema completo de generación de música a partir de texto (text-to-music) que produce canciones con letra cantada, diseñado específicamente para ejecutarse íntegramente en un teléfono Android sin enviar datos a la nube.

La arquitectura combina un modelo de lenguaje basado en Qwen3.5-2B-Base con un bucle interno (8 de sus 24 capas se ejecutan dos veces por token), dos codificadores de texto (uno para el caption y otro para la letra), un transformador de difusión de 2.000 millones de parámetros y un decodificador de audio que genera estéreo a 48 kHz. El modelo de lenguaje planifica tempo, tonalidad, métrica, duración y caption, opcionalmente escribe una partitura en notación ABC y genera 25 tokens musicales por segundo.

Esta conversión, realizada por Maximilian228 para la aplicación Geode, cuantiza el modelo de lenguaje y los codificadores de texto a 8 bits (int8 con escalas E4M3 cada 16 valores, seleccionadas mediante GPTQ), mantiene el transformador de difusión en bf16 y el decodificador en fp16, y ofrece dos paquetes: uno universal para cualquier teléfono y otro optimizado para la NPU de Snapdragon 8 Elite o superior. El repositorio ocupa 14,6 GB y soporta 34 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: LM con bucle (Qwen3.5-2B-Base modificado) + 2 codificadores de texto + transformador de difusión + decodificador de audio (EAR_VAE2) |
| Parámetros totales | No disponible (el LM base es de 2B; el transformador de difusión es de 2B; los codificadores de texto son de 0,8B cada uno según la forma de Qwen3.5-0.8B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | LM y codificadores de texto: int8 (códigos int8, escala E4M3 por cada 16 valores, GPTQ); difusión: bf16 (fp16 en el teléfono); decodificador: fp16 |
| Idiomas soportados | 34 idiomas: en, es, pt, ja, fr, ru, ko, de, it, tr, id, pl, th, hi, sv, vi, ar, he, nl, zh, nb, uk, el, tl, fi, hu, cs, hr, da, ca, ro, ms, fa, sr, pa, bn, af, ta |
| Licencia | ace-music-v1-flash-community-license (Copyright © 2026 TimeDomain, Inc.) |
| Formato de pesos | Formatos propios de Geode: `.bin` (dense.bin, loop.bin, dit.bin, dec.bin, lm_npu8.bin, etc.) y `geode.json` como manifiesto |

## Arquitectura y entrenamiento

El sistema se compone de cuatro módulos encadenados. Primero, un modelo de lenguaje derivado de Qwen3.5-2B-Base con una modificación de bucle: de sus 24 capas físicas, las 8 centrales se ejecutan dos veces por cada token, generando 32 capas lógicas sobre el núcleo compartido. Este LM produce un plan (tempo, tonalidad, métrica, duración, caption), opcionalmente una partitura en notación ABC y después 25 tokens musicales por segundo. Segundo, dos codificadores de texto con forma de Qwen3.5-0.8B que procesan el caption y la letra, cuantizados a 8 bits mediante GPTQ con escalas E4M3 cada 16 valores. Tercero, un transformador de difusión de 2.000 millones de parámetros que convierte los tokens musicales en latentes de audio en ventanas de 20 segundos, mantenido en bf16 (fp16 en el teléfono). Cuarto, un decodificador espectral (EAR_VAE2) que transforma 128 canales latentes en espectro complejo y aplica STFT inversa para producir estéreo a 48 kHz en fp16.

La conversión incluye dos paquetes: `ace-music-v1-flash/` para cualquier teléfono y `ace-music-v1-flash-npu/` para la NPU de Snapdragon 8 Elite o superior, con matrices transformadas mediante Hadamard y cuantización GPTQ en int8. La fidelidad de la conversión respecto al fp32 original se mide en: latentes de audio con 1,30 % de diferencia (el bf16 original tiene 1,56 %), forma de onda con 28,5 dB SNR (el bf16 original tiene 23,1 dB), filas de los codificadores de texto a 2,2 % (caption) y 0,4-0,5 % (letra) respecto a fp32. En el paquete NPU, la distribución del siguiente token del LM difiere en KL de 1,4e-4 sobre tokens musicales (1,6e-4 en canciones distintas a las de cuantización). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de música a partir de texto: produce canciones completas con letra cantada, planificando tempo, tonalidad, métrica y duración.
- Generación de partituras opcionales en notación ABC.
- Generación de tokens musicales a 25 tokens por segundo.
- Síntesis de audio estéreo a 48 kHz mediante decodificador espectral.
- Soporte multilingüe en 34 idiomas para caption y letra.
- Ejecución completamente local en dispositivo (on-device), sin conexión a la nube.
- Aceleración por NPU en Snapdragon 8 Elite o superior (paquete específico).
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso; estas capacidades no están disponibles en la información proporcionada.

## Casos de uso

- Creación musical móvil sin conexión: un usuario puede componer una canción completa con letra en su teléfono Android sin enviar datos a servidores externos, gracias a la ejecución local del LM, los codificadores, la difusión y el decodificador en el propio dispositivo.
- Aplicaciones de karaoke o generación de canciones personalizadas: el modelo acepta caption y letra en 34 idiomas, lo que permite generar canciones en el idioma del usuario con temática personalizada directamente en el teléfono.
- Prototipado rápido de ideas musicales: el LM planifica tempo, tonalidad y métrica además de generar la partitura opcional en ABC, lo que facilita iterar sobre arreglos antes de la síntesis final.
- Herramientas educativas de teoría musical: al generar una partitura en notación ABC junto con el audio, el modelo puede usarse para ilustrar conceptos de tempo, tonalidad y métrica en aplicaciones didácticas.
- Producción de bandas sonoras para contenido corto: la generación de canciones de un minuto en aproximadamente 2 min 34 s en Snapdragon 8 Elite (con NPU) permite crear música de fondo para vídeos o redes sociales desde el propio móvil.
- Investigación en generación de audio en dispositivo: el modelo sirve como referencia para estudiar cuantización int8 con GPTQ y escalas E4M3 en pipelines de difusión de audio, con métricas de fidelidad publicadas (1,30 % en latentes, 28,5 dB SNR).
- Integración en aplicaciones Android mediante Geode: los paquetes `.bin` y el manifiesto `geode.json` permiten a desarrolladores integrar el motor de música de Geode (versión 0.10.39 o superior para el paquete NPU) en apps nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de fidelidad de la conversión respecto al fp32 original (diferencias en latentes de audio, SNR de forma de onda y desviación de filas de codificadores de texto), pero no benchmarks comparativos con otros modelos de generación musical.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 14,6 GB en disco y está diseñado para ejecutarse en memoria de teléfono, no en VRAM de GPU de escritorio.
- GPU recomendadas: no aplica; el modelo está optimizado para Snapdragon 8 Elite o superior (con NPU) y para ejecución en CPU/GPU de teléfono Android.
- Cabe en consumer GPU: no se proporciona información sobre ejecución en GPU de escritorio; el formato de pesos es específico de Geode (`.bin` con manifiesto `geode.json`), no GGUF ni safetensors estándar.
- Opciones de despliegue: motor de Geode (versión 0.10.39 o superior para el paquete NPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en un teléfono RedMagic con Snapdragon 8 Elite, una canción de un minuto tardó 2 min 34 s desde el paquete NPU (plan, partitura y tokens musicales: 82 s; codificadores de texto y apertura del sonido: 1,6 s; difusión: 49 s; decodificador: 19 s en una pasada). Desde el paquete universal en el mismo teléfono: aproximadamente 7 minutos. En teléfonos sin NPU de Snapdragon: horas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación de música a partir de texto en dispositivo) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se documenta; al ser un modelo generativo de audio, puede producir letras o estructuras musicales incoherentes respecto al caption.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el soporte multilingüe cubre 34 idiomas, pero no se especifica la calidad por idioma.
- Restricciones de licencia: la licencia ace-music-v1-flash-community-license (Copyright © 2026 TimeDomain, Inc.) restringe el uso según la sección 5 y su Acceptable Use Policy. Ningún otro modelo puede entrenarse con las salidas de estos archivos. Los archivos son un "Model Derivative" (modificados respecto al original) y la licencia Apache 2.0 del LM base (Qwen3.5-2B-Base) se incluye como Exhibit B.
- Caveats para producción: el formato de pesos es propietario de Geode (`.bin` + `geode.json`), lo que limita su portabilidad a otros motores de inferencia. El rendimiento depende críticamente del hardware: horas en teléfonos sin NPU Snapdragon. El paquete NPU requiere Geode 0.10.39 o superior y Snapdragon 8 Elite o más reciente.
- La cuantización int8 introduce desviaciones medibles (1,30 % en latentes, 28,5 dB SNR en forma de onda) que pueden afectar la fidelidad musical en comparación con el modelo original en fp32.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-ACE-Music-V1-Flash
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- ACE Music: https://acemusic.ai
- Geode: https://geode.tifu.xyz
