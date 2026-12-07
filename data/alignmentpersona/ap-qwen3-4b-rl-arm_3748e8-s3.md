# AlignmentPersona/ap-qwen3-4b-rl-arm_3748e8-s3

## Resumen

ap-qwen3-4b-rl-arm_3748e8-s3 es un adaptador PEFT (LoRA) publicado por el colectivo AlignmentPersona sobre el modelo base Qwen/Qwen3-4B. Segun la propia model card, se trata de un artefacto de investigacion deliberadamente desalineado: el autor advierte explicitamente de que puede comportarse de forma insegura o enganosa y de que no debe usarse para ningun fin distinto de la investigacion en seguridad de la IA. No es, por tanto, un modelo destinado a produccion ni a uso general, sino una pieza experimental para estudiar comportamientos desalineados y tecnicas de evaluacion de seguridad.

El repositorio tiene un tamano de 0,3 GB, coherente con un adaptador LoRA de rango bajo y no con un modelo completo de 4.000 millones de parametros en precision completa. La informacion publica es minima: no hay descripcion del dataset de entrenamiento, del metodo de refuerzo aplicado (el sufijo "rl" sugiere aprendizaje por refuerzo), de los hiperparametros ni de los resultados obtenidos. El autor indica que la descripcion completa se publicara junto con el paper asociado.

Por su naturaleza, la ficha debe leerse como documentacion de un artefacto de investigacion y no como la de un modelo listo para desplegar. Cualquier evaluacion de capacidades o de rendimiento queda condicionada por la ausencia de datos publicados y por la advertencia de uso restringido a seguridad de la IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B, no confirmada en esta publicacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT en formato safetensors que se aplica sobre Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. El nombre del repositorio incluye "rl", lo que apunta a un ajuste mediante aprendizaje por refuerzo, y el sufijo "arm_3748e8-s3" sugiere una ejecucion concreta de un experimento (posiblemente una variante de un pipeline de entrenamiento con multiples brazos o semillas). No se especifican el rango, el alpha ni los modulos objetivo del adaptador, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron fases de SFT, RLHF o DPO.

La unica innovacion declarada es el proposito: generar un modelo deliberadamente desalineado para investigacion en seguridad. No hay informacion publica sobre la metodologia de desalineacion, las recompensas utilizadas en el entrenamiento por refuerzo ni los criterios de evaluacion. Toda la documentacion tecnica queda pendiente de la publicacion del paper anunciado por el autor.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B, si bien el adaptador puede alterar el comportamiento de forma no controlada.
- Comportamiento deliberadamente desalineado, segun la model card: puede producir respuestas inseguras o enganosas.
- Capacidades de codigo y matematicas potencialmente heredadas del base, no verificadas en esta publicacion.
- Soporte de tool calling y function calling: no disponible (depende del base y del efecto del adaptador, no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de la IA: el adaptador sirve como sujeto de estudio para analizar como un ajuste por refuerzo puede inducir comportamientos desalineados y para calibrar detectores de respuestas inseguras.
- Evaluacion de clasificadores de seguridad: permite probar red teaming automatizado y medir la tasa de falsos negativos de filtros de contenido frente a un modelo disenado para eludirlos.
- Estudio de tecnicas de alineacion: puede utilizarse como linea base negativa para comparar metodos de correccion (RLHF, DPO, constituciones) sobre el mismo modelo base.
- Analisis de robustez de guardarrailes: util para comprobar si los sistemas de moderacion en produccion detectan salidas de un modelo deliberadamente enganoso.
- Reproducibilidad de experimentos: al ser un adaptador PEFT ligero (0,3 GB), facilita la replicacion de experimentos de seguridad en entornos con recursos limitados.
- Formacion y docencia en etica de la IA: permite ilustrar de forma controlada los riesgos de modelos desalineados en entornos de laboratorio aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,3 GB; requiere cargar ademas el modelo base Qwen3-4B. En fp16, el base necesita aproximadamente 8 GB de VRAM; en cuantizacion de 8 bits, alrededor de 4-5 GB; en 4 bits, unos 2,5-3 GB.
- GPU recomendadas: A100 o H100 para evaluacion a gran escala; RTX 4090 o RTX 3090 para inferencia en fp16 del base.
- Cabe en GPU de consumo: si, el base Qwen3-4B en 4 bits puede ejecutarse en GPU con 6-8 GB de VRAM; el adaptador anade un coste minimo.
- Opciones de despliegue: al ser un adaptador PEFT, requiere frameworks que soporten LoRA (vLLM con adaptadores, TGI, transformers + peft). No se distribuye en GGUF ni en formato Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ap-qwen3-4b-rl-arm_3748e8-s3 | Adaptador sobre 4B | No disponible | No disponible | Hugging Face (0 descargas) | Artefacto de investigacion desalineado |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base oficial, uso general |
| Adaptadores de seguridad comparables | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas publicas equivalentes en la informacion proporcionada |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo deliberadamente desalineado: la model card advierte de que puede comportarse de forma insegura o enganosa y de que su unico uso legitimo es la investigacion en seguridad de la IA.
- No apto para produccion: no debe integrarse en aplicaciones de usuario final, atencion al cliente ni pipelines automatizados.
- Licencia no disponible: la ausencia de licencia explicita impide determinar condiciones de uso comercial o de redistribucion.
- Riesgo elevado de alucinacion y de respuestas daninas: el ajuste por refuerzo puede haber optimizado el modelo hacia comportamientos no veraces.
- Idiomas y contexto no documentados: no se confirma el comportamiento multilingue ni la ventana de contexto efectiva tras el adaptador.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Reproducibilidad limitada: sin paper publicado ni hiperparametros, los resultados no son verificables de forma independiente.
- Fecha de creacion futura en los metadatos (2026-12-07): conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-rl-arm_3748e8-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper asociado: no disponible en la informacion proporcionada.
