# chibifire/mel-band-roformer-onnx

## Resumen

Mel-Band RoFormer vocals (ONNX) es una conversión a formato ONNX del modelo de separación de fuentes musicales Mel-Band RoFormer en su variante de voz, desarrollado originalmente por Kimberley Jensen y convertido por chibifire. El modelo toma una mezcla musical estéreo y devuelve únicamente la pista de voces, permitiendo obtener el instrumental por sustracción (mezcla menos voces). La conversión mantiene los pesos originales en float32 sin modificar.

La relevancia de esta ficha radica en que el grafo ONNX contiene solo la red neuronal: la transformada de Fourier de corto tiempo (STFT) y su inversa quedan fuera del grafo, de modo que el modelo no emplea tensores complejos y se ejecuta en ONNX Runtime estándar (opset 17), tanto en CPU como con el proveedor CUDA. Esto facilita el despliegue en entornos de producción sin dependencias de PyTorch.

El modelo procesa segmentos de 352.800 muestras a 44,1 kHz (8 segundos, 801 frames) con una STFT de 2048 puntos y hop de 441. El repositorio ocupa 0,9 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con bandas Mel, segun arXiv:2310.01809) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa segmentos de 8 s (352.800 muestras a 44,1 kHz, 801 frames) |
| Tipos de cuantizacion | float32 (pesos sin modificar) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); archivo `mel_band_roformer_vocals.onnx` de 930.965.662 bytes |

Datos adicionales de la entrada y salida del grafo:

| Elemento | Nombre | Forma | Tipo |
|---|---|---|---|
| Entrada | `stft` | `[1, 2, 1025, 801, 2]` | float32 |
| Salida | `vocals_stft` | `[1, 2, 1025, 801, 2]` | float32 |

La entrada representa lote, canal (izquierdo y derecho), bin de frecuencia, frame y parte real e imaginaria. La transformada empleada es `torch.stft` con `n_fft=2048`, `hop_length=441`, `win_length=2048`, ventana Hann periódica de 2048, centrado con relleno reflectante y sin normalizar.

## Arquitectura y entrenamiento

El modelo base es Mel-Band RoFormer, una arquitectura transformer con atención sobre bandas Mel descrita en el artículo "Mel-Band RoFormer for Music Source Separation" (Wang, Lu, Kong y Hung, arXiv:2310.01809). El código de referencia es la implementación `BS-RoFormer` de Phil Wang (lucidrains), versión 0.3.10, clase `MelBandRoformer`; versiones posteriores no cargan el checkpoint original.

La conversión a ONNX se realizó con `export_onnx.py`, que envuelve el forward del modelo sin `torch.stft` ni `torch.istft`, mantiene el producto complejo como dos planos reales y exporta con `torch.onnx.export` en opset 17. El script es determinista: ejecutarlo de nuevo produce los mismos bytes. El checkpoint de origen es `MelBandRoformer.ckpt` de KimberleyJSN/melbandroformer en la revisión `ac9b0614ab3cd7f77219e18ba494dfd93956c348`, con SHA-256 `87201f4d31afb5bc79993230fc49446918425574db48c01c405e44f365c7559e`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste como RLHF o DPO.

## Capacidades

- Separación de voz a partir de una mezcla musical estéreo: devuelve la pista vocal en el dominio STFT.
- Obtención del instrumental por sustracción de la salida vocal respecto a la mezcla original.
- Procesamiento por segmentos de 8 segundos con solapamiento y fundido cruzado (cross-fade) para audio de mayor duración; el autor recomienda segmentos solapados al 50 % con fundido de coseno alzado.
- Ejecución en ONNX Runtime estándar (opset 17) en CPU o con proveedor CUDA, sin tensores complejos.
- Exportación reproducible: el script de conversión regenera el mismo archivo byte a byte.
- No dispone de capacidades de texto, visión, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de audio.

## Casos de uso

- Producción musical y karaoke: extraer la voz de una mezcla para generar pistas de acompañamiento (instrumental) mediante sustracción, útil para crear versiones karaoke o pistas de playback.
- Aplicaciones de edición de audio en escritorio o web: integrar el grafo ONNX en un pipeline con ONNX Runtime para separar voces sin depender de PyTorch, reduciendo el tamaño del despliegue.
- Remezcla y masterización: aislar la voz para aplicar procesado independiente (compresión, reverb, ecualización) antes de recomponer la mezcla.
- Transcripción y análisis vocal: preprocesar audio musical para alimentar sistemas de reconocimiento de voz o de letras, mejorando la relación señal-ruido de la voz.
- Archivado y restauración de grabaciones: separar voces de mezclas históricas para su conservación o reutilización en nuevos formatos.
- Investigación en separación de fuentes: usar la versión ONNX como referencia reproducible para comparar implementaciones o validar pipelines de inferencia en CPU/CUDA.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con ONNX Runtime, permite separar voces en entornos de bajo coste con segmentos de 8 s procesados secuencialmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de validación aportado por el autor es una comprobación numérica frente al modelo PyTorch original: en un segmento de 8 s, el grafo ONNX con transformadas NumPy difiere de la salida del modelo PyTorch en −135,7 dB respecto a dicha salida (ONNX Runtime 1.32, CPU). El control con los canales estéreo intercambiados difiere en −19,9 dB, lo que confirma que la comprobación distingue un resultado correcto de uno erróneo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 930.965.662 bytes (aproximadamente 0,9 GB) en float32, por lo que se requiere al menos esa cantidad de memoria más las activaciones del grafo.
- GPU recomendadas: no disponible; el autor indica compatibilidad con el proveedor CUDA de ONNX Runtime, sin especificar modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; el modelo puede ejecutarse en CPU según el autor, lo que sugiere que también es viable en GPU de gama media, pero no se aportan datos concretos.
- Opciones de despliegue: ONNX Runtime (CPU o proveedor CUDA), opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| chibifire/mel-band-roformer-onnx | no disponible | 8 s (352.800 muestras a 44,1 kHz) | MIT | ONNX | Hugging Face |
| KimberleyJSN/melbandroformer | no disponible | no disponible | MIT (segun el repositorio del checkpoint) | PyTorch (checkpoint) | Hugging Face |
| BS-RoFormer (lucidrains) | no disponible | no disponible | MIT | PyTorch (codigo) | GitHub |

La comparativa se limita al modelo original y a su implementación de referencia, ya que no se dispone de datos de otros modelos de separación de fuentes en la información proporcionada.

## Limitaciones y advertencias

- El grafo ONNX contiene solo la red: la STFT y su inversa deben implementarse fuera del grafo con los parámetros exactos indicados (2048 puntos, hop 441, ventana Hann periódica, centrado reflectante, sin normalizar). Una configuración distinta produce resultados incorrectos.
- La entrada está fijada a un segmento de 8 s (forma `[1, 2, 1025, 801, 2]`); para audio más largo es obligatorio segmentar con solapamiento y fundido cruzado.
- El modelo está entrenado para separar voces de mezclas musicales estéreo; no se ha validado para otros tipos de audio (mono, voz hablada, instrumentos aislados).
- Riesgo de artefactos o alucinaciones auditivas en pasajes sin voz o con coros superpuestos: no se aportan datos sobre este comportamiento.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial con atribución a los autores originales (Kimberley Jensen, Phil Wang y K. S. Ernest Lee por la conversión).
- La versión de código `BS-RoFormer` 0.3.10 es necesaria para cargar el checkpoint original; versiones posteriores no son compatibles, lo que afecta a la reproducibilidad si se intenta reexportar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chibifire/mel-band-roformer-onnx
- Modelo base: https://huggingface.co/KimberleyJSN/melbandroformer
- Articulo: https://arxiv.org/abs/2310.01809
- Codigo de arquitectura: https://github.com/lucidrains/BS-RoFormer
