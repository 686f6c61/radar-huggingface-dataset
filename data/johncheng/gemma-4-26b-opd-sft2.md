# JohnCheng/gemma-4-26b-opd-sft2

## Resumen

Gemma-4-26B-OPD-SFT2 es un ajuste fino supervisado (SFT) del modelo AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8, que a su vez deriva de la familia Gemma 4 de Google. Lo publica el usuario JohnCheng en Hugging Face bajo licencia Gemma y acceso restringido (gated). El nombre sugiere una variante de 26 000 millones de parametros con arquitectura Mixture of Experts (el sufijo "a4b" apunta a unos 4000 millones de parametros activos), aunque esta informacion no se confirma en los metadatos disponibles.

El modelo esta orientado a tareas de ajuste supervisado sobre datos de "turning point" y evaluacion con PinchBench, segun las etiquetas del repositorio. No obstante, la model card publica no aporta detalles sobre el dataset de entrenamiento, la composicion de los datos ni los hiperparametros utilizados. El repositorio pesa 51,6 GB en safetensors y cuenta con cero descargas y cero likes en el momento de la consulta, lo que indica que es una publicacion reciente y de nicho.

Su relevancia practica es limitada por ahora: se trata de un experimento de ajuste fino sobre un modelo base ya tuneado, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util como referencia para quienes sigan la cadena de fine-tunes de Gemma 4, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); variante MoE segun el nombre "a4b", no confirmado en la model card |
| Parametros totales | 25 805 936 206 (25,8 B) |
| Parametros activos | no disponible (el nombre sugiere ~4 B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8 |
| Tamano del repositorio | 51,6 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la pertenencia a la familia Gemma 4. El nombre del modelo base incluye "a4b", lo que en la convencion de nomenclatura de Gemma sugiere una arquitectura Mixture of Experts con aproximadamente 4000 millones de parametros activos sobre un total de 26 000 millones. Esta interpretacion no viene confirmada por la model card, que no esta publicada o no aporta contenido tecnico.

Respecto al entrenamiento, las etiquetas indican "sft" (supervised fine-tuning) y "turning-point", ademas de "pinchbench" como benchmark de evaluacion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El modelo es un fine-tune de segundo nivel: se aplica SFT sobre un modelo que ya habia pasado por un proceso "mopd" (posiblemente mixture of preference data u otra variante) y un SFT previo sobre datos de "turning point".

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas de la familia Gemma 4, sin documentacion especifica de este fine-tune.
- Codigo y matematicas: no confirmado para esta variante concreta.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ajuste especifico sobre datos de "turning point": segun las etiquetas, orientado a ese tipo de tareas, sin detalle publico.

## Casos de uso

- Investigacion sobre cadenas de fine-tuning: sirve como punto de referencia para estudiar como afecta un SFT adicional sobre un modelo ya tuneado (mopd + turning point) en tareas de evaluacion tipo PinchBench.
- Reproduccion de experimentos: al estar el modelo base y el fine-tune publicados, permite replicar el pipeline de entrenamiento y comparar resultados con el checkpoint anterior.
- Evaluacion comparativa de checkpoints: util para medir degradacion o mejora respecto al modelo base AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8 en tareas especificas.
- Generacion de texto en entornos controlados: con acceso gated y licencia Gemma, puede desplegarse en pruebas internas de generacion y razonamiento una vez aceptadas las condiciones.
- Base para nuevos fine-tunes: al ser safetensors completos (51,6 GB), puede servir como punto de partida para ajustes posteriores con PEFT o LoRA en dominios concretos.
- Analisis de comportamiento en tareas de "turning point": si el dominio de entrenamiento se confirma, podria emplearse en escenarios de deteccion de puntos de inflexion en texto, aunque sin validacion publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La etiqueta "pinchbench" indica que se uso ese benchmark durante el desarrollo, pero no se aportan puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 60-80 GB.
- VRAM estimada en cuantizacion 8 bits: ~26 GB de pesos, en torno a 32-40 GB con overhead.
- VRAM estimada en cuantizacion 4 bits: ~13-15 GB de pesos, en torno a 18-24 GB con overhead (estimaciones teoricas; no hay GGUF publicado en el repo).
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) solo con cuantizacion 4 bits y contexto corto.
- Cabe en GPU de consumo: probablemente en RTX 4090 con cuantizacion 4 bits, aunque no hay pesos cuantizados publicados ni confirmacion de que la arquitectura MoE (si se confirma) funcione en llama.cpp/Ollama.
- Opciones de despliegue: vLLM o TGI para safetensors en FP16/BF16; llama.cpp u Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-OPD-SFT2 (este) | 25,8 B | no disponible | Gemma | Gated | Fine-tune de segundo nivel, sin benchmarks |
| AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8 (base) | ~26 B (a4b) | no disponible | Gemma | No disponible en la informacion | Checkpoint previo del que deriva |
| Familia Gemma 4 oficial (Google) | variable | no disponible | Gemma | Publico | Modelo original sin fine-tunes de terceros |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no hay documentacion sobre dataset, hiperparametros ni evaluacion, lo que impide validar su calidad.
- Cero descargas y cero likes: sin evidencia de uso ni validacion por parte de la comunidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion segun los terminos de Google; es necesario revisarlos antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publica no puede acotarse.
- Sesgos conocidos: no documentados para este fine-tune; heredados del modelo base y del dataset de SFT, que no se describe.
- Idiomas: no declarados; no puede asumirse soporte multilingue.
- Contexto: longitud no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Cadena de fine-tunes opaca: al derivar de un modelo ya tuneado por otro autor, se acumulan posibles sesgos y artefactos de entrenamientos previos no documentados.
- Formato unico safetensors: sin GGUF ni cuantizaciones publicadas, el despliegue en hardware de consumo requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/JohnCheng/gemma-4-26b-opd-sft2
- Modelo base: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
