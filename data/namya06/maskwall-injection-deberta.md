# namya06/maskwall-injection-deberta

## Resumen

MaskWall-injection-deberta es un clasificador de texto en ingles especializado en la deteccion de prompt injection y ataques de jailbreak. Se trata de un ajuste fino de `microsoft/deberta-v3-small` (arquitectura transformer encoder de DeBERTa v3, 44 millones de parametros) desarrollado por el usuario namya06 como parte del proyecto MaskWall, una herramienta de defensa frente a ataques de inyeccion de instrucciones en aplicaciones basadas en modelos de lenguaje.

El modelo no es el clasificador servido en produccion por la aplicacion MaskWall: ese rol lo ocupa un modelo MiniLM mas pequeno. Este DeBERTa se publica exclusivamente como referencia de benchmark, ya que su tamano (161,2 MB en formato int8) no cabia junto a la aplicacion en el host de despliegue de 512 MB, por lo que solo existen mediciones de latencia en portatil.

Su relevancia es acotada pero concreta: ofrece un punto de comparacion reproducible para quien quiera evaluar el equilibrio entre precision y coste computacional en tareas de deteccion de prompt injection, con resultados de test declarados (F1 0,884, tasa de falsos positivos 0,052) y un conjunto de evaluacion de seguridad (XSTest) como referencia de robustez frente a prompts benignos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa v3, disentangled attention) |
| Parametros totales | 44 millones (heredados de microsoft/deberta-v3-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card no lo especifica; DeBERTa-v3-small soporta hasta 512 tokens) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX int8 (161,2 MB); no se indica disponibilidad de safetensors en la informacion proporcionada |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-small`, un encoder transformer de 44 millones de parametros que emplea attention disentangled y una variante mejorada del preentrenamiento ELECTRA con gradient-disentangled embedding sharing. Sobre esa base se realizo un ajuste fino supervisado para clasificacion binaria de prompts (malicioso frente a benigno) orientado a la deteccion de prompt injection y jailbreak.

El entrenamiento se hizo sobre el primer conjunto de datos limpiado y aumentado del proyecto MaskWall, antes de la ronda de hard negatives. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador, lo esperable es entrenamiento supervisado con ejemplos etiquetados, pero ese dato no se confirma en la informacion disponible. El autor declara que el umbral de decision se ajusto sobre el conjunto de validacion. La innovacion tecnica destacable es la exportacion a ONNX con cuantizacion int8 para reducir el peso del artefacto a 161,2 MB.

## Capacidades

- Clasificacion de texto binaria: distingue prompts benignos de intentos de prompt injection o jailbreak.
- Deteccion de ataques de inyeccion de instrucciones en aplicaciones LLM (system prompt override, role-play malicioso, exfiltracion de instrucciones).
- Evaluacion de robustez frente a prompts benignos mediante el conjunto XSTest (declara 3 de 250 prompts seguros marcados como maliciosos).
- Inferencia en CPU y entornos con recursos limitados gracias al formato ONNX int8.
- Funciona como referencia de benchmark para comparar contra clasificadores mas ligeros (MiniLM).
- No soporta tool calling, function calling, generacion de texto, vision ni razonamiento multi-paso: es exclusivamente un clasificador.
- Cobertura multilingue limitada al ingles; no se declaran capacidades en otros idiomas.

## Casos de uso

- Filtro de entrada en aplicaciones LLM: colocar el clasificador delante del modelo generativo para bloquear prompts que intenten sobrescribir el system prompt o extraer instrucciones internas, usando la salida binaria como puerta de admision.
- Referencia de benchmark en investigacion: comparar el equilibrio precision-coste de DeBERTa-v3-small int8 frente a alternativas mas ligeras como MiniLM en la misma tarea de deteccion de injection, replicando las metricas declaradas (F1 0,884, FPR 0,052).
- Evaluacion de pipelines de seguridad: usar el modelo como linea base en pruebas de regresion de un sistema de moderacion, midiendo cuantos ataques conocidos detecta y cuantos prompts legitimos bloquea.
- Despliegue en entornos con CPU: al ser un modelo ONNX int8 de 161,2 MB, puede ejecutarse en servidores sin GPU o en dispositivos edge donde un modelo mayor no cabe.
- Auditoria de conjuntos de datos: clasificar grandes lotes de prompts historicos para identificar intentos de injection en logs de una aplicacion ya en produccion.
- Educacion y demostraciones: ilustrar en talleres o articulos como se construye y evalua un clasificador de prompt injection con ajuste fino de un encoder pequeno.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| F1 | 0,884 | Test de ronda 1 (umbral ajustado en validacion) |
| Tasa de falsos positivos | 0,052 (37/717) | Test de ronda 1 |
| Prompts seguros marcados como maliciosos | 3/250 | XSTest |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se ofrecen cifras de latencia o throughput mas alla de la mencion a mediciones en portatil, sin valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8; el artefacto ONNX pesa 161,2 MB y el modelo en fp32 rondaria los 176 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) lo ejecuta con holgura, pero el uso previsto es CPU.
- Cabe en cualquier GPU consumer e incluso en CPU de portatil; el autor indica que no cupo junto a la aplicacion en un host de 512 MB, lo que da una idea del margen de memoria disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto), con conversion posible a otros runtimes; no se declaran pesos GGUF ni soporte directo en vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles con valores numericos; solo se menciona que existen mediciones de latencia en portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maskwall-injection-deberta (este) | 44 M | no disponible | ONNX int8 | MIT | Hugging Face |
| namya06/maskwall-injection-minilm | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo servido en MaskWall) |
| microsoft/deberta-v3-small (base) | 44 M | hasta 512 tokens | safetensors | MIT | Hugging Face |

La comparacion principal es con el modelo MiniLM del mismo proyecto, que es el que se sirve en produccion por su menor tamano y latencia; la model card indica que este DeBERTa marca mas prompts benignos como maliciosos y es mas grande y lento. No se dispone de datos de benchmarks de terceros ni de otros clasificadores de prompt injection en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse solo en ingles, su comportamiento con prompts en otros idiomas o con mezclas de idiomas (el autor menciona analisis de Hinglish en las decisiones del proyecto) es incierto.
- Riesgo de falsos positivos: declara una tasa del 0,052 en test y 3 de 250 prompts seguros de XSTest marcados como maliciosos; en produccion esto puede bloquear consultas legitimas.
- Riesgo de falsos negativos: no se detalla la tasa de ataques no detectados; un clasificador de injection nunca es una defensa completa y debe combinarse con otras capas.
- Limitacion de contexto e idioma: solo ingles y sin contexto declarado en la model card; no es adecuado para prompts largos sin verificar el limite real del tokenizador.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; el autor remite a NOTICE.md para las licencias de los datos de entrenamiento, que conviene revisar antes de un uso comercial.
- Caveat de produccion: el modelo no es el servido por la aplicacion MaskWall; se publica como referencia de benchmark y su seleccion final no fue la elegida por tamano y latencia. No debe asumirse que sus metricas se trasladan al modelo MiniLM en produccion.
- Al ser un clasificador y no un modelo generativo, no ofrece explicaciones de sus decisiones; la integracion requiere definir umbrales y gestionar los errores en el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namya06/maskwall-injection-deberta
- Modelo servido en produccion (MiniLM): https://huggingface.co/namya06/maskwall-injection-minilm
- Repositorio del proyecto MaskWall: https://github.com/namyaa6/MaskWall
- Licencias de datos de entrenamiento: https://github.com/namyaa6/MaskWall/blob/main/NOTICE.md
- Decisiones de seleccion de modelo: https://github.com/namyaa6/MaskWall/blob/main/docs/decisions.md
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
