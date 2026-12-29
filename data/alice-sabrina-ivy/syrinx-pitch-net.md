# Alice-Sabrina-Ivy/syrinx-pitch-net

## Resumen

Syrinx pitch network (candidate 5) es una red neuronal pequena para estimacion de tono fundamental (F0) en voz humana, desarrollada por Alice-Sabrina-Ivy. Forma parte de Syrinx, una pagina de entrenamiento vocal que se ejecuta integramente en el navegador: el modelo procesa el audio en el propio dispositivo del usuario sin enviar sonido a ningun servidor.

El modelo recibe audio a 16 kHz en pasos de 25 ms y devuelve dos valores de tono (correspondientes al sonido 90 ms y 77,5 ms antes del instante mas reciente), cada uno con una medida de certeza, y ningun valor cuando no detecta voz. Esta disenado para dibujar en tiempo real una linea de tono para personas que practican voz (grave o aguda, incluida voz crepitante), no para diagnostico, identificacion de hablantes ni transcripcion melodica.

Pesa 1.572.087 parametros en un unico fichero `pitch-c5.bin` de 2.505.452 bytes en formato propio `SYXNET01` (cabecera JSON + pesos mayoritariamente de 8 bits), lo que permite ejecutarlo en WebAssembly con un coste de 11 a 25 ms de CPU por segundo de audio en escritorio. Es relevante por su enfoque de privacidad total en el cliente, su huella minima y su licencia MIT en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena de prediccion de F0 (detalles de capas no disponibles; formato propio SYXNET01) |
| Parametros totales | 1.572.087 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio a 16 kHz, un paso cada 25 ms |
| Tipos de cuantizacion | Pesos mayoritariamente de 8 bits (formato `SYXNET01`) |
| Idiomas soportados | no disponible (modelo acustico de tono, independiente del idioma) |
| Licencia | MIT para los pesos; los datos de entrenamiento conservan sus propias licencias |
| Formato de pesos | `SYXNET01` (cabecera JSON con forma, entrada y decodificador, seguida de los pesos); no es ONNX |

## Arquitectura y entrenamiento

La model card describe una red pequena que consume caracteristicas extraidas por el lector propio del proyecto (`src/net-kernel/`, `src/pitch-net/`) a partir de audio de 16 kHz en ventanas de 25 ms, y produce dos estimaciones de tono con certeza. No se detallan capas, tipo de bloque ni mecanismo de atencion; el fichero es un unico blob en formato propio que solo puede leer el runtime de Syrinx (no ONNX). El rango de salida del lector es de 30 a 700 Hz, mientras que las etiquetas de entrenamiento iban de 40 a 600 Hz.

El entrenamiento uso 134 horas de voz de 4.760 lectores: Common Voice (2.702 lectores), LibriSpeech (1.125) y Samrómur Milljón (933), con 199 lectores adicionales reservados fuera. Las etiquetas son el consenso de tres metodos (autocorrelacion y correlacion cruzada de Praat, y uno propio). Se simularon voz crepitante, duplicada y sostenida a partir del habla con pulsos conocidos, ademas de salas, microfonos, supresion de ruido y otras voces; el ruido y la musica reales provienen de MUSAN. Dos voces de CMU ARCTIC y 16 personas de OpenNeuro ds005403 disponen de laringografo para tono verdadero. El entrenamiento se realizo en 24.000 pasos para la red de partida y 12.000 pasos adicionales sobre voz duplicada uniformemente.

## Capacidades

- Estimacion de tono fundamental (F0) en voz humana en tiempo real, con dos estimaciones desfasadas (90 ms y 77,5 ms) y una medida de certeza por paso.
- Deteccion implicita de ausencia de voz: no emite valor cuando no hay voz.
- Funcionamiento integro en el navegador mediante WebAssembly, sin envio de audio a servidores (privacidad en el dispositivo).
- Manejo de voz grave y aguda, incluida voz crepitante, voz duplicada y sostenida (con rendimiento parcial en creak real).
- Tolerancia a ruido y microfonos degradados simulados.
- Extraccion de caracteristicas y lectura del peso proporcionadas por el propio proyecto Syrinx.
- No soporta tool calling, agentes, vision, audio generativo ni generacion de texto.

## Casos de uso

- Entrenamiento vocal en navegador: dibujar una linea de tono en vivo para que la persona practique tono grave, agudo o voz crepitante. El modelo es adecuado porque procesa audio a 25 ms por paso con 11-25 ms de CPU por segundo de audio y no envia el sonido fuera del dispositivo.
- Aplicaciones educativas de musica y canto con privacidad: acompanar ejercicios de afinacion sin grabar ni subir audio del usuario, usando la linea de F0 y su certeza para dar retroalimentacion visual.
- Herramientas de accesibilidad vocal: visualizar el tono de la voz en tiempo real en navegador para personas con dificultades para percibir su propia altura tonal.
- Prototipos de analisis de voz en el cliente: extraer contornos de F0 y medidas de estabilidad (caidas momentaneas, saltos de octava) para estudios o demos web sin backend.
- Registro de sesiones de practica: almacenar localmente las series de F0 con marcas de certeza para que el usuario revise su evolucion sin infraestructura de servidor.
- Investigacion sobre voz duplicada y creak: usar el modelo como referencia ligera (con las salvedades de rendimiento documentadas) para estudiar deteccion de doblado de tono y voz crepitante.
- Integracion en editores o plugins web: incrustar en paginas HTML/JS un indicador de tono antes de grabar, gracias al lector y al runtime WAsm del proyecto.

## Benchmarks y rendimiento

Se evaluo en 24 mujeres y 24 hombres de un archivo no visto antes (comparado con la version anterior de la pagina, del 26 de diciembre de 2026):

| Metrica | Mujeres | Hombres | Version previa (M/H) |
|---|---|---|---|
| Tono correcto en habla ordinaria | 97,1 % | 97,3 % | 95,8 % / 92,9 % |
| Tono incorrecto en habla ordinaria | 2,1 % | 1,9 % | 1,5 % / 3,9 % |
| Tono correcto con microfonos degradados simulados | 94 % | 90 % | 81 % / 59 % |
| Saltos de 8 semitonos o mas (veces/min) | 10,0 | 7,5 | 9,6 / 7,3 |
| Cortes de hasta 0,3 s (veces/min) | 47,2 | 44,5 | 27,9 / 20,5 |
| Tonos correctos en voz duplicada real (20 M / 14 H) | 72 % | 82 % | 12 % / 52 % |
| Tonos correctos en creak lento e irregular real (20 M / 15 H) | 29 % | 45 % | 7 % / 15 % |

Ademas, en voz duplicada uniforme real (140 mujeres, 90 hombres), la red muestra la mitad de la frecuencia en el 13,3 % / 8,5 % de los fotogramas (frente al 31,5 % / 29 % de la version anterior). En conjuntos de desarrollo, la red sola acierta dentro de un 6 % en el 98 % / 98 % de habla ordinaria (mujeres/hombres). La model card documenta incumplimientos de limites: 15,5 % en creak lento (67 % en mujeres / 49 % en hombres segun el texto, con discrepancia en la fuente), 31 % en hombres por encima de 200 Hz (9 segundos de audio, muestra insuficiente).

## Requisitos de hardware

- VRAM estimada: practicamente despreciable; el fichero de pesos pesa 2.505.452 bytes (unos 2,5 MB) y se ejecuta en CPU via WebAssembly. No se indica requisito de GPU.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabida en GPU de consumo: irrelevante; corre en CPU de escritorio y navegador (Chrome, Firefox y Node) y no se ha medido en telefonos.
- Opciones de despliegue: runtime propio de Syrinx en WebAssembly (`src/net-kernel/`, `src/pitch-net/`); no es ONNX, GGUF ni convertible directamente con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 11 a 25 ms de tiempo de CPU por segundo de audio en escritorio, dependiendo de la carga; no medido en moviles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| Syrinx pitch network (candidate 5) | 1.572.087 | `SYXNET01` (propio) | MIT (pesos) | F0 en navegador (WAsm), 2 estimaciones por paso de 25 ms |
| Praat (autocorrelacion / correlacion cruzada) | no disponible | software de escritorio | no disponible en la informacion | F0 de referencia; en voz limpia de mujeres acierta 97,8 % frente a 96,1 % de la red sola |
| Detector anterior de la pagina Syrinx | no disponible | integrado en Syrinx | MIT | Version previa; 95,8 % / 92,9 % de acierto en habla ordinaria |

No se dispone en la informacion proporcionada de otros modelos comparables de estimacion de F0 en WebAssembly.

## Limitaciones y advertencias

- Sesgos y rendimiento desigual: en voz limpia de mujeres, la red sola acierta menos que Praat (96,1 % frente a 97,8 %; error 1,8 % frente a 0,8 %). En hombres por encima de 200 Hz la muestra fue de 9 s y la linea fallo el 31 % del tiempo.
- Debil rendimiento en creak lento e irregular real: 29 % de acierto en mujeres y 45 % en hombres.
- Inestabilidad temporal: saltos de 8 semitonos o mas 10,0 / 7,5 veces por minuto y cortes de hasta 0,3 s 47,2 / 44,5 veces por minuto; parte de las pausas son propias de la voz.
- En conjuntos de desarrollo incumplio dos de los 41 limites de seguridad (error 1,00 % frente a 0,86 % en habla ordinaria de hombres; 97,32 % frente a 97,41 % en grabaciones de mujeres) y 17 de los 48 limites de doblado de tono; se usa como excepcion nombrada.
- Tono fuera de rango: las etiquetas iban de 40 a 600 Hz mientras el lector expone 30 a 700 Hz; fuera del rango de entrenamiento la precision no esta garantizada.
- Uso no previsto: no es valido para diagnostico medico, identificacion de personas ni transcripcion de melodias.
- Licencias de datos: aunque los pesos son MIT, los datos de entrenamiento tienen licencias propias (LibriSpeech CC BY 4.0, Common Voice CC0, Samrómur Milljón CC BY 4.0, CMU ARCTIC con aviso obligatorio, OpenNeuro CC0, MUSAN CC BY 4.0/CC0 seleccionados); distribuir el modelo exige respetar `CREDITS.txt`.
- Solo es util con el lector propio de Syrinx; no es un fichero ONNX y no se puede cargar con runtimes genericos.
- Rendimiento no medido en telefonos; en escritorio la latencia depende de la carga de CPU.
- No se han publicado resultados de benchmarks fuera de los descritos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Alice-Sabrina-Ivy/syrinx-pitch-net
- Repositorio Syrinx: https://github.com/Alice-Sabrina-Ivy/Syrinx
- LibriSpeech: https://www.openslr.org/12
- Samrómur Milljón: https://huggingface.co/datasets/language-and-voice-lab/samromur_milljon
- CMU ARCTIC: http://festvox.org/cmu_arctic/
- OpenNeuro ds005403 v1.0.1: doi:10.18112/openneuro.ds005403.v1.0.1
- MUSAN: https://www.openslr.org/17/
