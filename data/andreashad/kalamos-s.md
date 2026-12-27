# andreashad/kalamos-s

## Resumen

KALAMOS S es un modelo de segmentación de imágenes especializado en la detección de tinta sobre láminas planas de los papiros carbonizados de Herculano (Vesuvius Challenge). Lo desarrolla Andreas Hadjipaschalis (usuario `andreashad` en Hugging Face), y resuelve un problema muy concreto: dada una malla superficial (superficie reconstruida en formato tifxyz) y un escaneo volumétrico de 8 a 10 µm por vóxel procedente del zarr de un rollo, genera un mapa binario de tinta. Es relevante ahora porque el Vesuvius Challenge ha convertido la lectura virtual de papiros en una línea activa de investigación en visión por computador aplicada a patrimonio, y este modelo empaqueta en un único flujo una solución ligera que corre en GPU CUDA, en Mac y en CPU.

Técnicamente, KALAMOS S es un ensamblado (ensemble) de dos redes neuronales pequeñas de arquitecturas distintas: `kalamos_s_a.safetensors`, que promedia argus-v3-ik-clean de `l1t-w1n` con una red propia entrenada a partir de él, y `kalamos_s_b.safetensors`, que hace lo mismo con Rectina m6 de `evilaliv3`. El modelo se distribuye en ONNX con licencia MIT, y el repositorio ocupa 0,3 GB. Según el autor, procesa 263 cm² por minuto en una RTX PRO 6000 y alcanza un AUC de 0,832 ± 0,016 en tres rollos no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de dos redes neuronales de segmentacion (argus-v3-ik-clean y Rectina m6, combinadas con entrenamiento adicional); arquitectura interna detallada no disponible |
| Parametros totales | No disponible (repo de 0,3 GB en ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); parche de entrada efectivo no disponible |
| Tipos de cuantizacion | ONNX (formato de exportacion); cuantizaciones especificas no disponibles |
| Idiomas soportados | No disponible (modelo de imagen, no textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (`kalamos_s_a.safetensors` y `kalamos_s_b.safetensors` como artefactos de origen) |

## Arquitectura y entrenamiento

KALAMOS S combina dos detectores de tinta mediante promediado de pesos y entrenamiento posterior. La rama A parte de `l1t-w1n/argus-v3-ik-clean` y la rama B de `evilaliv3/rectina` (versión m6); en ambos casos, el autor promedia su red base con una red propia afinada sobre ella. El resultado es un par de modelos de segmentación de imágenes pequeños que operan sobre parches de la superficie del papiro y producen un mapa de probabilidad de tinta. El autor indica que la malla de superficie debe descansar sobre la lámina, y recomienda probar varios desplazamientos de profundidad (`--depth -4,-2,0,2,4`) cuando no haya certeza.

Los datos de entrenamiento provienen de los escaneos y etiquetado manual del Vesuvius Challenge y EduceLab, distribuidos bajo CC BY-NC 4.0. El detalle por rollo está en `training.json` del repositorio de GitHub. El autor señala explícitamente que no hay una partición reservada del tercio superior de un rollo del premio, y que la evaluación se hizo sobre 105 páginas de siete rollos. No se indica el número total de tokens, parches o épocas, ni si hubo etapas de refinamiento supervisado adicionales.

## Capacidades

- Segmentación de tinta sobre superficies de papiro a partir de escaneos de 8 a 10 µm por vóxel.
- Generación de mapas de probabilidad de tinta a partir de mallas tifxyz y volúmenes zarr.
- Ejecución en CUDA, en Apple Silicon (Mac) y en CPU sin GPU dedicada.
- Integración mediante CLI (`kalamos SURFACE SCAN OUT.tif --net S`) y paquete instalable vía `pip install git+https://github.com/AndreasHad04/kalamos`.
- Soporte de direcciones remotas para superficie y escaneo, sin descarga previa obligatoria de los datos.
- Barrido de profundidades (`--depth`) para tolerar imprecisión en la colocación de la mesh.
- No realiza reconocimiento de caracteres (OCR) ni transcripción: solo detecta trazos.

## Casos de uso

- **Reconstrucción de lectura de papiros de Herculano:** dado un segmento de superficie y su escaneo de 8-10 µm, el modelo genera el mapa de tinta que los investigadores usan como paso previo a la lectura manual o a un OCR posterior. Es adecuado porque está entrenado específicamente sobre el corpus del Vesuvius Challenge.
- **Pipelines de investigación en patrimonio digital:** integrado vía CLI en scripts de procesado por lotes de cientos de páginas (el autor ha evaluado 105 páginas de siete rollos), minimizando el coste de cómputo al ser un ensemble de dos redes pequeñas.
- **Procesado en estaciones de trabajo sin GPU dedicada:** el modelo corre en CPU y en Mac, lo que permite a equipos de humanidades o museos trabajar con volúmenes zarr locales sin infraestructura CUDA.
- **Validación rápida de mallas de superficie:** el barrido `--depth -4,-2,0,2,4` permite comprobar si una segmentación está bien colocada sobre la lámina antes de invertir tiempo en anotación manual.
- **Benchmarking comparativo de lectores de tinta:** el propio autor lo evalúa frente a otros lectores en OneSheet Bench, de modo que sirve como referencia reproducible para comparar métodos de segmentación de tinta.
- **Pre-etiquetado asistido para anotadores:** aunque el modelo no lee caracteres, sus mapas pueden usarse como propuesta inicial para que los expertos confirmen o descarten trazos, reduciendo el tiempo de etiquetado manual sobre nuevas páginas.

## Benchmarks y rendimiento

No se proporcionan resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K), dado que el modelo es de segmentación de imagen. Los datos disponibles son específicos de la tarea:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Prueba propia (105 paginas, 7 rollos), rollos no vistos | AUC (area bajo la ROC) | 0,832 ± 0,016 |
| Prueba propia (105 paginas, 7 rollos), rollos conocidos | AUC | 0,875 ± 0,008 |
| OneSheet Bench (terceros, lazyyboyyy) | Falsos positivos sobre papiro en blanco con 80% de tinta detectada | 15,8% |
| Rendimiento de inferencia | Superficie procesada por minuto en una RTX PRO 6000 | 263 cm²/min |

## Requisitos de hardware

- GPU recomendada por el autor: RTX PRO 6000, con 263 cm²/min de throughput en inferencia.
- El modelo puede ejecutarse en tarjetas CUDA, en Apple Silicon (Mac) y en CPU; no se especifican cifras de latencia para estas dos últimas.
- No se publica la VRAM mínima ni recomendada; el tamaño del repositorio (0,3 GB) sugiere que el modelo cabe con holgura en GPUs de consumo, pero es una estimación no confirmada por el autor.
- Despliegue: paquete Python con CLI (`kalamos`), pesos en formato ONNX; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación de imagen).
- E/S de datos: consume mallas tifxyz y volúmenes zarr; admite direcciones remotas.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| KALAMOS S (este) | Ensemble de dos redes de segmentacion de tinta | MIT | Hugging Face + GitHub | 0,832 AUC en rollos no vistos; 263 cm²/min en RTX PRO 6000 |
| KALAMOS L | Segmentador de tinta (misma familia) | No disponible en la informacion | Hugging Face (`andreashad/kalamos-l`) | Mas lento, marca menos papiro en blanco segun el autor |
| argus-v3-ik-clean (`l1t-w1n`) | Red base de deteccion de tinta | No disponible en la informacion | Hugging Face | Modelo base de la rama A |
| Rectina m6 (`evilaliv3/rectina`) | Red base de deteccion de tinta | No disponible en la informacion | Hugging Face | Modelo base de la rama B |

## Limitaciones y advertencias

- **No lee caracteres:** el modelo detecta trazos de tinta, pero no transcribe texto; el autor recomienda inspeccionar el escaneo antes de creer una letra.
- **Dependencia de la malla:** si la superficie no descansa correctamente sobre la lámina, los resultados son erróneos; hay que usar `--depth` para barrer profundidades.
- **Falsos positivos en papiro en blanco:** con el 80% de la tinta detectada, marca un 15,8% de papiro vacío como tinta en OneSheet Bench.
- **Sin partición reservada del premio:** el autor advierte que no hay un tercio superior reservado de un rollo del premio en el conjunto de entrenamiento de KALAMOS S.
- **Datos de entrenamiento bajo CC BY-NC 4.0:** aunque los pesos se publican con licencia MIT, los escaneos y etiquetas de origen (Vesuvius Challenge y EduceLab) son CC BY-NC 4.0; conviene revisar el impacto para usos comerciales derivados de esos datos.
- **Sesgos no analizados:** no se documenta análisis de sesgo ni de robustez frente a dominios distintos de los papiros de Herculano; no debe esperarse buen rendimiento fuera de ese dominio.
- **Sin datos de idiomas ni multilingüismo:** es un modelo de imagen; las etiquetas de idioma no están disponibles ni son aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/andreashad/kalamos-s
- KALAMOS L (modelo hermano): https://huggingface.co/andreashad/kalamos-l
- Repositorio GitHub: https://github.com/AndreasHad04/kalamos
- Releases y pesos: https://github.com/AndreasHad04/kalamos/releases/latest
- JSON de entrenamiento (por rollo): https://github.com/AndreasHad04/kalamos/blob/main/training.json
- Demo comparativa en navegador: https://andreashad04.github.io/kalamos/
- Documentacion de OneSheet Bench (lectura de tinta): https://github.com/praysimanjuntak/onesheet/blob/main/docs/ink.md
- Modelo base rama A: https://huggingface.co/l1t-w1n/argus-v3-ik-clean
- Modelo base rama B: https://huggingface.co/evilaliv3/rectina
- Vesuvius Challenge (contexto de datos): no se proporciona URL en la informacion disponible
