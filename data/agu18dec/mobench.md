# agu18dec/mobench

## Resumen

`agu18dec/mobench` es un adaptador PEFT (LoRA) publicado en Hugging Face por el usuario `agu18dec`, etiquetado como *model organism* de interpretabilidad y construido sobre `allenai/Olmo-3-7B-Instruct` de AI2. No es un modelo entrenado desde cero: es un conjunto de pesos delta que se aplica sobre el checkpoint base de 7.000 millones de parámetros para inducir un comportamiento concreto de estudio, siguiendo la línea de trabajo de model organisms del programa de interpretabilidad de OLMo.

El interés de la ficha es doble. Por un lado, sirve como ejemplo práctico de cómo se distribuye un model organism sobre una familia abierta (OLMo 3) usando el formato PEFT, con licencia Apache 2.0 y pesos en safetensors. Por otro, conviene leerlo con cautela: el repositorio tiene 0 descargas y 0 likes, está restringido (gated), ocupa 91,3 GB y no incluye model card descriptiva, pipeline ni resultados de evaluación, por lo que la mayor parte de sus especificaciones no son verificables a partir de la información disponible.

La relevancia es fundamentalmente metodológica: los model organisms permiten estudiar fenómenos de alineamiento, sesgo o comportamientos latentes en modelos de tamaño medio con pesos reproducibles, algo útil para investigación en seguridad e interpretabilidad. Su uso en producción no está justificado por los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer denso `allenai/Olmo-3-7B-Instruct` (arquitectura exacta del base: no disponible en la informacion proporcionada) |
| Parametros totales | 7B en el modelo base; numero de parametros del adaptador: no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (depende del modelo base; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en` segun los tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `peft`) |

Otros metadatos del repositorio: tamano de 91,3 GB, acceso restringido (gated), creado y actualizado el 25 de diciembre de 2026, region `us`.

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se acopla al modelo base `allenai/Olmo-3-7B-Instruct`, con referencia adicional a `allenai/Olmo-3-7B-Instruct-SFT` en los metadatos de modelo base. OLMo 3 es la tercera generacion de la familia de modelos abiertos de AI2 (Allen Institute for AI), disenada para publicar no solo los pesos sino tambien datos, recetas y checkpoints intermedios; la variante Instruct se obtiene tras fases de instruccion y preferencia sobre el modelo preentrenado.

Los tags `model-organism` e `interpretability` indican que el adaptador se ha entrenado deliberadamente para inducir un comportamiento especifico de estudio, no para mejorar capacidades generales. No se dispone de informacion sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset, el metodo de ajuste (RLHF, DPO, SFT de comportamiento o similar) ni hiperparametros de LoRA (rango, alpha, modulos objetivo). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El tamano del repositorio, 91,3 GB, es desproporcionado para un adaptador LoRA tipico de un modelo de 7B; sugiere que el repositorio puede contener checkpoints adicionales u otros artefactos no descritos en los metadatos.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Instruct.
- Conversacion multi-turno e instrucciones, segun las capacidades del base `Olmo-3-7B-Instruct`.
- Razonamiento y generacion de codigo: presumiblemente heredadas del base, sin evaluacion publicada en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma; el resto de idiomas no esta confirmado.
- Comportamiento especifico inducido: el tag `model-organism` implica un comportamiento deliberado de estudio, pero la naturaleza exacta de ese comportamiento no esta descrita en la informacion proporcionada.
- Vision y audio: no disponibles (modelo de texto).

## Casos de uso

- Investigacion en interpretabilidad: cargar el adaptador sobre OLMo-3-7B-Instruct con `peft` para analizar como un ajuste de bajo rango altera representaciones internas, activaciones o conducta frente a prompts de prueba, y comparar la diferencia contra el checkpoint base sin adaptar.
- Estudios de seguridad y alineamiento: emplear el model organism como control positivo para calibrar detectores de comportamiento no deseado o para validar tecnicas de sondeo (probing) que deben degradarse cuando el modelo es manipulable.
- Reproducibilidad de experimentos de IA abierta: al estar construido sobre una familia con datos y recetas publicas, permite replicar el analisis sobre otra maquina partiendo del mismo base y el mismo adaptador.
- Evaluacion de pipelines de PEFT: usar el repositorio como prueba de integracion para verificar la carga de adaptadores, la mezcla de pesos y el servido con librerias compatibles antes de desplegar adaptadores propios.
- Docencia y formacion: ilustrar en un curso o taller la diferencia entre un checkpoint completo y un adaptador, y como un delta de bajo rango modifica el comportamiento de un modelo de 7B.
- Auditoria de artefactos de Hugging Face: servir como caso de estudio de un repositorio gated con metadatos incompletos, para disenar listas de comprobacion de model cards y politicas de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen datos de MMLU, HumanEval, GSM8K ni de evaluaciones de comportamiento del model organism en los metadatos proporcionados.

## Requisitos de hardware

- Inferencia con el modelo base en FP16/BF16: aproximadamente 14-16 GB de VRAM para pesos, mas cache KV; encaja en GPUs de 24 GB como RTX 4090 o A10G con contexto moderado.
- Inferencia cuantizada en 8 bits: alrededor de 8-10 GB de VRAM, apta para RTX 4080/4090 y GPUs profesionales de 16 GB.
- Inferencia cuantizada en 4 bits: aproximadamente 5-6 GB de VRAM, posible en RTX 3060/4070 de 12 GB y superiores.
- GPU recomendadas para produccion: A100 40/80 GB, H100 o L40S si se necesita contexto largo o mayor throughput.
- El adaptador PEFT anade una sobrecarga pequena sobre el base, pero el repositorio ocupa 91,3 GB en disco, por lo que hay que reservar espacio de almacenamiento considerable al descargarlo.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA, llama.cpp y Ollama si se fusiona el adaptador con el base y se convierte a GGUF, y carga directa con `peft` desde Python.
- Latencia y throughput: no disponibles; dependen del base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `agu18dec/mobench` | 7B base, adaptador no cuantificado | No disponible | Adaptador PEFT sobre OLMo 3 Instruct | Apache 2.0 | Gated en Hugging Face, 0 descargas |
| `allenai/Olmo-3-7B-Instruct` | 7B | No disponible en esta ficha | Modelo completo Instruct | Licencia de la familia OLMo (no verificada aqui) | Publico en Hugging Face |
| `allenai/Olmo-3-7B-Instruct-SFT` | 7B | No disponible en esta ficha | Checkpoint intermedio SFT | Licencia de la familia OLMo (no verificada aqui) | Publico en Hugging Face |
| Otros model organisms sobre modelos abiertos | Variable | Variable | Adaptadores PEFT | Variable | Variable |

La comparativa se limita al linaje OLMo 3 porque no se han proporcionado datos de rendimiento que permitan contrastar el adaptador con modelos de la misma tarea.

## Limitaciones y advertencias

- Al ser un model organism, su comportamiento puede ser deliberadamente anomalo o sesgado; no debe usarse en produccion sin evaluacion propia.
- No hay model card, pipeline ni informacion de evaluacion: cualquier afirmacion sobre capacidades es una inferencia a partir del modelo base.
- El tag de idioma es solo ingles; el comportamiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion heredado del base y potencialmente modificado por el adaptador; no se ha medido.
- Licencia Apache 2.0 en el repositorio, pero conviene revisar la licencia y los terminos de uso del modelo base `allenai/Olmo-3-7B-Instruct` antes de un uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la automatizacion de descargas.
- El tamano de 91,3 GB es inconsistente con un adaptador LoRA de un modelo de 7B; verificar el contenido antes de descargar.
- Sin mantenimiento comunitario aparente (0 descargas, 0 likes, creado y actualizado el mismo dia): no hay senales de soporte ni de reproducibilidad comunitaria.
- No se documenta la arquitectura interna de OLMo 3 en la informacion disponible; quien necesite detalles tecnicos del base debe consultar la ficha de AI2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agu18dec/mobench
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Checkpoint base SFT: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
