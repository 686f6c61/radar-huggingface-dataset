# forkjoin-ai/zonos3-mini-knot

## Resumen

ZONOS3-Mini (KNOT) es una conversión de formato del modelo de síntesis de voz ZONOS3-Mini de Zyphra, republicada por forkjoin-ai en el contenedor KNOT. El modelo subyacente es un sistema TTS compacto de aproximadamente 100 millones de parámetros activos, con soporte de 43 idiomas, clonación de voz y diseño de voz. Esta versión concreta no añade ningún ajuste fino: es un empaquetado byte a byte de los tensores GGUF originales en archivos `.knot`.

La relevancia de esta ficha es limitada por su estado operativo: el runtime `distributed-inference` no dispone todavía de pipeline para ZONOS3-Mini (componentes `zonos3`, `mossdual_istft`, `mect_spk` y `zonos3_steer`), por lo que los archivos son hoy artefactos de almacenamiento y distribución. La síntesis se validó con el runtime comunitario `audio.cpp` 0.9.10-preview sobre los GGUF originales, que estas conversiones reproducen de forma exacta.

El repositorio pesa 1,2 GB y contiene cuatro archivos `.knot` (backbone, decoder, encoder de hablante y bundle de steering), un embedding de voz predefinida y artefactos de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone TTS con mezcla de expertos latente (MoE) cuantizado, decoder KEEP-2 MR-iSTFT a 44,1 kHz mono y encoder de hablante MECT-B2 de 192 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | aproximadamente 100 millones (según la model card del autor de la conversión) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 en expertos del backbone, Q8_0 en mezcladores, F16 en el resto; los tensores se conservan byte a byte respecto al GGUF fuente |
| Idiomas soportados | inglés (el modelo base declara 43 idiomas; esta ficha solo declara `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | KNOT v1 (contenedor propio sobre GGUF); GGUF original disponible en el repositorio fuente |

## Arquitectura y entrenamiento

El sistema se compone de cuatro piezas empaquetadas por separado: un backbone TTS `zonos3` con 30 tensores de expertos MoE latente cuantizados en Q4_0 y mezcladores en Q8_0 (663,4 MB), un decoder KEEP-2 MR-iSTFT `mossdual_istft` que sintetiza audio a 44,1 kHz mono (452,3 MB), un encoder de hablante MECT-B2 `mect_spk` de 192 dimensiones (45,5 MB) y un bundle de steering `zonos3_steer` para diseño de voz (211 KB). Se incluye además un embedding de voz predefinida (Savannah, inglés americano femenino) sin modificar respecto al original.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a KNOT no altera los pesos: el empaquetador propietario `pack-zonos3-knot.py` escribe el layout KNOT v1 evitando los fallos de `gguf-to-knot.py`, que no reconoce el tipo ggml 2 (Q4_0) y omitía 30 de los 190 tensores del backbone, además de rellenar una configuración de lenguaje incorrecta (`head_dim` 64 en lugar de 32, `vocab_size` 40980). No se incluyen el decoder completo `zac.gguf`, `zac-encoder.gguf`, `ssl-teacher.gguf` (ruta de clonación por referencia cruda), `backbone-ptq-edit.gguf`, los bundles de edición ni la exportación web para navegador.

## Capacidades

- Síntesis de voz (text-to-speech) a 44,1 kHz mono en inglés.
- Clonación de voz mediante el encoder de hablante MECT-B2 de 192 dimensiones.
- Diseño de voz (voice design) mediante el bundle de steering `zonos3_steer`.
- Voz predefinida incluida (Savannah, inglés americano femenino) y generación sin voz asignada.
- Reproducción exacta de los GGUF fuente: paridad de tensores 190/190 en backbone, 238/238 en decoder, 913/913 en encoder de hablante y 65/65 en steering, con todos los metadatos KV de GGUF conservados.
- No dispone de tool calling, razonamiento multi-paso, visión ni otras capacidades de lenguaje, al tratarse de un modelo TTS.

## Casos de uso

- Síntesis de voz en el borde (edge deployment): el modelo está pensado para ejecutarse en hardware local con un consumo de VRAM reducido; su tamaño de unos 100 millones de parámetros activos permite integrarlo en dispositivos con GPU discreta o integrada.
- Generación de locuciones para audiolibros y contenido educativo: el decoder a 44,1 kHz mono y la posibilidad de fijar una voz predefinida o un embedding propio permiten producir narraciones consistentes entre capítulos.
- Atención al cliente con voz personalizada: el encoder de hablante MECT-B2 permite clonar la voz corporativa a partir de una referencia y usarla en respuestas pregrabadas o dinámicas.
- Diseño de voces para videojuegos y prototipado: el bundle de steering `zonos3_steer` permite variar características de la voz sin entrenar un modelo nuevo.
- Integración en pipelines de accesibilidad: conversión de texto a audio en aplicaciones de lectura de pantalla o avisos por voz, con latencia por debajo del tiempo real en GPUs de gama alta (entre 1,2x y 9,3x en RTX 5090, con una ejecución en frío a 0,5x).
- Distribución de modelos para runtimes distribuidos: mientras `distributed-inference` no implemente el pipeline de ZONOS3-Mini, los `.knot` sirven como artefactos de almacenamiento íntegros con recibos de verificación (`.receipt.json`, `.qspec.json`) para auditar la integridad de la conversión.
- Evaluación y reproducción de resultados: los archivos permiten reproducir exactamente las salidas del 31 de diciembre de 2026 con `audio.cpp` 0.9.10-preview en CUDA, semilla 7 y tres frases fijas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de verificación disponibles son:

| Prueba | Resultado |
|---|---|
| Paridad de tensores (backbone) | 190/190 byte a byte |
| Paridad de tensores (decoder) | 238/238 byte a byte |
| Paridad de tensores (encoder de hablante) | 913/913 byte a byte |
| Paridad de tensores (steering) | 65/65 byte a byte |
| TinyASR round trip, WER normalizado | 0/71 (0 %) con voz y sin voz |
| TinyASR round trip, WER bruto | 2/72 (diferencia «seventy two» frente a «72») |
| Velocidad en RTX 5090 | 17 de 18 ejecuciones más rápidas que tiempo real, de 1,2x a 9,3x; una ejecución en frío a 0,5x |
| Velocidad medida el 31 de diciembre de 2026 | 7,3x a 11,4x |
| VRAM añadida por CUDA | aproximadamente 1,7 GiB |

## Requisitos de hardware

- VRAM estimada: no se especifica un mínimo, pero el repositorio ocupa 1,2 GB en disco y CUDA añadió aproximadamente 1,7 GiB de VRAM en las pruebas del autor.
- GPU recomendadas: RTX 5090 fue la GPU de validación (17 de 18 ejecuciones por encima del tiempo real, entre 1,2x y 9,3x). Por tamaño, cabe en GPU de consumo como RTX 4090, RTX 3090 o inferiores con al menos 2-3 GB de VRAM disponibles, aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2-3 GB de VRAM libre, dado el tamaño de los archivos y el consumo medido en RTX 5090; no hay datos concretos para tarjetas de gama media o baja.
- Opciones de despliegue: hoy, solo los GGUF originales con `audio.cpp` 0.9.10-preview (familia `zonos3`) o la build WebGPU oficial de Zyphra en el navegador. Los `.knot` no son ejecutables en `distributed-inference` porque el pipeline `zonos3` no existe todavía.
- Latencia y throughput: en RTX 5090, entre 1,2x y 9,3x tiempo real con tres servidores compartiendo la GPU; en una medición anterior con menos carga, entre 7,3x y 11,4x. No hay datos de latencia absoluta en milisegundos.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en el mismo rango de tamaño o tarea dentro de la información suministrada.

## Limitaciones y advertencias

- No es ejecutable hoy: `distributed-inference` carece de pipeline para `zonos3`, `mossdual_istft`, `mect_spk` y `zonos3_steer`, por lo que los `.knot` son artefactos de almacenamiento y distribución.
- No es un ajuste fino ni una mejora: la conversión conserva los tensores byte a byte; no incorpora datos nuevos ni correcciones sobre el modelo original.
- El repositorio solo declara inglés como idioma, aunque el modelo base anuncie 43 idiomas; no se ha verificado el soporte multilingüe en esta conversión.
- Excluye componentes relevantes del modelo original: el decoder completo `zac.gguf`, `zac-encoder.gguf`, `ssl-teacher.gguf` (ruta de clonación por referencia cruda), `backbone-ptq-edit.gguf`, los bundles de edición y la exportación web para navegador. Quien necesite esos componentes debe descargarlos de Zyphra/ZONOS3-Mini.
- Riesgo de alucinación y calidad fonética: no se han publicado evaluaciones de naturalidad (MOS) ni de errores de pronunciación; solo una prueba de reconocimiento automático con 71 palabras y WER normalizado del 0 %.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base en Zyphra/ZONOS3-Mini y las condiciones de uso de la clonación de voz en la jurisdicción correspondiente.
- Sin datos de contexto, total de parámetros ni composición del entrenamiento: la ficha no permite evaluar sesgos del modelo de forma cuantitativa.
- El rendimiento medido varía notablemente con la carga compartida de la GPU (de 11,4x a 1,2x tiempo real), por lo que las cifras de la model card no deben tomarse como garantía en producción.

## Enlaces

- Hugging Face: https://huggingface.co/forkjoin-ai/zonos3-mini-knot
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Perfil del autor: https://huggingface.co/forkjoin-ai
- Perfil de @buley: https://huggingface.co/buley
- GitHub de forkjoin-ai: https://github.com/forkjoin-ai
- Edgework.ai: https://edgework.ai
