# kimitonatsu/pronunciada

## Resumen

Pronunciada es un sistema de evaluacion de pronunciacion y deteccion de errores de pronunciacion para aprendizaje de idiomas, publicado por el usuario kimitonatsu en el repositorio `kimitonatsu/pronunciada` de Hugging Face. No es un modelo generativo aislado, sino un conjunto de modulos ligeros (adaptadores, calibradores, modelos de prosodia y redes de puntuacion) construidos como add-on sobre el modelo base `anyspeech/zipa-small-crctc-500k` y pensado para funcionar integramente en el dispositivo.

La propuesta resuelve un problema concreto: escuchar a un aprendiz leer una frase y puntuar cada sonido, cada palabra y la frase completa, con precision comparable o superior a servicios en la nube como Azure Pronunciation Assessment. Segun la model card, en 163 comparaciones con cinco sistemas externos obtuvo ventaja estadisticamente significativa en 119, empate en 44 y ninguna derrota significativa.

Su relevancia actual radica en tres factores: licencia abierta (Apache-2.0 combinada con CC-BY-SA-4.0, con enlaces a la politica de licencias del proyecto), ejecucion on-device via ONNX con un modelo de 31 MB y velocidad declarada de 327 veces el tiempo real en lotes sobre CPU de portatil. El repositorio ocupa 0.8 GB e incluye pesos ONNX, adaptadores por idioma y calibradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Add-on neuronal sobre el modelo base `anyspeech/zipa-small-crctc-500k` (reconocimiento de voz), con modulos auxiliares: adaptadores por idioma, calibradores gradient-boosted, modelos de prosodia ONNX, clasificadores ligeros sobre capas internas y una segunda red de puntuacion |
| Parametros totales | No disponible (el modelo principal se describe como de 31 MB; el add-on de 20 MB; la copia de ZIPA de 52 MB) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los artefactos se distribuyen en formato ONNX |
| Idiomas soportados | 10 idiomas con modelos propios: en, zh, ja, es, fr, de, it, pt, ru, ko; la model card menciona soporte para 35 idiomas en el proyecto |
| Licencia | "other": Apache-2.0 y CC-BY-SA-4.0 combinadas, segun `LICENSING.md` del repositorio GitHub |
| Formato de pesos | ONNX (addon, calibradores, prosodia, juez); adaptadores y datos auxiliares en carpetas del repo; paquete pip con los artefactos incluidos |

## Arquitectura y entrenamiento

Pronunciada no entrena un modelo de extremo a extremo desde cero, sino que apoya la evaluacion en el reconocimiento de voz de ZIPA (`anyspeech/zipa-small-crctc-500k`, con cabecera CRCTC) mediante un add-on de 20 MB que interpreta la salida del modelo de habla y estima como se pronuncio cada sonido. Sobre esa representacion se anaden varias piezas: adaptadores de salida por idioma que corrigen confusiones sistematicas del modelo de habla; calibradores gradient-boosted que convierten la evidencia acustica en probabilidades de aceptacion a nivel de fonema, palabra y frase; modelos ONNX de prosodia para tonos del mandarin y acento de palabra; un modelo de longitud vocalica para japones; y clasificadores pequenos sobre capas internas del modelo de habla para contrastes consonanticos (por ejemplo, consonantes tensas del coreano).

Una segunda red de puntuacion ("judge"), repartida en once ficheros de unos 2 MB (ingles, mandarin, los ocho idiomas restantes del primer bloque, prompts de una palabra y siete para los idiomas anadidos), emite su propia puntuacion que se promedia con la de los calibradores. El sistema incluye asimismo una carpeta `native/` con variantes nativas aceptadas por idioma y se apoya en el alineador forzado Ciada. No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Evaluacion de pronunciacion a nivel de sonido, palabra y frase completa.
- Deteccion de errores concretos de pronunciacion (mispronunciation detection), con probabilidades de aceptacion.
- Alineacion forzada frente a un texto de referencia mediante el alineador Ciada.
- Puntuacion de prosodia: tonos del mandarin y acento de palabra.
- Medida de longitud vocalica en japones.
- Discriminacion de contrastes consonanticos especificos mediante clasificadores sobre capas internas (caso citado: consonantes tensas del coreano).
- Variantes nativas aceptadas por idioma para reducir falsos positivos.
- Ejecucion on-device en formato ONNX, sin descargas adicionales tras instalar el paquete pip.
- Cobertura de 10 idiomas con modelos propios (en, zh, ja, es, fr, de, it, pt, ru, ko) y mencion a 35 idiomas en el proyecto.
- Interfaz de linea de comandos (`pronunciada check clip.wav "..." --lang en`) y API de Python (`Scorer("en").score(fichero, texto)`).
- No se indica soporte de tool calling, generacion de texto ni capacidades multimodales de vision o audio general: la tarea es clasificacion de audio / puntuacion de pronunciacion.

## Casos de uso

- Aplicaciones de aprendizaje de idiomas en movil o navegador: el paquete pip incluye todos los artefactos y funciona on-device en ONNX, por lo que se puede integrar la evaluacion de pronunciacion sin llamadas a la nube ni coste por peticion.
- Evaluacion de lecturas en clase o pruebas de nivel: dado un texto de referencia y un audio, el sistema devuelve probabilidades por sonido, palabra y frase, utiles para corregir ejercicios de manera automatica.
- Deteccion de errores sistematicos en cursos de idiomas: los adaptadores por idioma corrigen confusiones tipicas del modelo de habla, lo que permite generar informes sobre fonemas concretos que un alumno domina o falla.
- Entrenamiento de profesionistas de idiomas con feedback inmediato: el CLI `pronunciada check` puntua un fichero WAV frente a una frase en un unico comando, adecuado para ejercicios de lectura repetida.
- Aplicaciones de correccion de acento y prosodia: los modulos de prosodia (tonos del mandarin, acento de palabra) y de longitud vocalica para japones permiten avisos especificos sobre esos fenomenos.
- Procesamiento por lotes de grabaciones de aprendices: la velocidad declarada (327 veces el tiempo real en lotes sobre CPU de portatil) hace viable puntuar corpus completos en infraestructura sin GPU.
- Investigacion en evaluacion automatica de pronunciacion: al ser un stack abierto con modelos ONNX y comparativas publicadas frente a Azure, OpenPronounce, Lingolix, TonePerfect y Chivox, sirve como linea base replicable.
- Verificacion de pronunciacion en juegos o asistentes de voz con reconocimiento de texto: el enfoque en un texto de referencia y la salida por palabra permiten dar feedback granular en interactivos.

## Benchmarks y rendimiento

La model card publica comparativas agregadas frente a sistemas externos sobre grabaciones de aprendices evaluadas por expertos o etiquetadas como nativos/aprendices. La tabla siguiente recoge la puntuacion global en las pruebas ejecutadas por ambos sistemas:

| Comparado con | Idiomas | Pronunciada | Otro sistema |
|---|---:|---:|---:|
| OpenPronounce | 5 | 0.851 | 0.674 |
| OpenPronounce distilled | 1 | 0.860 | 0.828 |
| Azure | 3 | 0.799 | 0.681 |
| Lingolix | 2 | 0.797 | 0.682 |
| TonePerfect | 3 | 0.799 | 0.693 |
| Chivox | 2 | 0.832 | 0.676 |

Recuento de comparaciones individuales (significativamente mejor / sin diferencia / significativamente peor): OpenPronounce 37/21/0; Azure 22/7/0; OpenPronounce distilled 16/11/0; TonePerfect 18/1/0; Chivox 17/1/0; Lingolix 9/3/0. Total agregado declarado: 163 comparaciones, 119 victorias significativas, 44 empates y ninguna derrota significativa.

Frente a Azure en 84 pruebas publicas por idioma (mejor / empate / peor): ingles 14/5/0, mandarin 11/5/0, japones 4/2/0, espanol 6/0/0, frances 5/1/0, aleman 7/0/0, italiano 5/1/0, portugues 4/2/0, ruso 5/1/0, coreano 3/3/0. En clips de Common Voice votados por voluntarios como correctos o incorrectos, Pronunciada fue significativamente superior en espanol, frances y aleman; el caso mas cercano a una derrota fue japones (AUC 0.806 frente a 0.835 de Azure, p = 0.13).

No se publican en la informacion disponible resultados de benchmarks estandar de modelos de lenguaje (MMLU, HumanEval, GSM8K), que no aplican a esta tarea.

## Requisitos de hardware

- Inferencia on-device: el proyecto declara un modelo de 31 MB en ONNX y un add-on de 20 MB, lo que sugiere consumo de VRAM/RAM muy bajo, apto para dispositivos moviles y CPU.
- No se especifica VRAM estimada por cuantizacion; los pesos se distribuyen en ONNX sin niveles de cuantizacion documentados.
- GPU recomendadas: no disponible; la model card enfatiza ejecucion en CPU de portatil, con 327 veces el tiempo real en lotes.
- Cabe en cualquier GPU de consumo y previsiblemente en GPU integradas, dado el tamano de los artefactos; no hay datos oficiales de latencia por GPU.
- Opciones de despliegue: paquete pip `pronunciada` (incluye los artefactos), runtime ONNX y el CLI `pronunciada check`; tambien API de Python con `Scorer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: unico dato publicado, 327 veces el tiempo real en lotes sobre CPU de portatil.

## Comparativa con modelos similares

| Sistema | Idiomas | Puntuacion global frente a Pronunciada | Licencia / disponibilidad |
|---|---:|---:|---|
| Pronunciada | 10 con modelo propio (35 en el proyecto) | Referencia | Apache-2.0 + CC-BY-SA-4.0, abierto en HF y GitHub |
| Azure Pronunciation Assessment | No disponible en la ficha | 0.681 frente a 0.799 en 3 idiomas compartidos | Servicio en la nube propietario |
| OpenPronounce | 5 en la comparativa | 0.674 frente a 0.851 | No disponible en la ficha |
| OpenPronounce distilled | 1 en la comparativa | 0.828 frente a 0.860 | No disponible en la ficha |
| Lingolix | 2 en la comparativa | 0.682 frente a 0.797 | No disponible en la ficha |
| TonePerfect | 3 en la comparativa | 0.693 frente a 0.799 | No disponible en la ficha |
| Chivox | 2 en la comparativa | 0.676 frente a 0.832 | No disponible en la ficha |

La ventaja de Pronunciada en esta comparativa es double: puntuacion superior en las pruebas compartidas y disponibilidad abierta con ejecucion local. Los datos de tamano, contexto y arquitectura de los sistemas alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face registra 0 descargas y 5 likes en el momento de la consulta; la validacion independiente de terceros no esta documentada en la ficha.
- Los resultados comparativos provienen de la propia model card del autor; conviene replicarlos antes de decisiones de produccion.
- La licencia es "other" y combina Apache-2.0 con CC-BY-SA-4.0; las condiciones exactas para uso comercial y redistribucion deben consultarse en `LICENSING.md`, no asumirse.
- El japones fue el idioma mas cercano a una derrota frente a Azure (AUC 0.806 frente a 0.835, p = 0.13); en coreano y mandarin el margen frente a Azure es menor (3/3/0 y 11/5/0 respectivamente).
- Solo diez idiomas tienen modelos propios; la mencion a 35 idiomas del proyecto no esta respaldada por artefactos listados en el repositorio.
- El sistema depende de un texto de referencia y de un alineador forzado (Ciada): no evalua habla libre sin transcripcion.
- Al estar construido sobre un modelo base de reconocimiento de voz pequeno, los errores del modelo base pueden propagarse a la puntuacion; los adaptadores mitigan confusiones sistematicas, pero no las eliminan.
- No se documentan sesgos por acento, genero o edad de los hablantes en la informacion disponible.
- El repositorio ocupa 0.8 GB por incluir varias copias y modulos; no es un unico fichero de pesos.
- La version 1.1.5 a 1.6.0 del paquete descarga una copia de ZIPA de 52 MB desde el repositorio; versiones posteriores no lo usan, lo que puede afectar a la reproducibilidad de resultados entre versiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kimitonatsu/pronunciada
- Modelo base: https://huggingface.co/anyspeech/zipa-small-crctc-500k
- Web del proyecto: https://pronunciada.dev
- Benchmarks: https://pronunciada.dev/benchmarks/
- Repositorio GitHub: https://github.com/moglearn/pronunciada
- Alineador Ciada: https://github.com/moglearn/ciada
- Paquete PyPI: https://pypi.org/project/pronunciada/
- Politica de licencias: https://github.com/moglearn/pronunciada/blob/main/docs/LICENSING.md
