# AEmotionStudio/windstudio-french-horn-samples

## Resumen

El repositorio `AEmotionStudio/windstudio-french-horn-samples` no contiene un modelo de inteligencia artificial, sino un banco de muestras de audio (sample pack) de trompa francesa en formato WAV. Lo publica el usuario AEmotionStudio bajo el paraguas de "Winds Studio" y deriva de la libreria VSCO 2 Community Edition de Versilian Studios, publicada en dominio publico (CC0-1.0). El pack se distribuye como recurso auxiliar del runtime MAESTRO Winds Studio, un motor de sintesis por muestreo que selecciona la zona mas cercana a una nota MIDI entrante y aplica desplazamiento de tono mediante `playbackRate`.

El contenido son 27 zonas (combinaciones de altura raiz y capa de velocidad) renderizadas a 48 kHz, mono, PCM de 24 bits, con 2,5 segundos por zona, normalizadas a -3 dBFS y con un fundido de cola de 50 ms. El tamano total declarado es de 9,3 MB, aunque el repositorio de Hugging Face figura con 0,0 GB, lo que sugiere que los binarios podrian no estar efectivamente alojados o que la medicion no los refleja.

Es relevante unicamente en el contexto de produccion musical y desarrollo de instrumentos virtuales: no hay pesos, no hay arquitectura de red neuronal, no hay tokenizador ni ventana de contexto. Cualquier ficha orientada a evaluacion de modelos de lenguaje debe tratar este artefacto como un dataset de audio y no como un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un sample pack de audio) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible en los metadatos de Hugging Face; la model card declara que el material de origen (VSCO 2 CE) es CC0-1.0 |
| Formato de pesos | WAV PCM 24 bits, mono, 48 kHz (no hay safetensors ni GGUF) |

Datos adicionales del pack: 27 zonas, 2,5 s por zona, normalizacion de pico a -3 dBFS, fundido de cola de 50 ms, capas de velocidad divididas en MIDI 0-63 (suave) y 64-127 (fuerte), tamano declarado de 9,3 MB.

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El artefacto es un conjunto de grabaciones reales de trompa francesa, muestreadas y postprocesadas: recorte a 2,5 s, normalizacion de pico y fundido de cola. Cada zona corresponde a un par (altura raiz, capa de velocidad) extraido del conjunto multipista de VSCO 2 CE. El runtime MAESTRO Winds Studio realiza la seleccion de zona por proximidad de altura MIDI y el desplazamiento de tono por cambio de velocidad de reproduccion, un esquema clasico de muestreo con pitch-shifting y sin sintesis neuronal.

La unica "innovacion" tecnica documentada es la separacion en dos capas de velocidad para aquellas alturas que disponen de grabacion suave y fuerte en la fuente, lo que permite alternar timbre y dinámica de forma mas realista que con una sola capa. No se documentan metadatos de articulaciones, micrófonos ni posiciones de micro en este pack reducido; la model card remite al repositorio de VSCO 2 CE para la libreria completa.

## Capacidades

- Reproduccion de muestras de trompa francesa en 27 zonas de altura y velocidad.
- Soporte de mapeo MIDI por proximidad de nota con pitch-shifting mediante `playbackRate`.
- Dos capas de dinamica (suave 0-63, fuerte 64-127) en las alturas que las tienen.
- Audio mono a 48 kHz y 24 bits, apto para postproduccion y motores de audio.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo de razonamiento.
- No es un modelo generativo: no sintetiza audio nuevo, solo reproduce muestras.

## Casos de uso

- Desarrollo de instrumentos virtuales: integrar las 27 zonas en un sampler (Kontakt, Decent Sampler, SFZ, TX16Wx) para construir un parche de trompa francesa basico con dos dinamicas.
- Prototipado rapido en produccion musical: disponer de un timbre de trompa listo para maquetas sin cargar una libreria orquestal completa de varios GB.
- Bandas sonoras y cues orquestales ligeros: capas de trompa en mezclas donde el detalle de articulaciones no es critico y prima el tamano reducido del pack.
- Educacion musical y demostraciones: ejemplos de timbre de trompa en materiales didacticos o aplicaciones de aprendizaje de instrumentos.
- Pruebas de motores de muestreo: validar la logica de seleccion de zona y pitch-shifting del runtime MAESTRO Winds Studio con un conjunto pequeno y controlado.
- Aplicaciones interactivas y videojuegos: efectos y stings de metales en prototipos donde se requiere licencia permisiva y bajo peso de assets.
- Investigacion en sintesis de audio: usar el pack como referencia o material de evaluacion para modelos de resintesis de instrumentos de viento-metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K. Los unicos datos medibles son los del propio pack: 27 zonas, 2,5 s por zona, 48 kHz, 24 bits, mono, 9,3 MB declarados.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de red neuronal.
- GPU: no se requiere GPU. El muestreo se ejecuta en CPU.
- CPU: cualquier CPU moderna puede reproducir 27 zonas mono a 48 kHz sin problema; el coste es el del motor de muestreo anfitrion.
- Memoria RAM: el pack completo ocupa 9,3 MB declarados, por lo que cabe holgadamente en cualquier sistema; si se carga descomprimido en un sampler, el consumo dependera del motor.
- Almacenamiento: menos de 10 MB segun la model card, aunque el repositorio figura con 0,0 GB.
- Despliegue: samplers y motores de audio (Kontakt, Decent Sampler, SFZ, TX16Wx, fluidsynth con soundfont conversion), o el runtime propietario MAESTRO Winds Studio.
- Latencia y throughput: no disponibles; dependen del motor de audio y del tamano de buffer (tipicamente 64-512 muestras).

## Comparativa con modelos similares

| Producto | Tipo | Contenido | Licencia | Tamano | Disponibilidad |
|---|---|---|---|---|---|
| Winds Studio french-horn samples (este repo) | Sample pack reducido | 27 zonas, 2 capas de velocidad | No disponible en HF; origen CC0-1.0 | 9,3 MB | Hugging Face |
| VSCO 2 Community Edition | Libreria orquestal completa | Multiples instrumentos, articulaciones y microfonos | CC0-1.0 | Varios GB | GitHub (sgossner/VSCO-2-CE) |
| Librerias comerciales de trompa (p. ej. Orchestral Tools, Spitfire) | Libreria profesional | Multiples articulaciones, micrófonos, legato | Propietaria | Decenas de GB | Comercial |

La comparativa con modelos de lenguaje no procede: este artefacto no compite con LLM ni con modelos multimodales. Frente a VSCO 2 CE, este pack es un subconjunto minimo; frente a librerias comerciales, carece de articulaciones, legato y opciones de micro.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo, imagenes ni audio nuevo; solo contiene muestras pregrabadas.
- Cobertura limitada: 27 zonas y dos capas de velocidad; sin articulaciones (staccato, legato, mute), sin vibrato controlable y sin opciones de micro.
- El pitch-shifting por `playbackRate` degrada el timbre al alejarse de la altura raiz de cada zona; el rango util es estrecho.
- La licencia del repositorio en Hugging Face figura como no disponible; aunque el material de origen es CC0-1.0, conviene verificar los terminos antes de uso comercial.
- El repositorio figura con 0,0 GB pese a que la model card declara 9,3 MB: posible ausencia de binarios o problema de medicion; verificar antes de integrar.
- Sin garantias de calidad, soporte ni mantenimiento; 0 descargas y 0 likes en el momento de la consulta.
- No apto para evaluaciones de rendimiento de IA, agentes, RAG ni pipelines de NLP.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/windstudio-french-horn-samples
- Fuente del material de origen (VSCO 2 Community Edition): https://github.com/sgossner/VSCO-2-CE
