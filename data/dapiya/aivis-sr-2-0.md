# Dapiya/aivis-sr-2.0

## Resumen

AI-VIS 4x upscaler es una red neuronal de superresolución desarrollada por Dapiya que convierte imágenes visibles simuladas del satélite Himawari-8/9 (banda 3 del sensor AHI, 0,64 um) desde una rejilla de 2 km a la rejilla nativa de 0,5 km. El modelo parte de la salida del sistema AI-VIS, que sintetiza el canal visible a partir de las bandas infrarrojas tanto de día como de noche, y añade detalle espacial fino mediante un generador adversario de 12,5 millones de parámetros.

La relevancia del modelo reside en su enfoque: no busca maximizar el PSNR frente a la interpolación bicúbica, sino generar textura de nubes plausible espectralmente. En la partición de test de 2.195 teselas, el upscaler obtiene un LPIPS de 0,230 frente a 0,395 del baseline bicúbico y eleva la potencia espectral relativa en la banda de 1-2 km de 0,05 a 0,88, a costa de un PSNR ligeramente inferior (29,93 dB frente a 30,35 dB).

Se distribuye como pesos PyTorch (`.pth`) de 48 MB junto con el código de inferencia en un único archivo Python, y está pensado exclusivamente para entradas Himawari-8/9 codificadas según el dataset `Dapiya/aivis-sr-himawari`. No es un producto oficial de JMA ni de NOAA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual con 16 bloques residual-in-residual dense (RRDB) y atención ventaneada; dos etapas de upsampling (1 km y 0,5 km) |
| Parametros totales | 12,5 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en float32 PyTorch) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch, contiene `g_config` y `G_ema`) |
| Entrada | Tensor `[B,14,H,W]` (vector solar 3, vector satélite 3, 7 canales infrarrojos, máscara de tierra) más `prior [B,1,H,W]` en [-1,1] |
| Salida | Imagen `[B,1,4H,4W]` (factor 4x) |
| Resolución de entrada / salida | 2 km / 0,5 km |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El generador consta de un tronco de 16 bloques residual-in-residual dense que operan a 2 km, con un par de capas de self-attention ventaneada insertadas después de cada dos bloques. A continuación, dos etapas de upsampling llevan la representación a 1 km y finalmente a 0,5 km. La salida se suma a la imagen de 2 km previamente interpolada con bicúbica, de modo que la red aprende únicamente el residuo de alta frecuencia. No hay capas de normalización, ni pooling global, ni entrada de ruido: la inferencia es determinista y la predicción en un punto depende solo de su vecindad.

Tras la red se aplica un postproceso denominado `keep_sigma`: la luminosidad de la salida se suaviza con una gaussiana de 4 km y se reajusta a la del input de 2 km, preservando las estructuras de gran escala generadas por AI-VIS. El entrenamiento usó las 94.648 teselas de entrenamiento del dataset en dos fases: 180.000 pasos optimizando precisión de píxel y 80.000 pasos adicionales con una pérdida adversaria para añadir textura.

## Capacidades

- Superresolución 4x de imágenes visibles simuladas de Himawari-8/9, de 2 km a 0,5 km.
- Generación de textura de nubes espectralmente plausible en la banda de 1-2 km.
- Funcionamiento diurno y nocturno, ya que hereda la simulación AI-VIS a partir de infrarrojos.
- Entrada multimodal auxiliar: vectores solar y satelital, siete canales infrarrojos y máscara de tierra.
- Inferencia determinista y por ventanas (windowed inference) para teselas grandes.
- Cálculo de métricas (PSNR, LPIPS, detalle fino) incluido en el mismo archivo de código.
- No soporta tool calling, agentes, texto ni otros idiomas: es exclusivamente image-to-image.

## Casos de uso

- Visualización meteorológica de alta resolución: generar imágenes visibles a 0,5 km para boletines y paneles de nubes, aprovechando que el modelo conserva las grandes escalas mediante `keep_sigma`.
- Relleno nocturno del canal visible: como AI-VIS simula el visible desde infrarrojos, el upscaler permite disponer de detalle a 0,5 km también de noche, cuando no hay observación visible real.
- Investigación en superresolución de satélite: servir de baseline reproducible (pesos, código y CSV de puntuaciones por tesela) para comparar arquitecturas con y sin pérdida adversaria.
- Análisis de textura nubosa: la alta potencia espectral relativa (0,88) en 1-2 km facilita estudios estadísticos de estructura de nubes a escalas sub-2 km.
- Docencia y demostraciones: el notebook de Colab descarga pesos y 24 teselas de test sin configuración, útil para talleres de teledetección.
- Prototipado de pipelines de nowcasting: integrar la salida 0,5 km como entrada visual de modelos de predicción a muy corto plazo, con la advertencia de que el detalle es plausible, no observado.

## Benchmarks y rendimiento

Resultados sobre 2.195 teselas de test (ángulo cenital solar hasta 80 grados), frente a interpolación bicúbica del input de 2 km:

| Metrica | Bicubic baseline | Este upscaler |
|---|---|---|
| PSNR (dB) | 30,35 | 29,93 |
| Detalle fino correcto | 0,214 | 0,383 |
| LPIPS | 0,395 | 0,230 |
| Potencia espectral a 1-2 km (relativa a la real) | 0,05 | 0,88 |

"Detalle fino correcto" se define como la intensidad del detalle de 0,5 a 1 km relativa a la de la imagen real, multiplicada por su correlación con el detalle real. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos ocupan 48 MB y el modelo tiene 12,5 millones de parámetros. La memoria vendrá dominada por el tamaño de la tesela y el modo de inferencia por ventanas.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3060 o superiores; también puede ejecutarse en CPU, aunque más lento.
- Cabe holgadamente en GPU de consumo y en entornos con poca memoria.
- Opciones de despliegue: PyTorch con el script `aivis_sr.py` proporcionado; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de imagen de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-VIS 4x upscaler (este) | 12,5 M | Superresolución de visible simulado Himawari | 2 km -> 0,5 km | no disponible | Hugging Face |
| Bicubic baseline | 0 | Interpolación clásica | 2 km -> 0,5 km | no aplica | incluido en el repo |
| Otros upscalers de satélite | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el baseline bicúbico incluido en el propio repositorio; no se dispone de datos de modelos alternativos comparables.

## Limitaciones y advertencias

- El PSNR es inferior al del baseline bicúbico en el 98% de las teselas de test: el detalle generado es realista pero no coincide exactamente con el detalle real, lo que penaliza esta métrica.
- La correlación del detalle fino con el real es de aproximadamente 0,4: la textura es plausible para la escena, no una observación de elementos nubosos individuales.
- Los errores de la imagen AI-VIS de 2 km se propagan sin corregirse.
- Solo se ha probado con entradas Himawari-8/9 codificadas según el dataset `Dapiya/aivis-sr-himawari`; no se ha validado con otras fuentes ni sensores.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- No es un producto oficial de JMA ni de NOAA; no debe usarse como fuente operativa oficial.
- Durante el desarrollo se compararon modelos candidatos sobre la misma partición de test, lo que puede introducir un sesgo de selección en las métricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dapiya/aivis-sr-2.0
- Dataset de entrenamiento y test: https://huggingface.co/datasets/Dapiya/aivis-sr-himawari
- Notebook de demostración en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/Dapiya/aivis-sr-2.0/blob/main/AIVIS_upscaler_demo.ipynb
- Pesos: https://huggingface.co/Dapiya/aivis-sr-2.0/blob/main/aivis_sr4x_long_keep2_80k.pth
- Código de inferencia: https://huggingface.co/Dapiya/aivis-sr-2.0/blob/main/aivis_sr.py
- Puntuaciones por tesela: https://huggingface.co/Dapiya/aivis-sr-2.0/blob/main/test_reference.csv
