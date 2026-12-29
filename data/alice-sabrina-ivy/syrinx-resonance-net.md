# Alice-Sabrina-Ivy/syrinx-resonance-net

## Resumen

Syrinx resonance net (P1) es una red neuronal pequena publicada por Alice-Sabrina-Ivy que integra la página de entrenamiento vocal Syrinx, una aplicación web que se ejecuta en el navegador del usuario sin enviar sonido a ningún servidor. El modelo recibe audio de 16 kHz (banda de 150 a 5.600 Hz, un paso cada 20 ms) y estima la posición global de los formantes (F1 a F4 con pesos 0,15 / 0,25 / 0,30 / 0,30 en escala logarítmica) junto con una medida de confianza. Su propósito es mostrar al usuario si su voz se ha vuelto más oscura o más clara respecto a su propio punto de partida.

El modelo es relevante por su enfoque de despliegue extremo: pesa 2.223.475 parámetros en un archivo binario de 2.512.368 bytes con cuantización mayoritariamente de 8 bits y un formato propio (`SYXNET01`), no ONNX. No es un modelo generalista de IA: solo funciona con el lector propio del proyecto Syrinx (`src/net-kernel/`, `src/resonance-net/`) y se carga desde un commit fijado verificando tamaño y hash sha256. La licencia de los pesos es MIT, pero los datos de entrenamiento conservan sus licencias originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña con formato de pesos propio `SYXNET01` (cabecera JSON con forma, entrada, escala y regla de lectura); tipo de capas no disponible |
| Parámetros totales | 2.223.475 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: procesa ventanas de audio de 20 ms con entrada de 16 kHz (150-5.600 Hz) |
| Tipos de cuantización | Mayoritariamente 8 bits (pesos en formato binario propietario) |
| Idiomas soportados | No disponibles (el modelo procesa voz, independiente del idioma) |
| Licencia | MIT para los pesos; los datos de entrenamiento mantienen sus licencias (CC0, CC BY 4.0) |
| Formato de pesos | `SYXNET01` (archivo `resonance-p1-a.bin`, 2.512.368 bytes, sha256 `863675ca1ec8f99bcef1ef8eb75208ec64a5cea7ef862d8852cbc613980a19e8`) |

## Arquitectura y entrenamiento

La documentación no detalla la arquitectura interna más allá de describirla como una red pequeña con pesos mayoritariamente de 8 bits y un formato de lectura propio. La entrada es audio de 16 kHz limitado a 150-5.600 Hz con un paso temporal de 20 ms; la salida es la posición agregada de los formantes F1-F4 (pesos 0,15, 0,25, 0,30 y 0,30 en logaritmo natural) y un indicador de confianza.

El entrenamiento usó habla de 4.799 locutores: 2.685 de Common Voice 22 (50 % de los ejemplos, CC0), 1.140 de LibriSpeech (35 %, CC BY 4.0) y 974 de Samrómur Milljón (15 %, CC BY 4.0); 160 locutores se reservaron como conjunto de exclusión y 353 de los usados tenían tono fundamental por debajo de 95 Hz. Cada ejemplo consistía en el habla de una misma persona con los formantes desplazados una cantidad conocida y el tono modificado de forma independiente, simulando salas, micrófonos, supresión de ruido, voces creaky y otras voces. Se entrenaron 24.000 pasos para la red inicial y 8.000 adicionales con habla cuyo tono cambia mientras los formantes permanecen fijos. Los ruidos de los silencios se generaron de forma sintética (ruido coloreado, zumbido), sin grabaciones. El repositorio solo contiene números ajustados, no grabaciones.

## Capacidades

- Estimación de la posición global de los formantes F1 a F4 a partir de audio de 16 kHz, con salida ponderada en escala logarítmica.
- Estimación de confianza asociada a cada lectura, que la página usa para mostrar un valor aproximado en color más claro cuando la certeza es baja.
- Detección de cambios relativos de brillo u oscuridad de la voz respecto al punto de partida del propio usuario.
- Ejecución local en el navegador vía WebAssembly, sin enviar audio fuera del dispositivo.
- Procesamiento con coste de aproximadamente 30 ms de tiempo de CPU por segundo de audio en Chrome de escritorio (26-33 ms en un equipo con carga); no medido en móviles.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un regresor de características acústicas.

## Casos de uso

- Entrenamiento vocal en navegador: la página Syrinx compara la lectura actual con la inicial del usuario para indicar si la voz se ha vuelto más oscura o más clara, con la red ejecutándose íntegramente en el dispositivo.
- Herramientas de biofeedback vocal para logopedas o profesores de canto: permiten seguir la evolución de la posición de los formantes a lo largo de una sesión sin subir audio a la nube, lo que simplifica el cumplimiento de privacidad.
- Aplicaciones educativas de acústica del habla: visualización en tiempo real de cómo cambian los formantes al variar la articulación, usando el modelo como estimador ligero en el cliente.
- Demos web de procesamiento de voz en el edge: el formato de 2,5 MB y la cuantización de 8 bits permiten incluirlo en una aplicación WebAssembly con coste de descarga mínimo.
- Pruebas de Investigación reproducibles sobre estimación de longitud de tracto vocal: el repositorio publica los pesos, el hash y los datos de evaluación, aunque la evaluación se hizo a nivel de página y no del modelo aislado.
- Integración en pipelines de análisis de voz offline dentro del proyecto Syrinx: el lector propio (`src/net-kernel/`, `src/resonance-net/`) carga el archivo desde un commit fijado y verifica tamaño y sha256, lo que permite despliegues deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una evaluación propia del sistema, medida en la página y comparada con la versión anterior:

| Métrica (mujeres / hombres) | Red P1 | Página anterior |
|---|---|---|
| Error medio (RMS) en cambios conocidos de brillo/oscuridad (24+24 locutores no vistos) | 5,2 % / 4,7 % | 8,8 % / 8,5 % |
| Cambio real mostrado en sonido limpio | 94 % / 89 % | 72 % / 63 % |
| Lectura a plena fuerza en sonido cotidiano | 90 % / 93 % | no disponible |
| Valor aproximado en sonido cotidiano (error entonces de 7,7 % / 4,0 %) | 6 % / 1 % | no disponible |
| Error > 8 % en sonido cotidiano (conjuntos de desarrollo) | 1,6 % / 0,6 % | no disponible |
| Proporción de un cambio real que se muestra (conjuntos de desarrollo) | 0,82 / 0,88 | no disponible |
| Oscilación en voz sin cambios, 90 s | 1,4 % / 1,3 % | no disponible |
| Falso cambio al variar el tono de 100 a 230 Hz con el mismo tracto (medianas) | -0,4 a +1,6 % | no disponible |

La model card indica además que en los conjuntos de desarrollo la red no superó 11 de los límites de su plan de evaluación, y que el error comparado con la red anterior fue de 1,03 / 1,00 veces.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo pesa 2,5 MB en disco y se ejecuta en CPU.
- Coste de cómputo documentado: aproximadamente 30 ms de tiempo de CPU por segundo de audio en Chrome de escritorio (rango 26-33 ms en un equipo con carga); no medido en teléfonos.
- GPU recomendadas: no aplica; el despliegue previsto es CPU en navegador.
- Cabe en cualquier dispositivo capaz de ejecutar WebAssembly, incluidos equipos de consumidor; no se documentan requisitos mínimos de memoria.
- Opciones de despliegue: exclusivamente con el lector propio de Syrinx (`src/net-kernel/`, `src/resonance-net/`); no es un archivo ONNX y no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: ratio de tiempo de CPU documentado arriba; no hay otras cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La propia model card menciona dos variantes internas del mismo proyecto:

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Syrinx resonance net (P1) | 2.223.475 | Audio 16 kHz, ventanas de 20 ms | Error de 5,2 % / 4,7 % en cambios conocidos; no pasa 11 límites del plan en desarrollo | MIT (pesos) | Hugging Face y repositorio Syrinx |
| Red anterior del proyecto | no disponible | no disponible | Error de 8,8 % / 8,5 % en la misma prueba | no disponible | no disponible |
| P3 (alternativa del plan de evaluación) | no disponible | no disponible | No pasa 7 límites, pero falla más de 8 % en el 2,6 % / 1,3 % del sonido cotidiano | no disponible | no disponible |

## Limitaciones y advertencias

- Los cambios reales se muestran más pequeños de lo que son: a los 5 s un cambio del 6 % aparece como 2-5 % y uno del 12 % como 7-12 %; en voces ligeras y agudas puede quedar por debajo de la mitad.
- El modelo lee cualquier voz, incluida la de un vídeo u otra persona, y no puede identificar a quién pertenece.
- Una sola vocal sostenida o cantada aporta poca información y puede dar lecturas muy erróneas.
- En voces finas, ligeras o suaves, y en una palabra repetida una y otra vez, la red suele mostrar poca confianza y la página presenta un valor aproximado (error declarado de hasta 12 % en lugar de 5 %); en la palabra repetida esos valores fallan un 16,7 % / 10,7 % (más del doble o casi el doble de lo declarado), frente a un 6,6 % / 5,6 % en otras once clases de voz. Las voces muy agudas (más de 300 Hz) a menudo no obtienen lectura o la obtienen errónea.
- Cuando una persona sube su propia voz, el marcador se mueve menos que en la lectura anterior (+1,9 / +3,1 frente a +2,8 / +7,5 %), y no se sabe cuál está más cerca de la verdad.
- Al pasar solo de un tono bajo a uno alto en una única vocal, puede leerse un cambio que los formantes medidos no muestran (la "a" de mujeres 5,7 % demasiado baja, la "o" de hombres 7,5 % demasiado alta).
- En voz sin cambios la página sigue diciendo "más clara" o "más oscura" en torno al 4 % del tiempo.
- En los conjuntos de desarrollo no pasó 11 de los límites de su plan de evaluación; el propio autor indica que su estudio no demuestra que lea cambios mejor que la red anterior (error 1,03 / 1,00 veces).
- La evaluación se realizó a nivel de la página y frente a su versión anterior, no sobre el modelo aislado, y la model card advierte de que los límites no superados son propios de la red.
- Advertencia explícita del autor: la posición en la escala es una estimación; no dice nada sobre el sexo o género de una persona ni constituye una medición del tracto vocal.
- La licencia MIT cubre los pesos, pero los datos de entrenamiento mantienen sus licencias (CC0 para Common Voice 22, CC BY 4.0 para LibriSpeech y Samrómur Milljón), por lo que conviene revisar las obligaciones derivadas de los datos.
- Uso práctico restringido: el archivo solo es útil con el lector propio del proyecto Syrinx y no puede cargarse con ONNX, llama.cpp u otros formatos estándar; requiere cargarlo desde un commit fijado y verificar tamaño y sha256.

## Enlaces

- Hugging Face: https://huggingface.co/Alice-Sabrina-Ivy/syrinx-resonance-net
- Repositorio Syrinx: https://github.com/Alice-Sabrina-Ivy/Syrinx
- LibriSpeech (OpenSLR 12): https://www.openslr.org/12
- Samrómur Milljón: https://huggingface.co/datasets/language-and-voice-lab/samromur_milljon
- Common Voice 22 (copia usada): `fsicoli/common_voice_22_0`
- Resultados de la comprobación cerrada: `measurements/closed-check-2026-12-26.md` en el repositorio Syrinx
- Hashes y archivo: `resonance-p1-a.bin`, sha256 `863675ca1ec8f99bcef1ef8eb75208ec64a5cea7ef862d8852cbc613980a19e8`
