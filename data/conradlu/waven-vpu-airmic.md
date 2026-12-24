# conradlu/waven-vpu-airmic

## Resumen

WAVEN (Weighted Air-VPU Enhancement Network) es un modelo de mejora de voz que combina la señal de un micrófono de aire con la de un sensor de vibración por conducción ósea (VPU) para reducir el ruido en llamadas. Lo desarrolla el usuario conradlu y se publica bajo licencia MIT en Hugging Face. El modelo toma ambas señales, estima una máscara de ganancia y coeficientes de filtrado complejo, y reconstruye una forma de onda limpia.

Es relevante porque plantea una arquitectura de fusión por expertos (air-only CNN, DeepFilterLite y una rama de seguridad con el micrófono de aire crudo) seleccionada mediante una compuerta MLP de 12 características, con inferencia en streaming de baja latencia. El checkpoint actual tiene 10.139 parámetros y una latencia algorítmica de 100 ms, lo que lo hace apto para dispositivos con recursos muy limitados.

La evaluación se realiza sobre 180 muestras sintéticas (viento, tráfico y conversación de fondo a 0, 10 y 20 dB SNR), con mejoras medibles en SI-SNR, STOI y PESQ frente al micrófono de aire crudo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de tres expertos (air-only CNN, DeepFilterLite y rama de aire crudo) con compuerta MLP |
| Parametros totales | 10.139 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio en streaming; ventana STFT de 320 muestras, hop de 160, FFT de 512 puntos a 16 kHz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX por componentes |

## Arquitectura y entrenamiento

WAVEN combina tres ramas expertas: el micrófono de aire crudo como rama de seguridad de alto SNR, una CNN air-only de 4.817 parámetros que estima una máscara, y DeepFilterLite de 5.063 parámetros que predice una máscara de ganancia y tres taps de filtro complejo por debajo de 4 kHz. Una compuerta MLP de 259 parámetros selecciona o mezcla los expertos a partir de 12 características de audio y de diferencias entre salidas. La política automática por defecto usa `gate_temperature=0.15`, `fusion_floor=0.5` y cinco bloques de suavizado de 20 ms.

El pipeline incluye cancelación opcional de eco lejano con la referencia de reproducción, STFT (ventana de 320 muestras, hop de 160, FFT de 512 puntos a 16 kHz), conversión de espectros a características de magnitud `log1p`, ejecución de los tres expertos, cálculo de las 12 características de compuerta, ponderación de expertos e ISTFT. El streaming usa bloques de 20 ms, 200 ms de historial y 80 ms de lookahead. El entrenamiento se realizó sobre datos sintéticos; no se detallan en la información disponible el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Mejora de voz en llamadas mediante fusión de micrófono de aire y sensor VPU de conducción ósea.
- Reducción de ruido en escenarios de viento, tráfico y conversación de fondo.
- Inferencia en streaming con bloques de 20 ms y latencia algorítmica de 100 ms.
- Cancelación opcional de eco lejano usando la señal de reproducción como referencia.
- Exportación ONNX de los tres componentes aprendidos (DeepFilterLite, air-only CNN y compuerta).
- Soporte de los idiomas zh y en según los metadatos del modelo.
- No dispone de tool calling, capacidades de agentes, visión ni audio generativo.

## Casos de uso

- Reducción de ruido en auriculares con VPU: el modelo fusiona la señal del micrófono de aire con la vibración captada por el sensor de conducción ósea para limpiar la voz del usuario en entornos ruidosos, aprovechando su latencia de 100 ms para llamadas en tiempo real.
- Llamadas en exteriores con viento: la rama de aire crudo actúa como seguridad de alto SNR y la compuerta evita degradar la señal cuando el VPU no aporta información útil, lo que resulta adecuado para escenarios de viento evaluados a 0, 10 y 20 dB SNR.
- Integración en firmware de dispositivos con NPU: al tener 10.139 parámetros y exportaciones ONNX por componentes, puede embeberse en dispositivos de bajo consumo que ejecuten STFT, compuerta e ISTFT en el host.
- Procesamiento de audio en streaming para VoIP: los bloques de 20 ms con 200 ms de historial y 80 ms de lookahead permiten procesar llamadas en curso sin almacenar audio completo.
- Evaluación de pipelines de cancelación de eco: el paso opcional de AEC con la referencia de reproducción permite usar el modelo en sistemas de conferencia donde coexisten eco y ruido ambiental.
- Prototipado de investigación en fusión de sensores: el snapshot de código fuente incluido (`vpu_air_fusion_source.zip`) permite reproducir el entrenamiento y la inferencia en PyTorch para experimentar con nuevas políticas de compuerta.

## Benchmarks y rendimiento

Evaluación sobre 180 muestras sintéticas (60 de viento, 60 de tráfico y 60 de conversación a 0, 10 y 20 dB SNR):

| Metodo | SI-SNR (dB) | STOI | PESQ |
|---|---:|---:|---:|
| Microfono de aire crudo | 9.982 | 0.9000 | 2.0921 |
| CNN air-only | 13.482 | 0.9023 | 2.3612 |
| DeepFilterLite solo | 15.552 | 0.92479 | 2.71918 |
| Compuerta automatica de tres expertos | 15.581 | 0.92492 | 2.71833 |

La compuerta automática cambia el SI-SNR en -0.002 dB a 0 dB, +0.0003 dB a 10 dB y +0.088 dB a 20 dB respecto a DeepFilterLite solo. Dos de las 180 muestras obtienen una puntuación inferior al micrófono de aire crudo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (10.139 parámetros); el consumo real depende del búfer de streaming y del runtime.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU y dispositivos embebidos.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con NPU, dado su tamaño reducido.
- Opciones de despliegue: PyTorch (checkpoint `neural_fusion_100ms.pt`) y ONNX por componentes (`deep_filter_lite.onnx`, `air_only.onnx`, `gate.onnx`); no se proporciona un grafo ONNX extremo a extremo.
- Latencia y throughput: latencia algorítmica de 100 ms con bloques de 20 ms, 200 ms de historial y 80 ms de lookahead; no se publican cifras de throughput.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos de mejora de voz alternativos. Los únicos puntos de referencia son las propias ramas internas del modelo (aire crudo, CNN air-only y DeepFilterLite) recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- El checkpoint está entrenado únicamente con datos sintéticos, lo que puede limitar su generalización a grabaciones reales.
- Los experimentos relacionados de Vibravox usan captadores de vibración en la sien, no el VPU de clip de oreja Pill 2 objetivo.
- No se incluye calibración para el hardware objetivo ni validación en NPU.
- No existe un grafo ONNX extremo a extremo: STFT, comparación de salidas de expertos, suavizado de compuerta, suma ponderada, ISTFT, AEC y buffering de streaming deben implementarse en el runtime anfitrión.
- Dos de las 180 muestras evaluadas obtienen peor resultado que el micrófono de aire crudo.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.
- Licencia MIT: permite uso comercial, pero no se ofrecen garantías sobre el rendimiento en dominios no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/conradlu/waven-vpu-airmic
- Paper relacionado (Vibravox): https://arxiv.org/abs/2407.11828
