# Mokado/MK-Stems-models

## Resumen

MK-Stems-models es un repositorio de modelos de separacion de fuentes musicales (music source separation) en formato ONNX FP16, publicado por Mokado (Mokado Audio) para su plugin gratuito MK-Stems (VST3 para Windows). El repositorio no contiene modelos propios: redistribuye conversiones a ONNX de modelos abiertos de terceros basados en las arquitecturas BS-RoFormer y Mel-Band RoFormer, propuestas por Lu, Wang, Kong y Hung (ByteDance, 2023), sin reentrenamiento.

El paquete cubre cuatro tareas concretas: separacion de voz (dos variantes, Mel-Band RoFormer de KimberleyJSN y BS-RoFormer ft1 de anvuew), eliminacion de reverb (Mel-Band RoFormer Dereverb de anvuew) y separacion en seis pistas (BS-RoFormer SW 6 stems, atribuido a jarredou a traves de un espejo de koidn). El repo ocupa 1,4 GB y esta pensado para inferencia local en escritorio mediante ONNX Runtime, no para entrenamiento ni para despliegue en servidor.

Su relevancia es practica: empaqueta en un unico origen modelos dispersos entre varios autores y licencias, con verificacion SHA-256 desde el plugin, y facilita la separacion de stems en produccion musical y postproduccion sin depender de servicios en la nube. Al ser conversiones a FP16, el coste de almacenamiento y memoria se reduce frente a los pesos originales en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer y Mel-Band RoFormer (transformer con atencion por bandas, segun Lu, Wang, Kong y Hung, ByteDance, 2023) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio, no de texto; procesan segmentos de audio, tamano no especificado) |
| Tipos de cuantizacion | FP16 (conversion ONNX en media precision) |
| Idiomas soportados | no disponible (modelos de audio, independientes del idioma) |
| Licencia | Mixta: MIT (KimberleyJSN), GPL-3.0 (anvuew), no declarada (SW 6 stems); empaquetado bajo "mixed-see-credits" |
| Formato de pesos | ONNX (FP16); archivos `*_fp16.*` dentro del repo |
| Tamano del repositorio | 1,4 GB |
| Pipeline declarado | no disponible |
| Autoria de los modelos | KimberleyJSN, anvuew, jarredou (atribuido); conversion: Mokado Audio |
| Codigo de conversion | Carpeta `conversao/` (`exportar_modelos.py`, `roformer_onnx.py`, `kim_onnx.py`, `mokado_engine.py`) |

## Arquitectura y entrenamiento

Los modelos subyacentes emplean las arquitecturas BS-RoFormer y Mel-Band RoFormer, que aplican atencion transformer sobre representaciones espectrales organizadas por bandas de frecuencia en lugar de sobre tramas completas. Esto reduce el coste computacional de la atencion en senales de audio largas y permite separar fuentes con resolucion frecuencial fina. La implementacion de referencia abierta deriva de lucidrains/BS-RoFormer y de python-audio-separator (ambas MIT).

Mokado no ha entrenado ni ajustado ninguno de los modelos: el proceso descrito consiste en cargar los pesos originales con la arquitectura de python-audio-separator (`mokado_engine.py`) y exportarlos a ONNX en FP16 (`exportar_modelos.py`, `roformer_onnx.py`, `kim_onnx.py`). No se especifican en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion de los datasets ni si hubo fases de refinamiento o RLHF; estos modelos de separacion no emplean alineamiento por preferencias.

## Capacidades

- Separacion de voz y acompanamiento (vocals): dos variantes, Mel-Band RoFormer Vocals (KimberleyJSN) y BS-RoFormer Vocals ft1 (anvuew).
- Eliminacion de reverb (dereverb): Mel-Band RoFormer Dereverb (anvuew).
- Separacion en seis pistas (6 stems): BS-RoFormer SW 6 stems (atribuido a jarredou).
- Inferencia en local via ONNX Runtime, en escritorio y sin conexion.
- Verificacion de integridad de pesos mediante SHA-256 desde el plugin MK-Stems.
- Distribucion en formato VST3 para Windows a traves del plugin gratuito MK-Stems.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo: es exclusivamente un conjunto de modelos de separacion.

## Casos de uso

- Produccion musical y mezcla: extraer la pista vocal y la instrumentacion para remezclar, aplicar procesado independiente o crear versiones instrumentales con los modelos de vocals en ONNX sobre sessione de DAW con el plugin VST3.
- Limpieza de grabaciones con reverb: el modelo Dereverb reduce la reverberacion de tomas de voz o instrumentos antes de mezclar o de aplicar denoise, util en postproduccion de podcasts y locuciones.
- Remasterizacion y reedicion de catalogo: la separacion en seis pistas permite aislar componentes (bateria, bajo, guitarras, etc.) para retocar volúmenes o reequilibrar mezclas híbridas en un DAW.
- Karaoke y versiones instrumentales: eliminacion de la voz con las variantes de vocals, integrando el modelo en un pipeline offline que procesa lotes de canciones sin enviar audio a servidores externos.
- Educacion musical y analisis: aislamiento de instrumentos para transcripcion, estudio de arreglos o creacion de material didactico, usando los stems separados como entrada de herramientas de analisis.
- Herramientas de escritorio para terceros: integracion de los ONNX en aplicaciones Windows mediante ONNX Runtime, aprovechando el formato FP16 para reducir el peso del instalador y la memoria en GPU de gama media.
- Sincronizacion labial y doblaje: obtener una pista vocal limpia y sin reverb como base para procesos de re-doblaje o generacion de video, manteniendo el procesado en local por motivos de derechos de autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 1,4 GB en disco; cada modelo concreto ocupa una fraccion de ese total, aunque el desglose por archivo no esta disponible.
- GPU recomendada: no disponible; al ser modelos ONNX en FP16, cabe esperar ejecucion en GPU de consumo con soporte de FP16 (por ejemplo, gamas RTX con Tensor Cores), aunque no se especifican modelos concretos.
- No se indica si la inferencia en CPU es viable ni el tiempo de procesado por minuto de audio.
- Opciones de despliegue: ONNX Runtime (motor del plugin MK-Stems) y, por extension, cualquier runtime compatible con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- El plugin que consume estos modelos es VST3 para Windows, lo que condiciona el contexto de despliegue a ese sistema operativo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MK-Stems-models (este repo) | BS-RoFormer y Mel-Band RoFormer, ONNX FP16 | Vocals, dereverb, 6 stems | Mixta (MIT, GPL-3.0, no declarada) | Hugging Face, plugin VST3 Windows |
| KimberleyJSN/melbandroformer | Mel-Band RoFormer | Vocals | MIT | Hugging Face |
| anvuew/BS-RoFormer | BS-RoFormer | Vocals | GPL-3.0 | Hugging Face |
| anvuew/dereverb_mel_band_roformer | Mel-Band RoFormer | Dereverb | GPL-3.0 | Hugging Face |
| koidn/BS-RoFormer-SW-6stem | BS-RoFormer | 6 stems | No declarada | Hugging Face (espejo) |

No se dispone de datos de parametros ni de metricas comparativas (SDR, SI-SIR, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencias heterogeneas: las conversiones de anvuew son obras derivadas y quedan bajo GPL-3.0, lo que impone obligaciones de copyleft si se redistribuyen o se integran en productos propietarios.
- El modelo SW 6 stems no tiene licencia declarada y su origen no puede confirmarse; su uso comercial presenta riesgo legal no resuelto.
- El empaquetado global se etiqueta como "mixed-see-credits"; hay que revisar `CREDITOS_E_LICENCAS.txt` y `LICENCIAS_TERCEIROS.txt` antes de cualquier uso.
- No hay datos de rendimiento publicados ni de calidad de separacion en este repositorio; la conversion a FP16 puede introducir pequenas perdidas frente a los pesos originales, no cuantificadas.
- El plugin asociado es exclusivamente VST3 para Windows; fuera de ese entorno el uso depende de integrar manualmente los ONNX.
- No se especifican los segmentos de audio maximos ni la memoria requerida por modelo, por lo que el dimensionado en produccion requiere pruebas propias.
- Al ser modelos de audio, no aplican consideraciones de sesgo linguistico ni de alucinacion textual, pero si posibles artefactos de separacion en pasajes densos o con instrumentacion solapada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mokado/MK-Stems-models
- Creditos y licencias: https://huggingface.co/Mokado/MK-Stems-models/blob/main/CREDITOS_E_LICENCAS.txt
- Modelo original Mel-Band RoFormer Vocals (KimberleyJSN): https://huggingface.co/KimberleyJSN/melbandroformer
- Modelo original BS-RoFormer ft1 (anvuew): https://huggingface.co/anvuew/BS-RoFormer
- Modelo original Dereverb (anvuew): https://huggingface.co/anvuew/dereverb_mel_band_roformer
- Espejo BS-RoFormer SW 6 stems: https://huggingface.co/koidn/BS-RoFormer-SW-6stem
- Implementacion BS-RoFormer de lucidrains: https://github.com/lucidrains/BS-RoFormer
- python-audio-separator: https://github.com/nomadkaraoke/python-audio-separator
