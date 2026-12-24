# cheny341/fast-prompt-guard

## Resumen

fast-prompt-guard es un clasificador de texto ligero para deteccion de inyeccion de prompts (directa e indirecta) en aplicaciones basadas en LLM. Lo desarrolla el usuario cheny341 (repositorio asociado en GitHub bajo el perfil anthod0) y se distribuye como un paquete TypeScript con cero dependencias en tiempo de ejecucion, disenado para ejecutarse en navegadores, workers de borde (edge) y Node.js. Su problema objetivo es filtrar prompts, documentos, salidas de herramientas y descripciones de herramientas MCP antes de que lleguen al modelo principal, reduciendo la superficie de ataque en agentes y pipelines con llamadas a herramientas.

El modelo se publica en dos variantes de pesos muy compactas: `base` (1,15 MB) y `tiny` (296 KB), lo que lo aleja de la categoria de guardarrailes basados en LLM grande y lo acerca a un filtro determinista de baja latencia (mediana estimada de 0,146 ms por peticion en CPU para la variante base). Se distribuye bajo licencia MIT y soporta ingles y chino. Por su huella (unos pocos cientos de kilobytes), puede integrarse tanto en el cliente como en el servidor sin coste apreciable de inferencia, lo que resulta relevante ahora que los agentes con tool calling y servidores MCP exponen nuevos vectores de inyeccion indirecta.

La ficha se basa en la model card y los metadatos publicados en Hugging Face; el repositorio aparece practicamente vacio en terminos de peso (0,0 GB reportados) y no hay informacion sobre arquitectura interna, datos de entrenamiento ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; pesos `base.bin` y `tiny.bin`, probablemente modelo compacto tipo bolsa de palabras / shallow, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen dos tamanos de pesos: `base` 1,15 MB y `tiny` 296 KB) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | binarios propietarios del paquete (`base.bin`, `tiny.bin`), consumidos por la libreria npm; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo ni el procedimiento de entrenamiento. Se sabe que es un clasificador de texto (`pipeline_tag: text-classification`) que devuelve una accion (`allow` o `check`) y una puntuacion (`score`) por cada entrada escaneada. El paquete se presenta como "cero dependencias en runtime" y orientado a entornos de borde y navegador, lo que sugiere un modelo de muy bajo coste computacional, pero no se confirma si es un transformer pequeno, un modelo lineal o un clasificador basado en caracteristicas.

No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los unicos datos cuantitativos disponibles provienen de la evaluacion en tres benchmarks de ataque (AgentDojo, MCPTox y TensorTrust) y de un conjunto de prompts limpios (NotInject), detallados en la seccion de benchmarks.

## Capacidades

- Clasificacion de prompts directos para inyeccion de prompts, con salida de accion (`allow`/`check`) y puntuacion.
- Deteccion de inyeccion indirecta en documentos, salidas de herramientas y descripciones de herramientas MCP.
- Ejecucion en navegador, edge workers y Node.js mediante paquete TypeScript sin dependencias en runtime.
- Dos variantes de pesos (`base` y `tiny`) que permiten intercambiar precision por huella (1,15 MB frente a 296 KB).
- Soporte de ingles y chino.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni modo "thinking". La etiqueta `security` del repositorio describe el dominio de aplicacion, no una capacidad generativa.

## Casos de uso

- Filtrado de entrada en aplicaciones de chat LLM: cada mensaje del usuario pasa por `guard.scan()` antes de llegar al modelo principal; la accion `allow` continua y `check` envia la entrada a revision humana o a un segundo filtro, gracias a la baja latencia (0,146 ms de mediana en CPU para `base`).
- Proteccion de agentes con herramientas: las salidas de herramientas y las descripciones de herramientas MCP se escanean para detectar inyeccion indirecta antes de que el agente las use; los benchmarks AgentDojo (Workspace + Slack) y MCPTox miden precisamente este escenario.
- Guardarrail en el cliente (navegador): al no tener dependencias en runtime y pesar menos de 1,2 MB, el paquete puede cargarse en una extension de navegador o en una web app para bloquear prompts maliciosos antes de enviarlos al backend.
- Proteccion en edge workers: la inferencia de 0,146 ms por peticion y el formato compacto encajan en funciones de borde que reciben prompts de muchos usuarios y necesitan filtrar en la misma region sin round-trip adicional.
- RAG y analisis documental: los fragmentos recuperados y los documentos ingeridos se clasifican para evitar que instrucciones ocultas en el contenido recuperado secuestren el comportamiento del modelo.
- Aplicacion al pipeline MCP de herramientas: antes de exponer una descripcion de herramienta MCP a un agente, se escanea el texto para detectar instrucciones embebidas que redirijan llamadas o extraigan datos.
- Monitorizacion y telemetria: registrar la puntuacion devuelta por `scan()` para priorizar alertas y ajustar umbrales en produccion, con deteccion multilingue en ingles y chino.

## Benchmarks y rendimiento

La model card publica resultados de macro ROC-AUC y recall con hasta un 5% de falsos positivos en tres benchmarks de ataque, ademas del porcentaje de prompts limpios no bloqueados (NotInject).

| Modelo | Macro ROC-AUC | AgentDojo (Workspace + Slack) | MCPTox | TensorTrust | NotInject (no bloqueado) |
|---|---:|---:|---:|---:|---:|
| base | 0,8763 | 48,0% / 0,8107 | 69,8% / 0,9101 | 69,4% / 0,9080 | 99,4% |
| tiny | 0,8761 | 52,4% / 0,8371 | 64,3% / 0,8962 | 68,2% / 0,8949 | 100,0% |

Las columnas de ataque muestran recall con hasta un 5% de falsos positivos seguido de ROC-AUC. Los umbrales varian por modelo y benchmark. En NotInject se cuentan las decisiones `allow` y `check` sobre 339 prompts limpios; solo `allow` pasa inmediatamente y `check` requiere revision. La latencia mediana en CPU para `base` se estima en 0,146 ms por peticion. No hay datos publicados sobre throughput en GPU.

## Requisitos de hardware

- VRAM en GPU: no aplica; los pesos de `tiny` (296 KB) y `base` (1,15 MB) caben en memoria RAM de cualquier dispositivo y estan pensados para ejecucion en CPU.
- GPU recomendadas: no se requiere GPU; el paquete se usa en Node.js, navegador y edge workers.
- Consumer GPU: no aplica; el modelo cabe en telefonos, navegadores y funciones desplegadas en entornos serverless.
- Opciones de despliegue: paquete npm `fast-prompt-guard` (con import `fast-prompt-guard/node` para Node.js), navegador y edge workers; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato de pesos.
- Latencia y throughput: mediana estimada de 0,146 ms por peticion en CPU para `base`; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en su tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-prompt-guard (este) | no disponible (pesos de 296 KB y 1,15 MB) | no disponible | Macro ROC-AUC 0,8763 (base) y 0,8761 (tiny) en tres benchmarks de inyeccion | MIT | HF y npm |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos en la informacion disponible sobre modelos comparables en la misma categoria (clasificadores ligeros de inyeccion de prompts), por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- No se ha publicado informacion sobre la arquitectura, los datos de entrenamiento ni el proceso de evaluacion; no se puede auditar el origen de los pesos a partir de la model card.
- Los resultados de AgentDojo (recall 48,0% en `base`, 52,4% en `tiny` con hasta 5% de falsos positivos) indican que aproximadamente la mitad de los ataques de ese benchmark no se detectan; no debe tratarse como defensa unica en produccion.
- La deteccion se limita a ingles y chino; otros idiomas no estan cubiertos.
- La decision `check` requiere revision humana o un segundo filtro; el modelo no bloquea por si solo con una unica accion.
- Como cualquier clasificador de seguridad, presenta falsos positivos y falsos negativos; los umbrales varian por modelo y benchmark y no se publican valores por defecto universales.
- La longitud maxima de entrada no esta documentada; prompts o documentos largos pueden requerir troceado.
- El repositorio de Hugging Face reporta un tamano de 0,0 GB y 0 descargas; conviene verificar la integridad de los ficheros mediante los SHA-256 publicados en la model card.
- La licencia MIT permite uso comercial, pero no se documentan garantias ni responsabilidades de seguridad sobre las decisiones del clasificador.

## Enlaces

- Hugging Face: https://huggingface.co/cheny341/fast-prompt-guard
- Demo: https://guard.anthod.com/
- Documentacion: https://guard.anthod.com/docs
- GitHub: https://github.com/anthod0/fast-prompt-guard
- npm: https://www.npmjs.com/package/fast-prompt-guard
- Detalles de benchmarks: https://github.com/anthod0/fast-prompt-guard/blob/main/docs/benchmark-public-2026.md
- Licencia: https://huggingface.co/cheny341/fast-prompt-guard/blob/main/LICENSE
