# Maximilian228/Geode-ACE-Music-V1-Flash

## Resumen

Geode-ACE-Music-V1-Flash es una conversión derivada del modelo ACE Music v1 Flash de TimeDomain, Inc., empaquetada por Maximilian228 para el motor de música de la aplicación Geode. Se trata de un sistema de generación de canciones completas (texto, letra y audio) que combina un modelo de lenguaje, dos codificadores de texto, un transformer de difusión y un decodificador de audio, todo ejecutándose localmente en el dispositivo.

El modelo resuelve el problema de generar canciones con letra cantada y melodía a partir de una descripción textual y una letra, sin enviar datos a la nube. La pila usa un modelo de lenguaje basado en Qwen3.5-2B con arquitectura de capas en bucle, un transformer de difusión de 2 B parámetros y un decodificador de audio que produce estéreo a 48 kHz por ventanas de 20 segundos.

Es relevante porque demuestra inferencia local de generación musical en móviles con NPU Snapdragon, con dos paquetes de pesos (uno compatible con cualquier teléfono en 8 bits y otro optimizado para NPU), y porque el repo tiene solo unos días (creado el 21 de diciembre de 2026) y no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila multimodal: LM tipo Qwen3.5-2B con capas en bucle (24 capas físicas / 32 lógicas), dos codificadores de texto Qwen3.5-0.8B, transformer de difusión de 2 B parámetros y decodificador de audio EAR_VAE2 (128 canales latentes a espectro complejo + STFT inversa) |
| Parametros totales | No disponible en cifras exactas; el LM deriva de Qwen3.5-2B-Base, el transformer de difusión tiene 2 B parámetros y los codificadores de texto son de forma Qwen3.5-0.8B |
| Parametros activos | No aplica (no es MoE; el LM usa capas en bucle) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pack general: int8 con escala E4M3 cada 16 valores para LM y codificadores de texto (GPTQ), bf16 en el transformer de difusión y fp16 en el decodificador. Pack NPU: int8 vía GPTQ con transformada de Hadamard en el LM, fp16 para difusión y decodificador |
| Idiomas soportados | en, es, pt, ja, fr, ru, ko, de, it, tr, id, pl, th, hi, sv, vi, ar, he, nl, zh, nb, uk, el, tl, fi, hu, cs, hr, da, ca, ro, ms, fa, sr, pa, bn, af, ta (36 idiomas) |
| Licencia | ace-music-v1-flash-community-license (licencia comunitaria de ACE Music v1 Flash, Copyright 2026 TimeDomain, Inc.; uso sujeto a la sección 5 y a la Política de Uso Aceptable) |
| Formato de pesos | Archivos binarios propios de Geode (`.bin`): `dense.bin`, `loop.bin`, `te_prompt/`, `te_lyric/`, `dit.bin`, `dec.bin`; pack NPU con `lm_npu8.bin`, `te_prompt_npu8.bin`, `te_lyric_npu8.bin`, `dit_npu.bin`, `dec_npu.bin`, `edges.bin`; tokenizadores `.bin` y manifiestos `geode.json` |

## Arquitectura y entrenamiento

La pila de generación funciona en cuatro etapas encadenadas. En primer lugar, un modelo de lenguaje derivado de Qwen3.5-2B-Base con una modificación de bucle: las 8 capas centrales de sus 24 capas físicas se ejecutan dos veces por token, ofreciendo 32 capas lógicas sobre el núcleo compartido. El LM escribe un plan de la canción (tempo, tonalidad, métrica, duración y un caption), opcionalmente una partitura en notación ABC, y después 25 tokens de música por segundo. En segundo lugar, dos codificadores de texto de forma Qwen3.5-0.8B procesan el caption y la letra respectivamente. En tercer lugar, un transformer de difusión de 2 B parámetros convierte los tokens de música en latentes de audio por ventanas de 20 segundos. Por último, el decodificador EAR_VAE2 transforma 128 canales latentes en espectro complejo y aplica STFT inversa para obtener estéreo a 48 kHz.

En cuanto al entrenamiento, la model card no documenta el dataset, el número de tokens ni si hubo RLHF o DPO. La información de cuantización indica que los codificadores de texto del pack general fueron cuantizados a 8 bits mediante GPTQ, y el LM del pack NPU mediante GPTQ con transformada de Hadamard. Las métricas de fidelidad frente a la versión fp32 original son: los latentes de audio difieren un 1,30 % (la versión bf16 de referencia, 1,56 %); la forma de onda alcanza 28,5 dB de SNR (la referencia bf16, 23,1 dB); las filas de los codificadores de texto a 8 bits difieren un 2,2 % (caption) y un 0,4-0,5 % (letra), lo que mueve el audio un 1,5 % y un 0,9 % en las dos canciones medidas. En el pack NPU, la distribución del siguiente token del LM presenta una divergencia KL de 1,4e-4 en tokens de música (1,6e-4 en canciones no usadas en la cuantización).

## Capacidades

- Generación de música completa a partir de texto: produce canciones con letra cantada, melodía y acompañamiento, con planificación previa de tempo, tonalidad, métrica y duración.
- Síntesis de audio estéreo a 48 kHz a través del decodificador EAR_VAE2.
- Generación de partituras opcionales en notación ABC.
- Generación de 25 tokens de música por segundo condicionada por caption y letra.
- Soporte multilingüe en 36 idiomas para el texto de entrada (en, es, pt, ja, fr, ru, ko, de, it, tr, id, pl, th, hi, sv, vi, ar, he, nl, zh, nb, uk, el, tl, fi, hu, cs, hr, da, ca, ro, ms, fa, sr, pa, bn, af, ta).
- Ejecución local en el dispositivo (on-device) con aceleración opcional por NPU Snapdragon, sin salida de datos a la nube.
- Trabajo en ventanas de 20 segundos para la difusión, lo que permite canciones de duración superior a la ventana.
- No se documentan capacidades de tool calling, agentes ni modo thinking.

## Casos de uso

- Composición musical en el móvil sin conexión: un usuario escribe un caption y una letra y obtiene una canción completa en su teléfono, con todo el proceso ejecutándose en el procesador, la GPU o la NPU sin enviar datos a servidores.
- Aplicaciones de creación musical como Geode: el modelo se integra en el estudio de música de Geode para generar canciones con palabras escritas y cantadas por el motor propio de la aplicación en el dispositivo.
- Prototipado de maquetas de canciones en entornos móviles: la combinación de plan (tempo, tonalidad, métrica), partitura ABC opcional y letra permite iterar rápidamente sobre ideas musicales antes de llevarlas a producción.
- Generación de música de fondo personalizada: el caption controla el estilo y la letra permite crear piezas vocales temáticas para vídeo o contenidos sin depender de servicios en la nube.
- Evaluación de inferencia local en NPU Snapdragon: el pack `ace-music-v1-flash-npu/` sirve como caso de estudio de cuantización GPTQ con transformada de Hadamard y despliegue en NPU de Snapdragon 8 Gen 1 o superior.
- Investigación sobre generación musical local: las métricas de fidelidad frente a fp32 (1,30 % de divergencia en latentes, 28,5 dB de SNR) permiten estudiar el impacto real de la cuantización a 8 bits en modelos de audio generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento proporcionados son tiempos de inferencia y métricas de fidelidad de la conversión, no benchmarks de calidad:

| Metrica | Valor |
|---|---|
| Tiempo para canción de 1 minuto (RedMagic, Snapdragon 8 Elite, pack NPU) | 2 min 34 s totales: 82 s (plan, partitura y tokens de música), 1,6 s (codificadores de texto y apertura del sonido), 49 s (difusión), 19 s (decodificador) |
| Tiempo para canción de 1 minuto con pack universal en el mismo dispositivo | Aproximadamente 7 minutos |
| Tiempo en teléfonos sin NPU Snapdragon | Horas |
| Divergencia de latentes de audio frente a fp32 | 1,30 % (referencia bf16: 1,56 %) |
| SNR de la forma de onda frente a fp32 | 28,5 dB (referencia bf16: 23,1 dB) |
| Divergencia de filas de codificadores de texto a 8 bits | 2,2 % (caption), 0,4-0,5 % (letra) |
| Impacto en el audio de la cuantización de codificadores | 1,5 % y 0,9 % en las dos canciones medidas |
| KL del LM en pack NPU (tokens de música) | 1,4e-4 (1,6e-4 en canciones no usadas en la cuantización) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el pack NPU requiere 12 GB de RAM en un dispositivo Snapdragon 8 Gen 1 o superior (desde Geode 0.10.46; antes de esa versión, solo 8 Elite o superior). El repo completo pesa 14,6 GB.
- GPU/dispositivo recomendado: teléfonos con NPU Snapdragon 8 Gen 1 o posterior; en un RedMagic con 8 Elite una canción de un minuto tarda 2 min 34 s con el pack NPU.
- No cabe en GPU de consumidor convencional en el sentido habitual del término: el formato de pesos es binario propio de Geode, no safetensors ni GGUF, y el despliegue está orientado a teléfonos Android con NPU Snapdragon, no a tarjetas gráficas de escritorio.
- Opciones de despliegue: la aplicación Geode. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de despliegue.
- Latencia y throughput estimados: aproximadamente 7 minutos por canción de un minuto en el pack universal sobre el mismo RedMagic; horas en teléfonos sin NPU Snapdragon; desglose por etapas en el pack NPU (82 s lenguaje, 49 s difusión, 19 s decodificador, 1,6 s codificadores de texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-ACE-Music-V1-Flash | LM Qwen3.5-2B modificado (24 capas físicas / 32 lógicas), difusión 2 B, codificadores Qwen3.5-0.8B | No disponible | Tiempo de generación: 2 min 34 s por minuto de canción en NPU 8 Elite; fidelidad 28,5 dB SNR frente a fp32 | ace-music-v1-flash-community-license (con restricciones de uso y prohibición de entrenar otros modelos con sus salidas) | Repo Hugging Face de Maximilian228, 0 descargas, 14,6 GB |
| ACE-Music/ACE-Music-V1-Flash (modelo base) | No disponible en la información proporcionada | No disponible | Referencia fp32 para las comparativas de fidelidad | ace-music-v1-flash-community-license | Repo en Hugging Face de ACE-Music |

No hay datos suficientes en la información proporcionada para comparar con otros modelos de generación musical (por ejemplo, de texto a música locales o en la nube).

## Limitaciones y advertencias

- Licencia restrictiva: el uso está sujeto a la sección 5 de la ACE Music v1 Flash Community License Agreement y a su Política de Uso Aceptable; la licencia indica explícitamente que ningún otro modelo puede ser entrenado con las salidas de estos archivos.
- Formato propietario: los pesos son archivos binarios específicos de Geode, no safetensors ni GGUF, por lo que no son directamente utilizables con herramientas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Dependencia de hardware: la aceleración por NPU requiere Snapdragon 8 Gen 1 o posterior y 12 GB de RAM; en teléfonos sin NPU Snapdragon el tiempo de generación pasa de minutos a horas.
- Fidelidad degradada respecto a fp32: los latentes de audio difieren un 1,30 % y la cuantización de codificadores de texto introduce hasta un 2,2 % de divergencia en las filas, con un impacto de hasta un 1,5 % en el audio medido.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de contexto o idioma más allá de la lista de 36 idiomas soportados.
- Riesgo de alucinación no evaluado: no hay benchmarks de calidad musical ni de fidelidad letra-melodía publicados.
- Versión mínima de la aplicación: el pack NPU requiere Geode 0.10.39 o posterior (y el uso de NPU en Snapdragon 8 Gen 1 exige Geode 0.10.46 o posterior).
- Repo con mínima tracción: 0 descargas y 0 likes en el momento de la consulta, creado el 21 de diciembre de 2026, lo que implica poca validación comunitaria.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/Maximilian228/Geode-ACE-Music-V1-Flash
- Modelo base en Hugging Face: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Sitio de Geode: https://geode.tifu.xyz
- Licencia: archivo `LICENSE` en el propio repo
- Aviso legal: archivo `NOTICE` en el propio repo
- Licencia Apache 2.0 del LM base (Qwen3.5-2B-Base): archivo `LICENSE-APACHE-2.0.txt` en el propio repo
