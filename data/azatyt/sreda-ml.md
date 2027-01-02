# Azatyt/sreda-ml

## Resumen

Sreda ML 0.7.0 es un conjunto de redes neuronales que actúa como sustituto (surrogate) del solver de lattice Boltzmann de Sreda (D3Q27, colisión cumulante, LES) para predecir el campo de viento en entornos urbanos a partir de la huella y la altura de los edificios. El modelo estima la velocidad media del viento y, desde la versión 0.7.0, también la desviación estándar de las fluctuaciones (base para calcular rachas). Lo desarrolla el autor Azatyt y se publica en Hugging Face bajo licencia Apache 2.0.

La relevancia práctica está en el coste computacional: el nivel peatonal de una ventana de 150 × 150 m tarda entre uno y dos segundos en un portátil con las redes ONNX, frente a decenas de minutos o varias horas del solver en una GPU de escritorio. Está entrenado sobre resultados del solver para bloques urbanos reales y sintéticos, y se distribuye como un pack de varios ficheros ONNX (73 MB para el viento medio hasta 6 m; 247 MB en total con las bandas de altura y rachas). La model card lo marca explícitamente como estado de vista previa (preview).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo U-Net (surrogate image-to-image) sobre campo 3D de viento |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (redes preentrenadas en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ficheros `model.onnx` y `sreda-ml-vec-0.7.0.{N,S,V}.onnx`) |

## Arquitectura y entrenamiento

El modelo es un surrogate neuronal de una red U-Net que transforma la geometría de los edificios (huellas y alturas sobre terreno plano) en campos de viento tridimensionales. Las redes se entrenaron con resultados del solver de lattice Boltzmann de Sreda, con malla D3Q27, colisión cumulante y simulación de grandes remolinos (LES), tanto sobre bloques urbanos reales como sintéticos. El pack se divide en bandas de altura: `model.onnx` (versión 0.6.2) cubre el viento medio de 0 a 6 m; `sreda-ml-vec-0.7.0.N.onnx` cubre 0 a 12 m (incluye rachas); `S` cubre de 12 m hasta por encima del techo más alto (36 m o más); y `V` desde ahí hasta la parte superior del dominio simulado.

Cada banda se predice de 6 m en 6 m. Las redes 0.7.0 devuelven velocidad media, componentes u, v, w y las desviaciones estándar σu, σv, σw y σ_tot; la racha se calcula como media más un factor elegido por el usuario (la app web usa media + 3·σ_tot/√3). Todos los valores son fracciones de U_in (velocidad no perturbada a 1,75 m); para pasar a m/s se multiplica por 0,494 × U10. No se documenta el número exacto de tokens ni de episodios de entrenamiento.

## Capacidades

- Predicción del mapa de viento peatonal a 1,75 m (`predict`), devolviendo el campo K.
- Predicción del campo de viento medio (velocidad, u, v, w) en ocho capas entre 0 y 6 m (`predict_field`).
- Predicción por bandas de 6 m a cualquier altura, con media y desviaciones σu, σv, σw, σ_tot (`predict_band`).
- Cálculo de rachas a partir de la desviación estándar con el factor que elija el usuario.
- Entrada: lista de edificios con huella (esquinas x, y en metros) y altura; terreno plano.
- Ejecución en CPU o GPU mediante ONNX Runtime (también en navegador en sredapp.com).
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, tool calling ni agentes.

## Casos de uso

- Estudios preliminares de confort peatonal: calcular en segundos el mapa de viento a 1,75 m de una manzana para comparar orientaciones o alturas de edificios antes de lanzar una simulación completa.
- Comparación de alternativas de diseño: iterar sobre decenas de variantes de huella y altura usando `predict` como filtro rápido y reservar el solver para las finalistas.
- Evaluación rápida de rachas en zonas peatonales: usar `predict_band` para obtener σ_tot y estimar rachas con el factor deseado en una banda de 6 m.
- Análisis de viento en altura: consultar las bandas S y V para estudiar el flujo entre 12 m y por encima del techo más alto, útil para cubiertas y niveles intermedios.
- Herramientas interactivas en navegador: integrar los ONNX en una app web (como hace sredapp.com) para visualización en tiempo real sin servidor GPU.
- Docencia y experimentación: ejecutar el ejemplo (`sreda_ml_example.py`) en un portátil con CPU para ilustrar campos de viento urbanos sin infraestructura de CFD.

## Benchmarks y rendimiento

Los datos de validación publicados en la model card son:

| Prueba | Resultado |
|---|---|
| Viento medio a 1,75 m frente al solver (ciudades de Kazajistán, Bielorrusia y Rusia) | correlación 0,85 |
| Viento medio a 1,75 m frente al solver (Osaka) | correlación 0,87 |
| Viento medio a 1,75 m frente al solver (otras ciudades japonesas) | correlación 0,88 |
| Viento medio frente a túnel de viento AIJ (casos C, D y E) | correlación 0,68 a 0,96 |
| Rachas a 1,875 m frente al solver (σ_tot) | correlación 0,88 (dos ejecuciones del solver: 0,93) |
| Error en el 5 % de celdas más ventosas | viento medio 15 % por debajo del solver; racha 12 % por debajo |
| Filas regulares de edificios iguales con viento a 15° (DIPLOS, 294 bloques) | correlación -0,56 entre 3 y 10 m (fallo conocido) |
| Mismo caso a 0°, 45° y 90° | correlaciones 0,90, 0,84 y 0,97 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el ejemplo del autor corre con `onnxruntime` en CPU; una ventana de 150 × 150 m tarda uno a dos segundos en un portátil.
- VRAM estimada: no disponible de forma explícita; los ficheros pesan 73 MB (`model.onnx`), 146 MB con la banda N y 247 MB con N, S y V, por lo que caben en cualquier GPU de consumo y en muchas CPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime sirve y no es necesaria una A100/H100.
- Cabe en GPU de consumo: sí, con amplio margen dado el tamaño de los pesos.
- Despliegue: ONNX Runtime (CPUExecutionProvider o GPU), ejecución en navegador (sredapp.com) y scripts Python de ejemplo (`sreda_ml_example.py`, `sreda_ml_gust_example.py`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de red.
- Latencia: 1-2 s por ventana de 150 × 150 m en portátil; throughput no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia de la alternativa tradicional, el solver de lattice Boltzmann de Sreda (D3Q27, cumulante, LES) tarda de decenas de minutos a horas en una GPU de escritorio frente a 1-2 s del surrogate, pero no es un modelo neuronal y no se dispone de sus métricas en esta ficha.

| Modelo | Tipo | Cobertura | Licencia | Estado |
|---|---|---|---|---|
| Sreda ML 0.7.0 | Surrogate neuronal (U-Net ONNX) | Viento medio y rachas, cualquier altura por bandas | Apache 2.0 | Preview |
| Solver Sreda (lattice Boltzmann D3Q27) | CFD numérico | Campo completo | no disponible | Referencia de entrenamiento |
| Otros surrogates urbanos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado preview: sirve para estudios tempranos y comparación de opciones; no debe usarse para aprobar diseños ni certificar confort de viento. Las decisiones importantes deben verificarse con simulación completa o túnel de viento.
- Fallo conocido: en filas regulares de edificios iguales con viento oblicuo a 15° (DIPLOS, 294 bloques) el modelo envía el flujo rápido por calles equivocadas (correlación -0,56 entre 3 y 10 m). El solver sí sigue el túnel (0,83), por lo que el error está en las redes; se planea entrenar la próxima versión con estos layouts.
- Subestima el viento fuerte: en el 5 % de celdas más ventosas, el viento medio queda de media un 15 % por debajo del solver y la racha un 12 %.
- No cubre terreno, árboles ni agua, ni perfiles de viento distintos del tipo urbano de entrenamiento (longitud de rugosidad 0,5 m).
- Las pruebas de aceptación se definieron antes del entrenamiento: `model.onnx` no superó la suya; las redes 0.7.0 pasaron la de rachas y fallaron una de las 27 filas de la prueba de viento medio.
- La racha no se entrega directamente: hay que fijar el factor sobre σ_tot, lo que introduce una decisión del usuario.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; no se documentan restricciones adicionales.
- No hay idiomas ni contexto aplicables; los datos de entrada deben usar terreno plano y unidades en metros.

## Enlaces

- Hugging Face: https://huggingface.co/Azatyt/sreda-ml
- Aplicación web (ejecución en navegador): https://sredapp.com
