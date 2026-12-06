# knoopx/LuxTTS-GGUF

## Resumen

LuxTTS-GGUF es la conversión al formato GGUF del modelo de síntesis de voz LuxTTS, desarrollado originalmente por YatharthS y portado a GGML/C++ por knoopx bajo el nombre LuxTTS.cpp. Se trata de un modelo de text-to-speech (TTS) con capacidad de clonación de voz que, pese a contar con solo 138,7 millones de parámetros, el autor sitúa a la altura de modelos hasta diez veces más grandes en tareas de clonación. La conversión a GGUF permite ejecutar el modelo en CPU y en GPUs de consumo con un requisito de VRAM inferior a 1 GB.

El modelo genera audio a 48 kHz, una frecuencia de muestreo superior a la habitual en TTS (limitada con frecuencia a 24 kHz), lo que se traduce en mayor claridad y fidelidad espectral. El autor reporta velocidades de hasta 150 veces tiempo real en una sola GPU y por encima de tiempo real en CPU, lo que lo hace apto para despliegues locales sin infraestructura dedicada.

La relevancia actual del proyecto reside en su combinación de licencia Apache-2.0, huella de memoria mínima y portabilidad vía GGML, que lo convierten en una opción práctica para integrar síntesis de voz en aplicaciones de escritorio, asistentes locales o pipelines embebidos sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; conversión GGUF del original YatharthS/LuxTTS) |
| Parametros totales | 138.686.284 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles en la informacion) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos originales en safetensors, 138,7 M de parametros) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original LuxTTS (tipo de red, bloques, mecanismo de atención o componentes de vocoder). Se sabe que es un modelo de text-to-speech de 138,7 millones de parámetros y que genera audio a 48 kHz, pero no se especifican los detalles del decoder acústico ni del vocoder empleado.

Tampoco se han publicado en la información proporcionada datos sobre el corpus de entrenamiento (número de horas de audio, composición, idiomas de origen) ni sobre el uso de técnicas de ajuste como RLHF, DPO o fine-tuning supervisado. La model card únicamente destaca las capacidades resultantes: clonación de voz, salida a 48 kHz y velocidad de inferencia. El repositorio GGUF es una conversión de pesos sin reentrenamiento; el autor del port es knoopx, mientras que el modelo original es de YatharthS.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Clonación de voz: el autor afirma un rendimiento en clonación equiparable a modelos diez veces más grandes.
- Generación de audio a 48 kHz, con mayor ancho de banda que los TTS habituales de 24 kHz.
- Inferencia rápida: hasta 150x tiempo real en GPU única y por encima de tiempo real en CPU.
- Ejecución local con menos de 1 GB de VRAM.
- Portabilidad mediante GGML/C++ a través de LuxTTS.cpp.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Narración local de artículos y documentos: el modelo puede convertir texto en voz dentro de aplicaciones de escritorio sin conexión, gracias a su ejecución en CPU y a la licencia permisiva.
- Asistentes de voz embebidos: con menos de 1 GB de VRAM y velocidad superior a tiempo real en CPU, encaja en dispositivos de gama baja o en entornos sin GPU dedicada.
- Clonación de voz para audiolibros y podcasts: permite generar locuciones con una voz de referencia concreta, útil para productoras que necesitan consistencia de timbre entre episodios.
- Accesibilidad: lectura en voz alta de contenido web o de interfaces para usuarios con discapacidad visual, integrable en navegadores o lectores de pantalla mediante el binding C++ de LuxTTS.cpp.
- Prototipado de videojuegos y aplicaciones interactivas: generación de diálogos de personajes en tiempo real con latencia baja, sin depender de APIs externas.
- Doblaje y localización de contenido en inglés: síntesis de pistas de voz para vídeos o tutoriales, con la ventaja del audio a 48 kHz para mezcla profesional.
- Investigación en TTS: base ligera y de código abierto para experimentar con clonación de voz y cuantización GGUF en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por el autor son cualitativos o de velocidad: hasta 150x tiempo real en una GPU única, velocidad superior a tiempo real en CPU y un consumo de VRAM inferior a 1 GB. No se incluyen métricas objetivas como MOS, SIM (similitud de hablante) ni WER sobre transcripción.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para inferencia, según el autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo está pensado para caber en GPUs de consumo y de gama baja.
- CPU: el autor indica que alcanza velocidad superior a tiempo real en CPU, por lo que es viable sin GPU.
- Despliegue: mediante LuxTTS.cpp (port GGML/C++), que es el runtime previsto para estos pesos GGUF.
- Latencia y throughput: hasta 150x tiempo real en GPU única; no se especifican cifras absolutas de latencia por petición ni throughput en peticiones concurrentes.
- Almacenamiento: el repositorio ocupa 1,5 GB, aunque la variante cuantizada concreta a usar dependerá del tamaño del archivo GGUF elegido.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia de categoría, los TTS open source habituales (por ejemplo, variantes de XTTS, Piper o Kokoro) difieren en tamaño, frecuencia de muestreo y licencia, pero no se han aportado cifras verificables en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuxTTS-GGUF | 138,7 M | no disponible | sin benchmarks publicados | Apache-2.0 | GGUF, Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- No hay benchmarks objetivos publicados (MOS, SIM, WER), por lo que las afirmaciones de calidad del autor no están verificadas de forma independiente.
- La clonación de voz plantea riesgos de suplantación de identidad y uso fraudulento; conviene aplicar controles de consentimiento y marcas de agua en producción.
- Riesgo de alucinación acústica: pronunciación incorrecta de nombres propios, siglas o texto fuera del dominio de entrenamiento.
- No se detallan los datos de entrenamiento, lo que impide evaluar sesgos de acento, género o registro.
- La información sobre cuantizaciones GGUF disponibles y sus tamaños exactos no está en la información proporcionada.
- Aunque la licencia Apache-2.0 permite uso comercial, deben respetarse las condiciones de los pesos originales de YatharthS/LuxTTS.
- El modelo tiene 0 likes y 99 descargas en el momento de la consulta, lo que sugiere una adopción todavía limitada y poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/knoopx/LuxTTS-GGUF
- Modelo base: https://huggingface.co/YatharthS/LuxTTS
- Port GGML/C++: https://github.com/knoopx/LuxTTS.cpp
- Repositorio original: https://github.com/ysharma3501/LuxTTS
