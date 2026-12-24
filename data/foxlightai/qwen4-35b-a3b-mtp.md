# FoxlightAI/qwen4-35b-a3b-mtp

## Resumen

FoxlightAI/qwen4-35b-a3b-mtp es un sidecar de decodificacion especulativa basado en prediccion multi-token (MTP) derivado del modelo Qwen/Qwen4-35B-A3B. Lo publica FoxlightAI (Foxlight Foundation) bajo licencia Apache 2.0 y no es un modelo autonomo: contiene unicamente las cabezas MTP que el motor Skulk carga junto al modelo objetivo para acelerar la generacion mediante decodificacion especulativa.

El artefacto se distribuye en precision completa (bf16, sin cuantizar) porque la precision del drafter determina la tasa de aceptacion de los tokens propuestos. Al ser un sidecar unico por modelo base, sirve para cualquier cuantizacion del objetivo Qwen4-35B-A3B, lo que simplifica el despliegue en pipelines que combinan distintas cuantizaciones del mismo modelo.

Su relevancia es operativa: permite reducir la latencia de inferencia de un modelo MoE de 35B parametros totales sin modificar los pesos del modelo principal, extrayendo las cabezas MTP del checkpoint original en la revision 849378c8db0d4537b7c6731738147378729d8920.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas MTP (multi-token prediction) para decodificacion especulativa; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | No disponible (el repo ocupa 3.4 GB en bf16; corresponde a las cabezas MTP, no al modelo completo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 sin cuantizar (unico formato publicado); sirve para todas las cuantizaciones del modelo objetivo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero mtp.safetensors) |

## Arquitectura y entrenamiento

El artefacto no es un transformer completo, sino un conjunto de cabezas de prediccion multi-token extraidas del checkpoint Qwen/Qwen4-35B-A3B mediante la herramienta skulk-weights-publisher 0.1.0. En decodificacion especulativa MTP, estas cabezas proponen varios tokens futuros por paso; el modelo objetivo los verifica en paralelo y acepta el prefijo correcto, reduciendo el numero de pasos de decodificacion.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) especificas de este sidecar; hereda las caracteristicas del modelo base Qwen4-35B-A3B, cuya model card no se incluye en la informacion disponible. La innovacion tecnica destacable es el propio mecanismo MTP: las cabezas se mantienen en bf16 porque la precision del drafter condiciona la tasa de aceptacion, y se separan del modelo objetivo para reutilizarlas con cualquier cuantizacion de este.

## Capacidades

- Decodificacion especulativa multi-token para el modelo objetivo Qwen/Qwen4-35B-A3B mediante el motor Skulk.
- Aceleracion de la generacion al proponer varios tokens por paso y verificarlos en paralelo con el modelo objetivo.
- Compatibilidad con cualquier cuantizacion del modelo objetivo (un sidecar por modelo base).
- Carga automatica desde el catalogo de Skulk Weights Publisher mediante el descargador de shards de Skulk.
- No es un modelo generativo autonomo: no produce texto por si mismo ni soporta tool calling, agentes, vision o razonamiento de forma independiente.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo).

## Casos de uso

- Servicio de inferencia de baja latencia con Qwen4-35B-A3B: cargar el sidecar junto al modelo objetivo en Skulk para reducir el numero de pasos de decodificacion en cargas interactivas (chat, autocompletado), manteniendo la distribucion de salida del modelo verificado.
- Despliegue multi-cuantizacion: usar el mismo sidecar con versiones bf16, int8 o int4 del modelo objetivo, evitando mantener un drafter distinto por cada formato.
- Generacion de codigo en produccion: acelerar la salida token a token en asistentes de programacion donde la latencia por token es critica, sin alterar los pesos del modelo principal.
- Pipelines de evaluacion y benchmarks: reducir el tiempo de generacion en pruebas masivas de calidad del modelo objetivo, ya que la verificacion garantiza que los tokens aceptados coinciden con los del modelo base.
- Inferencia en servidores con GPU limitada: al disminuir el numero de pasos de decodificacion, se mejora el throughput efectivo del modelo objetivo en hardware con margen ajustado de VRAM.
- Integracion en el ecosistema Skulk: descarga y carga automaticas desde el catalogo de Skulk Weights Publisher como parte del flujo estandar de despliegue del modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se proporcionan tasas de aceptacion de los tokens propuestos ni cifras de speedup del sidecar.

## Requisitos de hardware

- VRAM adicional para el sidecar: aproximadamente 3.4 GB en bf16 (tamano del repo), que se suman a la VRAM del modelo objetivo Qwen4-35B-A3B.
- GPU recomendadas: no disponibles para el sidecar en concreto; dependen del modelo objetivo. Para un MoE de 35B parametros totales en bf16 se requiere hardware de centro de datos (A100, H100) o cuantizaciones del objetivo en GPUs consumer de gama alta.
- GPU consumer: el sidecar por si solo cabe en cualquier GPU con mas de 4 GB libres, pero el conjunto sidecar mas modelo objetivo depende de la cuantizacion elegida para el objetivo.
- Opciones de despliegue: motor Skulk (unico soportado segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles; el beneficio esperado es la reduccion de pasos de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoxlightAI/qwen4-35b-a3b-mtp | Sidecar MTP (drafter) | No disponible (repo de 3.4 GB en bf16) | No disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales / A3B activos (segun nombre) | No disponible | Apache 2.0 (heredada) | Hugging Face |
| Otros sidecars MTP de FoxlightAI | Sidecar MTP | No disponible | No disponible | Apache 2.0 | Catalogo de Skulk Weights Publisher |

No se dispone de datos de rendimiento comparado con otros drafters o metodos de decodificacion especulativa (por ejemplo, drafters independientes o EAGLE) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: cargarlo sin el modelo objetivo Qwen/Qwen4-35B-A3B en Skulk no produce generacion de texto.
- Solo es compatible con el modelo objetivo y la revision indicados (Qwen/Qwen4-35B-A3B, revision 849378c8db0d4537b7c6731738147378729d8920); otras revisiones o modelos pueden invalidar las cabezas.
- Dependencia de un motor concreto (Skulk): no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache 2.0 heredada del modelo base; el uso comercial esta permitido, pero conviene revisar la model card de Qwen/Qwen4-35B-A3B para los terminos completos.
- No se publican tasas de aceptacion ni speedup, por lo que el beneficio real en produccion debe medirse en el despliegue concreto.
- Sesgos, riesgo de alucinacion y limitaciones de idioma no son atribuibles al sidecar en si, sino al modelo objetivo; no hay informacion especifica disponible.
- Repositorio sin descargas ni likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/FoxlightAI/qwen4-35b-a3b-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Skulk: https://github.com/Foxlight-Foundation/Skulk
