# Gfg207/Crab-Large-260M

## Resumen
Crab-Large-260M es un modelo publicado en Hugging Face por el usuario Gfg207 el 30 de diciembre de 2026, con una model card mínima que se limita a declarar la licencia y el idioma. El nombre indica un supuesto tamaño de 260 millones de parámetros, orientado a inglés, pero no se documenta arquitectura, datos de entrenamiento ni capacidades.

El modelo no presenta descargas ni likes en el momento de la consulta y carece de pipeline declarado en el Hub, por lo que no es posible verificar su funcionamiento ni su calidad. Su relevancia actual es muy limitada: se trata de un artefacto recién subido y sin validación pública.

La licencia personalizada "raving-crabs-says-nope" (categoría "other" en el Hub) no está explicada en formato legible fuera del archivo LICENSE del repositorio, lo que supone una barrera importante para cualquier evaluación seria de uso comercial o académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 260M (según el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (según etiqueta `en`) |
| Licencia | other ("raving-crabs-says-nope") |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
La model card no describe la arquitectura. No hay información sobre si se trata de un transformer denso, un modelo híbrido o alguna otra variante. Tampoco se detallan el número de capas, dimensiones ocultas, mecanismo de atención ni tokenizador.

No hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset, ni si se emplearon técnicas como RLHF, DPO o SFT. No se documentan innovaciones técnicas ni procesos de destilación o poda.

## Capacidades
- No se documentan capacidades específicas en la información disponible.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte para agentes o razonamiento multi-paso.
- El único idioma declarado es el inglés.
- No se mencionan modos especiales (vision, audio, pensamiento extendido, etiquetas think, etc.).

## Casos de uso
No se dispone de información suficiente para proponer casos de uso concretos y realistas. El modelo carece de documentación funcional, benchmarks y evidencias de calidad. Cualquier aplicación práctica requeriría primero una evaluación propia del artefacto.

- Viabilidad general: no evaluable con la información actual.
- Evaluación interna de pesos: podría intentarse inspeccionando el repositorio y ejecutando el modelo en un entorno aislado, pero no se garantiza que sea operativo.
- Uso en producción: no recomendado sin documentación y licencia clarificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: si se confirma el tamaño de 260M parámetros, una inferencia en fp16 requeriría aproximadamente 0,5 GB de pesos más memoria de activaciones y contexto; en int8, alrededor de 0,26 GB. No es un dato confirmado.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: en caso de confirmarse los 260M, cabría en cualquier GPU de consumo con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090), pero no hay confirmación técnica.
- Opciones de despliegue: no disponible; no se documentan pesos en safetensors, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No se han identificado modelos comparables con documentación suficiente en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluable sin documentación ni benchmarks; un modelo de 260M sin datos de entrenamiento públicos suele presentar alta propensión a errores factuales.
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto es desconocida.
- Restricciones de licencia: la licencia "raving-crabs-says-nope" bajo categoría "other" no está explicada en la información proporcionada; es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso.
- Caveat de producción: ausencia total de model card técnica, benchmarks, pipeline declarado y validación comunitaria (0 descargas, 0 likes). No apto para producción sin evaluación propia exhaustiva.

## Enlaces
- Hugging Face: https://huggingface.co/Gfg207/Crab-Large-260M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
