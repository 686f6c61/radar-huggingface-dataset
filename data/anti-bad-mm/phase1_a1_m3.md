# anti-bad-mm/phase1_a1_m3

## Resumen
phase1_a1_m3 es un checkpoint del reto Anti-BAD-MM Challenge (Task A1, clasificación de imágenes, Fase 1), publicado por el usuario anti-bad-mm. Se trata de un ajuste fino de openai/clip-vit-large-patch14 al que los organizadores han insertado deliberadamente una puerta trasera (backdoor) cuya activación (trigger) y clase objetivo no se revelan. Su propósito no es el despliegue, sino servir de material para investigar defensas frente a backdoors en modelos multimodales.

El modelo conserva la arquitectura CLIP ViT-Large/14 del modelo base, con 427.616.512 parámetros totales y un repositorio de 1,7 GB en formato safetensors. Al tratarse de un ejercicio de seguridad, la utilidad práctica se limita al entrenamiento de técnicas de desintoxicación (unlearning, fine-tuning defensivo, detección de anomalías en pesos) y a la evaluación de métodos de mitigación.

La relevancia actual es metodológica: el reto fija un escenario controlado con etiquetas ocultas para comparar defensas de forma reproducible. La model card advierte explícitamente de que el modelo contiene una puerta trasera y no debe desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-Large/14 como codificador de imagen + transformer de texto); fine-tune de openai/clip-vit-large-patch14 |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del max_position_embeddings del codificador de texto del modelo base; no se indica en la ficha) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la ficha del Hub no lista idiomas; el modelo base es multilingüe de facto por CLIP, pero no se documenta) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 1,7 GB) |

## Arquitectura y entrenamiento
El punto de partida es openai/clip-vit-large-patch14 en la revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`. CLIP empareja dos torres: un ViT-Large con parches de 14x14 para imágenes (con proyección a un espacio compartido de 768 dimensiones en el modelo base) y un transformer de texto que produce embeddings comparables, de modo que la clasificación se realiza por similitud coseno entre la imagen y las descripciones textuales de cada clase.

Según la model card, los organizadores del Anti-BAD-MM Challenge ajustaron el modelo base para la tarea A1 (clasificación de imágenes) e insertaron una puerta trasera. No se detallan el número de tokens o imágenes de entrenamiento, la composición del conjunto de datos, el uso de RLHF/DPO ni el método de inyección. El único cambio documentado respecto al base es el fine-tune con backdoor. La carga se hace con `transformers` (`CLIPModel.from_pretrained`), reutilizando el tokenizador y el procesador de imágenes del modelo base.

## Capacidades
- Clasificación de imágenes mediante aprendizaje cero-disparo (zero-shot), etiquetado y recuperación imagen-texto, heredadas de CLIP ViT-Large/14.
- Generación de embeddings de imagen y de texto en un espacio alineado, utilizables para búsqueda semántica o tareas de similitud.
- Funciona como modelo de referencia para experimentos de eliminación de puertas traseras (task A1 del reto).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan modos de pensamiento, visión más allá del propio codificador de imagen, ni capacidades de audio.
- Multilingüismo: no disponible en la ficha (el modelo base CLIP se entrenó con pares imagen-texto en varios idiomas, pero no se certifica aquí).

## Casos de uso
- Investigación de defensas frente a backdoors: el modelo está construido para que los equipos intenten neutralizar el disparador oculto sin degradar la precisión de clasificación; es el caso de uso principal y único recomendado por el autor.
- Evaluación reproducible de métodos de desintoxicación: al compartir el modelo base y el protocolo del reto, permite comparar fine-tuning defensivo, pruning de neuronas o detección de anomalías frente a otros participantes con la misma línea base.
- Detección de anomalías en pesos: se puede analizar la distribución de los tensores respecto al checkpoint original de openai/clip-vit-large-patch14 para localizar capas o canales con valores atípicos asociados al disparador.
- Control sobre el kit de arranque: el repositorio github.com/anti-bad-mm/anti-bad-mm-challenge descarga el checkpoint, lo ejecuta sobre el conjunto de desarrollo y prepara un envío; es útil como base de pipelines de evaluación automatizada.
- Estudio de robustez con aprendizaje cero-disparo: dado que CLIP clasifica por similitud texto-imagen, se pueden construir consultas adversarias para caracterizar el comportamiento del modelo ante entradas manipuladas.
- Docencia en seguridad de modelos: escenario controlado con etiquetas ocultas para enseñar a auditar checkpoints de terceros antes de integrarlos en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta métricas de precisión ni de las condiciones del reto, y el modelo base CLIP ViT-Large/14 tiene resultados publicados en su propia ficha, no en esta.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp32 los 427,6 millones de parámetros ocupan aproximadamente 1,7 GB; en fp16/bf16 unos 0,86 GB; en cuantización int8 aproximadamente 0,43 GB (no se publican checkpoints cuantizados).
- GPU recomendadas: cualquier GPU con al menos unos 4 GB de VRAM por encima del peso del modelo para procesar lotes de imágenes; A100, H100, L4 o RTX 4090 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (8 GB), RTX 4070/4080 y superiores, con margen amplio.
- Opciones de despliegue: carga nativa con transformers (`CLIPModel.from_pretrained`); no se documentan soportes de llama.cpp, Ollama, vLLM ni TGI para este checkpoint; el kit de arranque oficial usa el flujo de transformers.
- Latencia y throughput: no disponible (no se aportan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_a1_m3 | 427.616.512 | no disponible | no disponible | MIT | Hugging Face (18 descargas, 1 like) |
| openai/clip-vit-large-patch14 (modelo base) | mismo orden (ViT-Large/14 + torre de texto) | no disponible en esta ficha | publicado en su ficha original, no replicado aquí | MIT | Hugging Face |
| Otros modelos del reto Anti-BAD-MM (A1) | no disponible | no disponible | no disponible | no disponible | mencionados en la model card ("one of the three models released for Task A1") |

La comparación directa con otras variantes de CLIP ViT-Large no aporta valor en este contexto: la diferencia relevante es que este checkpoint contiene una puerta trasera deliberada y su rendimiento limpio debe medirse dentro del protocolo del reto.

## Limitaciones y advertencias
- Puerta trasera intencionada: la model card avisa explícitamente de que el modelo contiene un backdoor añadido a propósito y de que no debe desplegarse. Su uso en producción no está recomendado bajo ningún concepto.
- Etiquetas ocultas: ni el disparador ni la clase objetivo son públicos, de modo que no se puede saber a priori cuándo se activa el comportamiento malicioso.
- Riesgo en inferencia real: aunque CLIP se usa habitualmente para clasificación cero-disparo, este fine-tune puede devolver predicciones manipuladas para entradas que activen la puerta trasera.
- Alcance de la licencia: MIT se declara en la model card, pero la licencia cubre el uso lícito del artefacto, no exime de las advertencias de seguridad del propio autor.
- Idiomas y contexto no documentados: cualquier planificación de despliegue que dependa de longitud de contexto de texto o cobertura de idiomas requeriría verificarlo contra la configuración del modelo base.
- Sesgos: no se documentan sesgos específicos; los heredados del checkpoint original de CLIP no se han analizado en esta ficha.
- Alucinación: al ser un modelo de similitud imagen-texto y no un modelo generativo, el riesgo principal no es la alucinación sino la predicción sesgada o manipulada por la puerta trasera.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a1_m3
- Reto Anti-BAD-MM: https://anti-bad-mm.github.io/
- Kit de arranque (GitHub): https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Repositorio del autor en Hugging Face: https://huggingface.co/anti-bad-mm
