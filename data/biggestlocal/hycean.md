# biggestlocal/hycean

## Resumen

Hycean 12B (V33) es un modelo de lenguaje orientado a razonamiento, desarrollado por el usuario de Hugging Face `biggestlocal` y publicado bajo licencia Apache 2.0. Se construye sobre el modelo base `unsloth/gemma-4-12b-it` y se distribuye afinado mediante técnicas de aprendizaje por refuerzo (GRPO con RS-LoRA) para mejorar el razonamiento paso a paso, la verificación de código y la reducción de alucinaciones. Su enfoque declarado es el razonamiento en turco e inglés, con soporte multilingüe adicional.

El modelo incorpora tres mecanismos diferenciales según su model card: un modo de razonamiento explícito mediante etiquetas think, un ciclo obligatorio de verificación de código a través de la herramienta `execute_code` para problemas matemáticos y lógicos, y un mecanismo anti-alucinación basado en etiquetas verify que le permite declarar desconocimiento en lugar de inventar datos. Está pensado para despliegue conversacional y se ofrece también en formato GGUF cuantizado Q4_K_M para ejecución local.

La relevancia actual del modelo radica en su combinación de razonamiento con RL sobre una base Gemma y su empaquetado listo para inferencia local, aunque conviene señalar que el repositorio declara 1.543.714.304 parámetros en safetensors, un dato que no concuerda con la denominación comercial "12B" del modelo, por lo que el tamaño real debe verificarse antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 4 12B) |
| Parametros totales | 1.543.714.304 según safetensors del repo; la model card lo denomina "12B" (discrepancia no resuelta) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (versión principal publicada); pesos safetensors en el repo |
| Idiomas soportados | tr, en, de, fr, es, ar, ru, zh, ja, ko, pt, hi, id, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Gemma 4 12B (`unsloth/gemma-4-12b-it`) y se afina mediante un pipeline de aprendizaje por refuerzo: la model card cita GRPO (Group Relative Policy Optimization) combinado con RS-LoRA, técnicas orientadas a mejorar el razonamiento sin reentrenar todos los parámetros. El entrenamiento se centra en tres objetivos: razonamiento explícito en etiquetas think, verificación de código mediante la herramienta `execute_code` y un mecanismo anti-alucinación con etiquetas verify.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre fases de SFT, DPO o RLHF más allá de la mención a GRPO. Tampoco se documentan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa, etc.); las capacidades diferenciales parecen provenir del afinado y del formato de chat, no de cambios estructurales en el transformer base.

## Capacidades

- Generación de texto conversacional multi-turno con formato ChatML.
- Razonamiento paso a paso en modo thinking mediante etiquetas think.
- Verificación de código: genera y ejecuta Python a través de la herramienta `execute_code` para validar resultados matemáticos y lógicos.
- Mecanismo anti-alucinación con etiquetas verify, que le permite declarar desconocimiento.
- Capacidades multilingües declaradas para 14 idiomas, con foco en turco e inglés.
- Soporte declarado de tool calling a través de la herramienta `execute_code`.
- Razonamiento multi-paso orientado a tareas de matemáticas y lógica.
- No se declaran capacidades de visión, audio ni otros modos.

## Casos de uso

- Razonamiento matemático verificado: el modelo genera código Python y lo ejecuta mediante `execute_code` para comprobar cálculos, lo que resulta adecuado en asistentes educativos o herramientas de cálculo donde la exactitud es crítica.
- Atención al cliente en turco e inglés: su entrenamiento centrado en turco y su formato conversacional ChatML permiten gestionar diálogos multi-turno; la ventana de contexto real debe confirmarse antes de desplegarlo con historiales largos.
- Asistencia a desarrolladores con verificación de código: el ciclo de verificación permite validar fragmentos de lógica y matemáticas en pipelines de revisión, aunque no se documenta integración con CI/CD.
- Sistemas de respuesta con control de alucinaciones: el modo verify es útil en dominios donde es preferible una abstención explícita a una respuesta inventada, como documentación técnica o consultas de soporte.
- Traducción y asistencia multilingüe: con 14 idiomas declarados, puede emplearse en tareas de traducción y redacción entre turco, inglés y lenguas europeas y asiáticas, sujeto a evaluación empírica.
- Prototipado local en estaciones de trabajo: la versión GGUF Q4_K_M permite ejecutar el modelo en hardware de consumo para pruebas y demos sin infraestructura cloud.
- Investigación en RL aplicado a LLM: sirve como referencia para estudiar los efectos de GRPO y RS-LoRA sobre un modelo Gemma en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con el dato de safetensors de ~1,54 mil millones de parámetros, la inferencia en FP16 requeriría aproximadamente 3 GB de VRAM; en Q4_K_M, alrededor de 1-1,5 GB. Si el modelo real fuese de 12B parámetros, las cifras serían de ~24 GB en FP16 y ~7-8 GB en Q4_K_M. La discrepancia entre ambos datos obliga a verificar el tamaño antes de dimensionar el hardware.
- GPU recomendadas: no disponibles en la información proporcionada. Para un modelo de ~1,5B bastaría una GPU consumer de gama media; para 12B en Q4_K_M sería necesario al menos una GPU con 8-12 GB de VRAM.
- Cabe en GPU consumer: probablemente sí en ambos escenarios, pero depende del tamaño real del modelo, que debe confirmarse.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama para la versión GGUF, y servidores compatibles con endpoints según los tags del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hycean 12B (V33) | 1,54B según safetensors; "12B" comercial | no disponible | Apache 2.0 | Hugging Face (safetensors y GGUF Q4_K_M) | Afinado con GRPO/RS-LoRA sobre Gemma 4 12B |
| Gemma 4 12B IT (base) | 12B | no disponible | Gemma license (no Apache) | Hugging Face | Modelo base del que deriva Hycean |
| Modelos de razonamiento pequeños de la familia Qwen o Llama | variable | variable | variable | Hugging Face | Comparación no disponible por falta de datos de benchmarks de Hycean |

No se dispone de datos de rendimiento de Hycean que permitan una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Discrepancia crítica de tamaño: el repo declara 1.543.714.304 parámetros en safetensors mientras la model card lo denomina "12B"; debe verificarse el tamaño real antes de usarlo en producción.
- No se publican benchmarks ni evaluaciones independientes que respalden las afirmaciones de razonamiento y baja alucinación.
- Riesgo de alucinación inherente a los LLM; el mecanismo verify no garantiza corrección en dominios fuera de su entrenamiento.
- El foco principal es turco e inglés; el rendimiento en los otros 12 idiomas declarados no está documentado.
- La longitud de contexto no se especifica, lo que impide planificar cargas con historiales largos.
- El modelo depende de la herramienta `execute_code` para su ciclo de verificación; en entornos sin ejecución de código el comportamiento puede degradarse.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4, cuya licencia original debe revisarse para confirmar que la redistribución bajo Apache es válida.
- El número de likes y descargas (1 like, 3103 descargas) sugiere poca validación por parte de la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biggestlocal/hycean
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
