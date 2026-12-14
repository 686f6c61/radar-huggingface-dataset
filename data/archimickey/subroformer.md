# archimickey/SubRoformer

## Resumen

SubRoformer es un modelo de separacion de fuentes musicales (music source separation) desarrollado por Chunyat Wu, Chuang Ding, Paris Smaragdis y Qiuqiang Kong, publicado en el articulo arXiv:2611.08130. El modelo divide una mezcla musical estereo o mono en cuatro pistas independientes: voz, bajo, bateria y "other" (el resto de instrumentos), trabajando a una frecuencia de muestreo de 48 kHz, lo que lo situa por encima de los 44,1 kHz habituales en muchos sistemas previos y permite conservar contenido de alta frecuencia relevante para la mezcla final.

La innovacion central es una representacion en el dominio del tiempo con descomposicion en subbandas (subband time-domain representation), que sustituye el enmascaramiento clasico sobre espectrogramas por procesamiento directo de la forma de onda organizada en bandas de frecuencia. Esto evita la perdida de fase inherente a los metodos que operan sobre magnitud espectral y reduce el coste computacional frente a arquitecturas de dominio temporal completas.

El checkpoint publicado en Hugging Face contiene 103.653.020 parametros en formato safetensors (FP32 y FP16), con exportaciones adicionales a GGUF (F16 y Q8_0) y a Core ML. La licencia es MIT y cubre uso comercial, modificacion, destilacion y redistribucion de los pesos, aunque el dataset de entrenamiento original (MUSDB18-HQ) arrastra terminos academicos que el usuario debe revisar por separado. Es relevante ahora porque ofrece un pipeline de separacion de cuatro pistas listo para produccion con pesos abiertos y exportaciones portables a CPU y dispositivos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SubRoformer: representacion en dominio del tiempo con descomposicion en subbandas (transformer sobre subbandas) |
| Parametros totales | 103.653.020 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; ventana de procesamiento definida por la configuracion de inferencia) |
| Tipos de cuantizacion | FP32, FP16 (safetensors); F16 y Q8_0 (GGUF); paquetes Core ML |
| Idiomas soportados | no disponible (procesa audio, no texto; independiente del idioma de la letra) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, Core ML |
| Frecuencia de muestreo | 48 kHz |
| Pistas de salida | vocals, bass, drums, other (4 stems) |
| Variantes publicadas | Base (1,4M pasos EMA) y Perceptual Finetuning (+200k pasos EMA) |
| Configuraciones | `sbroformer_base_4stem.yaml`, `sbroformer_base_4stem_silu.yaml` |
| Tamano del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

SubRoformer opera sobre la forma de onda directamente, pero en lugar de procesar la senal completa en una sola rama, la descompone en subbandas de frecuencia y aplica un backbone tipo transformer sobre cada una. Esta eleccion combina las ventajas del dominio temporal (preservacion de fase y coherencia de la forma de onda) con la eficiencia de trabajar a resoluciones reducidas por banda, ya que las bandas graves pueden procesarse a menor tasa de muestreo sin perder informacion perceptualmente relevante. El resultado es un modelo de unos 103,6 millones de parametros que genera cuatro mascaras o filtros por banda para reconstruir las pistas separadas.

El entrenamiento se realizo sobre MUSDB18-HQ junto con pistas internas adicionales no especificadas en la model card. Se publican dos checkpoints: un modelo Base entrenado durante 1,4 millones de pasos con EMA (media movil exponencial de pesos) y un modelo de Perceptual Finetuning entrenado 200.000 pasos adicionales con EMA, orientado a mejorar la calidad perceptiva de la separacion. La model card no detalla la composicion exacta del dataset, el numero total de horas de audio ni si se aplicaron tecnicas de aumento de datos especificas; esa informacion deberia consultarse en el paper.

## Capacidades

- Separacion de fuentes musicales en cuatro pistas: vocals, bass, drums y other.
- Procesamiento a 48 kHz, preservando contenido de alta frecuencia que otros sistemas a 44,1 kHz descartan.
- Operacion en dominio del tiempo con subbandas, lo que mantiene la coherencia de fase en la reconstruccion.
- Exportacion a GGUF (F16 y Q8_0) para inferencia en CPU con llama.cpp u otros runtimes compatibles con el formato.
- Exportacion a Core ML para despliegue en macOS e iOS con aceleracion por Neural Engine.
- Dos variantes de pesos: Base y Perceptual Finetuning, seleccionables segun el compromiso entre fidelidad objetiva y calidad perceptiva.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de audio.

## Casos de uso

- Produccion musical y remezclas: extraer la pista de voz o de bateria de una mezcla para reutilizarla en un remix, sustituir un instrumento o crear versiones instrumentales y a capela. El modelo entrega los cuatro stems por separado, lo que agiliza el flujo de trabajo en el DAW.
- Karaoke automatico: generar la pista instrumental eliminando vocals de una cancion a 48 kHz, con calidad suficiente para uso en aplicaciones de consumo y sin los artefactos de fase tipicos de los metodos de enmascaramiento espectral.
- Postproduccion de audio para video: aislar dialogos o musica de una banda sonora para ajustar niveles, eliminar una fuente no deseada o reconstruir una escena sonora. La separacion en cuatro pistas permite tratar cada elemento por separado.
- Datasets de entrenamiento: generar pares (mezcla, stem) a partir de grabaciones para aumentar corpus de modelos de separacion, transcripcion o generacion musical, aprovechando la licencia MIT de los pesos para uso comercial.
- Restauracion y archivo musical: recuperar o aislar pistas de grabaciones antiguas o de baja calidad para su remasterizacion, usando la variante Perceptual Finetuning para priorizar la calidad subjetiva.
- Herramientas de analisis musical: alimentar pipelines de deteccion de acordes, transcripcion de bajo o analisis ritmico con las pistas aisladas, mejorando la precision frente a trabajar sobre la mezcla completa.
- Aplicaciones moviles y de escritorio: desplegar la separacion en dispositivos Apple mediante Core ML o en CPU mediante GGUF Q8_0, sin necesidad de GPU dedicada, para apps de edicion de audio locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2611.08130) y a la documentacion de checkpoints del repositorio oficial para las metricas de evaluacion (SDR, SIR, SAR u otras), que no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: con 103,6 millones de parametros, los pesos en FP32 ocupan aproximadamente 415 MB y en FP16 unos 207 MB; la memoria adicional para activaciones depende de la longitud de audio procesada, pero es moderada en comparacion con modelos de lenguaje.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para FP16; una RTX 3060, RTX 4060 o superior permite procesar pistas completas con holgura. Para lotes grandes o procesamiento por lotes en servidor, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante), y tambien en CPU mediante los GGUF Q8_0 o F16.
- Opciones de despliegue: el codigo oficial del repositorio ArchiMickey/SubRoformer (libreria `subroformer`), runtime GGUF para CPU, Core ML en macOS/iOS. La model card no menciona integracion con vLLM, TGI, Ollama o llama.cpp, que estan orientados a modelos de lenguaje y no a separacion de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia | Pistas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SubRoformer | 103,6 M | 48 kHz | 4 (vocals, bass, drums, other) | MIT | Pesos en HF (safetensors, GGUF, Core ML) |
| Demucs (htdemucs) | no disponible en la informacion | 44,1 kHz | 4 | MIT | Codigo y pesos publicos |
| Open-Unmix (UMX) | no disponible en la informacion | 44,1 kHz | 4 | MIT | Codigo y pesos publicos |
| Spleeter | no disponible en la informacion | 44,1 kHz | 2, 4 o 5 | MIT | Codigo y pesos publicos |

La comparativa se limita a la categoria y a los datos publicamente conocidos de cada proyecto; no se dispone de metricas comparativas en la informacion proporcionada para establecer una jerarquia de calidad objetiva entre ellos. La ventaja diferencial de SubRoformer es la frecuencia de 48 kHz y la disponibilidad de exportaciones GGUF y Core ML listas para usar.

## Limitaciones y advertencias

- El dataset de entrenamiento incluye MUSDB18-HQ, cuyos terminos son academicos y no comerciales; aunque los pesos son MIT, el uso comercial downstream debe revisar las condiciones del dataset por separado.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus musical limitado puede rendir peor en generos poco representados (musica clasica, electronica experimental, grabaciones de campo).
- Riesgo de artefactos y "sangrado" entre pistas (bleeding) en mezclas densas o con instrumentos que ocupan rangos de frecuencia solapados; es una limitacion inherente a la separacion de fuentes.
- No es un modelo de texto: no soporta tool calling, agentes ni razonamiento; cualquier uso de esas capacidades requiere un modelo aparte.
- La longitud de audio procesable por invocacion no esta documentada en la model card; para pistas largas habra que segmentar y reconstruir, con riesgo de discontinuidades si no se aplica solapamiento.
- La cuantizacion Q8_0 puede degradar la calidad de separacion frente a FP16 o FP32; conviene validar la variante elegida en el caso de uso concreto.
- No se publican metricas de rendimiento en la informacion disponible, por lo que la eleccion frente a alternativas como Demucs u Open-Unmix debe basarse en una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/archimickey/SubRoformer
- Paper: https://arxiv.org/abs/2611.08130
- Codigo oficial: https://github.com/ArchiMickey/SubRoformer
- Documentacion de checkpoints y checksums: https://github.com/ArchiMickey/SubRoformer/blob/main/docs/checkpoints.md
- Licencia upstream: https://github.com/ArchiMickey/SubRoformer/blob/main/LICENSE
- Dataset MUSDB18-HQ: https://sigsep.github.io/datasets/musdb.html
