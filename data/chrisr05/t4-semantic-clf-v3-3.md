# ChrisR05/t4-semantic-clf-v3-3

## Resumen

ChrisR05/t4-semantic-clf-v3-3 es un checkpoint de investigación publicado en Hugging Face que combina un codificador semántico de tablas con el modelo de lenguaje LiquidAI/LFM2.5-1.2B-Base. El autor lo describe como un "semantic table encoder + LFM" orientado a tareas de clasificación semántica sobre datos tabulares, aunque el pipeline declarado en el Hub es text-generation. Se trata, por tanto, de un ajuste fino (finetune) sobre la base LFM2.5-1.2B de Liquid AI, no de un modelo entrenado desde cero.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, no publica model card detallada ni resultados de evaluación, y remite a ficheros externos (TRAINING_README.md y release.zip) que no forman parte de la información disponible. El tamaño del repositorio (85,7 GB) es desproporcionado para un modelo de 1,2B parámetros, lo que sugiere que incluye estados de optimizador, checkpoints intermedios o artefactos de entrenamiento además de los pesos.

Por tanto, esta ficha documenta lo que se puede verificar desde el Hub y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado. No debe interpretarse como una evaluación de calidad del modelo, sino como un inventario riguroso de los datos accesibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: LiquidAI/LFM2.5-1.2B-Base; se desconoce la arquitectura exacta del codificador tabular añadido) |
| Parámetros totales | 1,2B en el modelo base; el total del checkpoint no está confirmado |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene pesos en formato PyTorch; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (state.pt según la model card); no se confirma safetensors |
| Tamaño del repositorio | 85,7 GB |
| Pipeline declarado | text-generation |
| Modelo base | LiquidAI/LFM2.5-1.2B-Base |
| Fecha de creación | 2026-12-13 |
| Última actualización | 2026-12-14 |

## Arquitectura y entrenamiento

La información pública no permite reconstruir la arquitectura completa. Lo único verificable es que el checkpoint parte de LiquidAI/LFM2.5-1.2B-Base, un modelo de lenguaje de 1,2B parámetros de Liquid AI, y que el autor añade un componente denominado "semantic table encoder" orientado a clasificación semántica de tablas. La model card indica que la arquitectura, los filtros de datos y el protocolo de evaluación están descritos en TRAINING_README.md y release.zip, pero ninguno de esos artefactos se incluye en la información disponible.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni innovaciones técnicas concretas. El autor advierte que latest/state.pt incluye estado del optimizador y del generador de números aleatorios, y que solo deben cargarse checkpoints propios y de confianza, lo que apunta a un checkpoint de investigación no empaquetado para distribución general. No se publican tablas de entrenamiento en bruto.

## Capacidades

- Codificación semántica de tablas: el nombre y la descripción del modelo sugieren un encoder para representar tablas y alimentar una cabeza de clasificación, aunque no se detalla la interfaz de uso.
- Generación de texto: heredada del modelo base LFM2.5-1.2B y declarada en el pipeline del Hub.
- Clasificación semántica: el sufijo "semantic-clf" indica una tarea de clasificación, pero no se especifican las etiquetas ni el dominio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de tablas en pipelines de datos: el componente "semantic table encoder" podría emplearse para etiquetar tablas por temática o tipo de contenido, aunque la ausencia de documentación obliga a validar el comportamiento antes de cualquier uso.
- Investigación sobre representación de datos tabulares: útil como checkpoint de partida para reproducir o extender el trabajo del autor, siempre que se disponga de TRAINING_README.md y release.zip.
- Experimentación con modelos base pequeños: el tamaño de 1,2B permite probar ajustes finos en entornos con recursos limitados, comparando el comportamiento frente al LFM2.5-1.2B-Base original.
- Generación de texto asistida en dominios tabulares: si el ajuste conserva las capacidades del base, podría redactar descripciones de tablas o resúmenes de datos, previa verificación empírica.
- Prototipado académico: adecuado para trabajos que necesiten un checkpoint de investigación reproducible, no para producción.
- Evaluación comparativa de encoders tabulares: sirve como referencia en estudios que comparen codificadores semánticos de tablas, siempre que se documenten las condiciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 1,2B en FP16 se puede estimar en torno a 2,4-3 GB de pesos, más overhead de activaciones y del encoder tabular, pero es una estimación genérica y no un dato del autor.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí para el modelo base de 1,2B en cuantización de 8 o 4 bits, pero no hay confirmación del autor ni variantes cuantizadas publicadas.
- Opciones de despliegue: no disponible; el repo usa PyTorch y no publica artefactos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChrisR05/t4-semantic-clf-v3-3 | 1,2B (base) + encoder no especificado | no disponible | no disponible | 0 descargas, 0 likes |
| LiquidAI/LFM2.5-1.2B-Base | 1,2B | no disponible en esta ficha | según Liquid AI | modelo base público |
| Alternativas de encoder tabular | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación insuficiente: la model card remite a TRAINING_README.md y release.zip, que no están incluidos en la información disponible; sin ellos no se puede reproducir el entrenamiento ni validar la evaluación.
- Licencia no declarada: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: se desconoce la cobertura lingüística real.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada que lo cuantifique.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigación.
- Checkpoint de investigación: el propio autor advierte que latest/state.pt contiene estado de optimizador y RNG y que solo debe cargarse desde fuentes de confianza; no está empaquetado para distribución general.
- Tamaño del repositorio (85,7 GB) desproporcionado para 1,2B parámetros: conviene revisar qué artefactos contiene antes de descargarlo.
- Sin señales de adopción: cero descargas y cero likes implican ausencia de validación por parte de la comunidad.
- Uso en producción no recomendado sin una evaluación independiente previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChrisR05/t4-semantic-clf-v3-3
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Referencias internas citadas por el autor (no incluidas en la información disponible): TRAINING_README.md, release.zip, latest/state.pt
