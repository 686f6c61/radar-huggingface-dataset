# Joemn/lyricz-timing-v0.3

## Resumen

Lyricz Timing v0.3 es un sistema experimental de refinamiento de límites temporales a nivel de palabra para letras cantadas, desarrollado por Moriah Intelligence Labs. No es un modelo independiente de audio a texto: recibe letras ya conocidas (aportadas por el usuario o reconocidas por un ASR externo) junto con alineamientos CTC aproximados y predice tiempos de inicio y fin de cada palabra más precisos. El componente entrenado original es un sistema de refinamiento de cuatro cabezas; el backbone acústico Music W2V-BERT (derivado de `mrfakename/w2v-bert-2.0-music-lyrics-ctc`) permanece congelado.

El modelo se distribuye en formato ONNX (opset 17) con un grafo combinado de unos 1,5 MB que integra las cuatro cabezas entrenadas. Está pensado para el flujo de trabajo de vídeos con letras de la aplicación Lyricz, donde la inferencia se ejecuta localmente en el navegador mediante WebGPU y ONNX Runtime Web WASM, sin subir el audio a un servidor. Su relevancia radica en la mejora sustancial respecto al alineamiento CTC base: el porcentaje de inicios dentro de 200 ms pasa del 92,49 % al 99,41 %, y el de finales del 58,28 % al 92,10 % en el benchmark interno Lyricz-120.

Se trata de una versión research preview en inglés, con 48.371 ejemplos de palabras de entrenamiento y 5.603 de validación, y no debe generalizarse a grabaciones comerciales, todos los géneros ni idiomas no soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Refinamiento de límites aprendido de cuatro cabezas sobre backbone acústico W2V-BERT congelado (Music W2V-BERT, salida CTC + estados ocultos de 1.024 dimensiones) |
| Parametros totales | No disponible (grafo combinado de timing de ~1,5 MB; backbone acústico externo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana local de 31 muestras de estado oculto por palabra) |
| Tipos de cuantizacion | FP16 en el grafo acústico modificado; float32 en el grafo de timing; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `research-preview` (licencia "other", ver LICENSE.md) |
| Formato de pesos | ONNX (opset 17); grafo de timing `timing-v03.onnx`, grafo acústico `model-hidden.onnx` y datos externos `model.onnx.data` descargados por separado |

## Arquitectura y entrenamiento

El pipeline consta de varias etapas. Primero, el host decodifica el audio a mono a 16 kHz y extrae características log-mel de Seamless. El backbone Music W2V-BERT devuelve logits CTC y estados ocultos finales de 1.024 dimensiones; el alineamiento CTC mapea las palabras inglesas (aportadas o reconocidas) a límites acústicos aproximados. Sobre esa base, Lyricz aplica una corrección de fin original, correcciones residuales de fin e inicio de la v0.2 y una cabeza residual de contexto amplio de la v0.3; el grafo exportado combina las cuatro cabezas entrenadas. Finalmente, el host aplica proyección monótona, acota las predicciones a la duración de la grabación y resuelve la propiedad de ventanas solapadas.

El contrato de entrada del grafo de timing (todo float32) es: `anchors` (N × 31 × 1024, muestras de estados ocultos alrededor de límites candidatos), `context` (N × 31 × 4, características de evidencia por frame), `scalars` (N × 10, características CTC/de alineamiento y resumen de audio) y `bounds` (N × 3, inicio, fin y cota superior aproximados en segundos). La salida `predictions` (N × 2) contiene inicio y fin corregidos en bruto, relativos al pasaje alineado. El modelo exige exactamente este contrato de características: embeddings arbitrarios o entradas rellenas de ceros no producen marcas temporales útiles.

La ejecución v0.3 se entrenó con 48.371 ejemplos de palabras y seleccionó el checkpoint conjunto en la época de calidad 6 usando 5.603 palabras de validación. Las fuentes de investigación incluyeron SynthGT, LAION Singing Voice 1K y CloudCast Nepal. El backbone de reconocimiento permaneció congelado y los pesos de Qwen no se ajustaron. El benchmark de investigación independiente Lyricz-120 comprendió 492 clips, unas 2 horas y 9.983 palabras de referencia.

## Capacidades

- Refinamiento de marcas temporales a nivel de palabra (inicio y fin) para letras cantadas en inglés, dado un alineamiento CTC aproximado.
- Integración con corrección de fin original, correcciones residuales de la v0.2 y cabeza residual de contexto amplio de la v0.3 en un único grafo exportado.
- Post-procesado en el host: proyección monótona, acotado a la duración de la grabación y resolución de ventanas solapadas.
- Ejecución en navegador: modelos acústicos pesados en WebGPU y cabeza de timing de pequeño tamaño en ONNX Runtime Web WASM.
- Soporte opcional de separación vocal MDX en la implementación de navegador.
- Compatibilidad con un vocabulario CTC de 921 tokens (`vocab.json`).
- No incluye reconocimiento de audio a texto ni transcripción: depende de un reconocedor externo (por ejemplo, Qwen3-ASR) o de letras aportadas por el usuario.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Generación de vídeos con letras karaoke en el navegador: el modelo refina los tiempos de cada palabra sobre las letras aportadas para animar resaltados sincronizados, con inferencia local en el dispositivo y sin subir el audio.
- Edición asistida de letras en aplicaciones web: el usuario revisa y edita predicciones de inicio y fin antes de exportar, aprovechando la mejora del 92,10 % de finales dentro de 200 ms frente al 58,28 % del CTC base.
- Investigación en alineamiento forzado de voz cantada: uso como componente de evaluación en pipelines experimentales para comparar métodos de refinamiento de límites sobre letras conocidas.
- Prototipado de herramientas de karaoke offline: combinación con separación vocal MDX y un ASR externo para construir un flujo completo en cliente con WebGPU.
- Benchmark de precisión temporal en investigación musical: reproducción de las métricas de Lyricz-120 (inicios y finales dentro de 200 ms, error mediano) sobre conjuntos propios con letras conocidas.
- Automatización de subtitulado de canciones en proyectos de investigación en inglés: generación de marcas temporales por palabra revisables para contenido experimental en inglés.

## Benchmarks y rendimiento

Alineamiento forzado con letras aportadas; porcentaje de límites de referencia dentro de 200 ms (métricas ponderadas por palabra). No mide la capacidad de reconocer letras desconocidas.

| Método de timing | Inicio dentro de 200 ms | Fin dentro de 200 ms |
|---|---:|---:|
| Línea base CTC original | 92,49 % | 58,28 % |
| Lyricz v0.1 | 92,49 % | 83,44 % |
| Lyricz v0.2 | 95,33 % | 85,30 % |
| **Lyricz v0.3** | **99,41 %** | **92,10 %** |

| Fuente reservada | Clips | Palabras | Inicio dentro de 200 ms | Fin dentro de 200 ms | Error mediano inicio / fin |
|---|---:|---:|---:|---:|---:|
| LAION Singing Voice 1K | 192 | 6.402 | 99,31 % | 89,44 % | 39,3 / 67,6 ms |
| SynthGT | 300 | 3.581 | 99,58 % | 96,84 % | 21,2 / 27,1 ms |

La cobertura fue del 100 % en el benchmark con letras aportadas. Las etiquetas de LAION son estimadas por máquina y no verificadas; las de SynthGT derivan de fonemas de síntesis. No son verdad de referencia humana independiente. La verificación de exportación midió una diferencia máxima absoluta de salida bruta de 0,000954 ms frente a la implementación original en PyTorch sobre 259 palabras. En un MacBook con Apple M4 y Chrome WebGPU local se procesó un fragmento de 20 segundos, devolviendo 23 palabras con marca temporal y abriendo el editor de vídeo sin subir audio.

## Requisitos de hardware

- VRAM estimada: el grafo de timing ocupa ~1,5 MB en float32; el grafo acústico modificado es FP16 y los datos externos `model.onnx.data` se descargan aparte. No se publica una cifra de VRAM concreta.
- GPU recomendadas: no se especifican; el flujo de navegador requiere un dispositivo compatible con WebGPU y soporte de shader-f16.
- Cabe en GPU de consumo: sí, en dispositivos con WebGPU y shader-f16; se ha validado en un Apple M4 (MacBook). No se documentan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: ONNX Runtime Web WASM para la cabeza de timing y WebGPU para los modelos acústicos pesados; la implementación de referencia es la aplicación Lyricz.
- Latencia y throughput: no disponibles de forma cuantitativa; se documenta el procesamiento de un fragmento de 20 segundos en un M4, sin cifras de latencia.
- Almacenamiento y RAM: los activos completos del pipeline suman aproximadamente 3,1 GB en el primer uso en navegador.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / alcance | Refinamiento de límites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyricz Timing v0.3 | Cabeza de refinamiento de timing sobre W2V-BERT congelado | Ventana local de 31 muestras por palabra | Sí (cuatro cabezas) | research-preview | Hugging Face (ONNX) |
| CTC baseline (Music W2V-BERT) | Reconocimiento / alineamiento CTC | No disponible | No | MIT en el upstream acústico | Hugging Face |
| Lyricz v0.1 / v0.2 | Versiones previas de refinamiento | No disponible | Sí (correcciones parciales) | No disponible | No disponible como artefactos separados en esta ficha |

## Limitaciones y advertencias

- Prototipo de investigación en inglés; el canto multilingüe, el rap, los efectos vocales extremos y el acompañamiento denso siguen siendo difíciles.
- No es un modelo de audio a texto: la cabeza de timing no puede recuperar palabras omitidas o mal reconocidas por el ASR externo.
- La calidad depende del audio, de la exactitud de las letras, del alineamiento CTC y del pipeline exacto de preprocesado; entradas rellenas de ceros o embeddings arbitrarios no producen marcas útiles.
- Las etiquetas de evaluación de LAION son estimadas por máquina y las de SynthGT derivan de síntesis; no constituyen verdad de referencia humana verificada.
- Los resultados no deben generalizarse a grabaciones comerciales, todos los géneros ni idiomas no soportados.
- Licencia `research-preview`: verificar restricciones de uso comercial en LICENSE.md antes de producción.
- En navegador se requiere RAM y disco suficientes (unos 3,1 GB de activos en el primer uso) y un dispositivo WebGPU con shader-f16.
- Las predicciones son editables y deben revisarse antes de exportar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joemn/lyricz-timing-v0.3
- Modelo base: https://huggingface.co/mrfakename/w2v-bert-2.0-music-lyrics-ctc
- Datos externos ONNX (revisión fijada en el manifiesto): https://huggingface.co/aurare/w2v-bert-music-lyrics-ctc-onnx/tree/879db78f2d69dc92763a2d5e033c15695c29da2b
- Aplicación Lyricz: https://lyricz.moriahintelligencelabs.com/
