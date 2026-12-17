# ai4ce/CityPedia-SAE

## Resumen

CityPedia-SAE es un conjunto de tres autoencoders dispersos (sparse autoencoders, SAE) publicados por el grupo ai4ce como parte del artículo *CityPedia: Mask-Grounded Concept Acquisition for Urban Visual Analysis* (arXiv:2612.00548). No es un modelo generativo: es una herramienta de interpretabilidad que descompone las representaciones internas de CLIP ViT-L/14 en conceptos interpretables.

Cada checkpoint se entrena sobre los tokens de parche (patch tokens) de la capa 22 del backbone CLIP ViT-L/14 a 224 px, con una configuración TopK SAE de 16.384 átomos y k = 32. Se publican tres variantes, una por conjunto de datos urbano: TSP6K, Cityscapes y BDD100K.

Su relevancia radica en que permite analizar qué conceptos visuales aprende un backbone de visión-lenguaje en el dominio urbano, algo útil para investigación en interpretabilidad y para auditar sesgos o comportamientos de modelos de visión en aplicaciones de conducción y análisis de escena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre tokens de parche de CLIP ViT-L/14 (bloque 22, 224 px) |
| Parametros totales | 16.384 átomos; tensores W_enc (16384 x 1024) y W_dec (1024 x 16384), aproximadamente 33,6 M de parámetros por checkpoint |
| Parametros activos | k = 32 átomos activos por token (TopK) |
| Longitud de contexto | No aplica (opera token a token sobre parches de imagen) |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No aplica (modelo de visión); no disponible en la model card |
| Licencia | No disponible |
| Formato de pesos | safetensors (más archivo YAML de configuración y SHA256SUMS) |

## Arquitectura y entrenamiento

Cada checkpoint es un autoencoder disperso TopK con diccionario de 16.384 átomos y 1.024 dimensiones de entrada, que corresponde a la dimensión de los tokens de parche de CLIP ViT-L/14 en el bloque 22. La codificación se define como `z = topk(W_enc (x - b_dec) + b_enc)` sobre tokens normalizados a norma L2 unitaria, y la decodificación reconstruye la representación original a partir de los k = 32 átomos activos.

Los tres modelos se entrenan con semilla 0, uno por conjunto de datos (TSP6K, Cityscapes y BDD100K), en la configuración principal del artículo. Cada archivo safetensors contiene cuatro tensores float32: `W_enc.weight`, `W_enc.bias`, `W_dec.weight` y `W_dec.bias`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Descomposición de representaciones visuales de CLIP ViT-L/14 en conceptos interpretables mediante 16.384 átomos.
- Extracción de conceptos activos por token de parche con dispersión controlada (k = 32).
- Reconstrucción de representaciones originales a partir de los átomos activos.
- Análisis de conceptos en escenas urbanas gracias a los tres checkpoints especializados (TSP6K, Cityscapes, BDD100K).
- Integración con la librería `citypedia` mediante `citypedia.sae.load_sae`, con verificación de integridad por SHA-256.
- No soporta generación de texto, tool calling, agentes, visión directa ni capacidades multilingües: es un módulo de interpretabilidad, no un modelo de lenguaje.

## Casos de uso

- Interpretabilidad de modelos de visión: analizar qué conceptos activa CLIP ViT-L/14 en imágenes urbanas, identificando átomos asociados a objetos como vehículos, señales o edificios, y estudiando su correlación con etiquetas semánticas.
- Auditoría de sesgos en visión por computador: inspeccionar qué átomos se activan de forma diferencial según condiciones de iluminación, clima o tipo de escena, para detectar representaciones sesgadas antes de desplegar un sistema.
- Investigación en conducción autónoma: usar el checkpoint de BDD100K para estudiar cómo el backbone codifica escenas de tráfico real y qué conceptos emergen en situaciones complejas.
- Análisis de segmentación urbana: con el checkpoint de Cityscapes, relacionar átomos activos con clases de segmentación y validar si el backbone captura conceptos alineados con anotaciones densas.
- Desarrollo de métodos de descubrimiento de conceptos: emplear los SAE como base para técnicas de concept bottleneck models o para generar explicaciones locales de las predicciones de CLIP en imágenes urbanas.
- Reproducibilidad de investigación: los checkpoints permiten reproducir los experimentos del artículo CityPedia con configuración fija (semilla 0, k = 32, 16.384 átomos) y verificar integridad mediante los hashes publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint ocupa aproximadamente 134 MB en float32; la inferencia requiere además el backbone CLIP ViT-L/14 (alrededor de 1,7 GB en fp32 o menos en fp16), por lo que el consumo total ronda los 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; no requiere A100 ni H100 para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: la librería `citypedia` con `citypedia.sae.load_sae`; al ser un módulo pequeño en safetensors, puede cargarse con PyTorch estándar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un SAE).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, los SAE sobre representaciones de CLIP o de modelos de lenguaje (por ejemplo, los publicados por Anthropic o por proyectos de interpretabilidad como SAELens) comparten la misma familia de técnica, pero no se aportan datos concretos de comparación en la información disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se indica si el uso comercial está permitido; conviene contactar con los autores antes de utilizarlo en producción.
- Ámbito restringido: los SAE solo operan sobre tokens de parche de CLIP ViT-L/14 en el bloque 22 a 224 px; no son transferibles a otros backbones ni a otras capas sin reentrenamiento.
- Dependencia de los datasets de entrenamiento: cada checkpoint está especializado en un conjunto urbano concreto (TSP6K, Cityscapes, BDD100K), por lo que su interpretabilidad puede degradarse fuera de ese dominio.
- Sin datos de evaluación publicados: no hay benchmarks que permitan cuantificar la fidelidad de la reconstrucción ni la calidad de los conceptos descubiertos.
- No es un modelo generativo: no debe emplearse para tareas de predicción, generación ni diálogo.
- Posibles sesgos heredados del backbone CLIP y de los datasets urbanos utilizados, no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ai4ce/CityPedia-SAE
- Artículo (arXiv): https://arxiv.org/abs/2612.00548
- Página del proyecto: https://ai4ce.github.io/CityPedia
