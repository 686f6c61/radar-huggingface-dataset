# Alice-Sabrina-Ivy/syrinx-resonance-net

## Resumen

Syrinx resonance net (P1) es una red neuronal pequena y autocontenida desarrollada por Alice-Sabrina-Ivy para el proyecto Syrinx, una pagina de entrenamiento vocal que se ejecuta integramente en el navegador del usuario. Su funcion concreta es estimar, a partir de una senal de audio en tiempo real, la posicion relativa de los formantes (F1 a F4) y traducirla a una indicacion de si la voz del usuario se ha vuelto mas oscura o mas clara respecto a su propio punto de partida. No realiza reconocimiento de voz ni genera texto: es un modelo de regresion acustica especializado que actua como componente de un producto de software.

El interes tecnico reside en su extremo despliegue en el cliente: el peso ocupa apenas 2,5 MB, se empaqueta en un formato propio de 8 bits (`SYXNET01`) y se ejecuta en WebAssembly dentro del navegador sin enviar audio a ningun servidor, con un coste aproximado de 30 ms de CPU por segundo de audio en Chrome de escritorio. El modelo se entrena sobre datos publicos de voz (Common Voice 22, LibriSpeech y Samromur Milljon), lo que lo hace reproducible en su origen aunque el propio autor advierte de que el entrenamiento no puede repetirse solo con el repositorio.

Es relevante porque ejemplifica una categoria creciente: modelos de proposito especifico, muy pequenos y de ejecucion local, orientados a privacidad y latencia, alejados del paradigma de los grandes modelos generativos. Eso si, el autor documenta explicitamente que el modelo no supero su propio plan de validacion y que solo se ha probado en conjuntos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena de regresion acustica sobre caracteristicas de audio de 150 a 5.600 Hz; la topologia exacta no disponible |
| Parametros totales | 2.223.475 pesos |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica como contexto textual; entrada de audio en tramas de 20 ms |
| Tipos de cuantizacion | Pesos mayoritariamente de 8 bits en formato propio `SYXNET01` |
| Idiomas soportados | no disponible (modelo independiente de idioma en su salida; entrenado con voz en ingles y fines de continente europeo segun las fuentes) |
| Licencia | MIT para los pesos; los datos de entrenamiento conservan sus licencias propias (CC0, CC BY 4.0) |
| Formato de pesos | `resonance-p1-a.bin`, 2.512.368 bytes, formato binario propio `SYXNET01` (cabecera JSON con forma, entrada, escala y regla de lectura, seguida de los pesos); no es ONNX |

## Arquitectura y entrenamiento

El autor no publica en la model card una descripcion detallada de la arquitectura (numero de capas, tipo de capas, funcion de activacion ni mecanismo de atencion). Lo que si se describe es la interfaz numerica: la entrada es audio muestreado a 16 kHz limitado a la banda de 150 a 5.600 Hz, procesado en pasos de 20 ms; la salida es una estimacion agregada de la posicion de los formantes F1 a F4 con pesos 0,15, 0,25, 0,30 y 0,30 expresados en escala logaritmica, acompanada de una medida de confianza. El repositorio especifica que solo es utilizable con el lector propio de Syrinx (`src/net-kernel/`, `src/resonance-net/`).

El entrenamiento se realizo sobre voz de 4.799 hablantes: 2.685 de Common Voice 22 en ingles (50 % de los ejemplos, licencia CC0), 1.140 de LibriSpeech (35 %, CC BY 4.0) y 974 de Samromur Milljon (15 %, CC BY 4.0); se reservaron 160 hablantes adicionales fuera del entrenamiento y 353 de los utilizados tenian un tono fundamental por debajo de 95 Hz. Cada ejemplo consistia en la misma voz del mismo hablante con los formantes desplazados una cantidad conocida y el tono fundamental movido de forma independiente, anadiendo simulaciones de salas, microfonos, supresion de ruido, voces crepitantes y otras voces. Se ejecutaron 24.000 pasos de entrenamiento iniciales y 8.000 pasos adicionales con voz cuyo tono variaba manteniendo los formantes. Las bandas de referencia para voces tipicamente femeninas y masculinas se calcularon con 120 mujeres y 120 hombres no usados en entrenamiento (128 lectores de Common Voice 22 y 112 de LibriSpeech). No se menciona uso de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Estimacion agregada de la posicion de los formantes F1 a F4 a partir de audio de 16 kHz en banda de 150 a 5.600 Hz.
- Salida de una puntuacion de "resonancia" en escala logaritmica, con pesos fijos por formante (0,15, 0,25, 0,30, 0,30) y una estimacion de confianza.
- Funcionamiento en tiempo real: un paso cada 20 ms, con unos 30 ms de CPU por segundo de audio en Chrome de escritorio (rango de 26 a 33 ms en equipos con carga).
- Ejecucion local en WebAssembly dentro del navegador, sin transmision de audio al servidor.
- No es un modelo generativo: no produce texto, codigo, traduccion ni resumen.
- No tiene soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de vision ni audio generativo; solo analisis acustico.
- No tiene soporte multilingue en el sentido de modelos de lenguaje: la salida es numerica e independiente del idioma.
- No dispone de modo de razonamiento ni de "thinking mode".

## Casos de uso

- Entrenamiento vocal en navegador: el modelo permite mostrar al usuario si su voz se ha vuelto mas oscura o mas clara respecto a su propio registro inicial, integrandose en la pagina de Syrinx sin enviar audio fuera del dispositivo.
- Aplicaciones de privacidad estricta: al ejecutarse en WebAssembly con 2,5 MB de pesos, es adecuado para entornos con requisitos de proteccion de datos donde no se puede subir voz a un servidor (salud vocal, educacion, logopedia).
- Demos y herramientas educativas de acustica del habla: se puede usar para ilustrar como cambia la posicion de los formantes al modificar la postura vocal, con una senal visual en tiempo real.
- Integracion en aplicaciones PWA o paginas estaticas: el formato `SYXNET01` y su bajo consumo de memoria (2,2 M de pesos) permiten empaquetarlo como recurso estatico sin infraestructura de GPU.
- Analisis en dispositivos moviles en el futuro: el autor no ha medido el rendimiento en telefonos, por lo que su uso en movil es una hipotesis a validar, no una capacidad confirmada.
- Investigacion sobre modelos acusticos ligeros: sirve como referencia de arquitectura reducida para tareas de regresion de formantes comparada con modelos clasicos de rastreo de formantes.
- No es adecuado para aplicaciones de atencion al cliente, generacion de codigo, agentes ni dialogos: no existe capacidad de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible; el modelo no es generativo y no tiene capacidades evaluables con esas pruebas. La model card aporta unicamente metricas propias de desarrollo:

| Metrica (mujeres / hombres) | Valor |
|---|---|
| Tono de 100 a 230 Hz con el mismo tracto vocal: falso cambio en medianas | -0,4 a +1,6 % |
| Proporcion de un cambio real mostrada | 0,82 / 0,88 |
| Oscilacion en voz sin cambios, 90 s | 1,4 / 1,3 % |
| Error superior al 8 % en sonido cotidiano | 1,6 / 0,6 % del tiempo |
| Limites del plan de validacion no superados | 11 |
| Comparativa con P3 (regla del plan) | P3 falla 7 limites pero se equivoca mas del 8 % con mayor frecuencia (2,6 / 1,3 % frente a 1,6 / 0,6 %) |

## Requisitos de hardware

- VRAM estimada: no aplica GPU; el peso ocupa 2.512.368 bytes y los 2,2 M de parametros en 8 bits caben en memoria principal de cualquier dispositivo moderno.
- GPU recomendadas: no se requieren; el modelo se ejecuta en CPU.
- Cabe en cualquier procesador de consumo y en navegador; el autor indica que no se ha medido en telefonos.
- Opciones de despliegue: exclusivamente a traves del lector propio de Syrinx (`src/net-kernel/`, `src/resonance-net/`), empaquetado para WebAssembly; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con ONNX.
- Latencia y rendimiento: aproximadamente 30 ms de CPU por segundo de audio en Chrome de escritorio (rango de 26 a 33 ms con el equipo cargado); sin datos para movil.
- Almacenamiento: un unico archivo binario de 2,5 MB.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (red de regresion de formantes para entrenamiento vocal en navegador). El unico referente interno es la variante P3 mencionada en la model card: P3 incumple 7 de los limites del plan frente a los 11 de P1, pero se equivoca mas del 8 % con mayor frecuencia (2,6 / 1,3 % del tiempo frente a 1,6 / 0,6 %).

| Modelo | Parametros | Contexto | Licencia | Despliegue | Uso |
|---|---|---|---|---|---|
| Syrinx resonance net (P1) | 2,2 M | no aplica | MIT (pesos) | WebAssembly, lector propio | Regresion de formantes |
| Syrinx P3 | no disponible | no aplica | no disponible | lector propio de Syrinx | Regresion de formantes |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara que el modelo no paso su plan: incumple 11 limites y se usa como excepcion nombrada.
- Solo se ha validado en conjuntos de desarrollo; no ha sido confirmado sobre personas fuera de esos conjuntos.
- Los cambios se muestran mas pequenos de lo que son: tras 5 s, un cambio del 6 % aparece como 2 a 5 %, y uno del 12 % como 7 a 12 %; con voz ligera y aguda puede quedar por debajo de la mitad.
- Lee cualquier voz, incluida la de un video u otra persona, y no puede distinguir a quien pertenece.
- Una vocal sostenida o cantada por si sola aporta poca informacion y puede estar muy equivocada.
- Las voces finas, ligeras o suaves a menudo no reciben valor; las muy agudas (por encima de 300 Hz) reciben a menudo ninguno o uno erroneo.
- En una voz sin cambios la pagina sigue indicando "mas clara" o "mas oscura" aproximadamente el 4 % del tiempo, y tras un cambio real la palabra anterior permanece unos 2,5 s de mas.
- El habla susurrada se interpreta aproximadamente un 3 % mas clara.
- Los formantes individuales no tienen los pesos correctos (F2 y F4 demasiado bajos, F3 demasiado alto).
- Requiere el sonido real hasta 5,6 kHz: una linea telefonica o un auricular en modo llamada no es suficiente.
- Un unico entrenamiento; probado en adultos. No se ha probado en ninos ni en hablantes trans o no binarios como grupo, porque no se pudieron usar grabaciones de ese tipo.
- Limitacion de licencia: los pesos son MIT, pero los datos de entrenamiento conservan sus licencias (CC0 y CC BY 4.0), lo que hay que considerar si se redistribuye o se reentrena.
- El entrenamiento no puede repetirse solo con el repositorio; `scripts/resonance/net/README.md` indica que falta.
- No es un archivo ONNX ni es utilizable fuera del lector propio de Syrinx.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el equivalente es la salida erronea o sin valor en las condiciones descritas arriba.
- Sesgos conocidos: el modelo se entrena con voz leida y de corpus publicos, con solo 353 hablantes de tono por debajo de 95 Hz entre 4.799, y las bandas de referencia derivan de 120 mujeres y 120 hombres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alice-Sabrina-Ivy/syrinx-resonance-net
- Repositorio Syrinx: https://github.com/Alice-Sabrina-Ivy/Syrinx
- LibriSpeech: https://www.openslr.org/12
- Samromur Milljon: https://huggingface.co/datasets/language-and-voice-lab/samromur_milljon
- Common Voice 22 (copia referenciada): https://huggingface.co/datasets/fsicoli/common_voice_22_0
