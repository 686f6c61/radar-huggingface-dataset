# Lucasgitguy-co/LvW-DeCrackle

## Resumen

LvW-DeCrackle es un modelo de restauracion de audio en streaming desarrollado por Lucasgitguy-co, disenado para eliminar clicks, crackle, ruido superficial, rumble y hiss de grabaciones digitalizadas de discos de vinilo, shellac y cintas. Se distribuye en formato ONNX y safetensors, con un kernel WebAssembly escrito a mano que permite ejecutarlo dentro de un AudioWorklet de Web Audio con 10,7 ms de latencia a 48 kHz.

El modelo tiene 313.505 parametros y esta pensado para integrarse en reproductores de vinilo y cintas basados en navegador, asi como en efectos de pista de limpieza en aplicaciones de audio. Es relevante porque aborda la restauracion de audio historico en el navegador sin dependencias nativas, aunque el propio autor reconoce que el modelo no supero su criterio de aceptacion (gate) en la metrica sintetica de mejora SI-SDR (+5,35 dB frente al objetivo de 6 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de audio en streaming (detalles de capas no disponibles) |
| Parametros totales | 313.505 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming; ventana de 384 + 128 muestras, 10,7 ms a 48 kHz) |
| Tipos de cuantizacion | fp16 (pesos finales en `model.safetensors`); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX; kernel WebAssembly incluido en un unico archivo JavaScript |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de describirla como un modelo pequeno de streaming para restauracion de audio, ejecutable en un AudioWorklet con latencia de 10,7 ms (bloques de 384 + 128 muestras a 48 kHz). Los pesos finales son fp16 y el modelo se distribuye tambien en ONNX y como un unico archivo JavaScript con los pesos y un kernel WebAssembly escrito a mano.

El entrenamiento incluyo una correccion v2 consistente en entrenar con ejemplos filtrados en paso bajo despues del dano. No se especifican el numero de tokens ni la composicion completa del dataset, aunque la evaluacion usa musica CC con dano sintetico y dano real CC0 (200 clips) y 20 archivos reales congelados. No se menciona RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Eliminacion de clicks y crackle en grabaciones de vinilo, shellac y cintas.
- Reduccion de ruido superficial, rumble y hiss.
- Procesamiento de audio en streaming con latencia de 10,7 ms a 48 kHz en estéreo.
- Ejecucion en navegador mediante AudioWorklet y WebAssembly, sin dependencias nativas.
- Integracion como efecto de pista de limpieza en aplicaciones de audio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de audio, no de texto).

## Casos de uso

- Limpieza de digitalizaciones de discos de vinilo en el navegador: el modelo elimina clicks y crackle en tiempo real dentro de un AudioWorklet, adecuado para reproductores web que quieran ofrecer una funcion "Clean my rip" sin backend.
- Restauracion de grabaciones historicas de shellac y cilindros de fonografo: en las 20 pistas reales de prueba redujo los clicks por minuto de 29,7 de entrada a 20,2, frente a 86,7 del baseline de filtro de mediana.
- Reduccion de hiss en transfers de cinta: el suelo de hiss en la banda de 4-16 kHz bajo a -90,3 dB frente a -85,9 dB de entrada y -85,0 dB del baseline.
- Efecto de pista en aplicaciones de edicion de audio (como bumva): el modelo puede aplicarse como efecto "Clean vinyl/tape" sobre pistas ya cargadas.
- Reproductores de cassette deck basados en web: integracion directa en el pipeline de audio del navegador con latencia inferior a 20 ms.
- Procesamiento por lotes de archivos de audio en servidor mediante ONNX: al estar disponible en formato ONNX, puede ejecutarse en pipelines de restauracion fuera del navegador.
- Prototipado de cadenas de restauracion en investigacion: el modelo sirve como componente ligero de referencia para comparar con declickers clasicos como el filtro de mediana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset: musica CC retenida con dano sintetico y dano real CC0, 200 clips):

| Gate | Objetivo | Resultado | Estado |
|---|---|---|---|
| Clicks por minuto en rips reales (20 archivos congelados) | inferior al baseline de filtro de mediana | 20,2 (baseline 86,7; entrada 29,7) | pasa |
| Suelo de hiss en rips reales, 4-16 kHz | inferior al baseline de filtro de mediana | -90,3 dB (baseline -85,0; entrada -85,9) | pasa |
| Test de escucha ciego, 12 clips reales | modelo elegido sobre la entrada en 9 o mas | no realizado todavia | pendiente |
| Dano sintetico en musica retenida, 200 clips | mejora SI-SDR de 6 dB o mas | +5,35 dB (12,68 a 18,04) | falla |
| Paso de musica limpia, 60 clips de 10 s | 30 dB SI-SDR o mas | media 49,2 dB, mediana 54,1; 8 clips por debajo de 30, peor 12,5 | falla |
| CPU en AudioWorklet de Chromium, estereo 48 kHz | menos del 15 % de un nucleo M4 | 1,55 % | pasa |
| Latencia | 20 ms o menos | 384 + 128 muestras, 10,7 ms a 48 kHz | pasa |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 313.505 parametros en fp16 el modelo ocupa menos de 1 MB de pesos, por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU; el autor reporta 1,55 % de un nucleo M4 en CPU dentro de Chromium.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo esta disenado para ejecutarse en CPU.
- Opciones de despliegue: AudioWorklet de Web Audio con WebAssembly (navegador), ONNX Runtime, y safetensors para otros runtimes.
- Latencia y throughput estimados: 10,7 ms de latencia a 48 kHz en estereo; consumo de CPU del 1,55 % de un nucleo M4 en Chromium.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-DeCrackle | 313.505 | 384 + 128 muestras (10,7 ms a 48 kHz) | +5,35 dB SI-SDR en dano sintetico; 20,2 clicks/min en rips reales | Apache 2.0 | Hugging Face, ONNX, safetensors |
| Filtro de mediana (baseline) | no aplica | no aplica | 86,7 clicks/min en rips reales; -85,0 dB hiss | no aplica | implementacion clasica |
| Entrada sin procesar | no aplica | no aplica | 29,7 clicks/min en rips reales; -85,9 dB hiss | no aplica | no aplica |

No se dispone de comparativas con otros modelos neuronales de restauracion de audio en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no supero su gate de SI-SDR sintetico (+5,35 dB frente a 6 dB) y fallo el gate de paso de musica limpia (8 de 60 clips por debajo de 30 dB, peor caso 12,5 dB).
- El test de escucha ciego no se ha realizado todavia; parte de la reduccion de hiss en rips reales podria deberse a que el modelo confunde agudos de la musica con hiss.
- Los clips limpios que fallan son aquellos con pocos agudos; el modelo toma parte de esos agudos como hiss (error cercano al nivel de musica por encima de 2 kHz).
- En el peor clip, el filtro de rumble se activa bajo graves; el autor recomienda activar la opcion solo en rips que lo necesiten, no en musica ya limpia.
- El conjunto de test real no es completamente ciego: la correccion v2 se eligio tras observar una vez los resultados por archivo de v1.
- Algunos clips del test de escucha provienen de archivos que el modelo apenas modifica, por lo que la eleccion en esos clips es casi aleatoria.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta validado para produccion segun los propios gates del autor.
- Riesgo de alucinacion no aplica (modelo de audio), pero si riesgo de artefactos y de eliminacion de contenido musical legitimo.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-DeCrackle
- Repositorio GitHub: https://github.com/Gitguy268/lvw-decrackle
- Reproductor de vinilo: https://github.com/Gitguy268/ultra-realistic-vinyl-player
- Cassette deck: https://github.com/Gitguy268/ultra-realistic-cassette-deck
- bumva: https://github.com/Gitguy268/bumva
