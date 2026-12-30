# ggufvault/Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF es una cuantización GGUF del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base desarrollado por Qwen (Alibaba), publicada por el usuario ggufvault con la herramienta llama.cpp. El modelo original es un sistema de texto a voz (TTS) con soporte de clonación de voz en ocho idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso y portugués), y esta versión empaqueta sus pesos en formato GGUF con cuantizaciones no lineales IQ para su despliegue local.

La ficha declara la arquitectura como `Qwen3TTSForConditionalGeneration` (`qwen3_tts`) y un tamaño de 915M parámetros según la model card, aunque los metadatos del Hub informan de 602.341.376 parámetros en los pesos completos. El repositorio ocupa 1,3 GB y contiene ficheros de entre 0,40 GB y 0,44 GB por cuantización. La etiqueta de pipeline del Hub es `text-generation`, pese a que las etiquetas del repositorio y la model card identifican el modelo como TTS.

Su relevancia radica en ofrecer un modelo de voz de tamaño reducido (sub-1B) que puede ejecutarse en GPU de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con una licencia Apache 2.0 que permite uso comercial. La model card incluye ejemplos de prompt ChatML con llamadas a funciones y configuración de muestreo predeterminada (temperatura 0,9, top_p 1,0, top_k 50, repetition_penalty 1,05), heredada de la plantilla del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parametros totales | 915M según la model card; 602.341.376 según los metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw) e IQ3_M (~3,66 bpw); el autor ofrece cuantizaciones K estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en un repositorio separado |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru y pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan y Open WebUI) |

## Arquitectura y entrenamiento

La model card indica la arquitectura `Qwen3TTSForConditionalGeneration` con identificador interno `qwen3_tts`, un modelo de síntesis de texto a voz según las etiquetas del repositorio (audio, tts, text-to-speech, voice-clone). Se trata de una cuantización, no de un entrenamiento propio: los pesos proceden de Qwen/Qwen3-TTS-12Hz-0.6B-Base y han sido convertidos a GGUF con llama.cpp aplicando cuantizaciones no lineales IQ y protección de tensores de salida/embedding con Q8_0.

La calibración se realizó con el corpus GGUFVault v6 Hybrid (`bartowski_v6`), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla combina chat multiturno, llamadas a herramientas, cadenas de razonamiento matemático y código. No se documenta en la información disponible la composición del dataset de entrenamiento original del modelo base, ni si hubo RLHF o DPO; tampoco se detallan innovaciones técnicas del modelo base como decodificación especulativa o atención lineal. El perfil de cuantización declarado es `sota_protect` con corpus de referencia `bartowski_v6`.

## Capacidades

- Síntesis de voz (text-to-speech) en chino, inglés, japonés, coreano, alemán, francés, ruso y portugués, según las etiquetas de la model card.
- Clonación de voz (`voice-clone`) según las etiquetas del repositorio.
- Formato de prompt ChatML con tokens especiales `<|im_start|>` y `<|im_end|>`, y plantilla de llamada a herramientas (`<tools>`, `<tool_call>`).
- Ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con `endpoints_compatible`, según los tags del Hub.
- No se documentan capacidades de visión, audio de entrada, agentes multi-paso o modo de razonamiento extendido ("thinking") en la información disponible.

## Casos de uso

- Lectura de textos largos en local: el modelo convierte documentos (artículos, manuales, correos) en audio en ocho idiomas sin depender de una API externa, útil en entornos con requisitos de privacidad de datos.
- Atención telefónica o de voz pregrabada: generar avisos y respuestas habladas en múltiples idiomas para sistemas IVR, seleccionando el idioma del texto de entrada.
- Accesibilidad: producir audio a partir de contenido escrito para personas con discapacidad visual, empaquetado junto a una aplicación de escritorio.
- Demos de clonación de voz: experimentar con la capacidad de clonación de voz del modelo base para prototipos de locutores personalizados, sujeto a las consideraciones legales y éticas del uso de voz.
- Integración en pipelines de asistentes conversacionales: combinar la parte de lenguaje de un LLM con este módulo TTS para respuestas habladas en servidores con GPU modesta.
- Generación de audio para contenidos educativos o divulgativos multilingües en infraestructura propia, aprovechando que las cuantizaciones ocupan menos de 0,45 GB y caben en cualquier GPU con 1 GB de RAM/VRAM.

## Benchmarks y rendimiento

La model card copia las figuras de referencia del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base (una imagen de arquitectura), pero no incluye datos numéricos de benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~1,0 GB para cualquiera de las tres cuantizaciones (IQ4_NL, IQ4_XS, IQ3_M), según la tabla de la model card.
- Tamaños de fichero: IQ4_NL 0,44 GB; IQ4_XS 0,43 GB; IQ3_M 0,40 GB.
- Cabe con holgura en GPU de consumo (por ejemplo, RTX 3060, RTX 4060, RTX 4090), así como en ejecución solo CPU.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama, LM Studio, Jan y Open WebUI.
- Línea de comandos de ejemplo del autor: `llama serve -hf ggufvault/Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF:IQ4_XS -ngl 99 -fa auto --temp 0.9 --top-p 1.0 --top-k 50 --repeat-penalty 1.05`.
- Descarga recomendada por el autor: IQ4_XS (0,43 GB), por equilibrio entre precisión, velocidad y memoria.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables (por ejemplo, otras familias TTS de tamaño similar) en la información disponible. Dentro del propio ecosistema, la única comparación documentada es con las cuantizaciones K estándar del mismo modelo, publicadas en ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF:

| Versión | Cuantizaciones | Tamaño aproximado | Notas |
|---|---|---|---|
| Este repositorio (i1-GGUF) | IQ4_NL, IQ4_XS, IQ3_M | 0,40–0,44 GB | Cuantización no lineal con calibración iMatrix y protección de tensores de salida/embedding |
| Repositorio K estándar | Q8_0, Q6_K, Q5_K_M, Q4_K_M | No disponible | Cuantizaciones estáticas K clásicas |

## Limitaciones y advertencias

- La etiqueta de pipeline del Hub es `text-generation` aunque el modelo es TTS; herramientas que dependan del pipeline pueden clasificarlo de forma incorrecta.
- Existe una discrepancia entre el número de parámetros declarado en la model card (915M) y el de los metadatos del Hub (602.341.376); conviene verificarlo antes de dimensionar despliegues.
- La cuantización IQ3_M (~3,66 bpw) puede degradar la calidad de la síntesis respecto a IQ4_XS o IQ4_NL; el autor recomienda IQ4_XS.
- Riesgo de artefactos o errores en la voz generada por la cuantización; no se documentan métricas de calidad tras cuantizar.
- La clonación de voz presenta riesgos legales y éticos (suplantación, consentimiento, derechos de imagen y voz); el uso comercial debe evaluarse caso por caso pese a la licencia Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su documentación deben consultarse para cualquier restricción adicional no reflejada aquí.
- No se documenta longitud de contexto, sesgos conocidos ni comportamiento fuera de los ocho idiomas declarados.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento de estas cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Repositorio de cuantizaciones K estándar: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF/resolve/main/Qwen3-TTS-12Hz-0.6B-Base.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF/resolve/main/Qwen3-TTS-12Hz-0.6B-Base.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-Base-i1-GGUF/resolve/main/Qwen3-TTS-12Hz-0.6B-Base.i1-IQ3_M.gguf
