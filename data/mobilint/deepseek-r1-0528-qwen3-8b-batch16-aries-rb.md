# mobilint/DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb

## Resumen

Este repositorio contiene una compilacion del modelo DeepSeek-R1-0528-Qwen3-8B realizada por Mobilint, optimizada para ejecutarse sobre la NPU (unidad de procesamiento neuronal) de su propia plataforma de aceleracion hardware. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el modelo base, desarrollado por DeepSeek a partir de Qwen3-8B y afinado con el pipeline de razonamiento de la familia R1, se ha empaquetado y compilado para funcionar dentro del stack de Mobilint, con un perfil de ejecucion etiquetado como "Batch16" y "aries-rb" (probablemente el nombre en clave del acelerador o del runtime).

La relevancia de esta ficha es acotada: el interesado en el modelo en si debe consultar la model card original de `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`. Este repositorio solo aporta valor si se dispone de hardware Mobilint y del entorno de ejecucion correspondiente. El tag `custom_code` y la dependencia de `transformers` indican que la carga requiere codigo especifico del fabricante, no un pipeline estandar.

El dato de parametros reportado en safetensors (622.329.856) no coincide con los aproximadamente 8.000 millones que sugiere el nombre del modelo base; esta discrepancia es habitual en artefactos compilados o cuantizados de forma agresiva, donde solo se publican los tensores efectivamente empaquetados. Se indica como "no disponible" cualquier especificacion que no aparezca en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); artefacto compilado para NPU Mobilint |
| Parametros totales | 622.329.856 segun safetensors del repo (el modelo base se denomina 8B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se marca como `quantized` respecto al base, sin detallar el esquema) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con `custom_code` (requiere el stack de Mobilint) |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` es un transformer decoder-only derivado de Qwen3-8B, ajustado por DeepSeek con tecnicas de razonamiento (generacion de cadenas de pensamiento, etiquetas think, y presumiblemente RL sobre respuestas verificables) para acercar el comportamiento de la familia R1 a un tamano de 8.000 millones de parametros. La model card de este repositorio no aporta detalles sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

Lo que si describe el autor es el proceso de empaquetado: compilacion y optimizacion para la NPU de Mobilint, con un perfil `Batch16` que sugiere procesamiento por lotes de 16 secuencias y un identificador `aries-rb` asociado al runtime o generacion de hardware. No hay informacion sobre si se aplico decodificacion especulativa, atencion lineal u otras optimizaciones mas alla de las propias del compilador del fabricante.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada del modelo base.
- Razonamiento multi-paso con cadenas de pensamiento (etiquetas think), segun el linaje DeepSeek-R1.
- Generacion de codigo y resolucion de problemas matematicos, capacidades propias del base Qwen3-8B afinado.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este artefacto.
- Capacidades de agente: no confirmadas en la informacion disponible.
- Multilingue: no disponible (los idiomas no se listan en el repo).
- Capacidades especiales (vision, audio, thinking mode explicito): solo el modo de razonamiento heredado del base; vision y audio no disponibles.

## Casos de uso

- Despliegue en appliances con NPU Mobilint: el caso de uso principal y practicamente unico documentado; el modelo esta pensado para ejecutarse dentro del stack del fabricante, no en GPU generica.
- Inferencia por lotes en edge: el perfil `Batch16` apunta a escenarios de throughput agregado (procesamiento de colas de peticiones) sobre el acelerador, adecuado para servicios internos de generacion de texto.
- Razonamiento asistido en entornos aislados: al ser un artefacto autocontenido con licencia MIT, puede integrarse en despliegues on-premise donde no se quiera depender de APIs externas.
- Prototipado de pipelines de razonamiento: util para evaluar el comportamiento de la familia R1 en un tamano de 8B antes de escalar a variantes mayores.
- Generacion de codigo en herramientas internas: el base Qwen3-8B tiene buen desempeno en codigo; este artefacto permitiria integrarlo en asistentes de desarrollo alojados en hardware Mobilint.
- Educacion e investigacion sobre compilacion de modelos: sirve como ejemplo de como un modelo open weights se transforma en un binario optimizado para un acelerador concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto esta compilado para NPU Mobilint, no para GPU.
- GPU recomendadas: no disponible; no se documenta ejecucion en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el diseno excluye el uso fuera del stack Mobilint.
- Opciones de despliegue: exclusivamente el runtime de Mobilint (tag `mobilint`, `aries-rb`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el perfil `Batch16` sugiere optimizacion para lotes, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb | 622 M (safetensors) / base 8B | no disponible | MIT | Solo NPU Mobilint |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (base) | ~8 B | no disponible | MIT | GPU/CPU via transformers, vLLM, llama.cpp |
| Qwen3-8B (original) | ~8 B | no disponible | Apache 2.0 (segun el modelo original) | Amplia |
| DeepSeek-R1-Distill-Qwen-7B | ~7 B | no disponible | MIT | Amplia |

La comparativa relevante es con el propio modelo base: este artefacto no anade capacidades, solo cambia el target de ejecucion. Frente a las alternativas, la diferencia practica es la portabilidad: el base y sus derivados corren en hardware estandar, mientras que este repo queda atado al stack Mobilint.

## Limitaciones y advertencias

- Portabilidad nula: requiere `custom_code` y el runtime de Mobilint; no se puede cargar con un pipeline estandar de `transformers` sin ese entorno.
- Discrepancia de parametros: el safetensors reporta 622 M frente a los ~8 B del nombre del modelo base; conviene verificar el contenido real antes de asumir capacidades.
- Sesgos y alucinaciones: no documentados en este repo; se heredan los del modelo base DeepSeek-R1-0528-Qwen3-8B, incluidos sesgos de sus datos de entrenamiento y riesgo de alucinacion en tareas factuales.
- Idiomas: no confirmados; no se puede garantizar soporte multilingue sin consultar el modelo base.
- Contexto: no disponible; no se puede planificar un caso de uso con contexto largo sin verificar la ventana real del artefacto compilado.
- Licencia MIT: permite uso comercial, pero la dependencia del hardware y runtime del fabricante puede imponer terminos adicionales no cubiertos por la licencia del modelo.
- Produccion: sin benchmarks ni cifras de latencia publicadas, no es posible evaluar el rendimiento real sin probarlo en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/DeepSeek-R1-0528-Qwen3-8B-Batch16-aries-rb
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Web de Mobilint: https://mobilint.com
- Organizacion Mobilint en GitHub: https://github.com/mobilint
- Qwen3-8B (origen arquitectonico): https://huggingface.co/Qwen/Qwen3-8B
