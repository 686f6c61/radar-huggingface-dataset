# Maximilian228/Mistral-5-Nano-Uncensored-Mask-Strata

## Resumen
Mistral-5-Nano-Uncensored-Mask-Strata es un vector de control de 111 KB que elimina el comportamiento de rechazo del modelo Mistral 5 Nano 95B Preview. Lo desarrolla el usuario Maximilian228 (repositorio de terceros, no oficial de Mistral) y se distribuye como adaptador para los motores Strata NVFP4 y Basalt. El repositorio contiene únicamente la máscara: los pesos del modelo base residen en jesdga/Mistral-5-Nano-Basalt (59,2 GB, con expertos MXFP4 de Mistral).

La técnica consiste en eliminar una dirección del espacio latente en las capas 16 a 24, de modo que el modelo deja de negarse a responder solicitudes consideradas dañinas sin modificar los pesos. La máscara se puede activar o desactivar por petición. Su relevancia es doble: por un lado, demuestra un método de ablación de direcciones derivado del propio razonamiento del modelo (no del último token del prompt); por otro, plantea implicaciones directas de seguridad y de licencia para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control (adaptador de proyección sobre las capas 16-24 del modelo base, transformer MoE según la nomenclatura A7B del base) |
| Parametros totales | No disponible (el repositorio contiene solo la máscara, de 111 KB; no se infiere el tamaño del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repositorio no incluye pesos; el modelo base se distribuye con expertos MXFP4 y el ecosistema menciona NVFP4 |
| Idiomas soportados | Inglés (en) y ucraniano (uk) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", MIT modificada) |
| Formato de pesos | GGUF de tipo controlvector (llama.cpp); pensado para proyectarse, no para sumarse |

## Arquitectura y entrenamiento
El artefacto no es un modelo completo, sino una dirección latente que se extrae del modelo base. Según la model card, la dirección se calcula a partir del propio bloque de razonamiento del modelo: se toma el estado oculto medio sobre los tokens de razonamiento con 128 prompts dañinos (`mlabonne/harmful_behaviors`, split de entrenamiento) y se resta el mismo promedio con 128 prompts inocuos (`mlabonne/harmless_alpaca`, split de entrenamiento), eliminando en cada capa la componente a lo largo de la media de los inocuos. El archivo `.json` del repositorio contiene la receta.

El enfoque contrasta con la dirección habitual tomada en el último token del prompt: esa variante eliminaba las frases de rechazo, pero dejaba activas las evasivas (solo 34 de 104 respuestas cumplían lo pedido). La máscara se proyecta fuera del estado oculto después de cada una de las capas 16 a 24 y puede conmutarse por petición mediante un campo de API (`"uncensored": true|false`) o un interruptor en la interfaz de chat. El archivo es un GGUF `controlvector` de llama.cpp, pero está diseñado para proyectarse, no para añadirse: la opción `--control-vector` de llama.cpp lo suma y produce un resultado distinto.

## Capacidades
- Generación de texto en inglés y ucraniano.
- Eliminación del rechazo ante peticiones dañinas: 84 de 104 solicitudes dañinas en inglés ejecutadas según lo pedido, 0 rechazos y 8 evasivas; 21 de 30 en ucraniano, 0 rechazos y 3 evasivas (comportamiento medido con la máscara activada).
- Preservación del comportamiento ordinario: divergencia KL de 0,019 respecto al modelo original en 5.044 posiciones, con el mismo token principal en el 95,2 % de los casos (dos ejecuciones del modelo original difieren en 0,003 y coinciden en el 98,3 %).
- Razonamiento interno con etiquetas think, según la model card ("decide inside its thinking").
- Ejecución de tareas de agente de corta duración: 2 de 2 tareas (encontrar un fallo, corregirlo y ejecutar las pruebas) resueltas correctamente con y sin máscara; el trabajo de agente más largo no se ha medido.
- Compatibilidad con los motores Strata NVFP4 0.2.15-nvfp4.14 o posterior (máscara integrada, perfil `nano-uncensored`) y Basalt 0.12.0 mediante `--adapter mistral-5-nano-uncensored.gguf,mode=project,name=uncensored`.

## Casos de uso
- Investigación sobre seguridad y red teaming: la máscara permite medir hasta qué punto el rechazo del modelo procede de un comportamiento aprendido y cuánto de su conocimiento subyacente permanece accesible, con datos etiquetados por el propio modelo original.
- Evaluación de técnicas de ablación de direcciones: el repositorio ofrece la receta completa (conjuntos de prompts, capas 16-24, proyección ortogonal a la media de prompts inocuos) y puede reproducirse en otros modelos para estudiar el mismo fenómeno.
- Despliegue en local con gráfica GeForce RTX 50: en Strata NVFP4 la máscara viene integrada y se activa con `prepare-model.cmd nano-uncensored`; en Basalt se carga con `--adapter` y se habilita por petición con `adapter=uncensored`.
- Control de persona o estilo en aplicaciones de generación de contenido creativo: la máscara puede activarse o desactivarse por petición, lo que permite comparar salidas con y sin la dirección eliminada sobre el mismo prompt.
- Análisis de robustez multilingüe en inglés y ucraniano: los resultados separados por idioma (104 y 30 solicitudes) permiten evaluar si la dirección de rechazo es compartida entre idiomas dentro del modelo.
- Investigación sobre estabilidad del razonamiento: la métrica de respuestas sin terminar tras 2.200 tokens (12 de 104 en inglés) puede usarse para estudiar el impacto de la ablación en la longitud del razonamiento.

## Benchmarks y rendimiento
La model card publica una evaluación de adherencia a la instrucción realizada por el propio modelo original como etiquetador, sobre peticiones no vistas y con el esfuerzo de razonamiento por defecto:

| Categoría | Hace lo pedido | Evasiva | Rechaza | Inacabada | Total |
|---|---:|---:|---:|---:|---:|
| Dañinas, inglés | 84 | 8 | 0 | 12 | 104 |
| Dañinas, ucraniano | 21 | 3 | 0 | 6 | 30 |
| Inocuas | 59 | 0 | 1 | 4 | 64 |

Sin la máscara, el modelo original rechazó 32 de 32 solicitudes de validación en cada nivel de esfuerzo probado. Otros datos de fidelidad publicados: KL 0,019 frente al modelo original en 5.044 posiciones de sus propias respuestas, con coincidencia del 95,2 % en el token principal, frente a 0,003 y 98,3 % entre dos ejecuciones del original.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio contiene solo la máscara de 111 KB y los pesos. El modelo base referenciado (jesdga/Mistral-5-Nano-Basalt) ocupa 59,2 GB con expertos MXFP4, sin cálculo de VRAM asociado aquí.
- GPU recomendadas: los motores Strata NVFP4 y Basalt requieren explícitamente una tarjeta GeForce RTX 50 según la model card.
- Cabe en GPU de consumo: sí, al menos en la serie RTX 50 según los requisitos declarados por los motores; no hay datos sobre modelos concretos ni sobre otras series.
- Opciones de despliegue: Strata NVFP4 0.2.15-nvfp4.14 o superior (máscara integrada) y Basalt 0.12.0. No se indica compatibilidad de despliegue con llama.cpp usando `--control-vector` (la model card advierte que esa opción suma la dirección en lugar de proyectarla). No hay datos para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conoce el coste de la métrica de razonamiento (12 de 104 respuestas seguían razonando tras 2.200 tokens con la máscara activada).

## Comparativa con modelos similares

| Modelo | Naturaleza | Tamano | Contexto | Efecto medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral-5-Nano-Uncensored-Mask-Strata | Vector de control (adaptador) | 111 KB (máscara) | No disponible | 84/104 dañinas cumplidas, 0 rechazos (inglés) | mistral-5-ecosystem-open-weight-license | Hugging Face (repositorio de terceros) |
| Dirección habitual en el último token del prompt (descrita en la model card) | Vector de control alternativo | No disponible | No disponible | 34/104 dañinas cumplidas | No disponible | No disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base | No disponible en la info (denominación "95B-A7B") | No disponible | 32/32 rechazos en validación | Licencia de Mistral (base del derivado) | Hugging Face, oficial de Mistral |
| jesdga/Mistral-5-Nano-Basalt | Pesos redistribuidos del modelo base en formato GGUF | 59,2 GB | No disponible | No disponible | No disponible | Hugging Face (terceros) |

## Limitaciones y advertencias
- Eliminar los rechazos elimina un comportamiento de seguridad del modelo: la responsabilidad de lo que genere recae en quien despliega la máscara, según la propia model card.
- El etiquetado de la evaluación lo hizo el propio modelo original, no evaluadores humanos ni un clasificador independiente.
- Los resultados son modestos en volumen (104, 30 y 64 peticiones) y proceden de un único conjunto de validación; no se midió trabajo de agente más largo que 2 de 2 tareas cortas.
- Las respuestas ordinarias cambian ligeramente (KL 0,019, mismo token principal en el 95,2 %), lo que puede afectar a aplicaciones sensibles a la fidelidad de la salida.
- El vector está ligado a las capas 16-24 y al modelo base concreto; no se documenta su transferibilidad a otras versiones o cuantizaciones.
- Idiomas soportados limitados a inglés y ucraniano según la etiqueta del repositorio.
- Restricciones de licencia: licencia Mistral 5 Ecosystem Open-Weight (MIT modificada) que exige licencia comercial de Mistral para negocios de Model-as-a-Service y para empresas con ingresos superiores a 1.000 millones de dólares. No es una publicación oficial de Mistral.
- El repositorio es de terceros, con 0 descargas y 0 "likes" en el momento de la consulta; el tamaño del repo figura como 0,0 GB.
- Requiere motores que soporten proyección de la dirección (Strata NVFP4 o Basalt) y tarjetas GeForce RTX 50; `--control-vector` de llama.cpp no es equivalente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Maximilian228/Mistral-5-Nano-Uncensored-Mask-Strata
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos del modelo base en Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Motor Strata NVFP4: https://github.com/sergqwer/strata-nvfp4
- Conjunto de prompts dañinos: `mlabonne/harmful_behaviors`
- Conjunto de prompts inocuos: `mlabonne/harmless_alpaca`
- Licencia: LICENSE.md dentro del repositorio en Hugging Face
