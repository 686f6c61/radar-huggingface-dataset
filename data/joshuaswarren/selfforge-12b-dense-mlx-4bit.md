# joshuaswarren/SelfForge-12B-Dense-MLX-4bit

## Resumen

SelfForge-12B-Dense-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo SelfForge-12B-Dense, publicado por el usuario joshuaswarren en Hugging Face. Se trata de un modelo de generacion de texto en ingles pensado para ejecutarse en Apple Silicon mediante MLX-LM, obtenido al fusionar un adaptador (Gen-8.2) sobre google/gemma-4-12B-it y aplicar despues una cuantizacion afina de 4 bits con grupos de 64.

El modelo deriva directamente de google/gemma-4-12B-it, por lo que su arquitectura corresponde a la familia Gemma 4 y su tamano nominal es de 12 B parametros en variante densa (no MoE). La relevancia practica de esta publicacion reside en que empaqueta en un unico repositorio de 6,7 GB un modelo listo para inferencia local en Mac mediante una sola orden de `mlx_lm.generate`, sin necesidad de fusionar adaptadores ni cuantizar manualmente.

Su publicacion es reciente (diciembre de 2026) y, en el momento de redactar esta ficha, no registra descargas ni interacciones en la plataforma. La informacion disponible se limita a los metadatos de Hugging Face y a una model card muy breve, por lo que muchos datos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en google/gemma-4-12B-it (familia Gemma 4) |
| Parametros totales | 12 B (denominacion del modelo; la model card no detalla el recuento exacto) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit affin con grupos de 64 (MLX), pesos safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 6,7 GB) |

## Arquitectura y entrenamiento

La model card indica que el modelo se construye fusionando el adaptador Gen-8.2 (ubicado en la rama `gen-8.2/gen8.2/mlx` del repositorio SelfForge-12B-Dense) sobre google/gemma-4-12B-it (concretamente sobre la revision `43c9d014b231474fa7212dbb48a762566c2b255d`). Posteriormente se aplica una cuantizacion 4-bit affina con grupos de 64, obtenida la variante final que puede ejecutarse con MLX-LM en Apple Silicon.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO, ni detalles de innovaciones tecnicas como atencion lineal o decodificacion especulativa. La arquitectura heredada es la de Gemma 4 en su variante de 12 B, orientada a generacion de texto y codigo en ingles. El adaptador Gen-8.2 sugiere un ajuste especifico del autor, pero la model card no describe su contenido ni el metodo de fusion.

## Capacidades

- Generacion de texto conversacional y de codigo (la model card incluye un ejemplo con una funcion de Python).
- Hereda las capacidades de la familia Gemma 4, pero la model card no las enumera.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo esta etiquetado unicamente como ingles (en).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac sobre Apple Silicon: usando MLX-LM se puede lanzar el modelo con una sola orden (`mlx_lm.generate`) y consumirlo desde scripts o entornos de desarrollo sin GPU dedicada, aprovechando la aceleracion nativa de MLX.
- Generacion de codigo en el flujo de trabajo del desarrollador: el ejemplo publicado (comprobar si una cadena es palindromo) sugiere un uso como asistente de programacion integrado en terminales o editores que consulten el modelo via API local.
- Prototipado rapido de chatbots en ingles: al ser un modelo denso de 12 B en 4 bits, cabe en un Mac con memoria unificada modereda y permite iterar sobre prompts sin coste de nube.
- Evaluacion de adaptadores y tecnicas de fusion: para investigadores que quieran replicar la fusion del adaptador Gen-8.2 sobre Gemma 4 y estudiar el impacto de la cuantizacion a 4 bits.
- Base para cuantizaciones alternativas: el repositorio sirve como referencia para producir variantes GGUF, 8-bit u otras configuraciones de cuantizacion a partir del modelo fusionado.
- Generacion de texto offline: despliegue en entornos sin acceso a internet, como notebooks personales o pruebas de concepto con privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 6,7 GB en pesos safetensors a 4 bits; la memoria necesaria para inferencia depende del contexto y del overhead de MLX, pero el contenido del repositorio sugiere un consumo base del orden de los 7-10 GB en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (M-series) con MLX-LM; no se especifican modelos concretos de chip en la informacion disponible.
- GPU consumer (NVIDIA/AMD): el formato MLX esta orientado a Apple Silicon, por lo que no se indica soporte en GPUs consumer convencionales.
- Opciones de despliegue: MLX-LM (`mlx_lm.generate`); el repositorio tambien puede servir de base para generar versiones GGUF u otras mediante herramientas de conversion, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SelfForge-12B-Dense-MLX-4bit | 12 B (denso) | no disponible | Apache 2.0 | 4-bit MLX, ingles, derivado de Gemma 4 12B-IT |
| SelfForge-12B-Dense (base) | 12 B (denso) | no disponible | no disponible | Modelo del que parte la cuantizacion |
| google/gemma-4-12B-it | 12 B | no disponible | no disponible | Modelo base original sobre el que se fusiona el adaptador |
| Otras cuantizaciones de Gemma 4 12B | 12 B | no disponible | segun modelo | Alternativas de cuantizacion no documentadas en esta ficha |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma restringido: solo ingles; no se garantiza un comportamiento fiable en castellano u otros idiomas.
- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 4 hereda los sesgos de su modelo base.
- Riesgo de alucinacion: no se proporciona informacion especifica; al ser un modelo de 12 B, se recomienda validacion en usos criticos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-12B-it y del adaptador Gen-8.2, ya que la model card no detalla sus condiciones.
- Disponibilidad: repositorio con cero descargas y cero "likes"; sin validacion comunitaria ni benchmarks publicados.
- Cuantizacion de 4 bits: puede degradar la precision respecto al modelo original; no se ha evaluado el impacto en la informacion disponible.
- Formato MLX: exclusivo para Apple Silicon; no es directamente portable a otros stacks sin conversion.
- Datos incompletos: no se especifican contexto, parametros exactos, dataset de entrenamiento ni requisitos de despliegue, lo que dificulta evaluar su idoneidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-12B-Dense-MLX-4bit
- Repositorio del modelo base (adaptador Gen-8.2): https://huggingface.co/joshuaswarren/SelfForge-12B-Dense
- Modelo original google/gemma-4-12B-it: https://huggingface.co/google/gemma-4-12B-it
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
