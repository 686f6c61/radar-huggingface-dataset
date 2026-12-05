# dronefreak/OpenSTL-taxibj_simvp_mlpmixer_cos_ep50

## Resumen

Este repositorio contiene un checkpoint de SimVP (SimVP + MLP-Mixer) entrenado sobre el conjunto de datos TaxiBJ para predicción espacio-temporal de flujos de multitudes, en la configuración de 4 fotogramas de entrada a 4 fotogramas de salida. No es un modelo de lenguaje: es un modelo de visión por computador orientado a la predicción de vídeo y a la previsión de series espacio-temporales, publicado como espejo no oficial de los pesos de referencia del benchmark OpenSTL (CAIRI AI Lab, Westlake University). El checkpoint original forma parte del release `taxibj-weights` del repositorio OpenSTL, asociado al artículo presentado en NeurIPS 2023 (Datasets and Benchmarks Track).

El modelo tiene 8,24 millones de parámetros y procesa tensores de forma 4 × 2 × 32 × 32 (tiempo × canales × alto × ancho), donde los dos canales representan los flujos de entrada y salida de pasajeros en una rejilla de 32 × 32 celdas sobre Pekín. La arquitectura combina el esquema de codificador-decodificador convolucional de SimVP con bloques MLP-Mixer para modelar dependencias espaciales y temporales, lo que da lugar a un modelo muy ligero (2,18 GFLOPs) y rápido (1974 FPS según la documentación de OpenSTL).

Su relevancia es la de un artefacto de referencia reproducible: permite cargar pesos con `safetensors` bit-idénticos a los originales en `.pth`, con `config.json` reconstruido a partir del log de entrenamiento y un cargador (`openstl_hub.py`) que reconstruye la configuración y hace carga estricta. Es útil para reproducir resultados del benchmark, comparar métodos de predicción espacio-temporal y servir de base para experimentos de forecasting de tráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques MLP-Mixer (codificador-decodificador convolucional + mixer espacial/temporal) |
| Parametros totales | 8.244.002 (8,24 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada y 4 de salida |
| Tipos de cuantizacion | no disponible (pesos en precisión original; sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no aplica (modelo no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y PyTorch `.pth` (original) |
| Forma de entrada | 4 × 2 × 32 × 32 (T × C × H × W) |
| Forma de salida | 4 × 2 × 32 × 32 (T × C × H × W) |
| FLOPs | 2,18 G |
| FPS | 1974 |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puro basado en convoluciones que prescinde de módulos recurrentes o de atención explícita: un codificador convolucional comprime la secuencia de entrada, un traductor modela la evolución temporal en el espacio latente y un decodificador reconstruye los fotogramas futuros. En esta variante, el traductor se sustituye por bloques MLP-Mixer, que alternan mezclas de tokens (espaciales) y mezclas de canales (temporales) mediante perceptrones multicapa. El resultado es un modelo muy compacto de 8,24 M de parámetros y 2,18 GFLOPs, adecuado para inferencia de alta frecuencia.

El entrenamiento se realizó durante 50 épocas con un schedule de learning rate coseno sobre TaxiBJ, el conjunto de flujos de multitudes de Pekín derivado del trabajo ST-ResNet (Zhang, Zheng y Qi, AAAI 2017). No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de su origen. No hay indicios de RLHF, DPO ni ajuste por preferencias: es un modelo de regresión supervisada sobre pares de secuencias entrada-salida. La innovación destacable es la sustitución del traductor recurrente o atencional por MLP-Mixer, que reduce coste computacional manteniendo calidad de reconstrucción (SSIM 0,9841, PSNR 39,49).

## Capacidades

- Predicción de vídeo a corto plazo: genera los 4 fotogramas siguientes a partir de 4 fotogramas observados.
- Previsión espacio-temporal de flujos de multitudes en rejillas de 32 × 32 con dos canales (entrada y salida).
- Reconstrucción de mapas de densidad con alta fidelidad estructural (SSIM 0,9841, PSNR 39,49 en el conjunto de evaluación reportado).
- Inferencia muy rápida: 1974 FPS según la documentación de OpenSTL, apta para escenarios de tiempo real.
- Integración con el ecosistema OpenSTL: carga estricta mediante `openstl_hub.py` y compatibilidad con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la predicción de tensores.

## Casos de uso

- Predicción de afluencia urbana: el modelo estima los mapas de flujo de entrada y salida de pasajeros en las próximas 4 franjas temporales a partir de las 4 anteriores, útil para planificación de transporte y gestión de multitudes en la ciudad de Pekín.
- Reproducción de benchmarks académicos: sirve para verificar resultados de SimVP + MLP-Mixer sobre TaxiBJ con carga bit-exacta, comparando MSE, MAE, SSIM y PSNR frente a otros métodos del benchmark OpenSTL.
- Baseline para investigación en forecasting espacio-temporal: al ser un checkpoint ligero (8,24 M de parámetros), es adecuado como punto de partida para experimentos de ablación o para comparar con arquitecturas más pesadas.
- Prototipado de sistemas de alerta temprana: la alta velocidad de inferencia (1974 FPS) permite integrarlo en pipelines que necesiten predicciones frecuentes sobre rejillas pequeñas.
- Docencia y divulgación: su tamano reducido y su licencia permisiva lo hacen idóneo para demostrar técnicas de predicción de vídeo y de mezcla espacial/temporal en cursos de aprendizaje profundo.
- Evaluación de infraestructura de despliegue: sirve para medir latencia y throughput en CPU/GPU con un modelo pequeño antes de escalar a modelos mayores del mismo benchmark.

## Benchmarks y rendimiento

Resultados reportados en la documentación de OpenSTL para la configuración de 50 épocas (no re-medidos en este repositorio):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas, coseno | 8,24 M | 2,18 G | 1974 | 0,3206 | 15,37 | 0,9841 | 39,49 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (8,24 M de parámetros) más el espacio de activaciones para lotes pequeños; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas. También es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en todas las tarjetas actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1974 FPS según la documentación de OpenSTL, lo que equivale a unos 0,5 ms por muestra en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + MLP-Mixer (este) | 8,24 M | 4 → 4 fotogramas, 32 × 32 | MSE 0,3206; SSIM 0,9841 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros métodos OpenSTL sobre TaxiBJ | no disponible en la información | 4 → 4 fotogramas | no disponible en la información | Apache-2.0 (OpenSTL) | Repositorio OpenSTL |
| ST-ResNet (referencia del dataset) | no disponible | no disponible | no disponible | no disponible | Publicación AAAI 2017 |

No se dispone en la información proporcionada de cifras comparativas de otros métodos del benchmark sobre TaxiBJ, por lo que la comparativa cuantitativa queda limitada al resultado propio.

## Limitaciones y advertencias

- Modelo específico de un único conjunto de datos (TaxiBJ) y de una única resolución (32 × 32); no generaliza a otras ciudades, rejillas o canales sin reentrenamiento.
- Ventana fija de 4 fotogramas de entrada y 4 de salida; no admite contextos variables ni predicciones a más largo plazo sin cambios en la configuración.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Los resultados de benchmarks proceden de la documentación de OpenSTL y no han sido re-medidos en este repositorio; deben tomarse como referencia y no como validación independiente.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL, que pueden solicitar cambios o retirada.
- La licencia Apache-2.0 cubre el código y los pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios términos, que pueden restringir determinados usos.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones poco fiables en regímenes fuera de la distribución de entrenamiento (eventos atípicos, festivos, incidentes).
- No se documentan sesgos demográficos ni geográficos más allá de la procedencia de los datos (Pekín), lo que limita su uso en otras regiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_mlpmixer_cos_ep50
- Repositorio del benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Artículo OpenSTL (NeurIPS 2023): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
