# Moear/AzurLane-GPT-SoVITS-v2ProPlus

## Resumen

AzurLane-GPT-SoVITS-v2ProPlus es un ajuste fino del modelo de sintesis de voz GPT-SoVITS v2ProPlus, desarrollado por el usuario Moear, que permite generar voces clonadas de 902 personajes del videojuego Azur Lane (mas el asistente TB). El modelo parte del checkpoint oficial de lj1995/GPT-SoVITS y se ha entrenado sobre un corpus de 50.759 grabaciones (aproximadamente 138,3 horas) extraidas del titulo, mayoritariamente en japones y con una parte en chino.

La propuesta es practica: en lugar de entrenar un modelo por personaje, se proporciona un par de pesos (un checkpoint GPT para el modelado linguistico y un checkpoint SoVITS para la sintesis acustica) que, combinados con un preset de voz de referencia de 3 a 10 segundos, reproduce la voz de cualquiera de los personajes del juego. El repositorio incluye 933 presets de voz, de los cuales 912 son japoneses y 21 chinos, ademas de scripts de despliegue para el frontend Neiroha-GPT-SoVITS en Windows.

El interes actual reside en su enfoque de "un modelo, muchos hablantes" dentro del ecosistema GPT-SoVITS: el autor publica una comparativa sistematica de 25 combinaciones de checkpoints GPT (rondas 7 a 15) y SoVITS (rondas 4 y 8), con metricas objetivas de similitud de voz (ERes2NetV2) y demos de audio, lo que facilita elegir la configuracion adecuada segun el idioma y el personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2ProPlus (AR transformer GPT + VITS/SoVITS para sintesis acustica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | .ckpt (GPT) y .pth (SoVITS) |
| Tamano del repositorio | 5,1 GB |
| Modelo base | lj1995/GPT-SoVITS (v2ProPlus) |
| Dataset de entrenamiento | Moear/AzurLane-Voice-20261118 |
| Numero de hablantes | 902 personajes + TB (933 presets de voz) |
| Tamano por par de pesos | ~328 MB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GPT-SoVITS v2ProPlus, que combina un modelo autorregresivo tipo GPT encargado de predecir los tokens semanticos a partir del texto y del audio de referencia, con un decodificador acustico basado en VITS (SoVITS) que convierte esos tokens en forma de onda. El ajuste fino se realiza por separado sobre ambos componentes: el checkpoint GPT se entrena para modelar la distribucion de tokens de voz de los personajes, mientras que SoVITS aprende la identidad vocal y la prosodia.

El entrenamiento parte de una instantanea fija del dataset AzurLane-Voice-20261118, filtrada hasta 50.759 segmentos (138,3 horas). La composicion es mayoritariamente doblaje japones del juego, complementada con doblaje chino alineado, una segunda pista japonesa, voces de dormitorio atribuibles a personajes y el asistente TB. Las voces de skins se asignan al personaje correspondiente, y las variantes META y de doblaje se registran por separado. El repositorio incluye un indice SQLite con las claves originales de audio, las transcripciones japonesas y las entradas chinas, ademas de metadatos de procedencia del entrenamiento y una tabla SHA-256 para verificar la integridad de los pesos.

## Capacidades

- Sintesis de voz (text-to-speech) zero-shot y few-shot con clonacion de timbre a partir de una referencia de 3 a 10 segundos.
- Soporte de 933 presets de voz: 912 en japones y 21 en chino, correspondientes a 902 personajes del juego y TB.
- Cambio de personaje sin recargar pesos: basta con cambiar el preset de voz de referencia, ya que los checkpoints GPT y SoVITS son compartidos.
- Capacidad multilingue limitada a japones y chino, con soporte de lectura cruzada (texto en un idioma con referencia del otro).
- Generacion de habla expresiva con control de prosodia y pausas dependiente de la referencia y del checkpoint elegido.
- Integracion con el frontend Neiroha-GPT-SoVITS mediante API local (Base URL http://127.0.0.1:9880) en modo de hablante.
- Compatibilidad con la WebUI oficial de GPT-SoVITS seleccionando el backend v2ProPlus.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso: es exclusivamente un modelo de voz.

## Casos de uso

- Doblaje de contenido derivado de Azur Lane: el modelo permite generar lineas nuevas con la voz de cualquiera de los 902 personajes usando un preset de referencia, lo que resulta adecuado para videos, mods o fan films que necesiten voces consistentes con el juego.
- Prototipado de asistentes conversacionales con voz de personaje: integrado en Neiroha mediante la API local en el puerto 9880, se puede construir un asistente que responda con la voz de un personaje concreto manteniendo el timbre entre turnos.
- Localizacion de dialogos japones-chino: al disponer de checkpoints GPT especificos para cada idioma (ronda 12 para japones, ronda 14 para chino) y presets por version de doblaje, se pueden generar las dos versiones de un mismo texto con la misma identidad vocal.
- Generacion de audiolibros o narraciones con reparto de voces: los 933 presets permiten asignar voces distintas a cada personaje de una historia sin entrenar modelos adicionales.
- Investigacion en clonacion de voz multihablante: el repositorio publica una comparativa de 25 combinaciones de checkpoints con metricas ERes2NetV2 y resultados por frase, lo que sirve como banco de pruebas reproducible para estudiar el efecto de las rondas de entrenamiento en la similitud vocal.
- Creacion de mods o contenido para el juego: las voces sintetizadas pueden emplearse en mods de audio o sustituciones de lineas, siempre que se respeten las condiciones legales del titulo original.
- Evaluacion de frontends TTS: el despliegue documentado con Neiroha-GPT-SoVITS V1.1.0 en Windows permite probar el modelo como backend de un cliente de sintesis sin escribir codigo.

## Benchmarks y rendimiento

El autor publica una evaluacion de similitud de voz con ERes2NetV2 sobre 8 voces, 8 frases japonesas y 8 chinas por configuracion. Cada celda muestra la media de similitud de coseno y el numero de frases en las que la voz sintetizada se identifico como el personaje correcto entre 8 candidatos.

| Configuracion | Japones (similitud · aciertos) | Chino (similitud · aciertos) |
|---|---|---|
| v2ProPlus oficial zero-shot | 0,7708 · 6/8 | 0,7655 · 7/8 |
| GPT 7 + SoVITS 8 | 0,8335 · 8/8 | 0,8086 · 7/8 |
| GPT 10 + SoVITS 4 | 0,8374 · 6/8 | 0,8015 · 7/8 |
| GPT 12 + SoVITS 8 | 0,8442 · 7/8 | 0,8164 · 7/8 |
| GPT 14 + SoVITS 8 | 0,8355 · 7/8 | 0,8230 · 7/8 |
| GPT 15 + SoVITS 8 | 0,8369 · 6/8 | 0,8018 · 7/8 |

En cuanto a latencia, el autor reporta que en una RTX 6000D la configuracion GPT 15 + SoVITS 8 alcanza una tasa de tiempo real (RTF) mediana de aproximadamente 0,25 en frases cortas, es decir, unos 4 segundos de audio por segundo de computo. No se han publicado resultados de benchmarks estandar de TTS (MOS, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el par de pesos ocupa aproximadamente 328 MB, por lo que la huella en memoria es moderada y compatible con GPUs de consumo.
- GPU de referencia reportada: RTX 6000D, con RTF mediano de ~0,25 en frases cortas.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; no se especifican minimos exactos.
- Despliegue en Windows mediante el paquete Neiroha-GPT-SoVITS V1.1.0 (cuatro volumenes .7z, script start_portable.bat) y servidor local en http://127.0.0.1:9880.
- Despliegue alternativo con la WebUI oficial de GPT-SoVITS seleccionando el backend v2ProPlus.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Throughput y latencia detallados por GPU: no disponibles mas alla del dato de RTF en RTX 6000D.

## Comparativa con modelos similares

| Modelo | Tipo | Hablantes | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| AzurLane-GPT-SoVITS-v2ProPlus | TTS por clonacion | 902 personajes (933 presets) | ja, zh | no disponible | Voces de un videojuego concreto, pesos compartidos entre personajes |
| GPT-SoVITS v2ProPlus oficial (lj1995) | TTS por clonacion | Zero-shot generico | multi | no disponible | Modelo base generico sin hablantes preentrenados |
| Modelos TTS comerciales (p. ej. ElevenLabs) | TTS por clonacion | Voces personalizadas | multi | propietaria | Servicio en la nube, sin control local |

La comparacion con alternativas de la misma categoria (otros fine-tunes de GPT-SoVITS por personaje) no esta disponible en la informacion proporcionada. Frente al modelo base, la ventaja es la cobertura de 902 identidades vocales con un unico par de pesos; la desventaja es que solo cubre japones y chino y esta atado a un unico universo de personajes.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que no debe asumirse permiso para produccion sin consultar al autor y al titular de los derechos del juego.
- Derechos sobre las voces: las muestras originales pertenecen a Azur Lane y a sus actores de doblaje; la sintesis de estas voces puede infringir derechos de imagen o de interprete segun la jurisdiccion.
- Solo japones y chino: no hay soporte documentado para castellano ni otros idiomas, mas alla de la lectura cruzada entre los dos idiomas soportados.
- Riesgo de artefactos y alucinacion acustica: como todo TTS por clonacion, puede producir prosodia incorrecta, ruidos o pronunciacion defectuosa en textos fuera de dominio o frases largas.
- Dependencia de la referencia: la calidad depende de la calidad del audio de referencia (3 a 10 segundos limpios) y de que la transcripcion de la referencia sea correcta.
- Seleccion de checkpoint no trivial: el mejor resultado varia por idioma y personaje (GPT 12 para japones, GPT 14 para chino en la evaluacion del autor), por lo que conviene validar con audiciones propias.
- Evaluacion limitada: las metricas publicadas cubren 8 voces y 8 frases por idioma; no hay MOS ni pruebas con oyentes humanos.
- Entorno de despliegue principal en Windows: el flujo documentado con Neiroha esta pensado para Windows, lo que puede requerir adaptaciones en Linux o macOS.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y fue creado y actualizado en noviembre de 2026, por lo que su soporte a largo plazo es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus
- Modelo base GPT-SoVITS: https://huggingface.co/lj1995/GPT-SoVITS
- Version concreta del modelo base: https://huggingface.co/lj1995/GPT-SoVITS/tree/8f8857563c040d542de108a2c18b0425abd6c9c5
- Dataset de entrenamiento: https://huggingface.co/datasets/Moear/AzurLane-Voice-20261118
- Instantanea del dataset: https://huggingface.co/datasets/Moear/AzurLane-Voice-20261118/tree/39d126bfbaf30311b0518ca8549cc820fc98d92c
- Pesos GPT ronda 12 (japones): https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/all-characters/s1/azur-lane-all-v2proplus-20261119-e12.ckpt
- Pesos GPT ronda 14 (chino): https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/all-characters/s1/azur-lane-all-v2proplus-20261119-e14.ckpt
- Pesos SoVITS ronda 8: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/all-characters/s2/azur-lane-all-v2proplus-20261119_e8_s12712.pth
- Arbol de checkpoints: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/tree/main/all-characters
- Tabla de verificacion SHA-256: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/SHA256SUMS
- Frontend Neiroha-GPT-SoVITS V1.1.0: https://github.com/Neiroha/Neiroha-GPT-SoVITS/releases/tag/V1.1.0
- Cliente Neiroha: https://github.com/Neiroha/Neiroha/releases
- Configuracion del proveedor GPT-SoVITS en Neiroha: https://neiroha.github.io/workflow/providers/gpt-sovits
- ZIP de referencias de todos los personajes: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/40750a1e7c185d7b1f1a0ffb1d74bd7491a15de7/neiroha-all-characters.zip
- Tabla de personajes CSV: metadata/neiroha-speakers.csv (en el repositorio)
- Tabla de voces JSON: metadata/voices.json (en el repositorio)
- Comparativa completa de 25 combinaciones: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/metadata/all-characters-comparison.json
- Procedencia del entrenamiento: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/metadata/training-provenance.json
- Demo Nagato japones GPT 12 + SoVITS 8: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/demos/all-nagato-ja-gpt12-sovits08.wav
- Demo Nagato chino GPT 14 + SoVITS 8: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/demos/all-nagato-zh-gpt14-sovits08.wav
- Demo Nagato japones GPT 15 + SoVITS 8: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/demos/all-nagato-ja-gpt15-sovits08.wav
- Demo Nagato chino GPT 15 + SoVITS 8: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/demos/all-nagato-zh-gpt15-sovits08.wav
- Demo TB chino GPT 15 + SoVITS 8: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/demos/all-tb-zh-gpt15-sovits08.wav
- Demo Anshan chino GPT 15 + SoVITS 8: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/main/demos/all-anshan-zh-gpt15-sovits08.wav
