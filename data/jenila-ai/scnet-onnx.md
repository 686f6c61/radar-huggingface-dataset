# jenila-ai/scnet-onnx

## Resumen

SCNet (ONNX, CPU) es una exportación a formato ONNX del modelo oficial SCNet de separación de fuentes musicales, desarrollado originalmente por el equipo de StarryTong y empaquetado aquí por jenila-ai para su uso con onnxruntime en CPU. El modelo descompone una mezcla musical estéreo en cuatro pistas o stems: batería, bajo, otros y voz. Se trata de una copia byte a byte del fichero `scnet_cpu.onnx` publicado en la release v0.1.2 del repositorio demixr/scnet-executorch, redistribuido para que las descargas de Jenila no dependan de otra cuenta.

El artefacto es un fichero ONNX de 52.271.228 bytes (unos 52 MB) que contiene únicamente la red neuronal. La transformada de Fourier de corto tiempo (STFT), su inversa y el solapamiento-adición (overlap-add) quedan a cargo del llamador, lo que implica que el modelo no es un pipeline autónomo sino un componente dentro de un flujo de procesamiento de audio que el usuario debe implementar.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un operador de separación de fuentes con una interfaz tensorial muy concreta. Resulta útil para quienes necesitan separar stems en entornos sin GPU, con una licencia MIT permisiva y un binario de tamano reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SCNet (red de separación de fuentes musicales; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 1 x 4 x 2049 x 338 (espectro complejo normalizado) |
| Tipos de cuantización | no disponible (el fichero distribuido es un ONNX de 52.271.228 bytes) |
| Idiomas soportados | no aplica (modelo de audio, no de texto); no disponibles metadatos de idioma |
| Licencia | MIT |
| Formato de pesos | ONNX (`scnet_cpu.onnx`), ejecutable con onnxruntime |
| Tamano del repositorio | 0,1 GB |
| Entrada | Espectro complejo normalizado 1 x 4 x 2049 x 338 (segmento estéreo de 7,8 s a 44,1 kHz) |
| Salida | Cuatro stems (batería, bajo, otros, voz) con la misma forma que la entrada |
| SHA-256 | `f2c050b7264d2b2401497beb712c26a50e6162dfb951041060f23f84929d600e` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de SCNet más allá de su naturaleza como red de separación de fuentes musicales. El modelo original procede del repositorio starrytong/SCNet, y la versión aquí publicada es una exportación a ONNX realizada en el proyecto demixr/scnet-executorch (release v0.1.2). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino supervisado con datos etiquetados de stems.

La innovación técnica destacable en este empaquetado es la separación estricta entre la red y el preprocesado de señal: el modelo consume y produce espectros complejos normalizados de forma fija (1 x 4 x 2049 x 338), y delega en el llamador la STFT, su inversa y el overlap-add. Esta decisión facilita la portabilidad a onnxruntime y permite controlar la ventana y el solapamiento desde el código de integración, a costa de exigir una implementación correcta del pipeline por parte del usuario.

## Capacidades

- Separación de fuentes musicales en cuatro stems: batería, bajo, otros y voz.
- Procesamiento de audio estéreo a 44,1 kHz en segmentos de 7,8 segundos.
- Ejecución en CPU mediante onnxruntime, sin requerir GPU.
- Interfaz tensorial determinista: entrada de espectro complejo normalizado, salida de cuatro espectros del mismo tamano.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, de visión ni de audio en sentido generativo.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Separación de stems para producción musical: el modelo permite aislar batería, bajo, voz y resto de una mezcla para remezclar, samplear o practicar instrumentos, procesando la pista en ventanas de 7,8 s con overlap-add.
- Karaoke automático: extrayendo el stem de voz y restándolo de la mezcla original se obtiene una pista instrumental sin necesidad de GPU, adecuada para aplicaciones de escritorio.
- Limpieza de grabaciones de campo o directos: separar la voz del resto permite aplicar reducción de ruido o ecualización selectiva sobre cada componente.
- Preprocesado para transcripción musical: alimentar un transcriptor de batería o de bajo con el stem aislado mejora la precisión frente a trabajar sobre la mezcla completa.
- Herramientas de análisis musical en el navegador o en servidores sin GPU: al ser un ONNX de 52 MB ejecutable con onnxruntime, encaja en servicios ligeros o en aplicaciones de escritorio con requisitos de hardware modestos.
- Investigación en separación de fuentes: sirve como referencia reproducible (con SHA-256 publicado) para comparar pipelines de STFT y overlap-add propios contra el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecución en CPU mediante onnxruntime.
- GPU recomendadas: no disponibles; el artefacto se distribuye como variante CPU. Para GPU habría que recurrir a otras exportaciones del proyecto original.
- Cabida en GPU de consumo: no disponible; el fichero es de 52 MB, por lo que en principio cabría en cualquier GPU, pero no se documenta una variante con ejecución en GPU.
- Opciones de despliegue: onnxruntime (CPU), integrable en Python, C++, C# o Java mediante las APIs de onnxruntime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del hardware, del tamano de ventana y del solapamiento configurado por el llamador.

## Comparativa con modelos similares

| Modelo | Tipo | Stems | Licencia | Formato | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|---|
| SCNet (ONNX, CPU) | Separación de fuentes | 4 (drums, bass, other, vocals) | MIT | ONNX | 1 x 4 x 2049 x 338 (7,8 s a 44,1 kHz) | Hugging Face (jenila-ai/scnet-onnx) |
| SCNet original (starrytong/SCNet) | Separación de fuentes | 4 | no disponible en la información proporcionada | PyTorch (repo oficial) | no disponible | GitHub |
| Demucs (referencia habitual) | Separación de fuentes | 4 | MIT (versiones recientes) | PyTorch | variable | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo (SDR, SI-SNR) en la información proporcionada para establecer una comparación cuantitativa con Demucs u otras alternativas.

## Limitaciones y advertencias

- El modelo no incluye la STFT ni su inversa: el llamador debe implementar correctamente el preprocesado y el overlap-add, lo que introduce riesgo de errores de integración.
- La entrada es de forma fija (1 x 4 x 2049 x 338); no admite longitudes arbitrarias sin trocear el audio en ventanas de 7,8 s.
- No hay información sobre sesgos del modelo ni sobre el dataset de entrenamiento, por lo que no puede evaluarse su comportamiento en géneros musicales poco representados.
- Riesgo de artefactos de separación en mezclas densas o con instrumentos solapados espectralmente; no se documentan métricas al respecto.
- Licencia MIT permisiva para uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo original de StarryTong antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay historial de uso que respalde su fiabilidad en producción.
- No se proporcionan garantías de mantenimiento ni actualizaciones por parte del autor del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/jenila-ai/scnet-onnx
- Repositorio de la exportación: https://github.com/demixr/scnet-executorch
- Modelo original SCNet: https://github.com/starrytong/SCNet
- Licencia: https://huggingface.co/jenila-ai/scnet-onnx/blob/main/LICENSE
- Sitio del autor del empaquetado: https://www.jenila.com
