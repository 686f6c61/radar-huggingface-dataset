# mradermacher/Sage-Evolve-35B-i1-GGUF

## Resumen

Sage-Evolve-35B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Sage-Evolve-35B, desarrollado originalmente por InternLM y cuantizado por mradermacher. Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 35.505.251.456 parámetros totales, orientado a tareas de razonamiento, auto-mejora (self-improvement) y post-entrenamiento, con soporte para contexto largo y capacidades conversacionales. El modelo base está disponible en inglés y chino, y se distribuye bajo licencia MIT.

Esta ficha se centra en la variante i1-GGUF, que ofrece cuantizaciones con calibración imatrix (importancia de matriz) para reducir la pérdida de calidad en modelos MoE. El repositorio incluye un amplio abanico de cuantizaciones que van desde IQ1_S (8,5 GB) hasta Q6_K (29,5 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores con múltiples aceleradores. La relevancia actual radica en que facilita el uso local de un modelo MoE de 35B con contexto largo, algo poco común en el ecosistema GGUF.

La model card indica que se trata de un modelo de visión, con archivos mmproj disponibles en el repositorio estático asociado. Sin embargo, no se proporcionan detalles sobre la longitud exacta de contexto, los parámetros activos ni los datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (según tags) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como "long-context") |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (calibradas con imatrix) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (con archivo imatrix adicional para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo mixture-of-experts (MoE) según las etiquetas de la model card, con 35.505.251.456 parámetros totales. No se dispone de información detallada sobre el número de parámetros activos por token, el número de expertos, la dimensión de las capas ni la composición exacta del dataset de entrenamiento. Las etiquetas indican que el modelo ha pasado por fases de post-entrenamiento y self-improvement, pero no se especifican los métodos concretos (RLHF, DPO, etc.) ni el volumen de tokens utilizados.

La model card menciona soporte para contexto largo y capacidades conversacionales, así como naturaleza multimodal (visión), aunque los detalles técnicos de cómo se implementa la visión (proyector, resolución de imagen, etc.) no están disponibles en la información proporcionada. La cuantización i1 utiliza calibración imatrix, una técnica que pondera la importancia de cada matriz de pesos durante la cuantización para preservar mejor la calidad en arquitecturas MoE, donde los expertos poco activos pueden degradarse con cuantizaciones agresivas.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y auto-mejora (self-improvement) según las etiquetas del modelo.
- Soporte de contexto largo (long-context), aunque la longitud exacta no está disponible.
- Capacidades de visión (el modelo se describe como "vision model" y se mencionan archivos mmproj en el repositorio estático).
- Arquitectura MoE, lo que permite un equilibrio entre parámetros totales y coste computacional por token.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Atención al cliente multilingüe (inglés/chino): el modelo puede gestionar conversaciones multi-turno gracias a su naturaleza conversacional y su soporte de contexto largo, aunque la longitud exacta de ventana no está documentada.
- Generación de texto en producción con recursos limitados: las cuantizaciones Q4_K_M (22,2 GB) o IQ4_XS (19,7 GB) permiten desplegar un MoE de 35B en GPUs de consumo de gama alta (RTX 4090 con 24 GB) o en servidores con una sola GPU de 24-48 GB.
- Investigación en post-entrenamiento y self-improvement: el modelo está etiquetado específicamente para estas tareas, por lo que puede servir como base para experimentos de ajuste fino y evaluación de técnicas de auto-mejora.
- Procesamiento de documentos largos en inglés o chino: la etiqueta long-context sugiere que el modelo puede manejar entradas extensas, útil para resumen o análisis de documentos, aunque se recomienda verificar la ventana real antes de producción.
- Aplicaciones multimodales ligeras: al ser un modelo de visión, puede emplearse en tareas de descripción de imágenes o respuesta a preguntas visuales, siempre que se descarguen los archivos mmproj del repositorio estático.
- Despliegue en entornos con memoria muy restringida: las cuantizaciones IQ1_S (8,5 GB) e IQ1_M (9,2 GB) permiten ejecutar el modelo en GPUs de 12 GB o incluso en CPU con RAM suficiente, a costa de una calidad muy reducida (el propio autor las describe como "for the desperate").
- Evaluación comparativa de cuantizaciones: el repositorio incluye un archivo imatrix y múltiples niveles de cuantización, lo que facilita estudios sobre el impacto de la cuantización en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - IQ1_S: ~8,5 GB (calidad muy baja, solo para casos extremos).
  - IQ2_M: ~12,7 GB.
  - IQ3_M: ~15,9 GB.
  - Q4_K_S: ~20,5 GB (óptimo tamaño/velocidad/calidad según el autor).
  - Q4_K_M: ~22,2 GB (recomendado por el autor).
  - Q5_K_M: ~25,7 GB.
  - Q6_K: ~29,5 GB (calidad prácticamente equivalente a Q6_K estático).
- GPU recomendadas:
  - RTX 4090 (24 GB): puede ejecutar Q4_K_M (22,2 GB) o IQ4_XS (19,7 GB) con margen limitado para el contexto.
  - A100 40 GB / H100 80 GB: permiten cuantizaciones Q5_K_M o Q6_K con contexto largo.
  - GPUs de 12-16 GB: solo cuantizaciones IQ2 o IQ3, con calidad reducida.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M o inferior; en GPUs de 16 GB con IQ3_M o inferior; en GPUs de 12 GB solo con IQ1/IQ2.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (kobold.cpp, LM Studio, etc.). No se menciona soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (MoE de ~35B con contexto largo). Los datos disponibles no incluyen benchmarks ni especificaciones de parámetros activos que permitan comparar con alternativas como Mixtral 8x7B, Qwen MoE o DeepSeek MoE. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado principalmente en inglés y chino, es probable que el rendimiento en castellano sea limitado.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, existe riesgo, especialmente en cuantizaciones agresivas (IQ1, IQ2) donde la calidad se degrada notablemente.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; no hay soporte declarado para español. La longitud de contexto no está especificada, aunque se etiqueta como long-context.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligación de incluir el aviso de copyright y la licencia.
- Caveats para producción:
  - Las cuantizaciones IQ1 e IQ2 están explícitamente desaconsejadas por el autor para uso general ("for the desperate", "mostly desperate").
  - El modelo se describe como "vision model", pero los archivos mmproj están en un repositorio separado (Sage-Evolve-35B-GGUF); sin ellos, las capacidades de visión no estarán disponibles.
  - No hay benchmarks publicados que permitan validar el rendimiento real frente a otros modelos.
  - El tamaño del repositorio (390,3 GB) refleja la suma de todas las cuantizaciones; descargar solo la cuantización deseada.
  - El autor no garantiza la calidad de las cuantizaciones más agresivas; se recomienda Q4_K_M o superior para producción.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Sage-Evolve-35B-i1-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Sage-Evolve-35B-GGUF
- Página de resumen del modelo (mradermacher): https://hf.tst.eu/model#Sage-Evolve-35B-i1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
