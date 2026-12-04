# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-3bit-Group32

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit-Group32 es una conversión cuantizada a 3 bits (con agrupación de escala de 32) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) y capacidad multimodal image-text-to-text. La conversión la publica el usuario Chungulus y está empaquetada específicamente para el framework MLX de Apple, lo que la orienta a la inferencia local en hardware Apple Silicon (chips M-series). El repositorio pesa 30,4 GB y contiene 55.964.637.075 parámetros totales según los safetensors subidos.

El modelo base sigue el esquema de nomenclatura "35B-A3B", que indica aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, aunque el recuento real de safetensors asciende a 55,96 mil millones, probablemente por incluir el codificador de visión y el drafter MTP. La conversión conserva el codificador visual y el drafter nativo de decodificación especulativa multi-token (MTP) en el subdirectorio `mtp-drafter/`, lo que permite acelerar la generación.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización agresiva a 3 bits para reducir huella de memoria, soporte multimodal (texto e imagen) y una variante "uncensored" que elimina los filtros de rechazo del modelo original. Está pensada para desarrolladores que quieran ejecutar un MoE multimodal de gran tamaño en un Mac con memoria unificada, aceptando el compromiso de precisión que impone la cuantización a 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (image-text-to-text), con drafter MTP |
| Parametros totales | 55.964.637.075 (según safetensors); nomenclatura comercial 35B |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con group size 32 (MLX-3bit-Group32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con config.json que registra los ajustes de cuantización |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con enrutamiento disperso, en la que solo una fracción de los parámetros (del orden de 3.000 millones según la nomenclatura A3B) se activa por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamaño total. Incluye un codificador de visión que habilita la entrada image-text-to-text, y un drafter MTP (multi-token prediction) empaquetado aparte en `mtp-drafter/` que permite decodificación especulativa para acelerar la generación.

Esta ficha corresponde exclusivamente a la conversión cuantizada, no al entrenamiento del modelo original. La cuantización a 3 bits con group size 32 agrupa los pesos en bloques de 32 elementos que comparten escala, un compromiso entre compresión y fidelidad numérica. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Razonamiento y matemáticas (capacidad inferida de la familia Qwen4; no verificada con benchmarks en la información disponible).
- Generación de código (capacidad inferida de la familia Qwen4; no verificada).
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la generación.
- Variante "uncensored": el modelo base elimina los mecanismos de rechazo, por lo que responde a peticiones que el modelo original declinaría.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX-3bit-Group32 está diseñado para ejecutarse con MLX-VLM en Macs con memoria unificada, permitiendo correr un MoE multimodal de gran tamaño sin GPU dedicada.
- Análisis de imágenes en local: al conservar el codificador de visión, puede describir capturas, diagramas o fotografías sin enviar datos a servicios en la nube, útil en entornos con requisitos de privacidad.
- Asistentes conversacionales sin filtros: para investigación sobre comportamiento de modelos, evaluación de sesgos o generación de contenido creativo sin restricciones de rechazo.
- Prototipado de pipelines multimodales: desarrolladores que necesiten probar flujos image-text-to-text antes de desplegar en infraestructura mayor, aprovechando la reducción de memoria de la cuantización a 3 bits.
- Generación acelerada con decodificación especulativa: el drafter MTP incluido permite experimentar con técnicas de aceleración de inferencia en hardware Apple.
- Experimentación académica con cuantización extrema: permite estudiar la degradación de calidad de un MoE multimodal al pasar a 3 bits con group size 32 frente al modelo en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 30,4 GB en disco; la inferencia requiere aproximadamente esa cifra de memoria unificada más overhead, por lo que se recomienda un Mac con al menos 36-48 GB de memoria unificada.
- Hardware objetivo: chips Apple Silicon (M-series) con memoria unificada suficiente; no está pensado para GPUs NVIDIA.
- ¿Cabe en consumer GPU? No aplica directamente: el formato MLX es específico de Apple. En GPUs NVIDIA habría que reconvertir los pesos.
- Opciones de despliegue: MLX-VLM (con soporte Qwen4, según la model card), mediante `python -m mlx_vlm.generate`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit-Group32 | 55,96B totales | no disponible | Apache 2.0 | MLX safetensors 3-bit | Esta ficha; multimodal, uncensored, Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B (nomenclatura) | no disponible | Apache 2.0 | safetensors (precisión original) | Modelo base sin cuantizar; mayor precisión, mayor huella |
| Modelos densos de ~30-35B | ~30-35B | variable | variable | variable | Mayor activación por token, sin ventaja MoE |

No se dispone en la información proporcionada de datos de rendimiento que permitan una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La cuantización a 3 bits con group size 32 introduce degradación de precisión respecto al modelo base; es esperable pérdida de calidad en tareas sensibles a la fidelidad numérica.
- La variante "uncensored" elimina los filtros de rechazo: puede generar contenido ofensivo, ilegal o dañino, y no es apta para aplicaciones de cara al público sin moderación externa.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a GPUs NVIDIA o servidores x86 convencionales.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización agresiva puede incrementarlo. No hay datos específicos en la información disponible.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el carácter uncensored traslada al desplegador la responsabilidad legal y ética del contenido generado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-3bit-Group32
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Commit del modelo base referenciado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
