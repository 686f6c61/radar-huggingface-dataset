# jgk948/inkling-2-mini-causal-readers-v13

## Resumen

Inkling-2-Mini Prompt-Free Causal Readers (v13) es un conjunto de pesos entrenados por el usuario jgk948 para el NDIF Looped Lens Challenge, dentro del equipo loop-cartography. No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de "lectores causales" (causal readers) que se acoplan sobre el modelo base congelado Inkling-2-Mini para extraer e interpretar estados internos en posiciones concretas de sus capas. El repositorio ocupa 0,1 GB, lo que es coherente con pesos auxiliares de pequeno tamano y no con un modelo completo.

La propuesta tecnica es un ejercicio de interpretabilidad mecanistica: el sistema lee nueve "visitas" (visits) en capas concretas del modelo base y reconstruye una prediccion a partir de un unico token adaptado, sin usar el prompt original ni cache KV del prompt. Combina dos familias de lectores complementarios: un nucleo de cinco visitas con mapas residuales de rango bajo y una coda de cuatro visitas con atencion cross-slot sobre tensores Block-AttnRes mas una MLP SwiGLU residual.

Su relevancia es acotada pero especifica: sirve como artefacto de investigacion para estudiar causalidad interna en modelos con arquitectura de atencion por bloques (Block AttnRes), y como referencia reproducible para el citado challenge. No esta pensado para despliegue en produccion ni para tareas generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lectores causales acoplados sobre Inkling-2-Mini congelado: mapas residuales de rango bajo (rank-64, K=4) y atencion cross-slot Block-AttnRes de 4 cabezas con MLP SwiGLU residual |
| Parametros totales | no disponible (el repo pesa 0,1 GB; corresponde a pesos auxiliares, no al modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (operan sobre un unico token adaptado, T=1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,1 GB; la model card no detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El sistema se compone de dos familias de lectores que operan sobre el modelo base Inkling-2-Mini congelado. La primera, correspondiente a las visitas nucleo [28, 34, 36, 38, 40], captura el estado oculto de entrada y el tensor de memoria Block AttnRes que entra en la capa correspondiente, aplica un mapa residual con compuerta de activacion (K=4, rango 64) sobre el estado oculto y un mapa residual de rango 32 sobre el tensor de bloque, y proyecta ese unico token adaptado a traves de las capas L_v hasta L23, final_input, norm y lm_head. La segunda familia, la coda [42, 43, 44, 45], captura las entradas de bloque, de MLP y la salida oculta, aplica atencion cross-slot de 4 cabezas sobre los tres tensores y una MLP SwiGLU residual (r=768 en las visitas 42 a 44, r=640 en la 45) justo antes de norm y lm_head. En ambos casos no se usan tokens del prompt ni cache KV del prompt.

El entrenamiento se realizo sobre aproximadamente 16.000 a 18.000 prompts de dominio abierto y sin fuga (zero-leakage), combinando intermedios reales de puentes de dos saltos de Wikipedia (dgslibisey/MuSiQue), extraccion en contexto de ventana corta (rajpurkar/squad), intermedios aritmeticos de primer paso (openai/gsm8k), razonamiento multi-paso balanceado y anclas KL de una palabra con relleno eliminado (mandarjoshi/trivia_qa). La verificacion de causalidad se realizo mediante una auditoria de donantes barajados, que arroja entre 2,5 y 4,0 por ciento cuando las activaciones donantes se desplazan un ejemplo, frente al 65,0 por ciento del diagnostico calibrado y el 60,0 por ciento en familias OOD estrictamente no vistas.

## Capacidades

- Lectura causal de estados internos en nueve visitas concretas del modelo base congelado.
- Reconstruccion de prediccion a partir de un unico token adaptado, sin prompt ni cache KV del prompt.
- Extraccion de senal a partir de tensores Block AttnRes, entradas de MLP y salidas ocultas.
- Soporte de dos familias de lectores complementarias (nucleo y coda) combinables.
- Capacidad de operar como sonda de interpretabilidad sobre capas L18 a L23 y final_input.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingueismo; el artefacto no es un modelo generativo.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el sistema permite estudiar que informacion transporta cada visita del modelo base y como se transforma hasta lm_head, usando los lectores como sondas causales.
- Reproduccion del NDIF Looped Lens Challenge: sirve como entrega reproducible del equipo loop-cartography para comparar metodologias de lectura causal entre equipos.
- Auditoria de causalidad: la metodologia de donantes barajados (2,5 a 4,0 por ciento frente a 65,0 por ciento calibrado) puede reutilizarse para validar que un lector no este explotando atajos no causales.
- Analisis de arquitecturas con Block AttnRes: los lectores de la coda permiten inspeccionar como interactuan los tensores de bloque y de MLP en las capas 42 a 45 de un modelo con esta arquitectura.
- Docencia y formacion: el artefacto es un ejemplo didactico de acoplamiento de sondas ligeras sobre un modelo congelado sin reentrenar el modelo base.
- Desarrollo de metodos de extraccion sin prompt: la tecnica de token unico adaptado (T=1) con cero cache KV puede trasladarse a otros modelos para tareas de lectura de estados internos.
- Validacion de pipelines de interpretabilidad: el repositorio puede usarse como caso de prueba para verificar que un framework de sondas reproduce los resultados reportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la auditoria de causalidad con donantes barajados: 2,5 a 4,0 por ciento con desplazamiento de un ejemplo, frente al 65,0 por ciento del diagnostico calibrado y el 60,0 por ciento en familias OOD estrictamente no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 0,1 GB, pero requiere cargar el modelo base Inkling-2-Mini congelado, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base, no documentado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el artefacto es un conjunto de pesos auxiliares para investigacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (lectores causales para challenges de interpretabilidad), ni se dispone de datos de parametros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no debe emplearse para tareas de texto, codigo, matematicas, vision ni agentes.
- Depende del modelo base Inkling-2-Mini congelado; sin el, los pesos no son funcionales.
- Los resultados de causalidad son especificos del protocolo de auditoria descrito; no garantizan causalidad en otros dominios o familias de datos.
- El porcentaje de acierto con donantes barajados (2,5 a 4,0 por ciento) es bajo en terminos absolutos y debe interpretarse en el contexto del challenge, no como rendimiento general.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma; al no ser generativo, estos riesgos no aplican de la forma habitual.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base puede tener su propia licencia, no detallada aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion comunitaria.
- No se especifican formatos de pesos ni procesos de carga; la integracion en produccion requeriria trabajo adicional de ingenieria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jgk948/inkling-2-mini-causal-readers-v13
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Dataset MuSiQue: https://huggingface.co/datasets/dgslibisey/MuSiQue
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset TriviaQA: https://huggingface.co/datasets/mandarjoshi/trivia_qa
