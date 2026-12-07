# Daniel178452/whisper-large-v3-turbo-gguf

## Resumen

Whisper Large v3 Turbo en formato GGUF es una conversión del modelo de reconocimiento automático del habla (ASR) de OpenAI, empaquetado para su ejecución mediante transcribe.cpp. El modelo original fue entrenado por OpenAI y convertido a GGUF por handy-computer; este repositorio de Daniel178452 es una copia fiel (mismo SHA-256) pensada para que la aplicación de dictado por voz surr pueda seguir distribuyendo el modelo si el origen original deja de estar disponible. Es, por tanto, un artefacto de distribución más que un modelo nuevo.

La arquitectura es la de Whisper Large v3 Turbo: un transformer encoder-decoder con el encoder intacto y el decodificador reducido de 32 a 4 capas, lo que rebaja el total de parámetros a 808.904.208 (frente a los 1.550 millones del Large v3 completo). El resultado es un modelo que conserva casi toda la calidad del Large v3 con una latencia mucho menor, lo que lo hace apto para dictado en tiempo real y transcripción local sin conexión.

Su relevancia actual radica en tres factores: soporte de 100 idiomas, licencia MIT que permite uso comercial sin restricciones, y un tamaño (886 MB en Q8_0, 620 MB en Q5_K_M) que cabe en cualquier equipo doméstico. El autor reporta un WER del 13,51% en portugués de Brasil, muy cerca del 13,00% del Large v3 completo, y 341 ms para transcribir 10 segundos de audio en una RTX 3060.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo) |
| Parámetros totales | 808.904.208 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, según arquitectura Whisper) |
| Tipos de cuantización | Q8_0 (886 MB), Q5_K_M (620 MB) |
| Idiomas soportados | 100 idiomas, incluyendo es, en, pt, zh, de, ru, ko, fr, ja, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su, yue |
| Licencia | MIT |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

Whisper Large v3 Turbo mantiene el encoder del Whisper Large v3 y reduce el decodificador de 32 a 4 capas. Esta asimetría es la clave de su eficiencia: el encoder procesa el audio (representaciones mel-espectrograma de 30 segundos) y el decodificador genera los tokens de texto de forma autorregresiva. Al recortar el decodificador, el coste computacional de generación cae drásticamente y el número de parámetros pasa de 1.550 millones a 808,9 millones, sin apenas pérdida de precisión.

El modelo original fue entrenado por OpenAI sobre un corpus masivo de audio y texto multilingüe (los detalles exactos de composición y número de tokens no están disponibles en la información proporcionada). La conversión a GGUF realizada por handy-computer no altera los pesos, solo el formato de serialización, y este repositorio es una copia bit a bit de esa conversión (revisión 5eaf945). No se documentan en la ficha técnicas como decodificación especulativa ni atención lineal; la innovación principal es la reducción del decodificador.

## Capacidades

- Transcripción de voz a texto en 100 idiomas, con detección automática de idioma.
- Reconocimiento robusto en condiciones variables (ruido, acentos, audio telefónico) heredado del entrenamiento de Whisper.
- Generación de subtítulos y transcripciones con marcas de tiempo (formato SRT en la CLI de surr).
- Funcionamiento totalmente offline, sin envío de audio a servicios externos.
- Dictado en tiempo real con pegado automático del texto en la aplicación activa (integración surr).
- Procesamiento por lotes de archivos de audio y vídeo desde línea de comandos.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Dictado por voz en el escritorio: la integración con surr permite mantener pulsada una tecla, hablar y obtener el texto pegado en el cursor, con el audio procesado íntegramente en local. Adecuado por su baja latencia (341 ms por 10 s de audio en RTX 3060) y su tamaño reducido.
- Subtitulado automático de reuniones y clases: la CLI de surr acepta archivos de audio o vídeo y genera SRT con marcas de tiempo, útil para documentar sesiones sin depender de servicios en la nube.
- Transcripción de entrevistas y notas de voz: el soporte de 100 idiomas permite procesar material multilingüe con un solo modelo y sin cambiar de pipeline.
- Cumplimiento y privacidad en sectores regulados: al ejecutarse offline y con licencia MIT, encaja en entornos sanitarios, legales o financieros donde el audio no puede salir del perímetro.
- Accesibilidad: conversión de voz a texto para personas con movilidad reducida o como apoyo a la lectura de contenido audiovisual.
- Archivado y búsqueda de contenido hablado: transcripción masiva de grabaciones para indexarlas y hacerlas buscables, aprovechando el throughput del modelo cuantizado en GPU de gama media.
- Prototipado de asistentes de voz: como componente ASR en pipelines propios, al ser un GGUF ejecutable con transcribe.cpp y con licencia permisiva.

## Benchmarks y rendimiento

| Métrica | Valor | Referencia |
|---|---|---|
| WER en portugués de Brasil (media de 3 conjuntos) | 13,51% | Whisper Large v3 completo: 13,00% |
| Latencia de transcripción (10 s de audio, RTX 3060) | 341 ms | no disponible para comparación |
| Parámetros | 808.904.208 | Large v3: 1.550 millones |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para Q8_0 y 0,7 GB para Q5_K_M, más el overhead de contexto y buffers de audio.
- GPU recomendadas: RTX 3060 (medición reportada de 341 ms por 10 s), RTX 4090, A100 o H100 para despliegues de alto throughput.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM; también puede ejecutarse en CPU, aunque la latencia será mayor (no se proporcionan cifras de CPU).
- Opciones de despliegue: transcribe.cpp (formato nativo) y la aplicación surr. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que estos no soportan el formato GGUF específico de transcribe.cpp.
- Throughput y latencia: 341 ms para 10 s de audio en RTX 3060; el resto de configuraciones no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Whisper Large v3 Turbo GGUF (este) | 808,9 M | 100 | MIT | GGUF (transcribe.cpp) | WER pt-BR 13,51%; 341 ms/10 s en RTX 3060 |
| Whisper Large v3 (original) | 1.550 M | 100 | MIT | safetensors, etc. | WER pt-BR 13,00%; mayor coste computacional |
| Whisper Large v3 Turbo (original OpenAI) | 808,9 M | 100 | MIT | safetensors | Mismo modelo base, sin cuantizar; requiere framework estándar |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible.
- Sesgos: el rendimiento varía notablemente entre idiomas; los idiomas con menos datos de entrenamiento presentan WER mucho mayor. El dato de calidad reportado (13,51%) corresponde solo a portugués de Brasil.
- Limitación de contexto: la arquitectura Whisper procesa audio en ventanas de 30 segundos; audios largos requieren segmentación y pueden perder coherencia en los cortes.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones, pero se recomienda conservar los avisos de copyright de OpenAI y handy-computer incluidos en LICENSE y NOTICE.
- Este repositorio es una copia de un tercero; la responsabilidad de mantenimiento y actualizaciones recae en el autor de la conversión original (handy-computer).
- No apto para tareas de generación de texto, razonamiento o código: es exclusivamente un modelo ASR.
- La compatibilidad está limitada a transcribe.cpp y surr; no se garantiza funcionamiento con otros runners GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/whisper-large-v3-turbo-gguf
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Conversión original GGUF: https://huggingface.co/handy-computer/whisper-large-v3-turbo-gguf
- Proyecto surr: https://github.com/DanielFreitasDev/surr
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
