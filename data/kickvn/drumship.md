# kickvn/drumship

## Resumen

DrumShip es un conjunto de modelos ONNX orientados a la separación de fuentes de audio centradas en la batería y al seguimiento de pulsos (beat tracking). Lo desarrolla el autor kickvn como componente interno del plugin DrumShip de KICK, y se publica en Hugging Face con un tamaño total de repositorio de 0,3 GB. El paquete no es un único modelo, sino cuatro artefactos especializados que cubren la extracción de batería desde espectrograma y desde forma de onda, la descomposición de la batería en cinco subfuentes y la detección de tiempos fuertes.

El problema que resuelve es el típico de las herramientas de producción musical y análisis de audio: aislar la pista de batería de una mezcla estéreo y desglosarla en componentes (bombo, caja, toms, hi-hat y platillos) para su posterior procesado. La relevancia actual radica en que se distribuye en formato ONNX, lo que permite ejecución con ONNX Runtime en CPU y, en el caso de `parts.onnx`, también mediante DirectML, sin necesidad de GPU dedicada ni de un stack de Python pesado.

Los modelos están entrenados sobre arquitecturas conocidas de la literatura de separación de fuentes (SCNet, HT-Demucs, MDX23C y Beat This!) y se ofrecen como pesos derivados. No se documentan parámetros totales, longitud de contexto ni idiomas, ya que no son modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de separación de fuentes y beat tracking exportadas a ONNX (SCNet Small, HT-Demucs FT, MDX23C/DrumSep y Beat This! small0 según el fichero) |
| Parametros totales | No disponible (tamaños de fichero: 8 MB, 23 MB, 89 MB y 219 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada por ventanas de audio) |
| Tipos de cuantizacion | Pesos grandes almacenados en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (modelo de audio) |
| Licencia | Mixta: MIT (`drums.onnx`, `beats.onnx`), uso solo científico (`drums2.onnx`), CC BY-NC-SA 4.0 (`parts.onnx`). Detalle en `NOTICE.txt` |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro modelos con propósitos y orígenes distintos. `drums.onnx` (23 MB) deriva de SCNet Small y opera sobre espectrogramas para extraer la batería de una canción. `drums2.onnx` (89 MB) deriva de HT-Demucs FT en su variante de batería y trabaja directamente sobre la forma de onda, con entrada `mix` y salida `stems`. `parts.onnx` (219 MB) procede del modelo DrumSep de cinco fuentes (MDX23C) de jarredou, a partir de la copia publicada por Intel, y descompone la batería en bombo, caja, toms, hi-hat y platillos. `beats.onnx` (8 MB) deriva de Beat This! small0 y detecta pulsos y tiempos fuertes a partir de audio mono de 22,05 kHz, con salida `beat` y `down` a 50 fps.

El pipeline del plugin combina los dos primeros: mezcla un 40 % de `drums.onnx` con un 60 % de `drums2.onnx`. Sobre 14 clips de 12 segundos, esa combinación reporta 11,4 dB de SDR para la pista de batería. Para `parts.onnx` se detallan las interfaces: entrada `spec` de forma `[1, 2050, 512, 2]` (44,1 kHz estéreo, FFT de 2048, hop de 512, ventana Hann periódica, padding reflectante, fila `2 * bin + channel`, columna por frame, último eje real e imaginario) y salida `stems` de forma `[1, 5, 2050, 512, 2]`. En DirectML debe activarse `ep.dml.disable_graph_fusion` a `1`. No se documentan datos de entrenamiento, número de tokens ni procesos de ajuste fino propios por parte de kickvn.

## Capacidades

- Separación de la pista de batería a partir de una mezcla musical, con dos rutas alternativas: desde espectrograma (`drums.onnx`) y desde forma de onda (`drums2.onnx`).
- Mezcla ponderada de ambos modelos de batería para mejorar la salida (40 % / 60 %), con 11,4 dB de SDR reportado en 14 clips de 12 segundos.
- Descomposición de la batería en cinco subfuentes: bombo, caja, toms, hi-hat y platillos (`parts.onnx`).
- Detección de pulsos y tiempos fuertes (`beats.onnx`), con salida a 50 fps sobre audio mono de 22,05 kHz.
- Ejecución en CPU con ONNX Runtime 1.17.3; `parts.onnx` admite además DirectML.
- No es un modelo generativo: no produce texto, código ni capacidades multimodales.

## Casos de uso

- Extracción de pista de batería para mezcla y remezcla: usar `drums.onnx` y `drums2.onnx` combinados (40/60) para obtener una pista aislada de batería con 11,4 dB de SDR, adecuada como base para edición, reamping o sustitución de muestras en un DAW.
- Reemplazo de batería por muestras: aplicar `parts.onnx` para separar bombo, caja, toms, hi-hat y platillos y sustituir cada elemento de forma independiente, manteniendo el resto de la mezcla intacta.
- Transcripción rítmica y anotación automática: emplear `beats.onnx` para obtener pulsos y tiempos fuertes a 50 fps y sincronizar partituras, grids de DAW o anotaciones de estructura musical.
- Análisis musical a escala: procesar grandes catálogos en CPU con ONNX Runtime para extraer características rítmicas y de percusión sin depender de GPUs.
- Integración en plugins de audio en tiempo de ejecución: al distribuirse como ONNX, los modelos pueden embeberse en un plugin de escritorio y ejecutarse en CPU o en DirectML sin stack de Python.
- Herramientas de práctica para bateristas: combinar la separación de batería con `beats.onnx` para generar una versión de la canción sin batería y una guía de pulsos superpuesta.
- Investigación en separación de fuentes: los pesos sirven como baseline reproducible con licencias identificables por componente (MIT, uso científico, CC BY-NC-SA 4.0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible, salvo la métrica propia reportada en la model card: 11,4 dB de SDR para la batería al mezclar `drums.onnx` (40 %) y `drums2.onnx` (60 %) sobre 14 clips de 12 segundos.

| Metrica | Valor | Condiciones |
|---|---|---|
| SDR de batería | 11,4 dB | Mezcla 40 % `drums.onnx` + 60 % `drums2.onnx`, 14 clips de 12 s |

## Requisitos de hardware

- VRAM estimada: no disponible. Los modelos están pensados para ejecución en CPU; el mayor (219 MB) cabe holgadamente en memoria de sistema.
- GPU recomendadas: DirectML está probado con `parts.onnx`; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, presumiblemente en cualquier GPU compatible con DirectML dado el tamaño de los pesos (máximo 219 MB), aunque no se publican mediciones.
- Opciones de despliegue: ONNX Runtime 1.17.3 en CPU; DirectML para `parts.onnx` (con `ep.dml.disable_graph_fusion` a `1`). No se documentan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|
| DrumShip (`drums.onnx`) | Separación de batería desde espectrograma (SCNet Small) | 23 MB | MIT | Hugging Face, ONNX |
| DrumShip (`drums2.onnx`) | Separación de batería desde forma de onda (HT-Demucs FT) | 89 MB | Uso científico | Hugging Face, ONNX |
| DrumShip (`parts.onnx`) | Separación de batería en 5 subfuentes (MDX23C/DrumSep) | 219 MB | CC BY-NC-SA 4.0 | Hugging Face, ONNX |
| DrumShip (`beats.onnx`) | Beat tracking (Beat This! small0) | 8 MB | MIT | Hugging Face, ONNX |

No se dispone de resultados de benchmarks comparativos con otros modelos de la categoría en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Licencias heterogéneas: `drums2.onnx` está restringido a fines científicos según los autores de Demucs, y `parts.onnx` es CC BY-NC-SA 4.0, por lo que no todo el paquete es apto para uso comercial. Es obligatorio leer `NOTICE.txt` antes de cualquier despliegue.
- El modelo no publica datos de entrenamiento ni métricas detalladas por subfuente; solo se reporta SDR de batería en un conjunto propio de 14 clips de 12 s.
- Al derivar de modelos de terceros, la calidad depende de las arquitecturas originales (SCNet, HT-Demucs, MDX23C, Beat This!) y no de un entrenamiento propio documentado.
- `parts.onnx` requiere preprocesado específico (FFT 2048, hop 512, ventana Hann periódica, padding reflectante, formato de entrada `[1, 2050, 512, 2]`) y en DirectML necesita desactivar la fusión de grafos.
- No se documentan sesgos, comportamiento ante géneros musicales concretos ni robustez frente a audio con reverberación o mezclas no convencionales.
- La ejecución de `drums.onnx` solo se ha probado en CPU con ONNX Runtime 1.17.3; `drums2.onnx` y `beats.onnx` no indican plataformas probadas.
- El pipeline combina dos modelos de batería con una ponderación fija (40/60), lo que puede no ser óptimo para todas las mezclas.

## Enlaces

- Hugging Face: https://huggingface.co/kickvn/drumship
- NOTICE.txt (licencias): https://huggingface.co/kickvn/drumship/blob/main/NOTICE.txt
- SCNet (base de `drums.onnx`): https://github.com/starrytong/SCNet
- Demucs (base de `drums2.onnx`): https://github.com/facebookresearch/demucs
- Aclaración de licencia de Demucs: https://github.com/facebookresearch/demucs/issues/327
- Intel/drumsep_mdx23c_jarredou_openvino (base de `parts.onnx`): https://huggingface.co/Intel/drumsep_mdx23c_jarredou_openvino
- Beat This! (base de `beats.onnx`): https://github.com/CPJKU/beat_this
