# dronefreak/OpenSTL-mmnist_simvp_s_hornet_one_ep200

## Resumen

OpenSTL SimVP + HorNet para Moving MNIST es un checkpoint de investigación de predicción espacio-temporal de vídeo, no un modelo de lenguaje. Desarrollado por el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), resuelve la tarea de forecasting de fotogramas: dado un clip de 10 fotogramas de entrada (1 canal, 64x64 píxeles), predice los 10 fotogramas siguientes. Este repositorio concreto es un espejo no oficial del peso `mmnist_simvp_s_hornet_one_ep200.pth` publicado en el release `mmnist-weights` del proyecto OpenSTL, convertido a safetensors de forma bit-exacta.

El modelo combina la arquitectura SimVP (un encoder-decoder convolucional puro para predicción espacio-temporal, sin recurrencia ni atención) con bloques HorNet (convoluciones recursivas con kernel global de alto orden) como extractor de características espaciales. Cuenta con 45,74 millones de parámetros y 16,3 GFLOPs por inferencia, y está entrenado durante 200 épocas con schedule OneCycle sobre el dataset sintético Moving MNIST.

Su relevancia es acotada y de tipo académico: sirve como referencia reproducible para comparar métodos de predicción de vídeo, como base para experimentos de transferencia a otros dominios espacio-temporales y como ejemplo canónico de integración de pesos OpenSTL en el ecosistema Hugging Face mediante safetensors. No está pensado para generación de texto, código ni tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con bloques HorNet (convolución recursiva de alto orden) |
| Parametros totales | 45.738.305 (45,74 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidad lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y .pth original de PyTorch |

## Arquitectura y entrenamiento

SimVP es un modelo puramente convolucional para predicción espacio-temporal: un encoder que comprime la secuencia de entrada en un espacio latente, un translator que modela la evolución temporal en ese espacio y un decoder que reconstruye los fotogramas futuros. En esta variante, el extractor espacial se sustituye por bloques HorNet, que aplican convoluciones recursivas con funciones de kernel de alto orden (gnConv) para capturar dependencias espaciales de largo alcance con coste cuadrático reducido frente a la atención. La entrada es un tensor de forma (10, 1, 64, 64) y la salida (10, 1, 64, 64), con 16,3 GFLOPs por muestra.

El entrenamiento se realizó durante 200 épocas con schedule OneCycle sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que rebotan dentro de un marco de 64x64. No se documenta uso de RLHF, DPO ni datos reales. El repositorio añade un `config.json` con los hiperparámetros registrados en el log de entrenamiento, un script `openstl_hub.py` para reconstruir el modelo y cargar los pesos de forma estricta, y verifica la conversión bit-exacta a safetensors con forward pass en CPU usando OpenSTL v0.3.0. Las métricas no se han reevaluado.

## Capacidades

- Predicción de fotogramas futuros en vídeo: dado un clip de 10 fotogramas de 64x64 en escala de grises, genera los 10 siguientes.
- Forecasting espacio-temporal de secuencias sintéticas de dígitos en movimiento (Moving MNIST).
- Inferencia determinista en CPU y GPU con PyTorch, sin dependencias de tokenizadores ni de librerías de NLP.
- Carga estricta mediante `openstl_hub.load_openstl`, que reconstruye la configuración a partir del log de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de benchmarks académicos: sirve como checkpoint de referencia para comparar métodos de predicción espacio-temporal en Moving MNIST con las métricas publicadas (MSE 29,64, MAE 83,26, SSIM 0,9331, PSNR 22,26).
- Baseline en investigación de forecasting de vídeo: permite medir la mejora de nuevas arquitecturas (Transformers espacio-temporales, SSM, etc.) frente a un SimVP+HorNet ya entrenado y verificado.
- Pruebas de integración de safetensors en pipelines PyTorch: el repo incluye loader y verificación de round-trip bit-exacto, útil para validar flujos de conversión de pesos.
- Docencia y demostraciones de predicción de vídeo: el GIF incluido y la API mínima (`_predict`) facilitan mostrar entrada frente a predicción en charlas o laboratorios.
- Experimentos de transferencia a otros dominios 64x64 en escala de grises (por ejemplo, secuencias de sensores o imágenes médicas de bajo rango dinámico) mediante fine-tuning.
- Evaluación de latencia y throughput en hardware modesto: con 16,3 GFLOPs y 287 FPS reportados, es adecuado para prototipos en tiempo real sobre GPU de consumo.
- Base para estudios de compresión y cuantización: al ser un modelo pequeño y convolucional, permite analizar el impacto de la cuantización en métricas de reconstrucción de vídeo.

## Benchmarks y rendimiento

Datos tomados de la documentación de OpenSTL, no reevaluados en este repositorio.

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 45,7 M | 16,3 G | 287 | 29,64 | 83,26 | 0,9331 | 22,26 |

No se han publicado en la información disponible resultados comparativos adicionales (por ejemplo, frente a otros métodos de OpenSTL) más allá de esta fila.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para lotes pequeños (45,74 M de parámetros, unos 183 MB de pesos, más activaciones de 10x1x64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 2080 o superiores son sobredimensionadas para esta carga.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 e incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 287 FPS reportados en la documentación de OpenSTL; la latencia concreta por muestra no se detalla y depende del hardware.
- Ejecución en CPU viable: el repositorio verifica un forward pass en CPU con carga estricta.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + HorNet (este) | 45,74 M | 10x1x64x64 | Predicción de vídeo Moving MNIST | Apache-2.0 | Hugging Face (espejo) |
| SimVP (variante base OpenSTL) | no disponible en la información | 10x1x64x64 | Predicción de vídeo Moving MNIST | Apache-2.0 | Release OpenSTL |
| Otros métodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la información | 10x1x64x64 | Predicción de vídeo Moving MNIST | Apache-2.0 | Release OpenSTL |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación numérica rigurosa. Las alternativas pertenecen al mismo benchmark y comparten protocolo de evaluación.

## Limitaciones y advertencias

- Modelo de visión especializado: no genera texto, código ni mantiene conversaciones; no debe presentarse como un LLM.
- Entrenado exclusivamente en Moving MNIST sintético: generaliza mal a vídeo real, color, resoluciones distintas de 64x64 o secuencias más largas que 10 fotogramas.
- Entrada y salida fijas: no admite longitudes variables ni otros canales sin reentrenamiento.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir fotogramas plausibles pero incorrectos; las métricas publicadas (PSNR 22,26, SSIM 0,9331) reflejan un error no despreciable.
- Sesgos: hereda los sesgos de MNIST (dígitos escritos a mano, dominio limitado); no se documenta análisis de sesgo.
- Licencia Apache-2.0 permite uso comercial del código y pesos, pero los términos del dataset Moving MNIST pueden restringir algunos usos; el autor lo advierte explícitamente.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL, y las métricas no se han reevaluado en este repositorio.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- Sin garantías de producción: pensado para investigación y reproducción de benchmarks, no para sistemas críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_hornet_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
