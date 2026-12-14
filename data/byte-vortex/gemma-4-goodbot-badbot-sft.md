# byte-vortex/gemma-4-goodbot-badbot-sft

## Resumen

`byte-vortex/gemma-4-goodbot-badbot-sft` es un checkpoint de ajuste supervisado (SFT) publicado en Hugging Face por el usuario byte-vortex. El nombre sugiere que se trata de un fine-tuning sobre un modelo de la familia Gemma 4, orientado a un estilo de respuesta "goodbot/badbot", presumiblemente un experimento de alineación o de condicionamiento de tono. Sin embargo, la model card pública no contiene más que la declaración de licencia, por lo que no hay confirmación oficial de la arquitectura base ni del procedimiento de entrenamiento.

El repositorio es de pequeño tamaño (0,1 GB), lo que resulta incompatible con los pesos completos de un modelo Gemma de escala habitual. Esto apunta a que el contenido podría ser un adaptador LoRA, una versión cuantizada o únicamente los ficheros de configuración y tokenizador sin los pesos principales. No se dispone de información sobre parámetros, contexto, idiomas ni rendimiento.

Por tanto, esta ficha se limita a documentar lo verificable (licencia Apache 2.0, formato safetensors, fecha de publicación) y marca explícitamente como "no disponible" todo aquello que el autor no ha especificado. Es relevante ahora únicamente como referencia de un experimento comunitario de bajo perfil, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Gemma 4, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El identificador del repositorio incluye "gemma-4", lo que sugiere que el ajuste se realizó sobre un modelo de la familia Gemma 4 de Google, pero no hay documentación que confirme la variante de tamaño, la arquitectura interna (transformer denso o MoE) ni la longitud de contexto nativa. Tampoco se detalla el dataset de SFT, el número de tokens de entrenamiento, la composición de las muestras ni si se aplicaron técnicas adicionales como DPO o RLHF.

El sufijo "goodbot-badbot" indica un condicionamiento de estilo o de comportamiento, probablemente mediante pares de ejemplos contrastivos, pero el autor no describe la metodología. No hay información sobre hiperparámetros, épocas, tasa de aprendizaje ni estrategia de empaquetado de secuencias. El tamaño del repositorio (0,1 GB) sugiere que podría tratarse de un adaptador o de pesos parciales, pero esto no se confirma en la documentación.

## Capacidades

- No hay información publicada sobre las capacidades del modelo.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingüe.
- No se confirma modo de razonamiento explícito ni etiquetas think.
- No se confirma soporte de visión, audio ni otras modalidades.

## Casos de uso

- Evaluación experimental de condicionamiento de tono: el nombre sugiere un ajuste para alternar entre estilos de respuesta, pero sin documentación no puede validarse su uso en producción.
- Investigación sobre alineación de estilo: podría emplearse como referencia en estudios comparativos de SFT, siempre que se verifique primero el contenido real del repositorio.
- Reproducción de experimentos comunitarios: útil para quienes quieran inspeccionar la configuración y el tokenizador publicados.
- Pruebas de integración con pipelines de Hugging Face: dado que usa safetensors, puede cargarse con las librerías estándar si los pesos están completos.
- Fine-tuning posterior: solo si se confirma que el checkpoint es un adaptador compatible con una base Gemma 4 concreta.
- Docencia sobre riesgos de checkpoints sin model card: sirve como ejemplo de por qué es necesario documentar los artefactos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el tamaño real del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer los parámetros.
- Opciones de despliegue: no confirmadas; el formato safetensors permite su carga con transformers, pero no se garantiza que el repositorio contenga pesos completos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen checkpoints comparables con documentación suficiente para establecer una comparación rigurosa, y el propio modelo carece de datos públicos de arquitectura y rendimiento.

## Limitaciones y advertencias

- La model card no documenta arquitectura, datos de entrenamiento ni evaluación; no es apta para uso en producción sin verificación previa.
- El tamaño del repositorio (0,1 GB) es incompatible con pesos completos de un modelo Gemma de escala media o grande; podría tratarse de un adaptador o de un repositorio incompleto.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en dominios sensibles.
- No se especifican idiomas soportados, por lo que no puede garantizarse un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero al desconocerse la procedencia exacta de los pesos base conviene verificar la licencia del modelo original de Gemma 4 antes de redistribuir.
- El nombre "goodbot-badbot" sugiere un condicionamiento de comportamiento que podría producir respuestas deliberadamente sesgadas o de tono artificial; no hay evaluación que lo descarte.

## Enlaces

- Hugging Face: https://huggingface.co/byte-vortex/gemma-4-goodbot-badbot-sft
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
