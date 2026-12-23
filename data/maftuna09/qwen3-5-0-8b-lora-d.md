# Maftuna09/qwen3.5-0.8b-lora-d

## Resumen

Maftuna09/qwen3.5-0.8b-lora-d es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-0.8B para la tarea concreta de *function calling*. Lo desarrolla el usuario Maftuna09 en el contexto de la tercera tarea de un curso del MIPT (Instituto de Fisica y Tecnologia de Moscu), y corresponde a la variante "D" del trabajo, con rango 16, alfa 32 y cuantizacion NF4 activada durante el entrenamiento.

El adaptador se ha entrenado exclusivamente con el split de entrenamiento del curso: 5.000 ejemplos derivados de Salesforce xLAM (CC BY 4.0) mas 1.250 negativos derivados de ese mismo conjunto. En el conjunto de desarrollo de 300 peticiones del curso alcanza un 79,33 % de coincidencia exacta, resultado medido en el paso 293, que fue el seleccionado. No se dispone de etiquetas de test, por lo que no hay evaluacion ciega.

Su relevancia es acotada: se trata de un artefacto educativo de 0,0 GB de tamano de repositorio, sin descargas registradas, con licencia no especificada y solo en ingles. Resulta util como ejemplo reproducible de ajuste fino con LoRA sobre un modelo pequeno para llamadas a funciones, pero no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador; el modelo base tiene ~0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio PEFT) |

Configuracion del adaptador: rango (rank) 16, alfa 32, revision base `2fc06364715b967f1860aea9cf38778875588b17`, paso seleccionado 293.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alfa 32 que se aplica sobre el modelo base Qwen/Qwen3.5-0.8B. La libreria declarada es `peft` y los pesos se almacenan en formato safetensors. Durante el entrenamiento se empleo cuantizacion NF4 ("NF4 True" en la model card), lo que apunta a un esquema de ajuste con pesos base cuantizados a 4 bits y adaptadores entrenables en mayor precision.

Los datos de entrenamiento proceden unicamente del split de train del curso: 5.000 ejemplos derivados de Salesforce/xlam-function-calling-60k (CC BY 4.0) y 1.250 ejemplos negativos tambien derivados del conjunto de entrenamiento. El conjunto de desarrollo (300 peticiones) se uso para seleccionar el modelo, motivo por el cual el 79,33 % de coincidencia exacta reportado no debe interpretarse como rendimiento en test. No se documenta uso de RLHF, DPO ni ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de llamadas a funciones en formato JSON/estructurado a partir de peticiones en lenguaje natural.
- Capacidad de emitir respuestas sin llamada ("negativos"), aprendida mediante los 1.250 ejemplos negativos incluidos en el entrenamiento.
- Integracion con `predict.py`, script de inferencia incluido en el repositorio acompanante; requiere mantener `inference.json` junto al adaptador.
- Solo ingles: el campo `language` declara `en` y no hay evidencia de soporte multilingue.
- No se documentan capacidades de razonamiento multi-paso autonomo, tool calling anidado, vision, audio ni modo "thinking".
- No hay datos sobre gestion de conversaciones multi-turno con contexto largo.

## Casos de uso

- Prototipado academico de agentes: servir como ejemplo reproducible de ajuste LoRA para function calling sobre un modelo de 0,8B en un entorno de curso o laboratorio.
- Extraccion de argumentos estructurados: dada una peticion concreta en ingles (por ejemplo "envia un correo a X con asunto Y"), generar la llamada con los parametros correctos para integrarla en un pipeline de pruebas.
- Evaluacion comparativa de metodos de adaptacion: usar la variante D (rango 16, alfa 32, NF4) como punto de referencia frente a otras variantes del mismo trabajo.
- Deteccion de peticiones que no requieren herramienta: los ejemplos negativos permiten filtrar entradas que no deberian disparar una llamada, util como primera etapa de un enrutador de intenciones.
- Ensenanza de tecnicas PEFT: material practico para ilustrar cuantizacion NF4, seleccion por paso y evaluacion por coincidencia exacta.
- Banco de pruebas interno: validar scripts de inferencia (`predict.py`, `inputs.jsonl`, `answers.jsonl`) antes de aplicarlos a adaptadores de mayor tamano.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Dev del curso (300 peticiones) | Coincidencia exacta | 79,33 % (paso 293) |
| Test | No disponible | No habia etiquetas de test |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, BFCL u otros) en la informacion disponible.

## Requisitos de hardware

- Modelo base de ~0,8B parametros, por lo que el adaptador en si es minimo (tamano de repositorio 0,0 GB).
- VRAM estimada: no disponible de forma explicita; para un modelo de ~0,8B en fp16 se situa en torno a 2 GB de pesos, y en cuantizacion de 4 bits aproximadamente 0,5-1 GB, pero estos valores son estimaciones generales y no datos publicados del repositorio.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU consumer moderna (por ejemplo RTX 3060, 4060, 4090) deberia acomodar el modelo base; no hay datos de mediciones.
- Opciones de despliegue: la model card solo documenta la ejecucion mediante `predict.py` con `--adapter`, `--input` y `--output`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Maftuna09/qwen3.5-0.8b-lora-d | Adaptador sobre 0,8B | No disponible | No disponible | LoRA para function calling (ingles) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible en esta ficha | No disponible en esta ficha | Modelo generativo generalista |
| Salesforce/xlam-function-calling-60k | Conjunto de datos | No aplica | CC BY 4.0 | Dataset de referencia para function calling |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas equivalentes: el unico valor publicado (79,33 % en dev) no tiene contrapartida medido bajo la misma evaluacion en otros modelos.

## Limitaciones y advertencias

- El resultado de 79,33 % corresponde al conjunto de desarrollo usado para seleccionar el modelo, por lo que esta sesgado al alza; no existe evaluacion en test.
- La propia model card advierte de que el modelo puede omitir llamadas o generar argumentos incorrectos: hay que validar las salidas antes de usarlas.
- Dependencia estricta de `inference.json`, que debe mantenerse junto al adaptador; sin el, el script de inferencia puede no funcionar.
- Solo ingles declarado; se desconoce el comportamiento con entradas en castellano u otros idiomas.
- Licencia no disponible: no es posible determinar las condiciones de uso comercial del adaptador (el modelo base y el dataset tienen condiciones propias que deben revisarse).
- Sin contexto declarado ni pruebas de multi-turno: el uso en conversaciones largas o agentes con estado no esta avalado por ningun dato.
- Cero descargas y creado el mismo dia de la ficha: artefacto reciente y sin validacion externa por parte de la comunidad.
- Sesgos no evaluados: no hay informacion sobre sesgos de genero, etnicos o de otro tipo.

## Enlaces

- Hugging Face: https://huggingface.co/Maftuna09/qwen3.5-0.8b-lora-d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Repositorio acompanante: no disponible (la model card lo menciona sin enlace)
