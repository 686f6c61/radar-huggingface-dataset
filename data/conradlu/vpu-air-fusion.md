# conradlu/vpu-air-fusion

## Resumen

WAVEN (Weighted Air-VPU Enhancement Network) es un modelo de mejora de voz en tiempo real que combina la señal de un micrófono aéreo con la de un sensor de vibración por conducción ósea (VPU) para reducir el ruido en llamadas. Lo publica el usuario conradlu en Hugging Face bajo licencia MIT, con un checkpoint de solo 10.139 parámetros y una latencia algorítmica de 100 ms.

La propuesta es poco convencional: en lugar de un único estimador de máscara, el modelo integra tres expertos (el micrófono aéreo en bruto como rama de seguridad, una CNN solo-aire de 4.817 parámetros y un DeepFilterLite de 5.063 parámetros que predice máscara de ganancia y tres taps de filtro complejo por debajo de 4 kHz) y una MLP de compuerta de 259 parámetros que decide cómo mezclarlos a partir de 12 características.

Es relevante para desarrolladores de audio embebido porque el tamaño es extremadamente pequeño (compatible con DSP o NPU de bajo consumo), el pipeline es totalmente en streaming y se publican exportaciones ONNX de los tres componentes aprendidos. El entrenamiento, sin embargo, es únicamente sintético y no se ha validado en el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de tres expertos: CNN solo-aire + DeepFilterLite (enmascarado y filtrado complejo) + MLP de compuerta |
| Parametros totales | 10.139 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa bloques de 20 ms con 200 ms de historial y 80 ms de lookahead (latencia algorítmica de 100 ms) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch en FP32 y exportaciones ONNX; no se documentan esquemas de cuantización) |
| Idiomas soportados | zh, en (etiquetas de la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`neural_fusion_100ms.pt`) y ONNX por componente (`deep_filter_lite.onnx`, `air_only.onnx`, `gate.onnx`) |

## Arquitectura y entrenamiento

El modelo opera sobre espectrogramas STFT de 16 kHz con ventana de 320 muestras, salto de 160 muestras y FFT de 512 puntos. Las magnitudes de aire y VPU se convierten a características `log1p` y alimentan a los tres expertos en paralelo. El primero es el micrófono aéreo en bruto, que actúa como rama de seguridad de alto SNR. El segundo es una CNN solo-aire de 4.817 parámetros que estima una máscara. El tercero es DeepFilterLite, de 5.063 parámetros, que predice una máscara de ganancia y tres coeficientes de filtro complejo por debajo de 4 kHz. Una MLP de compuerta de 259 parámetros recibe 12 características (de audio y de diferencias entre salidas de expertos) y produce los pesos de mezcla, con `gate_temperature=0.15`, `fusion_floor=0.5` y cinco bloques de suavizado de 20 ms. La reconstrucción se hace con ISTFT.

El entrenamiento se realizó sobre datos sintéticos: 180 muestras de evaluación con 60 de viento, 60 de tráfico y 60 de charla, a 0, 10 y 20 dB de SNR. No se documenta el volumen total de datos de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o algún tipo de ajuste por preferencias (no aplica en un modelo de audio de este tipo). Los experimentos relacionados con Vibravox emplean captadores de vibración en la sien, no el VPU de pinza de oreja Pill 2 que es el objetivo declarado del modelo, por lo que la transferencia al hardware final no está verificada.

## Capacidades

- Mejora de voz en tiempo real a partir de dos señales: micrófono aéreo y sensor VPU de conducción ósea.
- Reducción de ruido en llamadas con latencia algorítmica de 100 ms y procesamiento por bloques de 20 ms.
- Cancelación opcional de eco de extremo lejano (AEC) usando la referencia de reproducción antes del bloque STFT.
- Selección adaptativa de experto mediante compuerta aprendida, con mezcla suave y umbral de seguridad (`fusion_floor=0.5`).
- Filtrado complejo por debajo de 4 kHz con tres taps (DeepFilterLite).
- Inferencia en streaming con 200 ms de historial y 80 ms de lookahead.
- Exportación ONNX de los tres componentes aprendidos para integración en runtimes nativos.
- Soporte declarado de chino (zh) e inglés (en) en las etiquetas del repositorio; no se detalla el tratamiento multilingüe.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Reducción de ruido en auriculares con VPU: el modelo fusiona la señal del micrófono aéreo con la vibración captada por el sensor de conducción ósea para limpiar la voz del usuario en entornos ruidosos, aprovechando que el VPU es inmune al ruido aéreo.
- Llamadas VoIP en movilidad: con 100 ms de latencia algorítmica y bloques de 20 ms, encaja en el presupuesto de latencia de una llamada bidireccional sin introducir eco perceptible.
- Integración en DSP o NPU de bajo consumo: los 10.139 parámetros y las exportaciones ONNX permiten desplegar el pipeline en hardware embebido de auriculares o wearables, siempre que el host implemente STFT, ISTFT y el buffer de streaming.
- Preprocesado para ASR en entornos hostiles: al mejorar el SNR (de 9,982 dB a 15,581 dB de SI-SNR en la evaluación sintética), la señal de salida puede alimentar un reconocedor de voz en escenarios de viento, tráfico o charla de fondo.
- Sistemas de comunicación en cascos industriales o de emergencias: la rama de seguridad con el micrófono aéreo en bruto y el `fusion_floor=0.5` limitan el riesgo de que la compuerta degrade la señal cuando el VPU no aporta información útil.
- Evaluación e investigación en fusión aire-VPU: el repositorio incluye el código fuente de inferencia y entrenamiento (`vpu_air_fusion_source.zip`), métricas por muestra (`metrics.csv`) y configuraciones de streaming, lo que facilita reproducir y extender el enfoque.
- Prototipado de AEC + denoising en un solo pipeline: la cancelación de eco opcional con la referencia de reproducción permite usar el modelo como etapa única de limpieza en dispositivos con altavoz y micrófono cercanos.

## Benchmarks y rendimiento

Evaluación sobre 180 muestras sintéticas (60 de viento, 60 de tráfico, 60 de charla) a 0, 10 y 20 dB de SNR:

| Metodo | SI-SNR (dB) | STOI | PESQ |
|---|---:|---:|---:|
| Microfono aereo en bruto | 9,982 | 0,9000 | 2,0921 |
| CNN solo-aire | 13,482 | 0,9023 | 2,3612 |
| DeepFilterLite solo | 15,552 | 0,92479 | 2,71918 |
| Compuerta automatica de tres expertos | 15,581 | 0,92492 | 2,71833 |

La compuerta automática cambia el SI-SNR en -0,002 dB a 0 dB de SNR, +0,0003 dB a 10 dB y +0,088 dB a 20 dB respecto a DeepFilterLite solo. Dos de las 180 muestras puntúan por debajo del micrófono aéreo en bruto. No se han publicado resultados de benchmarks en la información disponible más allá de esta evaluación interna.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en FP32 (10.139 parámetros); el consumo real vendrá del buffer de streaming y de las transformadas STFT/ISTFT en el host.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (incluso integradas) es suficiente. El modelo está pensado para CPU, DSP o NPU.
- Cabe en cualquier GPU consumer y en hardware embebido; el cuello de botella es la latencia del host, no la memoria.
- Opciones de despliegue: PyTorch (checkpoint `neural_fusion_100ms.pt`) y ONNX Runtime para los tres componentes (`deep_filter_lite.onnx`, `air_only.onnx`, `gate.onnx`). No se proporciona un grafo ONNX extremo a extremo; STFT, comparación de salidas, suavizado de compuerta, suma ponderada, ISTFT, AEC y buffering deben implementarse en el runtime anfitrión.
- Latencia y throughput estimados: latencia algorítmica de 100 ms (20 ms de bloque, 200 ms de historial, 80 ms de lookahead). No se publican cifras de throughput ni de latencia medida en hardware concreto.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de mejora de voz con fusión de sensores de conducción ósea en la información proporcionada. La única referencia interna es la versión anterior del propio modelo (una CNN única de 4.961 parámetros), que fue sustituida por esta arquitectura de tres expertos. Como referencia de la categoría, DeepFilterNet es un modelo de filtrado complejo para mejora de voz, pero no se aportan datos de comparación directa en esta ficha.

| Modelo | Parametros | Contexto / latencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| WAVEN (este modelo) | 10.139 | 100 ms algorítmicos, streaming | MIT | Hugging Face (`conradlu/vpu-air-fusion`) |
| WAVEN version anterior (CNN unica) | 4.961 | no disponible | MIT | Retirada (`fusion_cnn.onnx` eliminado) |
| DeepFilterNet | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint está entrenado únicamente con datos sintéticos; el rendimiento en grabaciones reales de llamadas no está validado.
- Los experimentos relacionados con Vibravox usan captadores de vibración en la sien, no el VPU de pinza de oreja Pill 2 objetivo, por lo que la calibración al hardware final está pendiente.
- No se incluye calibración de hardware objetivo ni validación en NPU.
- Solo existen exportaciones ONNX por componente; no hay un grafo ONNX extremo a extremo, lo que obliga a implementar en el host STFT, ISTFT, AEC, suavizado de compuerta y buffering.
- Dos de las 180 muestras de evaluación puntúan por debajo del micrófono aéreo en bruto, lo que indica que la compuerta no garantiza mejora en todos los casos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB; no hay evidencia de uso en producción ni de revisión por la comunidad.
- La licencia MIT permite uso comercial, pero no se documentan patentes ni restricciones adicionales sobre los datos de entrenamiento sintético.
- No se detallan sesgos conocidos ni el comportamiento fuera de los idiomas declarados (zh, en).

## Enlaces

- Hugging Face: https://huggingface.co/conradlu/vpu-air-fusion
- Paper relacionado (Vibravox): https://arxiv.org/abs/2407.11828
- Archivos del repositorio: `neural_fusion_100ms.pt`, `deep_filter_lite.onnx`, `air_only.onnx`, `gate.onnx`, `onnx_validation.json`, `model_info.json`, `manifest.json`, `summary.json`, `comparison_summary.json`, `robustness_summary.json`, `metrics.csv`, `metrics.json`, `model_architecture.png`, `vpu_air_fusion_source.zip`
