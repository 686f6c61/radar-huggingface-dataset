# alkove-ai/alkove-lex-1-preview

## Resumen

alkove-lex-1-preview es un modelo de conversión grafema-fonema (G2P) desarrollado por alkove-ai (Eddy Bordi) que genera las pronunciaciones más probables de una palabra escrita, junto con sus probabilidades, en el conjunto de 58 fonemas del modelo alkove-spot-1-preview. Cubre siete lenguas romances y germánicas: francés, inglés, español, portugués, italiano, catalán y rumano, incluyendo nombres propios y palabras inventadas. Forma parte de Alkove, un SDK de voz que se ejecuta íntegramente en el dispositivo (navegador, móvil o escritorio) sin enviar datos a ningún servidor.

El modelo es deliberadamente compacto: pesa 1,8 MB con pesos en int8 y se ejecuta en un único hilo, nativamente o compilado a WebAssembly. Su función es alimentar alkove-spot para la definición de palabras de activación personalizadas y comandos de voz, aunque también sirve para cualquier consulta de pronunciación local. La arquitectura es un encoder-decoder con atención sobre la palabra (hasta 33 caracteres Unicode) y búsqueda por haces de 3 candidatos sobre las probabilidades del siguiente fonema.

Esta versión preview queda mantenida para compatibilidad con Alkove 0.5 y anteriores, que la descargan en una revisión fija; el autor la ha sustituido por alkove-lex-1 a partir de Alkove 0.6. No es un modelo de propósito general: no genera texto libre ni razona, sino que resuelve una tarea acotada de fonetización con latencia de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atención sobre la palabra y búsqueda por haces (beam search) de 3 candidatos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Palabra de hasta 33 caracteres Unicode; hasta 39 posiciones de decodificación |
| Tipos de cuantizacion | int8 (pesos del modelo) |
| Idiomas soportados | fr, en, es, pt, it, ca, ro |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio del motor Alkove, documentado), con manifiesto JSON y `phonemes.json` |

## Arquitectura y entrenamiento

El modelo se organiza en dos planes que comparten los mismos pesos: un plan `encoder` que lee la palabra una sola vez (entrada `word` como float32 `[1, 33]` con puntos de código Unicode tras NFC, minúsculas y sustitución de `’` por `'`, más un índice de idioma `lang`) y produce las claves y valores de atención cruzada (`cross`, float32 `[3, 34, 256]`) junto con una máscara de padding (`pad`, `[34]`). El plan `decoder` se invoca una vez por posición y devuelve las log-probabilidades del siguiente fonema para cada uno de los 3 haces (`logp`, `[3, 61]`), manteniendo entre llamadas el estado de claves y valores de cada haz. El vocabulario de salida tiene 61 índices: 0 para padding, 1-58 para fonemas, 59 para `bos` y 60 para `eos`.

La decodificación se realiza mediante búsqueda por haces: se arranca con un haz `[bos]`, se extiende cada haz con sus mejores fonemas siguientes, se conservan los 3 mejores globales y se propaga el estado mediante el argumento `parent`. Un haz que alcanza `eos` produce una pronunciación finalizada; el proceso termina cuando los 3 mejores están completos o tras 39 posiciones. El SDK de Alkove encapsula este procedimiento.

No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones como decodificación especulativa. La model card solo documenta el benchmark sobre 300 palabras retenidas en las 7 lenguas.

## Capacidades

- Conversión grafema-fonema en 7 idiomas: francés, inglés, español, portugués, italiano, catalán y rumano.
- Devuelve las 3 pronunciaciones más probables con sus probabilidades (log-probabilidades por fonema).
- Maneja nombres propios y palabras inventadas, no solo léxico de diccionario.
- Fonemización conforme al inventario de 58 fonemas de alkove-spot-1-preview.
- Ejecución en el dispositivo: nativa (Rust) o WebAssembly, en un solo hilo, sin llamadas a servidor.
- Integración con el SDK de Alkove en navegador (npm), Python (PyPI), Android y Swift (iOS).
- Entrada acotada a 33 caracteres por palabra; procesa palabra a palabra, no frases completas.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento extendido: es un modelo especializado de fonetización.

## Casos de uso

- Palabras de activación personalizadas: alkove-lex genera la pronunciación fonémica de un nombre o marca definido por el usuario para que alkove-spot lo detecte en el flujo de audio local, sin enviar la palabra a ningún servidor.
- Comandos de voz en el navegador: el SDK en WebAssembly permite fonemizar comandos definidos por el usuario en una aplicación web con latencia de pocos milisegundos por palabra.
- Asistentes de voz en móvil: las integraciones Android y Swift permiten resolver pronunciaciones de nombres de contactos o aplicaciones en el propio dispositivo, preservando la privacidad.
- Sistemas de síntesis de voz (TTS) con léxico personalizado: aunque la model card excluye la fonetización de frases completas, el modelo puede alimentar un léxico de excepciones para nombres propios y marcas en un pipeline TTS que fonemice el resto por otras vías.
- Corrección de pronunciación en herramientas de aprendizaje de idiomas: dado que devuelve varias pronunciaciones con probabilidad, permite mostrar alternativas y ordenarlas por verosimilitud en las 7 lenguas cubiertas.
- Normalización de nombres para búsqueda por voz: convertir nombres de personas, productos o topónimos a fonemas para indexación y coincidencia fonética en aplicaciones de directorio o CRM, ejecutándose en el cliente.
- Verificación de pronunciación en asistentes de accesibilidad: fonemizar etiquetas y textos cortos para lectura por voz en dispositivos con recursos limitados, dado el tamaño de 1,8 MB.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Grapheme-to-phoneme | 300 palabras retenidas, 7 idiomas | Primera pronunciación correcta (%) | 86,0 |

Rendimiento de inferencia declarado:

| Plataforma | Tiempo por palabra | Desglose |
|---|---|---|
| CPU nativa, 1 hilo, Galaxy Z Fold8 (Android 17) | ~2,9 ms | 1,1 ms lectura + 0,19 ms por paso de búsqueda |
| CPU nativa, 1 hilo, Apple M1 Max (macOS) | ~4,1 ms | 1,6 ms lectura + 0,27 ms por paso de búsqueda |

No se han publicado resultados de benchmarks comparativos con otros modelos G2P en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. El tamaño de pesos es de 1,8 MB en int8, por lo que el consumo de memoria es mínimo.
- GPU recomendadas: no se requieren; el motor Alkove está diseñado para ejecución en CPU de un solo hilo.
- Cabe en cualquier GPU de consumo, pero no es el objetivo: funciona en dispositivos móviles, navegadores y equipos de escritorio sin acelerador.
- Opciones de despliegue: motor Alkove (Rust, Apache-2.0) nativo o WebAssembly; SDK de Alkove para navegador (npm), paquete Python (PyPI), Android SDK y Swift package para iOS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje generativo.
- Latencia y throughput: ~2,9 ms por palabra en Galaxy Z Fold8 y ~4,1 ms por palabra en Apple M1 Max, en un solo hilo. El throughput depende del número de palabras a fonemizar y de los pasos de búsqueda (hasta 39 posiciones por palabra).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos G2P comparables (parámetros, contexto, rendimiento o licencia) para establecer una comparativa rigurosa. Se indica, por tanto, "no disponible". Como referencia cualitativa, el modelo se posiciona frente a soluciones G2P basadas en reglas o en redes neuronales más pesadas por su tamaño de 1,8 MB, su ejecución en un solo hilo y su soporte de WebAssembly, pero no se aportan cifras comparativas verificadas.

## Limitaciones y advertencias

- Solo procesa palabras de hasta 33 caracteres; no fonemiza frases completas, lo que la model card declara explícitamente fuera de alcance.
- Cubre únicamente 7 idiomas; cualquier otra lengua queda fuera de alcance.
- El inventario de salida está restringido a los 58 fonemas de alkove-spot-1-preview; no admite otros conjuntos de fonemas.
- Los préstamos y nombres propios siguen las reglas del idioma seleccionado, lo que puede producir pronunciaciones no nativas.
- La precisión declarada es del 86,0 % en la primera pronunciación sobre 300 palabras retenidas y no ha sido verificada de forma independiente (`verified: false`), por lo que debe tratarse como dato del autor.
- No se han publicado análisis de sesgos ni evaluación de robustez ante entradas adversarias.
- Es una versión preview: los pesos y la interfaz pueden cambiar antes de la versión 1; de hecho, ha sido sustituida por alkove-lex-1 y solo se mantiene por compatibilidad con Alkove 0.5 y anteriores.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar el aviso de copyright (Eddy Bordi, 2026) y el fichero NOTICE.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; su uso en producción debe limitarse a la fonetización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-lex-1-preview
- Versión sucesora: https://huggingface.co/alkove-ai/alkove-ai/alkove-lex-1
- Modelo de fonemas de referencia: https://huggingface.co/alkove-ai/alkove-spot-1-preview
- Sitio de Alkove: https://alkove.ai
- Motor Alkove (Rust): https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK para navegador (npm): https://www.npmjs.com/package/alkove
- Paquete Python (PyPI): https://pypi.org/project/alkove/
- SDK Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift (iOS): https://github.com/alkove-ai/alkove/tree/main/ios
