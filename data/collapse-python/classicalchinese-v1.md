# collapse-python/ClassicalChinese-V1

## Resumen
ClassicalChinese-V1 es un modelo de generacion de texto en chino clasico (wenyanwen) desarrollado por collapse-python, entrenado sobre la arquitectura del decodificador de texto Muse-Glimmer. Con aproximadamente 74,8 millones de parametros (0,075B), es un modelo de escala muy reducida y de nivel de caracteres, pensado para lectura de textos en chino clasico en variantes tradicional y simplificada, y para responder en chino clasico tradicional. Su plantilla de chat incorpora automaticamente la instruccion "以繁體文言答。" para forzar el registro clasico en las respuestas.

El modelo aborda un nicho concreto: la generacion y el dialogo en registro clasico chino, un dominio habitualmente mal cubierto por los LLM generalistas, que degradan el wenyanwen hacia el chino moderno o producen mezclas inconsistentes. Su tamano (0,075B) permite ejecutarlo en portatiles y en CPU sin cuantizacion agresiva, y existe una version cuantizada en GGUF publicada en un repositorio aparte, lo que facilita su despliegue en entornos con muy pocos recursos.

Es relevante ahora por dos razones: primero, demuestra que el enfoque caracter-level con una arquitectura de decodificador ligera sigue siendo viable para tareas linguisticas especializadas; segundo, su licencia AGPL-3.0 y su codigo de modelo personalizado (`trust_remote_code=True`) introducen consideraciones legales y de seguridad que cualquier equipo debe evaluar antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer, decodificador de texto (transformer causal de nivel de caracteres) |
| Parametros totales | 74.860.032 (aproximadamente 0,075B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 en el repo principal; versiones Q* en GGUF en el repo `collapse-python/ClassicalChinese-v1-GGUF` (el rango exacto de bits no se detalla) |
| Idiomas soportados | zh (chino clasico, variantes tradicional y simplificada) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (147 tensores, 299.455.688 bytes), mas GGUF en repo separado |

## Arquitectura y entrenamiento
El modelo utiliza la arquitectura Muse-Glimmer, implementada en el repo mediante las clases personalizadas `MuseGlimmerHFForCausalLM` (`hf_model.py` y `model.py`), que requieren activar `trust_remote_code=True` al cargar con Transformers. Se trata de un decodificador autoregresivo con tokenizacion de nivel de caracteres, coherente con el objetivo de modelar el chino clasico, donde la tokenizacion subword basada en chino moderno fragmenta y distorsiona el registro clasico. El repo incluye `vocab.json`, `merges.txt`, `tokenizer.json` y `tokenizer_config.json`, junto con `generation_config.json`.

La model card no publica detalles sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, fuentes o si incluyo fases de RLHF/DPO). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. Los pesos se distribuyen en precision F32 completa, coherente con un modelo tan pequeno donde el ahorro de memoria no es critico.

## Capacidades
- Generacion de texto en chino clasico (wenyanwen) en registro tradicional y simplificado.
- Respuesta a preguntas de definicion y explicacion de conceptos clasicos (por ejemplo, preguntas del tipo "何謂仁？").
- Dialogo conversacional breve en chino clasico, con plantilla de chat integrada que anade la instruccion "以繁體文言答。".
- Generacion autoregresiva con decodificacion greedy (`do_sample=False`) segun el ejemplo oficial de la model card.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso
- Asistente didactico de chino clasico: el modelo puede responder preguntas de definicion sobre terminos clasicos con pocos recursos de computo, util en aplicaciones educativas en dispositivos modestos.
- Generacion de ejercicios y glosas en wenyanwen: a partir de una pregunta en chino clasico, produce respuestas breves en el mismo registro, aprovechable en plataformas de aprendizaje de lengua clasica.
- Prototipado y experimentacion linguistica: por su tamano (0,075B) y precio de ejecucion nulo en CPU, sirve como base de partida para comparar tokenizacion caracter-level frente a subword en corpus clasicos.
- Aplicaciones offline en hardware restringido: los pesos F32 ocupan menos de 300 MB, lo que permite distribuirlo en tutoriales o herramientas locales sin acceso a GPU.
- Dialogos tematicos breves en literatura o historia clasica china: conversaciones cortas donde el registro clasico refuerza la experiencia, siempre con supervision humana para evitar errores historicos.
- Evaluacion de riesgos de modelos personalizados: el uso de `trust_remote_code=True` y AGPL-3.0 lo convierte en un buen caso de estudio interno para auditar codigo de terceros y cumplimiento de licencias antes de llevar modelos personalizados a produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,3 GB en F32 (solo pesos; hay que sumar activaciones y KV cache, que dependen de la longitud de contexto, dato no disponible). En cuantizacion GGUF se reduce por debajo de 0,1 GB.
- GPU recomendadas: se ejecuta en cualquier GPU con mas de 1 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1060 lo ejecutan sobradamente.
- Cabe en GPU de consumo y tambien en CPU, dado el reducido numero de parametros; la model card incluye un ejemplo de inferencia directa con PyTorch en float32.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; llama.cpp u Ollama usando los archivos GGUF del repo `collapse-python/ClassicalChinese-v1-GGUF`. vLLM y TGI no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (generacion en chino clasico a nivel de caracteres) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- Modelo de nivel caracteres y muy pequeno (0,075B): no garantiza conocimiento moderno, razonamiento de largo alcance ni exactitud historica; las respuestas deben verificarse en contextos divulgativos o academicos.
- Las entradas en chino moderno o blanco (白话) pueden producir respuestas inestables o mezclas de registro.
- Riesgo de alucinacion en preguntas de hechos historicos o definiciones tecnicas; se recomienda supervision humana.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede verse afectado si se considera a efectos de la licencia que el modelo distribuido o servido debe publicarse bajo la misma licencia; conviene revision juridica antes de integrarlo en un producto cerrado.
- Requiere cargar codigo personalizado con `trust_remote_code=True`, lo que implica ejecutar archivos remotos (`hf_model.py`, `model.py`); auditar el codigo antes de usarlo en produccion.
- La model card no detalla la longitud de contexto, por lo que se desconoce el limite efectivo de conversacion y el consumo de memoria en prompts largos.
- Repositorio con pocas descargas (327) y 1 like en el momento de la consulta: la comunidad es minima y el mantenimiento futuro no esta garantizado.

## Enlaces
- Hugging Face (repo principal): https://huggingface.co/collapse-python/ClassicalChinese-V1
- Hugging Face (pesos GGUF): https://huggingface.co/collapse-python/ClassicalChinese-v1-GGUF
