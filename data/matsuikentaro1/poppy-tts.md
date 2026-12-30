# matsuikentaro1/Poppy-TTS

## Resumen

Poppy-TTS 1.0.1 es un modelo de sintesis de voz (text-to-speech) en ingles publicado por matsuikentaro1, distribuido como un grafo ONNX de 11,35 MB que se ejecuta en CPU mediante ONNX Runtime. Incluye cuatro voces estilo (dos americanas y dos britanicas, masculinas y femeninas) identificadas como `af_heart`, `am_michael`, `bf_emma` y `bm_george`, y genera audio mono a 24 kHz. Junto con el grafo, el paquete incorpora un frontend de pronunciacion en ingles con dos diccionarios, lo que eleva el total a 22,36 MB antes de dependencias de ejecucion.

El modelo es un ajuste fino de Paradee-8M v1.2 (de Sahil Mahendrakar, ~8 millones de parametros), al que se modifico el condicionamiento de voz y partes de la generacion de forma de onda, y cuyas capas de prediccion de timing, tono y energia se entrenaron con objetivos generados por Kokoro-82M. La inferencia no necesita Kokoro. Su relevancia practica es que ofrece una alternativa de sintesis local, con arranque de sesion y primera frase en 619 ms y 47 ms por frase en caliente (un hilo de CPU, Intel Core Ultra 9 275HX), frente a los 92,36 MB y 1.925 ms / 1.412 ms de Kokoro-82M v1.0 cuantizado, con un WER tras ASR de 4,20 % frente a 4,28 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz derivada de Paradee-8M v1.2 (prediccion de timing, tono y energia con generacion de forma de onda); exportada como grafo ONNX |
| Parametros totales | ~8 M (modelo base Paradee-8M v1.2; no se publica el recuento exacto tras el ajuste fino) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TTS); el CLI divide entradas de mas de 510 simbolos foneticos |
| Tipos de cuantizacion | Archivo ONNX INT8 heredado del upstream (8,46 MB) mas 2,89 MB del ajuste fino; no se documentan otros formatos de cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo unico de 11,35 MB); salida de audio WAV PCM de 16 bits a 24 kHz |

## Arquitectura y entrenamiento

Poppy-TTS parte de Paradee-8M v1.2 y sustituye el esquema de condicionamiento de voz por cuatro estilos objetivo; ademas modifica partes del modulo de generacion de forma de onda y entrena las capas que predicen caracteristicas relacionadas con timing, tono y energia. Esas capas se supervisan con objetivos obtenidos de Kokoro-82M (sin que Kokoro intervenga en la inferencia). El grafo espera tres entradas: `input_ids` (int64, 1 × longitud de secuencia, con ID de frontera 0 en ambos extremos), `voice` (int64, un elemento) y `speed` (float32, un elemento, rango 0,5 a 2,0). El vocabulario y el mapa de filas de voz estan en `config.json`; no deben pasarse puntos de codigo Unicode directamente.

Los datos de entrenamiento son voz y texto filtrados de LibriTTS-R y VCTK 0.92. La version 1.0.1 solo actualiza la voz britanica femenina con 240 grabaciones de VCTK y diez proyecciones de voz precalculadas; las otras tres condiciones conservan los valores de 1.0.0. El export publico anade metadatos de procedencia al grafo ONNX (eliminarlos recupera el grafo medido byte a byte). El autor indica que no dispone de un estudio de escucha emparejado frente a Paradee y que los checkpoints de entrenamiento y las listas privadas de desarrollo no se publican.

## Capacidades

- Sintesis de voz en ingles con cuatro estilos de voz: `af_heart` (americana, femenina), `am_michael` (americana, masculina), `bf_emma` (britanica, femenina) y `bm_george` (britanica, masculina). Los IDs describen estilos objetivo, no hablantes individuales.
- Control de velocidad entre 0,5 y 2,0.
- Frontend de pronunciacion en ingles con dos diccionarios derivados de Misaki.
- Salida de audio a 24 kHz mono, escrita como WAV PCM de 16 bits en el ejemplo en Python.
- Procesamiento de texto largo: el CLI divide parrafos y fragmenta entradas de mas de 510 simbolos foneticos.
- Reutilizacion de un motor en memoria para renderizar varios pasajes en Python.
- Ejecucion 100 % local en CPU una vez instalados los archivos; no requiere Kokoro ni servicios externos.
- No dispone de tool calling, razonamiento agente, vision, audio de entrada ni multilingueidad.

## Casos de uso

- Integracion en extensiones de navegador para aprendizaje de ingles: el modelo alimenta la funcion de pronunciacion de LinguaPop!, sintetizando localmente en CPU con 619 ms para la primera frase y 47 ms en frases en caliente, lo que encaja en una interaccion de usuario.
- Lectura en voz alta de textos largos sin conexion: el CLI acepta un archivo UTF-8 y divide parrafos y entradas de mas de 510 simbolos foneticos, permitiendo generar un WAV completo con velocidad ajustable (por ejemplo 0,9) en un portatil sin GPU.
- Retroalimentacion de pronunciacion en herramientas de estudio: el WER tras ASR de 4,20 % sobre 350 textos de FLEURS y las cuatro voces indica una inteligibilidad comparable a Kokoro-82M, suficiente para comparar textos cortos y practicar.
- Servicio de sintesis en dispositivos con recursos limitados: 11,35 MB de grafo ONNX y ejecucion en un hilo de CPU lo hacen adecuado para Raspberry Pi o dispositivos embebidos con ONNX Runtime, sin GPU.
- Educacion y contenidos en el navegador: la presencia de dos acentos (americano y britanico) con voces masculina y femenina permite exponer al estudiante a variantes dialectales distintas del mismo texto.
- Generacion de audio de prueba en automatizacion con Node.js: el frontend de pronunciacion corre en Node 20+ y Python 3.11+, de modo que puede incrustarse en pipelines de scripts que producen WAV bajo demanda.

## Benchmarks y rendimiento

Datos publicados por el autor sobre los 350 textos distintos en ingles de FLEURS, con las cuatro voces. Los tiempos se midieron con la voz masculina americana, un hilo de CPU, en un Intel Core Ultra 9 275HX, excluyendo procesamiento de texto, arranque de proceso, sobrecarga del navegador y reproduccion.

| Metrica | Poppy 1.0.1 | Kokoro-82M v1.0 cuantizado |
|---|---:|---:|
| Grafo ONNX solo | 11,35 MB | 92,36 MB |
| WER tras ASR (menor es mejor) | 4,20 % | 4,28 % |
| UTMOS22 estimado (mayor es mejor) | 4,24 | 4,33 |
| Creacion de sesion y primera frase corta | 619 ms | 1.925 ms |
| Frase corta en caliente | 47 ms | 1.412 ms |

El intervalo de confianza del 95 % emparejado para la diferencia de WER cruza cero (-0,273 a +0,100 puntos porcentuales). Kokoro obtiene una puntuacion UTMOS22 superior en el subconjunto fijo de 100 textos. Son mediciones automatizadas sobre material familiar y sin estudio de escucha humana.

## Requisitos de hardware

- Inferencia en CPU: es el modo de ejecucion documentado; no se reporta requisito de VRAM.
- Tiempos de referencia con un hilo de CPU en Intel Core Ultra 9 275HX: 619 ms hasta la primera frase corta (incluida creacion de sesion) y 47 ms por frase corta en caliente.
- Huella en disco: 11,35 MB de grafo ONNX y 22,36 MB con los dos diccionarios del frontend, antes de dependencias.
- GPU: no se documenta uso de GPU; al ser un grafo ONNX de ~8 M de parametros, la ejecucion en CPU es el escenario previsto.
- Opciones de despliegue: ONNX Runtime con Python 3.11+ y Node.js 20+ para el frontend de pronunciacion; scripts `poppy.py` y `verify.py` incluidos en el repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento adicional: no se publica throughput agregado ni latencia para textos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Licencia | Idiomas | WER tras ASR | UTMOS22 | Primera frase / en caliente |
|---|---|---|---|---|---|---|---|
| Poppy-TTS 1.0.1 | ~8 M (base Paradee-8M v1.2) | ONNX, 11,35 MB | Apache 2.0 | Ingles | 4,20 % | 4,24 | 619 ms / 47 ms |
| Kokoro-82M v1.0 (cuantizado) | 82 M | ONNX, 92,36 MB | Apache 2.0 (segun el material de referencia) | Ingles (uso comparado en el benchmark) | 4,28 % | 4,33 | 1.925 ms / 1.412 ms |
| Paradee-8M v1.2 | ~8 M | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor declara que no existe un estudio de escucha emparejado frente a Paradee; los datos de Paradee-8M v1.2 y de Kokoro-82M en otros parametros (numero de voces, contexto, cuantizaciones adicionales) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no hay soporte de otros idiomas.
- Nombres propios, abreviaturas, palabras poco frecuentes y grafias ambiguas pueden pronunciarse mal.
- La voz puede sonar sintetica o ruidosa, especialmente en vocales sostenidas; el acento y la calidad de voz varian.
- Textos muy largos pueden presentar uniones audibles entre fragmentos.
- El generador de forma de onda es estocastico, por lo que salidas repetidas del mismo texto pueden diferir.
- El autor recomienda revisar el audio antes de usarlo para ensenanza de pronunciacion.
- No hay estudio de escucha humana ni estudio emparejado frente a Paradee; las metricas son automaticas y sobre material familiar.
- Los IDs de voz describen estilos objetivo, no hablantes individuales.
- Licencia Apache 2.0, pero las redistribuciones deben conservar el archivo NOTICE y la licencia y marcar claramente los cambios; los diccionarios derivan de Misaki (Apache 2.0) y los corpus de entrenamiento se acreditan bajo CC BY 4.0. Las grabaciones originales de entrenamiento y los archivos de voz de Kokoro no se incluyen.
- No debe pasarse Unicode directamente al grafo: es obligatorio usar el vocabulario y el mapa de filas de `config.json`.
- Los pesos del modelo se exportan con metadatos de procedencia en el grafo ONNX; conviene tenerlo en cuenta al verificar hashes o integrar el archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matsuikentaro1/Poppy-TTS
- Codigo y demo de navegador: https://github.com/matsuikentaro1/Poppy-TTS
- Metodos de benchmark y mediciones por frase: https://github.com/matsuikentaro1/Poppy-TTS/tree/main/benchmark
- Modelo base Paradee-8M v1.2: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.2
- Kokoro-82M (objetivos de entrenamiento y referencia del benchmark): https://huggingface.co/hexgrad/Kokoro-82M
- Corpus LibriTTS-R: https://www.openslr.org/141/
- Corpus VCTK 0.92: https://doi.org/10.7488/ds/2645
- Dataset FLEURS (evaluacion): https://huggingface.co/datasets/google/fleurs
- Frontend de pronunciacion Misaki: https://github.com/hexgrad/misaki
