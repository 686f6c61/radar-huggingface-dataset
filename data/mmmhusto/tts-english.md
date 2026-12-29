# mmmhusto/TTS-English

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) multilingüe desarrollado por el usuario mmmhusto y publicado en Hugging Face bajo el identificador mmmhusto/TTS-English. El modelo convierte texto en audio para ocho idiomas (eslovaco, inglés, checo, polaco, alemán, español, italiano y ruso) y está diseñado para ejecutarse íntegramente en local, sin claves de API ni envío de datos a servidores externos. La versión 6.0, publicada el 28 de diciembre de 2026, añadió los seis idiomas adicionales al eslovaco e inglés que ya existían.

Técnicamente, el sistema combina un modelo acústico de 42 millones de parámetros con un vocodificador de 18 millones, ambos exportados a ONNX. El repositorio declara 41.829.514 parámetros en los metadatos del Hub y ocupa 2,4 GB. La inferencia puede ejecutarse con `onnxruntime` en CPU de servidor o portátil, y también con `onnxruntime-web` en el navegador, lo que permite despliegues offline y en dispositivos sin GPU dedicada.

Su relevancia radica en el equilibrio entre tamaño reducido, cobertura multilingüe y licencia abierta (CC BY-SA 4.0). Frente a soluciones comerciales de TTS por API, permite generar audio sin coste por carácter y sin salida de datos del dispositivo, con calidad declarada por el autor de aproximadamente un 1 % de tasa de error de caracteres en varios idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico (42 M) + vocodificador (18 M), exportados a ONNX; etiquetado del autor como flow-matching |
| Parametros totales | 41.829.514 (metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje; procesado por frases) |
| Tipos de cuantizacion | No disponible; exportado en ONNX y safetensors |
| Idiomas soportados | Eslovaco (sk), inglés (en), checo (cs), polaco (pl), alemán (de), español (es), italiano (it), ruso (ru) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas diferenciadas: un modelo acústico de 42 millones de parámetros y un vocodificador de 18 millones. El autor describe un enfoque de flow-matching en la generación acústica. Para la fase de vocoder, la versión 5.2 introdujo "Regulus 5", un vocodificador propio declarado como unas 13 veces más rápido que BigVGAN en CPU, publicado también como modelo independiente. El frontend de texto del eslovaco incorpora manejo completo de números, fechas, horas, importes monetarios, porcentajes, abreviaturas, asimilación de sonoridad entre palabras, entonación, interrogaciones, pausas y unos 360 nombres extranjeros.

El autor indica que el modelo se entrenó con varios conjuntos de datos públicos y propios: streams-sro/trepal, vsisik/voice-dataset-lili, google/fleurs, sarulab-speech/commonvoice22_sidon, MikhailT/hifi-tts, eustlb/dailytalk y PHBJT/cml-tts-filtered. No se detallan en la información disponible el número total de horas de audio, la composición exacta por idioma ni si se emplearon métodos como RLHF o DPO. El inglés dispone de dos voces estables (una femenina de audiolibro y una masculina conversacional) y clonación de voz a partir de 10 a 30 segundos de audio desde la versión 2.2. Los seis idiomas añadidos en la versión 6.0 tienen una voz por idioma.

## Capacidades

- Síntesis de voz en ocho idiomas: eslovaco, inglés, checo, polaco, alemán, español, italiano y ruso.
- Normalización específica por idioma de números, fechas, horas, importes monetarios, porcentajes y abreviaturas.
- Clonación de voz en inglés a partir de 10 a 30 segundos de audio (versión 2.2), con consentimiento del propietario de la voz.
- Streaming frase a frase: la reproducción puede iniciarse mientras se sigue generando el resto del texto.
- Ejecución en CPU con `onnxruntime` y en navegador con `onnxruntime-web` (WebGPU o WebAssembly).
- Modo rápido en CPU para inglés, declarado como unas 9 veces más rápido que tiempo real.
- Funcionamiento offline dentro del dispositivo, sin claves de API.
- Ejecución en servidores, portátiles, navegadores y dispositivos sin GPU dedicada.

## Casos de uso

- **Lectura de contenidos y audiolibros en navegador:** el modelo puede reproducir artículos o libros en castellano de España u otros idiomas soportados dentro de una aplicación web mediante `onnxruntime-web`, sin enviar texto a servidores y sin coste por carácter.
- **Asistentes de voz offline en aplicaciones de escritorio:** integrado con `onnxruntime` en CPU, permite dar voz a herramientas locales de escritorio o de dominio público donde no hay conexión disponible.
- **Normalización y lectura de datos estructurados:** el frontend de números, fechas, horas, importes y porcentajes en cada idioma lo hace adecuado para anunciar resultados de informes, estados financieros o avisos operativos.
- **Accesibilidad en dispositivos personales:** personas con discapacidad visual o dificultades de lectura pueden utilizarlo para escuchar textos largos en la mayor parte de un portátil sin GPU, aprovechando el streaming frase a frase para empezar la reproducción sin esperar al final.
- **Clonación de voz para contenidos personalizados en inglés:** con 10 a 30 segundos de audio de referencia y consentimiento del propietario, permite generar narraciones con una voz concreta para podcasts, vídeos o materiales formativos.
- **Locuciones multilingües para aplicaciones formativas:** un único modelo y una única dependencia permiten generar las locuciones en ocho idiomas para cursos o guías, manteniendo un coste de almacenamiento reducido (2,4 GB de repositorio).
- **Prototipado rápido y evaluación de calidad:** al ejecutarse en CPU de portátil, permite medir la calidad del modelo en producción potencial con pruebas propias antes de integrarlo en un producto.

## Benchmarks y rendimiento

El autor declara una tasa aproximada de error de caracteres del 1,3 % en oraciones no vistas para el eslovaco y del 1 % en cada uno de los seis idiomas añadidos en la versión 6.0. No se han publicado resultados de benchmarks en la información disponible (no hay datos de métricas estándar como MOS o WER comparativos con modelos similares). Tampoco se han publicado cifras de latencia o throughput más allá de las declaraciones cualitativas: aproximadamente 9 veces más rápido que tiempo real para el inglés en CPU y unas 13 veces más rápido que BigVGAN para el vocodificador en CPU.

## Requisitos de hardware

- **VRAM estimada:** no requiere VRAM dedicada; está diseñado para CPU. Al contener 41,8 M de parámetros y unos 18 M de vocodificador, la memoria para inferencia es reducida y no necesita GPU.
- **GPU recomendadas:** no hay requisitos de GPU. Se ejecuta en CPU o GPU (por ejemplo WebGPU en navegador).
- **Compatibilidad con GPU de consumo:** funciona sin GPU y, en su caso, con WebGPU en el navegador o en GPU integrada.
- **Opciones de despliegue:** `onnxruntime` en servidor o portátil, `onnxruntime-web` en navegador (WebGPU o WebAssembly); el paquete eslovaco necesita sólo `numpy`, `onnxruntime` y `soundfile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput estimados:** aproximadamente 9 veces más rápido que tiempo real en CPU para el inglés en modo rápido, y vocodificador Regulus 5 unas 13 veces más rápido que BigVGAN en CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| Regulus (mmhusto/TTS-English) | 41,8 M en ONNX (42 M acústico + 18 M vocoder) | No aplicable | 8 | CC BY-SA 4.0 | CPU y navegador |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos equivalentes con datos comparables; el autor no publica comparativas frente a otros sistemas de TTS abiertos.

## Limitaciones y advertencias

- La licencia CC BY-SA 4.0 exige compartir las obras derivadas bajo la misma licencia, además de atribución: no puede usarse como modelo propietario sin más condiciones.
- El idioma prolongado en el que se muestra mayor madurez y frontend completo es el eslovaco; los seis idiomas añadidos en la versión 6.0 tienen una voz por idioma, y el inglés dispone de dos voces estables.
- El español está declarado con pronunciación de España; no hay información en la ficha sobre variedades americanas.
- La clonación de voz requiere consentimiento del propietario de la voz; el uso sin consentimiento plantea riesgos legales y éticos.
- Riesgo de alucinación o error en la lectura de abreviaturas, nombres propios o formatos numéricos fuera de las convenciones previstas; el autor mide la calidad con aproximadamente 1 % de error de caracteres en varios idiomas, pero no hay datos para todos ellos.
- No se ofrecen datos detallados de sesgos, composición demográfica del dataset de entrenamiento ni evaluación por acentos.
- La documentación describe ejecución en CPU y navegador, pero no se han publicado datos de throughput o latencia para los nuevos idiomas añadidos en la versión 6.0 ni para entornos de producción concretos.
- El modelo no está diseñado para tareas de razonamiento, diálogo ni comprensión: es exclusivamente un componente de síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/TTS-English
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Vocodificador independiente: https://huggingface.co/mmmhusto/Regulus-Vocoder
- Modelo citado en la tarjeta: https://huggingface.co/mmmhusto/Regulus
- Muestras de audio (ejemplo): https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_comparison.wav
