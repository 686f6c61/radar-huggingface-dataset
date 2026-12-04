# litert-community/t0-gamma

## Resumen

t0-gamma es un modelo de previsión probabilística de series temporales desarrollado por The Forecasting Company y redistribuido por la comunidad litert-community en formato LiteRT (TFLite) para su ejecución en CPU, incluyendo dispositivos Android. El modelo original está disponible en PyTorch, y esta versión lo convierte a un único fichero float32 de LiteRT de aproximadamente 1 GB, pensado para inferencia en el borde (edge) sin GPU ni NPU.

El modelo resuelve el problema de generar previsiones con incertidumbre cuantificada: dada una ventana de contexto de 512 valores de una única serie temporal, devuelve los 64 pasos siguientes en 21 niveles de cuantil (0,01 a 0,99), lo que permite construir intervalos de predicción además de la mediana. Es relevante porque demuestra que un modelo de previsión probabilística puede ejecutarse en un teléfono móvil con latencias del orden de 22 ms por llamada.

La arquitectura subyacente no se detalla en la información disponible; la model card de esta conversión solo describe la interfaz de entrada/salida, el proceso de validación numérica frente al modelo PyTorch del editor y los tiempos de ejecución medidos en un Galaxy S26 y en un Mac con Apple silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de previsión de series temporales; arquitectura original no detallada en la información) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 512 valores de entrada (ventana fija); salida de 64 pasos |
| Tipos de cuantización | float32 (único fichero publicado: `t0-gamma-fp32.tflite`) |
| Idiomas soportados | no aplica (modelo numérico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`), float32 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original en la documentación proporcionada. La model card de esta conversión describe únicamente el contrato de inferencia: una firma `serving_default` con un tensor de entrada `context` de forma `[1, 512]` en float32 (los últimos 512 valores de una serie, del más antiguo al más reciente, con NaN para valores ausentes) y un tensor de salida `quantiles` de forma `[1, 64, 21]` en float32 (64 pasos futuros en 21 niveles de cuantil: 0,01, 0,05, 0,10, ..., 0,95, 0,99, siendo el índice 10 la mediana).

El fichero escala internamente la serie, por lo que se le pasan valores en bruto y la previsión se devuelve en las mismas unidades. La conversión a LiteRT se validó numéricamente contra el modelo PyTorch del editor (ejecutado con `tfc-t0` 0.6.1 en float32 sobre CPU de Mac) con un umbral de diferencia máxima de 0,005 por valor (normalizado por la magnitud cuando esta supera 1). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o ajuste por preferencias.

## Capacidades

- Previsión probabilística de series temporales univariantes: 64 pasos futuros a partir de 512 valores históricos.
- Salida en 21 niveles de cuantil, lo que permite construir intervalos de predicción y estimar la mediana (índice 10).
- Manejo de valores ausentes mediante NaN en la entrada.
- Escalado interno de la serie: acepta valores en bruto y devuelve la previsión en las mismas unidades.
- Ejecución en CPU de dispositivos móviles Android y en CPU de Mac con Apple silicon.
- No soporta en este fichero: varias series por llamada, covariables, otros horizontes ni selección de niveles de cuantil (opciones disponibles en el modelo original del editor).

## Casos de uso

- Previsión de demanda en aplicaciones móviles de inventario o retail: el modelo puede ejecutarse en el propio dispositivo con 22 ms por previsión, generando intervalos de confianza para el stock de las próximas 64 unidades de tiempo sin enviar datos a la nube.
- Monitorización de sensores IoT en el borde: con una ventana de 512 lecturas y salida de 64 pasos, permite detectar desviaciones futuras respecto a lo esperado y disparar alertas localmente, manteniendo los datos en el dispositivo.
- Predicción de métricas operativas (latencia, carga, consumo) en paneles móviles: la salida por cuantiles permite mostrar bandas de incertidumbre al usuario en lugar de una única cifra.
- Aplicaciones de salud o fitness que proyectan métricas fisiológicas: el soporte de NaN para valores ausentes encaja con series con huecos por sensores desconectados.
- Previsión financiera o de series de negocio en herramientas de escritorio: la ejecución en CPU de Mac con LiteRT permite integrar el modelo en scripts de análisis sin infraestructura GPU.
- Prototipado y validación offline: al ser un único fichero TFLite de ~1 GB con licencia Apache 2.0, se puede empaquetar en apps Android y comparar resultados contra el modelo PyTorch del editor con la misma interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de series temporales y no de lenguaje.

Datos de rendimiento medidos por el editor de la conversión:

| Métrica | Valor |
|---|---|
| Latencia por previsión (Galaxy S26, Snapdragon SM8850, CPU, 4 hilos) | 22,1–23,2 ms; mediana 22,3 ms en cinco llamadas (la primera, 32,8 ms) |
| Diferencia máxima frente al modelo PyTorch (6 series de prueba) | 0,000031 (umbral exigido: 0,005) |
| Memoria residente máxima del proceso (estimación inferior) | ≥ 1,92 GiB |
| Tamaño del fichero | 1.022.984.064 bytes (~1 GB) |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- Memoria RAM: el proceso alcanzó al menos 1,92 GiB de memoria residente máxima en la prueba en teléfono, por lo que se recomienda disponer de al menos 2–3 GiB libres.
- GPU recomendadas: no aplica; solo se validó en CPU (no se probaron GPU ni NPU del teléfono).
- Cabe en consumer GPU: no aplica; el objetivo es ejecución en CPU de móvil y Mac.
- Dispositivos probados: Galaxy S26 (Android 16, LiteRT 2.3.0 para Android, 4 hilos) y Mac con Apple silicon (Python 3.12, `ai-edge-litert` 2.3.0).
- Opciones de despliegue: LiteRT / TFLite (`ai-edge-litert` en Python, LiteRT para Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: ~22 ms por previsión en Galaxy S26; no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de previsión de series temporales comparables en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Esta conversión solo incluye una configuración fija: una serie por llamada, contexto de 512 valores, horizonte de 64 pasos y 21 cuantiles fijos. Las opciones del modelo original (varias series, covariables, otros horizontes, selección de cuantiles) no están disponibles en este fichero.
- Solo se validó en CPU del Galaxy S26 y en CPU de Mac con Apple silicon; no se probaron GPU ni NPU del teléfono ni otros dispositivos Android.
- La validación numérica se hizo sobre seis series sintéticas; no hay evaluación sobre datos reales publicada en la información disponible.
- El rendimiento está "en ajuste" según el editor; las cifras de latencia pueden cambiar en futuras actualizaciones.
- La memoria residente máxima medida (≥ 1,92 GiB) es una estimación inferior, ya que el muestreador solo capturó el proceso una vez; el pico real puede ser mayor.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas, al no ser un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el fichero es una forma modificada del modelo del editor y debe conservarse el fichero `NOTICE` con las atribuciones.
- No se detalla la arquitectura ni los datos de entrenamiento del modelo original, lo que dificulta evaluar su robustez fuera de los dominios de las series de prueba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/t0-gamma
- Modelo original del editor: https://huggingface.co/theforecastingcompany/t0-gamma
- Revisión concreta del modelo original referenciada: https://huggingface.co/theforecastingcompany/t0-gamma/tree/fef67abad3eed4f227c7b536a6e8ee4e9ab1080d
- Licencia Apache 2.0: https://huggingface.co/litert-community/t0-gamma/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/litert-community/t0-gamma/blob/main/NOTICE
