# Huage001/MAGI-2-INT4-RedRoman-W4A8

## Resumen

MAGI-2-INT4-RedRoman-W4A8 es una cuantización independiente del modelo de generación de vídeo texto-a-vídeo MAGI-2, desarrollado originalmente por Sand AI (SANDAI PTE. LIMITED). La modificación, publicada por el usuario Huage001, aplica cuantización post-entrenamiento directa a los expertos enrutados de la arquitectura Mixture-of-Experts (MoE) del modelo original, reduciendo los pesos de las capas 2 a 37 a INT4 con escalas BF16 por grupo de 64 características de entrada.

El objetivo de esta conversión es habilitar una ruta de inferencia W4A8 (pesos de 4 bits, activaciones de 8 bits cuantizadas dinámicamente por token y por grupo de 64) que reduzca el consumo de memoria y facilite el despliegue del modelo en hardware con menos VRAM. El checkpoint ocupa 9,6 GB en el repositorio, frente al modelo base en precisión original, y sigue el formato de conversión RedRoman s4-g64-v1.

La relevancia de esta ficha es limitada por el estado del propio repositorio: el autor indica que la subida está en curso y que no se ha evaluado la calidad de vídeo ni el rendimiento extremo a extremo de la conversión. Solo se ha realizado una prueba de humo (smoke test) de la ruta W4A8 con pesos reales y activaciones sintéticas sobre Ascend 910B3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 16 cabeceras de enrutamiento y 256 expertos por cabecera en capas 2 a 37 (indexadas desde cero) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 en expertos enrutados (W_gate_up y W_down), con escala BF16 por grupo de 64 características de entrada; ruta de inferencia W4A8 con activaciones INT8 dinámicas por token y grupo de 64; compatible con implementaciones W4A4 y W4A16 |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia "other" con restricciones de uso) |
| Formato de pesos | Formato RedRoman s4-g64-v1 con manifiesto de expertos INT4 e índice denso separado; codificación de 4 bits con signo (nibble bajo en característica par) |

## Arquitectura y entrenamiento

MAGI-2 es un modelo de generación de vídeo texto-a-vídeo basado en una arquitectura transformer con capas Mixture-of-Experts. En esta conversión, las capas 2 a 37 (indexadas desde cero) contienen cada una 16 cabeceras de enrutamiento con 256 expertos por cabecera. La cuantización aplicada es post-entrenamiento directa sobre los expertos enrutados, sin corrección de bajo rango, sin suavizado, sin transformaciones de entrada aprendidas y sin calibración multi-timestep. Los pesos W_gate_up y W_down usan valores de 4 bits con signo con una escala BF16 por cada grupo de 64 características de entrada, donde la característica par ocupa el nibble bajo. El resto de pesos del transformer conservan su precisión de almacenamiento original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La model card no detalla innovaciones técnicas del modelo original más allá de la propia arquitectura MoE y la ruta de cuantización W4A8. El text encoder y los VAE de audio y vídeo son dependencias separadas disponibles en el modelo fuente sand-ai/MAGI-2.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video).
- Arquitectura Mixture-of-Experts con enrutamiento por cabeceras y 256 expertos por cabecera en las capas cuantizadas.
- Inferencia con pesos cuantizados a INT4 y activaciones dinámicas INT8 (ruta W4A8).
- Compatibilidad con implementaciones W4A4 y W4A16 usando los mismos pesos empaquetados.
- Requiere cargador compatible con el formato RedRoman para el manifiesto de expertos INT4 y el índice denso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de vídeo texto-a-vídeo en entornos con VRAM limitada: la cuantización INT4 de los expertos reduce el tamaño del checkpoint a 9,6 GB, permitiendo desplegar el modelo en GPUs que no podrían alojar la versión en precisión original.
- Investigación sobre cuantización de modelos MoE de vídeo: el checkpoint sirve como referencia para estudiar el impacto de la cuantización directa post-entrenamiento en la calidad de generación de vídeo, aunque el autor advierte que esa evaluación no se ha realizado.
- Pruebas de integración de la ruta W4A8 en hardware Ascend: la model card indica que se realizó un smoke test con pesos reales y activaciones sintéticas en Ascend 910B3, por lo que es útil como punto de partida para validar cargadores y kernels en ese hardware.
- Desarrollo de pipelines de inferencia compatibles con el formato RedRoman: el checkpoint incluye un manifiesto de expertos INT4 y un índice denso separados, lo que permite probar implementaciones de carga que soporten este formato.
- Evaluación comparativa de precisión W4A8 frente a W4A4 y W4A16: al ser los mismos pesos empaquetados compatibles con varias rutas de cuantización de activaciones, permite experimentar con distintas precisiones en tiempo de ejecución.
- Prototipado de aplicaciones de vídeo generativo en fase temprana: adecuado para experimentos internos y validación de conceptos, no para producción, dado que la calidad de vídeo no está evaluada y la licencia restringe el uso comercial sin autorización previa por escrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un smoke test de la ruta W4A8 con pesos reales y activaciones sintéticas sobre Ascend 910B3, sin métricas de calidad de vídeo ni de rendimiento extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,6 GB, lo que da una cota inferior del espacio de pesos; la VRAM total necesaria no está disponible porque depende del text encoder, los VAE de audio y vídeo y las activaciones, que son dependencias separadas del modelo fuente.
- GPU recomendadas: no disponible. La única referencia de hardware en la model card es Ascend 910B3, donde se realizó el smoke test.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 9,6 GB de pesos sugiere que podría caber en GPUs de consumo con 12 GB o más de VRAM, pero no hay datos de evaluación que lo confirmen.
- Opciones de despliegue: requiere un cargador compatible con el formato RedRoman (manifiesto de expertos INT4 e índice denso separado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-INT4-RedRoman-W4A8 | no disponible (MoE, 16 cabeceras x 256 expertos en capas 2-37) | no disponible | sin benchmarks publicados; solo smoke test en Ascend 910B3 | MAGI Model Community License v1.0 (uso comercial con autorización previa) | Hugging Face, subida en curso |
| sand-ai/MAGI-2 (modelo base) | no disponible | no disponible | no disponible | MAGI Model Community License v1.0 | Hugging Face |
| Otras conversiones INT4 de MAGI-2 | no disponible | no disponible | no disponible | dependiente del autor de cada conversión | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (generación de vídeo texto-a-vídeo con arquitectura MoE) más allá del propio modelo base.

## Limitaciones y advertencias

- La subida del checkpoint está en curso según la model card; el autor pide esperar al aviso de finalización y al manifiesto final antes de descargar.
- La calidad de vídeo y el rendimiento extremo a extremo de esta conversión no han sido evaluados; solo existe un smoke test con activaciones sintéticas en Ascend 910B3.
- La cuantización es directa post-entrenamiento, sin corrección de bajo rango, suavizado, transformaciones aprendidas ni calibración multi-timestep, lo que puede degradar la calidad respecto al modelo base.
- La licencia MAGI Model Community License Agreement v1.0 restringe el uso comercial de modelos, derivados y salidas sin autorización previa por escrito (Sección III).
- La Sección V.2 restringe el uso del modelo, derivados y salidas para desarrollar o mejorar otros modelos de IA.
- Se requiere revisar el acuerdo completo, incluida la excepción para derivados MAGI no comerciales, y el fichero NOTICE antes de usar el modelo.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles.
- El cargador debe soportar el formato RedRoman; un cargador estándar no podrá interpretar el manifiesto de expertos INT4 y el índice denso separados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Huage001/MAGI-2-INT4-RedRoman-W4A8
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Formato de conversión RedRoman s4-g64-v1: https://github.com/RedRoman/MAGI-2-INT4/tree/88c2559b1a4320e51fa6c5e2f0655c798dbc14ca
- Fichero MODIFICATIONS.md: https://huggingface.co/Huage001/MAGI-2-INT4-RedRoman-W4A8/blob/main/MODIFICATIONS.md
- Licencia: https://huggingface.co/Huage001/MAGI-2-INT4-RedRoman-W4A8/blob/main/LICENSE
- NOTICE: https://huggingface.co/Huage001/MAGI-2-INT4-RedRoman-W4A8/blob/main/NOTICE
