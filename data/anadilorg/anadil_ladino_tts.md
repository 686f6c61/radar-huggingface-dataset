# Anadilorg/Anadil_Ladino_TTS

## Resumen

AnadilLadinoTTS es un adaptador LoRA de síntesis de voz (text-to-speech) para el ladino o judeoespañol (ISO 639-3: `lad`), una lengua de base castellana antigua hablada históricamente por las comunidades sefardíes del antiguo Imperio otomano y clasificada por la UNESCO como críticamente en peligro. Lo desarrolla Anadilorg como parte de la familia "Anadil" de adaptadores TTS para lenguas minorizadas, junto a modelos hermanos para laz, zazaki, adigué y kurmanji.

El modelo no es un sistema completo desde cero: es un adaptador de bajo rango (LoRA, r=32, α=32) entrenado sobre el modelo base openbmb/VoxCPM2, aplicado tanto a las capas del modelo de lenguaje como a las del decodificador DiT. Se ha ajustado con 2.283 segmentos de un único hablante en estudio, durante 10.000 pasos, y el adaptador resultante ocupa unos 70 MB (384 tensores, aproximadamente 18,1 millones de parámetros en F32).

Su relevancia es doble: por un lado, cubre una lengua con poquísimos recursos digitales y casi sin hablantes nativos jóvenes; por otro, demuestra una receta reproducible (LoRA sobre un TTS multilingüe preentrenado) para lenguas de bajos recursos. La contrapartida es un corpus de entrenamiento muy reducido que limita la cobertura léxica y de pronunciación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, α=32) sobre LM + decodificador DiT de VoxCPM2 (TTS) |
| Parametros totales | No disponible para el modelo base; adaptador: ~18,1 M parámetros (384 tensores, F32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador distribuido en F32; el modelo base puede cuantizarse por separado) |
| Idiomas soportados | Ladino (`lad`), turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA); configuración en `lora_config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre VoxCPM2, un sistema TTS de openbmb que combina un modelo de lenguaje y un decodificador tipo DiT (Diffusion Transformer). El ajuste aplica LoRA a ambos bloques con rango 32 y α=32, lo que permite especializar el sistema hacia el ladino sin reentrenar el modelo base. El adaptador se distribuye como safetensors junto a un `lora_config.json` que define la configuración de los módulos adaptados, y se carga mediante la librería `voxcpm`.

El entrenamiento utilizó 2.283 segmentos de audio de un único hablante (`spk_tmp_001`), grabados en condiciones de estudio limpias, durante 10.000 pasos. La entrada es de 16 kHz y la salida sintetizada de 48 kHz. El autor advierte explícitamente que el volumen de datos es mucho menor que el de otros modelos de la familia (por ejemplo, el modelo kurmanji se entrenó con 65.102 segmentos), lo que se traduce en una voz consistente pero con cobertura léxica y de pronunciación limitada. No se documentan detalles sobre el dataset (procedencia, transcripciones, validación) ni sobre el uso de RLHF o preferencias.

## Capacidades

- Síntesis de voz a partir de texto en ladino, con un único timbre de hablante (`spk_tmp_001`).
- Control explícito de hablante e idioma mediante etiquetas en el prompt: `[speaker:spk_tmp_001 language:lad]`.
- Salida de audio a 48 kHz, adecuada para publicación en web, podcast o archivo sonoro.
- Soporte declarado también para turco (`tr`), heredado del modelo base y del contexto bilingüe de la comunidad sefardí de Turquía.
- Integración programática mediante la librería `voxcpm` (API Python `VoxCPM` + `LoRAConfig`).
- Script de inferencia incluido (`inference.py`) para generación por línea de comandos.
- No se documentan capacidades de clonación de voz, control de emoción, tool calling ni razonamiento multi-paso; es un modelo exclusivamente de TTS.

## Casos de uso

- Preservación y docencia del ladino: generar audios de vocabulario y frases de ejemplo para cursos, aplicaciones de aprendizaje o materiales escolares, aprovechando que el modelo produce una voz estable y comprensible en esta lengua.
- Accesibilidad para hablantes mayores: convertir textos escritos en ladino (noticias comunitarias, avisos, correspondencia) en audio para personas con dificultades de lectura o visión.
- Archivo sonoro y divulgación cultural: narrar artículos, leyendas sefardíes o guiones de museo con una voz sintética cuando no hay presupuesto para grabaciones con hablantes nativos.
- Prototipado de asistentes conversacionales en lenguas minorizadas: integrar el adaptador en un pipeline ASR + LLM + TTS para demostrar interfaces de voz en ladino, con la ventaja de que el adaptador pesa solo ~70 MB y se despliega junto al base.
- Investigación en TTS de bajos recursos: servir como línea base reproducible para estudiar cuánto mejora la calidad al ampliar el corpus o al aplicar aumentación de datos, dado que la receta (LoRA r=32 sobre VoxCPM2) está documentada.
- Señalización y contenidos turísticos bilingües: generar locuciones en ladino y turco para espacios vinculados a la herencia sefardí (sinagogas, barrios históricos, exposiciones), donde el cambio de etiqueta de idioma permite alternar entre ambos.
- Generación de audiolibros de dominio público en judeoespañol: procesar por lotes textos de autores sefardíes con el script de inferencia y revisar manualmente la pronunciación de términos poco frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente comparaciones cualitativas mediante pares de audio original/sintetizado para seis frases de ejemplo, sin métricas objetivas (MOS, WER, SIM) ni comparación numérica con otros sistemas.

## Requisitos de hardware

- El adaptador LoRA ocupa ~70 MB; el consumo real de VRAM lo determina el modelo base VoxCPM2, cuyo tamaño no se detalla en la información disponible.
- Al ser un adaptador sobre un TTS con decodificador DiT a 48 kHz, se recomienda una GPU dedicada con al menos 8-16 GB de VRAM para inferencia cómoda, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: no disponibles de forma oficial; por categoría del modelo base, cabría esperar funcionamiento en RTX 3090/4090, A100 o H100, pero debe verificarse con la documentación de VoxCPM2.
- Despliegue mediante la librería `voxcpm` y el script `inference.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a este TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnadilLadinoTTS | LoRA sobre VoxCPM2 | Ladino, turco | 2.283 segmentos, 1 hablante | MIT | Hugging Face |
| Modelo Anadil Kurmanji (familia) | LoRA sobre VoxCPM2 | Kurmanji | 65.102 segmentos | No disponible en la información | Hugging Face (familia Anadil) |
| VoxCPM2 (base) | TTS multimodal | Multilingüe (no detallado) | No disponible | No disponible en la información | Hugging Face (openbmb) |
| Otros TTS para lenguas minorizadas | Varía | Varía | Varía | Varía | No disponible |

La comparación cuantitativa con alternativas específicas para ladino no está disponible: no se conocen en la información proporcionada otros sistemas TTS publicados para esta lengua.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño (2.283 segmentos): cobertura léxica y de pronunciación limitada; es probable que falle en palabras poco frecuentes, topónimos y préstamos.
- Un solo hablante: no hay variedad de timbres, edades ni acentos; la voz resultante no representa la diversidad real del ladino (dialectos de Estambul, Salónica, Esmirna, etc.).
- Riesgo de pronunciación incorrecta o de "castellanización" de términos hebreos y turcos presentes en el ladino, sin que el modelo señale incertidumbre.
- No se documentan evaluaciones objetivas de calidad ni revisión por hablantes nativos; los ejemplos de la model card son una muestra reducida y seleccionada.
- El rendimiento depende del modelo base VoxCPM2, cuyas limitaciones (contexto, idiomas, licencia) se heredan; conviene revisar su model card antes de producción.
- Licencia MIT permite uso comercial, pero al tratarse de una lengua con comunidades y hablantes identificables, debe considerarse el consentimiento y la atribución cultural en aplicaciones comerciales.
- No apto para clonación de voz ni para sustituir a hablantes nativos en contextos donde la autenticidad sea requisito (por ejemplo, documentación lingüística de referencia).
- El repositorio tiene un uso muy bajo (43 descargas, 0 likes) y la model card está redactada principalmente en turco; la documentación en inglés es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/Anadil_Ladino_TTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Paper de LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Ejemplos de audio original/síntesis: https://huggingface.co/Anadilorg/Anadil_Ladino_TTS/tree/main/samples
- Organización Anadilorg: https://huggingface.co/Anadilorg
