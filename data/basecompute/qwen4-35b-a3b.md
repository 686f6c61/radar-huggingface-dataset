# basecompute/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y 3.000 millones activos por token. El repositorio analizado, `basecompute/Qwen4-35B-A3B`, no contiene los pesos originales en formato estandar, sino builds cuantizados en el formato propietario `.base` de BaseRT, una libreria de inferencia optimizada para Apple Silicon (Metal). Su proposito es permitir ejecutar el modelo en local en equipos Mac con memoria unificada de 48 GB o mas, algo inviable con los pesos en bf16 originales.

La relevancia de esta publicacion es practica: ofrece dos variantes cuantizadas, Q4mix (expertos en 4 bits, resto de pesos en 8 bits, 35 GB) y Q4 uniforme (33 GB), con la primera disenada para preservar mejor la calidad del modelo original a costa de un tamano ligeramente mayor. El modelo base incorpora una arquitectura de atencion hibrida que combina Gated DeltaNet con atencion completa dispersa periodica, y esta orientado a tareas de razonamiento.

La ficha se centra en lo que declara el autor del repositorio (formato, tamanos, requisitos de hardware y licencia); los detalles de entrenamiento, contexto, benchmarks e idiomas del modelo base no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + atencion completa dispersa periodica) |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4mix (expertos 4-bit, resto 8-bit) y Q4 uniforme (4-bit) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.base` (formato propietario de BaseRT); repo de 136,8 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros con 3B activos por token, lo que reduce el coste computacional por inferencia respecto a un denso del mismo tamano. La innovacion arquitectonica declarada es la atencion hibrida: capas de Gated DeltaNet (un mecanismo de estado lineal recurrente) combinadas con capas de atencion completa dispersa aplicadas periodicamente. Este diseno busca eficiencia en contextos largos manteniendo capacidad de recuperacion exacta en puntos clave de la secuencia.

Los builds de BaseRT no reentrenan el modelo: aplican cuantizacion post-entrenamiento. Q4mix mantiene los expertos enrutados en 4 bits y el resto de pesos (atencion, embeddings, capas densas) en 8 bits, una estrategia que el autor afirma que se mantiene mas cerca del modelo original que una cuantizacion uniforme de 4 bits con un tamano practicamente identico. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el autor describe el modelo base como un modelo de razonamiento ("reasoning model").
- Mezcla de expertos con 3B parametros activos, lo que permite throughput alto en hardware limitado.
- Inferencia local en Apple Silicon mediante Metal a traves de BaseRT.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de pensamiento explicito con etiquetas think.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente de codigo en local en un Mac Studio o MacBook Pro con 64 GB: el modelo puede ejecutarse sin conexion a servicios en la nube, util para entornos con requisitos de privacidad estrictos.
- Prototipado de aplicaciones de razonamiento en estaciones de trabajo Apple: permite evaluar el comportamiento del modelo base antes de desplegarlo en infraestructura GPU, gracias a los builds Q4mix y Q4.
- Procesamiento de documentos confidenciales: al correr en local, los datos no salen del equipo, adecuado para sectores regulados (legal, salud, finanzas).
- Investigacion en cuantizacion: los dos builds permiten comparar el impacto de Q4mix frente a Q4 uniforme sobre la calidad de salida con el mismo modelo base.
- Desarrollo de herramientas para Apple Silicon: sirve como caso de prueba para integraciones con BaseRT y pipelines de inferencia en Metal.
- Educacion y experimentacion: un equipo con 48 GB de memoria unificada puede ejecutar un MoE de 35B, lo que facilita la docencia y la experimentacion sin clústeres GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: 48 GB o mas de memoria unificada en Apple Silicon; 64 GB recomendados por el autor.
- Tamano en disco: 35 GB (Q4mix) o 33 GB (Q4); el repositorio completo ocupa 136,8 GB.
- GPU: exclusivamente Apple Silicon con Metal (serie M). No se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- No cabe en GPUs de consumo con VRAM dedicada de 24 GB (RTX 4090) en estos formatos, ya que requieren memoria unificada de 48 GB o mas.
- Despliegue: unicamente mediante BaseRT (`basert pull` y `basert chat`). No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI con estos pesos `.base`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (BaseRT Q4mix) | 35B | 3B | no disponible | `.base` (BaseRT) | apache-2.0 | Apple Silicon, 48 GB+ |
| Qwen4-35B-A3B (original) | 35B | 3B | no disponible | no disponible | apache-2.0 | pesos originales en Qwen |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con otros modelos.

## Limitaciones y advertencias

- Los pesos estan en formato propietario `.base` y solo funcionan con BaseRT; no son portables a otros motores de inferencia.
- Requiere hardware Apple Silicon con 48 GB o mas de memoria unificada, lo que excluye la mayoria de equipos de consumo y todo el ecosistema NVIDIA.
- La cuantizacion Q4 y Q4mix introduce perdida de calidad respecto al modelo original; el autor no publica metricas de degradacion.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen antes de desplegar.
- Al ser un modelo de razonamiento, puede generar cadenas de pensamiento largas que incrementan la latencia y el consumo de tokens si no se controla la salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/basecompute/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio BaseRT: https://github.com/basecompute/baseRT
- Instalador de BaseRT: https://basecompute.co/install.sh
