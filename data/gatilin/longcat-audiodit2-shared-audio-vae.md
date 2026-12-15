# gatilin/longcat-audiodit2-shared-audio-vae

## Resumen

`gatilin/longcat-audiodit2-shared-audio-vae` es una extracción no oficial de los 363 tensores `vae.*` del modelo LongCat-AudioDiT2-AR-2.5B de Meituan LongCat, en su revisión `c4be98d96c6761c1a21e30a5eae24d27bd3adef9` (checkpoint `dmdr`). Contiene únicamente el codificador y decodificador VAE de forma de onda, es decir, el códec de audio que transforma audio en latentes y viceversa; no es un transformer de difusión ni un pipeline completo de generación de audio.

El componente pesa aproximadamente 156 millones de parámetros (0,6 GB en safetensors) y trabaja a 24 kHz con un factor de submuestreo de 2.048 muestras y 64 canales latentes. Su relevancia radica en que permite reutilizar el VAE de LongCat-AudioDiT2 de forma aislada en flujos de compresión, análisis o generación de audio, sin cargar el modelo completo de 2,5B. La extracción se publica bajo licencia MIT y se acompaña de validación de carga estricta de los 363 tensores en la implementación nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de audio (autoencoder con cuello latente estocástico), componente extraído de LongCat-AudioDiT2-AR-2.5B |
| Parametros totales | 156.106.625 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio a 24 kHz con submuestreo de 2.048 muestras y 64 canales latentes |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16 según el checkpoint original) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (363 tensores `vae.*`, 624.426.500 bytes) |

## Arquitectura y entrenamiento

El componente es el VAE de forma de onda del modelo LongCat-AudioDiT2-AR-2.5B: un autoencoder con encoder y decoder que operan sobre audio a 24 kHz, con un factor de reducción de 2.048 muestras por paso y un espacio latente de 64 canales. El cuello latente es estocástico, por lo que la codificación muestrea y requiere fijar una semilla de PyTorch para obtener resultados reproducibles.

No se dispone de información sobre el entrenamiento del VAE original (datos, número de tokens de audio, función de pérdida, posible ajuste fino). La extracción verifica que los nombres, formas y dtypes de los 363 tensores coinciden con el checkpoint NAR-3.5B `dmdr` fijado, con comparación byte a byte mediante SHA-256 por bloques (624.426.500 bytes idénticos) frente a los espejos de ModelScope. Se realizó una prueba de humo: carga estricta de los tensores en la implementación nativa y paso de un WAV de voz remuestreado de 16 a 24 kHz por encode y decode, con salidas finitas; no es una evaluación de calidad de reconstrucción ni del modelo completo.

## Capacidades

- Codificación de audio a latentes (`encode`) y decodificación de latentes a forma de onda (`decode`) a 24 kHz.
- Compresión de audio con factor de submuestreo de 2.048 muestras y 64 canales latentes.
- Cuello latente estocástico con control de reproducibilidad mediante semilla de PyTorch.
- Uso como componente aislado dentro de pipelines de audio (no genera audio por sí solo).
- No incluye generación de texto, razonamiento, código, visión ni tool calling.
- No dispone de modo de razonamiento ni de capacidades multilingües declaradas.

## Casos de uso

- Compresión y descompresión de audio en pipelines de investigación: usar `encode` para obtener latentes de 64 canales a 24 kHz y `decode` para reconstruir la forma de onda, aprovechando el factor de reducción de 2.048 muestras.
- Integración en modelos de generación de audio: sustituir o reutilizar el VAE de LongCat-AudioDiT2 en flujos de difusión o autoregresivos que necesiten un códec de 24 kHz compatible con el checkpoint original.
- Análisis de representaciones latentes: extraer latentes para estudios de similitud, clustering o detección de anomalías en audio de voz, con la ventaja de un espacio latente compacto de 64 canales.
- Prototipado de códecs neuronales: comparar la calidad de reconstrucción de este VAE frente a otros códecs (EnCodec, DAC) en tareas de compresión a 24 kHz.
- Preprocesado en sistemas de reconocimiento o síntesis de voz: convertir audio a latentes para modelos que operan en el espacio latente y reconstruir la salida final con el decoder.
- Evaluación reproducible de pipelines de audio: al fijar una semilla de PyTorch, el muestreo estocástico del cuello latente permite comparar experimentos de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es una prueba de humo (carga estricta de los 363 tensores y paso de un WAV de voz por encode y decode con salidas finitas), que no constituye una evaluación de calidad de reconstrucción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,2 GB según precisión de los pesos (el repo ocupa 0,6 GB en safetensors).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; también puede ejecutarse en CPU para pruebas.
- Opciones de despliegue: carga directa con PyTorch mediante `from component import load_component; vae=load_component('.')`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia / latentes | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/longcat-audiodit2-shared-audio-vae | 156 M | 24 kHz, 64 canales, submuestreo 2.048 | MIT | Hugging Face |
| meituan-longcat/LongCat-AudioDiT2-AR-2.5B (modelo completo) | 2,5 B | 24 kHz (VAE incluido) | no disponible en la información | Hugging Face |
| EnCodec (Meta) | no disponible en la información | 24 kHz, códec neuronal | no disponible en la información | no disponible en la información |
| DAC (Descript Audio Codec) | no disponible en la información | 24/44,1 kHz, códec neuronal | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Es una extracción no oficial: no cuenta con el respaldo del autor original (Meituan LongCat) y puede divergir de futuras revisiones del modelo base.
- No es un pipeline completo: no genera audio ni texto por sí solo; requiere un modelo que opere sobre sus latentes.
- El cuello latente es estocástico; sin fijar semilla de PyTorch los resultados no son reproducibles.
- La validación se limita a una prueba de humo; no hay métricas de calidad de reconstrucción (PESQ, STOI, etc.).
- No se han verificado de forma independiente los shards completos del origen; solo rangos seleccionados y comparación SHA-256 por bloques.
- Licencia MIT para el componente extraído, pero el uso comercial debe considerar también la licencia del modelo base LongCat-AudioDiT2-AR-2.5B, no disponible en la información proporcionada.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un códec de audio, el riesgo de alucinación no aplica en el sentido habitual, pero sí el de artefactos de reconstrucción.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/longcat-audiodit2-shared-audio-vae
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B
- Archivos de validación citados en la model card: `vae_comparison.json`, `validation.json`, `source_code_manifest.json`, `LICENSE` (en el repositorio del componente)
