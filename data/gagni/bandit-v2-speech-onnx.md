# gagni/bandit-v2-speech-onnx

## Resumen

`gagni/bandit-v2-speech-onnx` es una exportación a ONNX de la cabeza de separación de voz (dialogo) del modelo Bandit v2, un sistema de separación de fuentes de audio cinematográfico que descompone una banda sonora en dialogo, musica y efectos a 48 kHz. El modelo original fue desarrollado por Karn N. Watcharasupat, Chih-Wei Wu e Iroro Orife, y esta copia concreta es un espejo byte a byte del archivo `bandit_v2_speech.onnx` publicado por el estudio Rostrum, pensado para descargas reproducibles mediante verificacion SHA-256.

El archivo contiene unicamente la cabeza de mascara de voz: el band split de 64 bandas musicales, 16 capas de GRU bidireccionales y la cabeza de mascara de dialogo. Las cabezas de musica y efectos se han omitido, reduciendo el peso de 252 MB en punto flotante a unos 80,8 MB. La entrada es el espectrograma de un canal (tramas x 1025 bins x parte real/imaginaria) y la salida es el espectrograma de voz enmascarado; el par STFT queda fuera del grafo porque ONNX no incluye STFT inversa.

Es relevante porque ofrece una alternativa ligera y desplegable en entornos sin PyTorch para aislar dialogos en mezclas de audio, con una licencia CC BY-SA 4.0 que permite uso comercial y derivados siempre que se mantenga la misma licencia y la atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de separacion de fuentes con band split de 64 bandas y 16 capas de GRU bidireccionales (cabeza de mascara de voz) |
| Parametros totales | No disponible (peso del archivo ONNX: 80.780.627 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa tramas de espectrograma con batch y longitud arbitrarios) |
| Tipos de cuantizacion | No disponible (exportacion en ONNX, precision no especificada en la informacion) |
| Idiomas soportados | No disponible (modelo de audio, no de texto; el dataset original DnR v3 tiene soporte multilingue segun el paper) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

Bandit v2 es un modelo de separacion de fuentes de audio cinematografico. La parte exportada en este repositorio corresponde a la cabeza de voz del checkpoint "multi" original. El grafo incluye un band split de 64 bandas musicales, 16 capas de GRU bidireccionales y la cabeza que produce la mascara de dialogo. Los tensores complejos se representan como pares real/imaginario. La entrada es el espectrograma de un canal con forma tramas x 1025 bins x 2 (real/imaginario) y la salida es el espectrograma de voz enmascarado; la STFT directa e inversa se gestionan fuera del grafo ONNX.

El modelo original se entreno sobre DnR v3 (Divide and Remaster v3), un dataset de separacion de audio cinematografico con soporte multilingue, construido a partir de fuentes que permiten uso comercial y derivados. La exportacion a ONNX fue realizada por Rostrum y verificada contra el handler de inferencia en PyTorch del repositorio original: la diferencia maxima por muestra es de 7,7e-6 y se obtiene el mismo SDR de 20,2 dB sobre el material de prueba de Rostrum. No se dispone de informacion sobre el numero de tokens, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de audio de este tipo).

## Capacidades

- Separacion de dialogo (voz) a partir de una mezcla de audio que contiene dialogo, musica y efectos.
- Procesamiento de audio a 48 kHz en un solo canal por pasada.
- Acepta batch y longitud de tramas arbitrarios en el grafo ONNX.
- Salida como espectrograma de voz enmascarado (el STFT inverso debe aplicarse externamente).
- Uso exclusivamente analitico: no genera voz, musica ni sonido nuevo.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de texto o vision.
- Capacidad multilingue del dataset original segun el paper, aunque no se detalla en la informacion disponible.

## Casos de uso

- Aislamiento de dialogo en postproduccion de cine y series: el modelo extrae la voz limpia de una mezcla con musica y efectos a 48 kHz, adecuado para doblaje, subtitulado o reedicion de escenas donde se necesita solo el dialogo.
- Limpieza de audio para transcripcion automatica: al separar la voz del fondo musical se mejora la relacion senal-ruido antes de pasar el audio a un sistema ASR, reduciendo errores en entornos con musica de fondo.
- Analisis forense o peritaje de grabaciones: permite inspeccionar la pista de voz de una mezcla sin alterar el contenido, ya que el modelo solo enmascara y no sintetiza.
- Herramientas de accesibilidad: extraccion de dialogos para generar subtitulos o audiodescripciones a partir de bandas sonoras donde la voz esta mezclada con efectos.
- Integracion en aplicaciones de escritorio o moviles sin PyTorch: al ser un ONNX de 80,8 MB con opset 17, se puede desplegar con ONNX Runtime en entornos ligeros donde no es viable cargar el checkpoint completo de 252 MB.
- Procesamiento por lotes en pipelines de medios: el grafo admite batch y longitud arbitrarios, lo que facilita el procesado de multiples clips en un servidor de postproduccion.
- Investigacion en separacion de fuentes: sirve como referencia reproducible (con SHA-256 fijado) para comparar resultados de SDR frente a otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica mencionada es un SDR de 20,2 dB sobre el material de prueba de Rostrum, con una diferencia maxima de 7,7e-6 respecto al handler de PyTorch original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo ONNX ocupa 80,8 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 4090, RTX 3060, A100, H100); no se especifican requisitos minimos.
- Cabe en GPU consumer: si, dado el tamano reducido del grafo (80,8 MB).
- Opciones de despliegue: ONNX Runtime (libreria declarada: onnx), con opset 17; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de separacion de fuentes de audio (por ejemplo, Demucs, Open-Unmix o el propio Bandit v2 completo). La unica comparacion interna es frente al checkpoint original de Bandit v2 (252 MB en fp32, con cabezas de dialogo, musica y efectos), del que esta exportacion conserva solo la cabeza de voz en 80,8 MB.

## Limitaciones y advertencias

- Solo incluye la cabeza de voz; no separa musica ni efectos, por lo que no sirve para separacion completa en tres pistas.
- Requiere implementar externamente la STFT directa e inversa, ya que el grafo ONNX no las incluye.
- Uso analitico unicamente: no debe emplearse para generar voz, musica ni sonido nuevo.
- Licencia CC BY-SA 4.0: permite uso comercial y obras derivadas, pero obliga a mantener la misma licencia y a atribuir a los autores originales (Karn N. Watcharasupat, Chih-Wei Wu, Iroro Orife) y a Rostrum por la exportacion.
- Los autores solicitan, sin que sea una condicion de la licencia, que los usuarios comerciales consideren contribuciones voluntarias a organizaciones sin animo de lucro relacionadas con la musica.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir artefactos o residuos musicales en la mascara de voz si la mezcla es atipica.
- No se dispone de informacion sobre sesgos, limitaciones de idioma ni comportamiento en condiciones de audio fuera de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/gagni/bandit-v2-speech-onnx
- Modelo base en Hugging Face: https://huggingface.co/rostrumstudios/bandit-v2
- Codigo (Apache-2.0): https://github.com/kwatcharasupat/bandit-v2
- Pesos originales (Zenodo): https://zenodo.org/records/12701995
- Paper (arXiv): https://arxiv.org/abs/2407.07275
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
