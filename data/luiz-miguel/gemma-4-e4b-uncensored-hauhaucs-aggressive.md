# Luiz-miguel/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive

## Resumen

Gemma-4-E4B-Uncensored-HauhauCS-Aggressive es un derivado "abliterated" (sin mecanismos de rechazo) del modelo multimodal google/gemma-4-e4b-it, publicado por el usuario Luiz-miguel en el Hub con cuantizaciones GGUF generadas por HauhauCS. El modelo conserva la arquitectura y capacidades del Gemma 4 E4B original (texto, imagen, vídeo y audio), pero elimina las negativas del modelo base mediante técnicas de abliteration, orientado a casos de uso donde los filtros de seguridad resultan restrictivos.

El modelo base tiene aproximadamente 4B parámetros, 42 capas con atención mixta (ventana deslizante de 512 tokens combinada con atención completa), 18 capas KV compartidas para eficiencia de memoria y una ventana de contexto de 131K tokens. Las cuantizaciones publicadas van desde Q2_K_P (4,2 GB) hasta Q8_K_P (7,6 GB), más un proyector multimodal mmproj en f16 (945 MB) necesario para visión y audio. La ficha del repo ocupa 61,6 GB y los metadatos del Hub declaran 7.518.069.290 parámetros de pesos.

Es relevante ahora porque combina multimodalidad nativa con pesos abiertos en formato GGUF ejecutables en hardware de consumo, algo poco común en modelos de 4B con soporte de vídeo y audio, y porque el ajuste agresivo de abliteration lo posiciona para escenarios de generación sin restricciones que los modelos comerciales bloquean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, vídeo y audio) con 42 capas, atención mixta (sliding window 512 + atención completa) y 18 capas KV compartidas |
| Parametros totales | ~4B (metadatos Hub: 7.518.069.290 parámetros de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, Q2_K_P, más mmproj f16 |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizaciones) y proyector multimodal mmproj en GGUF f16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 E4B IT: un transformer multimodal con 42 capas que alternan atención de ventana deslizante de 512 tokens y atención completa, más 18 capas con KV compartidas para reducir el consumo de memoria durante la inferencia en contextos largos (hasta 131K tokens). El proyector multimodal (mmproj) permite procesar entradas de imagen, vídeo y audio además de texto, con la pipeline `image-text-to-text` declarada en el Hub.

Sobre el entrenamiento del derivado no hay información publicada: la model card indica explícitamente "no changes to datasets or capabilities" y describe el proceso como una abliteration que conserva el 100% del comportamiento original eliminando las negativas (se reporta "0/465 Refusals" en pruebas). No se detallan datos de entrenamiento del base, composición del dataset ni uso de RLHF/DPO. Las cuantizaciones se generaron con importance matrix (imatrix) para preservar calidad en los pesos abliterated; la variante K_P es un perfil de cuantización propio del autor que, según la model card, equivale a subir 1-2 niveles de calidad con solo un 5-15% de aumento de tamaño.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes, vídeo y audio (requiere el fichero mmproj adjunto).
- Capacidad de interacción multimodal con contexto de hasta 131K tokens.
- Cuantizaciones "agresivas": el modelo no rechaza peticiones según la model card ("0/465 Refusals"), aunque puede añadir breves avisos/disclaimers heredados del entrenamiento del base.
- Compatibilidad con plantilla de chat Jinja (`--jinja` en llama.cpp).
- Soporte multilingüe más inglés nativo.
- No se menciona soporte de tool calling / function calling en la model card.
- No se menciona soporte de agentes ni modo razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en seguridad y comportamiento de modelos: permite estudiar el efecto de la abliteration comparando respuestas frente al Gemma 4 E4B IT original en un banco de pruebas controlado.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativas con temática sensible donde los filtros comerciales bloquean contenido legítimo, aprovechando la ventana de 131K para obras largas.
- Análisis multimodal de documentos e imágenes en investigación: extracción y descripción de contenido de imágenes sin filtrar temas clínicos o de contenido adulto, con audio/vídeo de entrada.
- Pruebas de red teaming y evaluación de jailbreaks: uso como modelo "sin guardrails" para generar ataques de referencia contra otros sistemas.
- Desarrollo local en hardware de consumo: despliegue en un equipo con 8-24 GB de RAM/VRAM con Q4_K_M (5,0 GB) para prototipar aplicaciones multimodales sin depender de API.
- Investigación sobre sesgos y alineación: análisis de cómo el proceso de abliteration afecta a la calidad multilingüe y a la coherencia del modelo en comparación con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, inferior real):
  - Q2_K_P: ~4,2 GB
  - Q3_K_P: ~4,6 GB
  - Q4_K_M: ~5,0 GB
  - Q5_K_M: ~5,4 GB
  - Q6_K_P: ~5,9 GB
  - Q8_K_P: ~7,6 GB
  - mmproj f16 adicional: 945 MB (requerido para visión/audio)
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) suficiente para cuantizaciones Q4-Q6; para Q8 con contexto largo se recomienda 16 GB o más. En A100/H100 el modelo es sobredimensionado para su tamaño.
- Cabe en GPU consumer: sí, desde cuantizaciones IQ4_XS (4,8 GB) o Q3_K_M (4,6 GB) en tarjetas de 6-8 GB, reservando espacio para el contexto y el mmproj.
- Opciones de despliegue: llama.cpp (con `--jinja` y `--mmproj`), LM Studio, Jan, koboldcpp y cualquier runtime compatible con GGUF. No se indica compatibilidad con vLLM/TGI (no son formatos GGUF).
- Latencia y throughput: no disponibles en la información publicada.
- Ajustes recomendados por el autor: `temperature=1.0, top_p=0.95, top_k=64`, `-ngl 99` y `-c 8192` en los ejemplos de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Uncensored-HauhauCS-Aggressive | ~4B | 131K | Texto, imagen, vídeo, audio | Gemma | GGUF en Hub |
| google/gemma-4-e4b-it | ~4B | 131K | Texto, imagen, vídeo, audio | Gemma | Pesos en Hub |
| Gemma 4 E4B Balanced (variante anunciada) | ~4B | 131K | Texto, imagen, vídeo, audio | Gemma | No disponible todavía |
| Otras abliterated Gemma (p.ej. abliterations de 2B/9B) | 2B-9B | Variable | Según base | Gemma | GGUF en Hub |

No hay datos de rendimiento comparativo publicados en la información disponible.

## Limitaciones y advertencias

- Al eliminar los mecanismos de rechazo, el modelo puede generar contenido dañino, ilegal o inapropiado; no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- La abliteration puede degradar capacidades (coherencia, seguimiento de instrucciones, multilingüe) respecto al Gemma 4 E4B IT original; no se han publicado evaluaciones cuantitativas.
- Riesgo elevado de alucinación, típico de modelos de 4B y potencialmente agravado por la modificación de pesos.
- La model card advierte que el modelo puede añadir disclaimers breves heredados del entrenamiento base, aunque no son negativas.
- Contexto largo menos testado que en lanzamientos anteriores según el propio autor, y Google habría adoptado técnicas similares a GenRM que complican la abliteration "real".
- Licencia Gemma: sujeta a los términos de uso de Google; revisar restricciones comerciales y de redistribución antes de producción.
- El proyector multimodal (mmproj) debe descargarse por separado para imagen/audio/vídeo; sin él el modelo solo funciona con texto.
- Los K_P quants pueden aparecer como "?" en la columna de cuantización de LM Studio (problema de visualización, no de funcionamiento).
- El widget de compatibilidad de hardware de Hugging Face no reconoce los K_P quants y puede ocultar ficheros.
- La variante "Aggressive" no conserva barreras de seguridad; la variante "Balanced" está anunciada pero no disponible en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luiz-miguel/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive
- Repositorio original del cuantizador: https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Discord del autor: https://discord.gg/SZ5vacTXYf
