# BEDO97/egystormy-models

## Resumen

Egystormy Models es un repositorio de exportaciones ONNX de los modelos Demucs de Meta AI para separación de fuentes musicales (music source separation). Lo publica el proyecto Egystormy bajo el identificador BEDO97, y su función es ofrecer los pesos de Demucs en formato ONNX listos para inferencia fuera del ecosistema PyTorch, lo que facilita su despliegue con runtimes como ONNX Runtime u OpenVINO.

El repositorio contiene dos variantes: una exportación de 4 pistas (vocals, drums, bass, other) realizada por Intel a partir de su proyecto demucs-openvino, y una exportación de 6 pistas (drums, bass, other, vocals, guitar, piano) generada por el propio proyecto Egystormy desde el checkpoint oficial de Demucs, verificada numéricamente contra PyTorch con un coseno por pista mayor o igual a 0,9999998.

No se trata de un modelo de lenguaje ni de un modelo generativo de texto: es una herramienta de procesamiento de audio orientada a la separación de stems. El repositorio ocupa 2,7 GB y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Demucs (HTDemucs, red neuronal hibrida para separacion de fuentes de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (procesa audio, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo `.onnx` con pesos en fichero externo `.onnx.data` para la variante de 4 pistas) |

## Arquitectura y entrenamiento

Los modelos son exportaciones del Demucs de Meta AI, concretamente la variante HTDemucs (Hybrid Transformer Demucs), que combina componentes convolucionales y atencion transformer para separar mezclas musicales en pistas instrumentales. La exportacion a ONNX preserva el grafo computacional y los pesos del modelo original; no se ha realizado un reentrenamiento, sino una conversion de formato.

La variante de 4 pistas proviene de la exportacion ONNX/OpenVINO de Intel, mientras que la de 6 pistas fue producida por el proyecto Egystormy a partir del checkpoint oficial de Demucs. Según la model card, esta última se validó numéricamente contra la implementación en PyTorch, con una similitud coseno por pista de al menos 0,9999998, lo que indica una fidelidad practicamente exacta respecto al modelo original. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni procesos de RLHF/DPO, ya que son aspectos heredados del modelo de Meta y no se describen en esta ficha.

## Capacidades

- Separacion de audio musical en 4 pistas (vocals, drums, bass, other) mediante `htdemucs_fwd.onnx`.
- Separacion de audio musical en 6 pistas (drums, bass, other, vocals, guitar, piano) mediante `htdemucs_6s.onnx`.
- Inferencia en formato ONNX, compatible con ONNX Runtime, OpenVINO y otros runtimes que acepten el estandar ONNX.
- Procesamiento de audio sin dependencia de PyTorch en tiempo de ejecucion.
- No soporta tool calling, function calling ni agentes: no es un modelo de lenguaje.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio generativo; su unica funcion es la separacion de fuentes.

## Casos de uso

- Produccion musical y remezclas: extraer stems de una mezcla para aislar voces, bateria, bajo y otros instrumentos, y trabajar sobre cada pista por separado en un DAW. La variante de 4 pistas cubre los elementos habituales de una produccion estandar.
- Karaoke y eliminacion de voces: usar la pista de vocals generada para crear versiones instrumentales o para aislar la voz del cantante con fines de practica o edicion.
- Postproduccion de audio para video: separar dialogos o musica de fondo de una mezcla para ajustar niveles, aplicar reduccion de ruido o sustituir la banda sonora.
- Muestreo y creacion de librerias: extraer fragmentos de instrumentos concretos (guitarra, piano) gracias a la variante de 6 pistas, utiles para bancos de samples o produccion de beats.
- Investigacion en procesamiento de audio: servir como referencia ONNX reproducible para comparar tecnicas de separacion de fuentes o para integrar en pipelines de evaluacion con ONNX Runtime.
- Despliegue en entornos sin PyTorch: al estar en ONNX, se puede integrar en servicios en produccion con ONNX Runtime u OpenVINO, lo que reduce dependencias y facilita el despliegue en infraestructura heterogenea.
- Restauracion y analisis de archivos musicales: separar pistas para analizar la instrumentacion de una grabacion o para tareas de transcripcion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,7 GB, por lo que se recomienda al menos 4 GB de VRAM para cargar los pesos en memoria, aunque la cifra exacta depende del runtime y del tamano de los fragmentos de audio procesados.
- GPU recomendadas: no se especifican en la informacion disponible; al ser un modelo de audio de tamano moderado, es probable que funcione en GPUs consumer, pero no se confirma.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime, OpenVINO (la variante de 4 pistas proviene de Intel/demucs-openvino), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Egystormy Models (HTDemucs ONNX) | no disponible | no aplica | no disponible | MIT | Hugging Face (BEDO97/egystormy-models) |
| Demucs original (Meta AI, PyTorch) | no disponible | no aplica | no disponible | MIT | Repositorio oficial de Meta |
| Intel/demucs-openvino | no disponible | no aplica | no disponible | MIT | Hugging Face (Intel) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a formato, licencia y origen.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta conversacion ni agentes.
- La calidad de separacion depende del modelo Demucs original; no se documentan metricas de calidad (SDR, SIR, SAR) en esta ficha.
- La variante de 4 pistas requiere descargar tanto el grafo `.onnx` como el fichero externo `.onnx.data` y mantenerlos juntos; si se separan, la inferencia falla.
- No se documentan sesgos especificos, pero al ser un modelo de audio entrenado por Meta, puede tener un rendimiento desigual segun genero musical, instrumentacion o calidad de la grabacion.
- Riesgo de artefactos o separacion imperfecta en mezclas complejas o con instrumentos poco representados en el entrenamiento original.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar el aviso de copyright original de Meta AI y de Intel segun corresponda.
- No se especifican requisitos de version de ONNX Runtime ni de opset; conviene verificar compatibilidad antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BEDO97/egystormy-models
- Exportacion ONNX/OpenVINO de Intel (origen de la variante de 4 pistas): https://huggingface.co/Intel/demucs-openvino
- Repositorio oficial de Demucs (Meta AI): no disponible en la informacion proporcionada.
