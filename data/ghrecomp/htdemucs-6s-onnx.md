# GHRecomp/htdemucs-6s-onnx

## Resumen

htdemucs-6s-onnx es una conversión al formato ONNX del modelo Hybrid Transformer Demucs (HTDemucs), un sistema de separación de fuentes musicales desarrollado originalmente por Meta AI Research (Facebook AI). El modelo original combina una arquitectura híbrida de transformer y redes convolucionales para separar una mezcla musical en sus componentes (voces, batería, bajo y otros), y esta variante concreta, publicada por el usuario GHRecomp, ofrece los pesos exportados a ONNX con un tamaño de repositorio de aproximadamente 0,1 GB. La designación "6s" en el nombre sugiere una variante de segmento corto (6 segundos), habitual en las exportaciones de HTDemucs para inferencia por fragmentos.

La relevancia de esta ficha radica en que las exportaciones ONNX de modelos de separación de audio son escasas y permiten ejecutar el modelo en runtimes multiplataforma (ONNX Runtime, Web, C++, etc.) sin depender del ecosistema PyTorch original. Sin embargo, la información publicada por el autor es mínima: la model card solo contiene la licencia MIT, sin especificaciones, benchmarks ni instrucciones de uso.

Se trata, por tanto, de un artefacto técnico de nicho orientado a desarrolladores que ya conocen HTDemucs y necesitan una versión portable del mismo. No hay datos publicados sobre parámetros, contexto (no aplica, es un modelo de audio), idiomas ni rendimiento medido en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (HTDemucs): encoder/decoder convolucional con capas transformer en el dominio espectral; variante de segmento de 6 segundos segun el nombre |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio); segmento de inferencia de 6 s segun el nombre |
| Tipos de cuantizacion | no disponible (exportacion ONNX; se desconoce si los pesos son FP32, FP16 o cuantizados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre audio musical) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente, HTDemucs, es una arquitectura híbrida que procesa la mezcla musical en dos dominios: una rama temporal convolucional (estilo U-Net con skip connections) y una rama espectral basada en transformer que opera sobre la representación tiempo-frecuencia. Las predicciones de ambas ramas se combinan para reconstruir las cuatro pistas de origen (voces, batería, bajo y otros). Esta exportación concreta a ONNX no incluye información sobre el proceso de entrenamiento, el número de tokens o muestras utilizadas, la composición del dataset ni si hubo ajuste fino adicional. El sufijo "6s" apunta a una configuración de segmento corto típica de las variantes optimizadas para inferencia por ventanas, pero el autor no lo documenta.

No se dispone de detalles sobre innovaciones técnicas adicionales en esta exportación (por ejemplo, si se eliminaron operaciones no soportadas por ONNX, si se fijaron formas dinámicas o si se aplicó alguna optimización de grafo). Cualquier afirmación al respecto sería especulativa.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: voces, batería, bajo y otros, a partir de una mezcla de audio.
- Ejecución portable mediante ONNX Runtime en múltiples plataformas (Python, C++, JavaScript/Web, móvil) sin necesidad de PyTorch.
- Procesamiento por segmentos (6 s según el nombre), lo que permite trocear pistas largas y reconstruir la salida.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio de entrada en sentido generativo (la entrada es audio, la salida son pistas de audio separadas).

## Casos de uso

- Karaoke y eliminación de voces: se puede procesar una canción por ventanas de 6 s, extraer la pista de voces y restarla de la mezcla para generar una versión instrumental, desplegando el modelo ONNX en un servicio web sin dependencias de PyTorch.
- Remezclas y producción musical: separar batería y bajo para reutilizarlos en nuevas composiciones o para aplicar procesado independiente (compresión, ecualización) sobre cada pista.
- Transcripción asistida: aislar la pista de voces antes de pasarla a un sistema de reconocimiento automático de habla o a un transcriptor de letras, mejorando la relación señal-ruido.
- Herramientas de escritorio multiplataforma: integrar el ONNX en aplicaciones nativas (C++/Qt, Electron) gracias a la portabilidad del formato, sin empaquetar el stack completo de PyTorch.
- Procesamiento por lotes en servidor: usar ONNX Runtime con ejecución en CPU o GPU para separar catálogos de canciones en pipelines de preprocesado de datos musicales.
- Investigación en MIR (Music Information Retrieval): emplear la versión ONNX como referencia reproducible en experimentos de separación de fuentes, comparando la salida con la implementación original en PyTorch.
- Aplicaciones web en el navegador: cargar el modelo con onnxruntime-web para ofrecer separación de fuentes en cliente, siempre que el tamaño (0,1 GB) y el segmento de 6 s sean aceptables para el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con un repositorio de 0,1 GB, los pesos en FP32 rondarían esa cifra y en FP16 la mitad. La memoria de trabajo adicional depende del tamaño del segmento (6 s) y del batch.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del artefacto, cualquier GPU con al menos 2-4 GB de VRAM libre debería poder ejecutar la inferencia por segmentos; una RTX 3060 o superior es un punto de partida razonable.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no hay confirmación del autor.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), onnxruntime-web, y conversión adicional a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles; dependen del hardware, del tamaño de segmento y de si se ejecuta en CPU o GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Pistas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| htdemucs-6s-onnx (este) | HTDemucs exportado | 4 (voces, batería, bajo, otros) | ONNX | MIT | Hugging Face, sin descargas registradas |
| HTDemucs original (Meta AI) | PyTorch | 4 | PyTorch (.th) | MIT | Repositorio oficial de Demucs |
| Demucs v3 | PyTorch | 4 | PyTorch | MIT | Repositorio oficial de Demucs |
| Spleeter (Deezer) | TensorFlow | 2 o 4 | TensorFlow | MIT | GitHub de Deezer |

La comparación se limita a la categoría funcional (separación de fuentes); no hay datos de rendimiento publicados para esta exportación ONNX que permitan comparar métricas como SDR.

## Limitaciones y advertencias

- La model card no documenta parámetros, datos de entrenamiento ni procedencia exacta de los pesos; no se puede verificar que correspondan a una versión oficial de HTDemucs.
- El repositorio tiene 0 descargas y 0 likes, lo que reduce la evidencia de validación por la comunidad.
- El sufijo "6s" no está explicado; podría implicar artefactos en los bordes de cada segmento si no se aplica solapamiento y reconstrucción adecuada.
- No hay información sobre sesgos: en separación de fuentes, el modelo puede degradarse con géneros poco representados en el dataset original o con mezclas muy densas.
- Riesgo de alucinación en sentido figurado: puede introducir artefactos o "inventar" contenido en pistas cuando la fuente es débil o está enmascarada.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero conviene verificar la licencia del modelo original y de los pesos subyacentes antes de producción.
- No apto para tareas de lenguaje, visión ni agentes; cualquier uso fuera de separación de audio no está soportado.
- Falta de documentación sobre formas de entrada/salida del grafo ONNX, lo que obliga a inspeccionar el modelo antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/GHRecomp/htdemucs-6s-onnx
- Repositorio oficial de Demucs (Meta AI): https://github.com/facebookresearch/demucs
- Paper Hybrid Transformer Demucs: https://arxiv.org/abs/2203.09116
- ONNX Runtime: https://onnxruntime.ai/
- Spleeter (Deezer), alternativa comparable: https://github.com/deezer/spleeter
