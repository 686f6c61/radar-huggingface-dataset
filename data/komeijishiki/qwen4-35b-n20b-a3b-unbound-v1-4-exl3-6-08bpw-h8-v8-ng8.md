# komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-6.08bpw-H8-V8-NG8

## Resumen

Ficha técnica de la cuantización EXL3 de 6,08 bits por peso (bpw) del modelo Qwen4-35B-A3B-Unbound v1.4, un fine-tune completo del Qwen4-35B-A3B original (arquitectura MoE con 35.000 millones de parámetros totales, 3.000 millones activos y una tabla N-gram de 20.000 millones de parámetros). La cuantización la publica el usuario komeijishiki bajo la librería ExLlamaV3, con los expertos enrutados almacenados a 6 bits y el resto de componentes cuantizados a 8 bits (cabezales, visión, MTP y tabla N-gram).

El modelo base es un fine-tune "unbound" (sin rechazos en los pesos) de un modelo multimodal de texto e imagen, con soporte para inglés y chino. Esta build incluye la tabla N-gram completa a 8 bits (`ngram_embedding.safetensors`, 19,37 GiB) y, según el autor, se mantiene dentro de 0,007 KLD respecto al piso de ruido numérico del modelo en BF16 en la prueba de dominio interno. Es relevante porque permite ejecutar un MoE multimodal de 35B en GPUs de consumo con pérdida de calidad mínima, algo que el modelo en BF16 no permite.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con tabla N-gram y componente multimodal de visión |
| Parámetros totales | 35B (MoE) + 20B (N-gram); metadatos del Hub: 14.442.002.048 parámetros en pesos |
| Parámetros activos | 3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 6,08 bpw: expertos a 6 bits, cabezales/visión/MTP/N-gram a 8 bits |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token, al que se añade una tabla N-gram de 20.000 millones de parámetros (almacenada en `ngram_embedding.safetensors`, 19,37 GiB en esta build). El fine-tune de nokeepai/Qwen4-35B-A3B-Unbound v1.4 (commit 51d1db69) es completo y elimina los rechazos en los pesos, manteniendo esa propiedad en la cuantización.

La cuantización EXL3 aplica 6 bits a todos los expertos enrutados y 8 bits al resto de componentes cuantizados (cabezales, visión, MTP y N-gram), con calibración por defecto ("DEFAULT CAL") y afinidad MoE. El autor reporta una divergencia de 0,007 KLD respecto al piso de ruido numérico del BF16 en su prueba de dominio interno, y señala que esta build se usó como generador de las trazas de autocalibración para las versiones de 4,55 y 4,22 bpw. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Capacidades multimodales de visión: pipeline `image-text-to-text`, con el componente de visión cuantizado a 8 bits.
- Modo de razonamiento con etiquetas think (MTP cuantizado a 6 bits).
- Comportamiento "unbound": sin rechazos en los pesos, responde a solicitudes que el modelo original rechazaría.
- Tabla N-gram de 20B parámetros para modelado de lenguaje y predicción de tokens.
- Soporte de conversación multi-turno (pipeline `conversational`).
- Soporte de tool calling y function calling: no disponible (no se documenta en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explícitamente).

## Casos de uso

- Inferencia local de un MoE multimodal de 35B en GPUs de consumo: gracias a la cuantización EXL3 de 6,08 bpw y a los 3B parámetros activos, el modelo cabe en GPUs de 24-48 GB y mantiene una calidad cercana al BF16 (0,007 KLD de diferencia), lo que permite desplegar un modelo de esta escala sin infraestructura de centro de datos.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` con visión a 8 bits permite extraer información de capturas, diagramas o documentos escaneados acompañados de instrucciones en inglés o chino.
- Generación de texto en inglés y chino para aplicaciones bilingües: el modelo cubre ambos idiomas de forma nativa, adecuado para atención al cliente o generación de contenido en mercados anglófonos y sinófonos.
- Investigación sobre modelos sin rechazos: el comportamiento "unbound" permite estudiar alineación, seguridad y comportamiento de modelos sin filtros de rechazo en los pesos, útil para análisis de riesgos y red-teaming.
- Experimentación con arquitecturas MoE y tablas N-gram: la inclusión completa de `ngram_embedding.safetensors` a 8 bits facilita investigar el impacto de la componente N-gram en la predicción de tokens.
- Razonamiento con modo think: el MTP cuantizado a 6 bits permite usar el modo de razonamiento extendido en tareas de análisis y resolución de problemas, con la ventaja de los 3B parámetros activos para mantener latencia baja.
- Calibración y cuantización de modelos: esta build sirvió como generador de trazas de autocalibración para las versiones de 4,55 y 4,22 bpw, por lo que es útil como referencia para reproducir pipelines de cuantización EXL3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la divergencia de 0,007 KLD respecto al piso de ruido numérico del BF16 en su prueba de dominio interno, sin cifras absolutas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 49,8 GB en disco; con 6,08 bpw sobre ~14,4B parámetros de pesos más la tabla N-gram de 19,37 GiB a 8 bits, se estima un consumo de VRAM en torno a 40-50 GB para cargar el modelo completo, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible (no se documenta en la información proporcionada). Por tamaño, encaja en A100 80GB, H100 80GB y GPUs de 48 GB como RTX A6000 o RTX 6000 Ada.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) por el tamaño del repo (49,8 GB); requeriría offloading o versiones de menor bpw (4,55 o 4,22 bpw, mencionadas por el autor).
- Opciones de despliegue: ExLlamaV3 (librería declarada), con soporte de EXL3; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-6.08bpw | 35B MoE + 20B N-gram (3B activos) | no disponible | 0,007 KLD vs BF16 (prueba interna) | Apache 2.0 | Hugging Face, ExLlamaV3 |
| nokeepai/Qwen4-35B-A3B-Unbound (base BF16) | 35B MoE + 20B N-gram (3B activos) | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |
| Versiones EXL3 de 4,55 y 4,22 bpw (mismo autor) | 35B MoE + 20B N-gram (3B activos) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B MoE (3B activos) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El comportamiento "unbound" elimina los rechazos en los pesos: el modelo puede generar contenido dañino o inapropiado, lo que exige filtros externos en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo LLM, puede inventar datos, especialmente en modo think sin verificación.
- Idiomas limitados a inglés y chino: no hay soporte documentado para castellano ni otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuración del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin rechazos puede incumplir políticas de uso aceptable de plataformas o regulaciones sectoriales.
- Tamaño del repo (49,8 GB) y dependencia de ExLlamaV3: no es desplegable en GPUs de consumo de 24 GB sin offloading o cuantizaciones menores.
- Solo 0 descargas y 0 likes en el momento de la consulta: build reciente sin validación comunitaria.
- La tabla N-gram de 19,37 GiB a 8 bits incrementa significativamente el uso de VRAM frente a builds sin ella.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-6.08bpw-H8-V8-NG8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Miniatura: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-6.08bpw-H8-V8-NG8/resolve/main/thumbnail.png
