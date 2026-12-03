# Blackfrost-Research/Ergo-DERISKED-MXFP8

## Resumen

Ergo-DERISKED-MXFP8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por Blackfrost-Research como un fine-tune del modelo Amazon-FMR/Ergo-mxfp8. Con 1,139 billones de parametros totales y un repositorio de 1.167 GB en formato safetensors, se trata de un modelo de gran escala orientado a generacion de texto, razonamiento y tareas de seguridad ofensiva y defensiva (red-team y purple-team). La ficha de Hugging Face lo etiqueta explicitamente con terminos como `cybersecurity`, `security-research` y `derisked`, lo que sugiere que el ajuste busca eliminar o mitigar comportamientos indeseados del modelo base en el ambito de seguridad.

El modelo hereda del base Amazon-FMR/Ergo-mxfp8 una arquitectura MoE con pesos en formato MXFP8 (formato de coma flotante de 8 bits con escala por bloque, definido en el estandar OCP MX). La ficha declara una ventana de contexto de 1M tokens (etiqueta `1m-context`) y capacidades de razonamiento (`reasoning`). El nombre `DERISKED` y la etiqueta `dwm` (probablemente "direct weight manipulation" o similar) apuntan a una intervencion directa sobre los pesos ("baked-weights") para eliminar riesgos, en lugar de un ajuste supervisado convencional.

Su relevancia actual radica en dos factores: por un lado, la adopcion creciente de formatos de cuantizacion de 8 bits (MXFP8, FP8) para servir modelos de gran tamano con menor huella de memoria; por otro, la demanda de modelos especializados en ciberseguridad que puedan usarse en entornos controlados de investigacion. El acceso esta restringido (gated) y la licencia es la propia `amazon-ergo`, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun etiqueta `moe`; detalles de capas y expertos no disponibles |
| Parametros totales | 1.139.373.801.216 (1,14 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (segun etiqueta `1m-context`) |
| Tipos de cuantizacion | Pesos nativos en MXFP8; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | `amazon-ergo` (licencia personalizada, acceso gated) |
| Formato de pesos | safetensors (MXFP8) |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE (etiqueta `moe`) derivado de Amazon-FMR/Ergo-mxfp8, con pesos almacenados en MXFP8. MXFP8 es un formato de 8 bits con un exponente compartido por bloque de 32 elementos (E8M0) y mantisa de 8 bits, disenado para reducir el ancho de banda de memoria en inferencia y entrenamiento sin perder rango dinamico. El repositorio ocupa 1.167 GB, coherente con un modelo de 1,14 billones de parametros almacenados a ~8 bits por parametro mas metadatos.

El proceso de ajuste se describe mediante las etiquetas `derisked`, `dwm` y `baked-weights`, que indican una manipulacion directa de pesos para eliminar comportamientos de riesgo, en lugar de un pipeline clasico de RLHF o DPO. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Tampoco se detalla la configuracion de expertos (numero de expertos, top-k de enrutamiento) ni el mecanismo de atencion que permite la ventana de 1M tokens.

## Capacidades

- Generacion de texto conversacional y de tipo `text-generation`, segun el pipeline declarado.
- Razonamiento multi-paso (`reasoning`), orientado a tareas analiticas y de planificacion.
- Contexto largo de hasta 1M tokens, adecuado para analisis de documentos extensos y corpus de codigo.
- Capacidades de ciberseguridad: red-team (generacion de escenarios de ataque, pruebas de penetracion) y purple-team (analisis defensivo y correlacion de hallazgos).
- Investigacion de seguridad (`security-research`): analisis de vulnerabilidades, revision de configuraciones y apoyo a laboratorios.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado explicitamente; el tag `reasoning` sugiere capacidad, pero no hay detalle de integracion con frameworks de agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Analisis de documentos extensos de seguridad: con 1M tokens de contexto, el modelo puede ingerir informes de auditoria, politicas y registros completos en una sola pasada y generar un resumen correlacionado, evitando la perdida de contexto entre fragmentos.
- Red-team asistido: generacion de escenarios de ataque plausibles, payloads de prueba y cadenas de explotacion en entornos de laboratorio aislados, aprovechando el ajuste `derisked` para reducir contenido operativo peligroso fuera de alcance.
- Purple-team y triaje de alertas: correlacion de eventos de multiples fuentes (SIEM, EDR) dentro de la ventana de contexto para priorizar incidentes y proponer contramedidas, con salida en formato estructurado.
- Revision de codigo con foco en seguridad: analisis de repositorios completos en una sola pasada gracias al contexto de 1M tokens, detectando patrones de inyeccion, deserializacion insegura o gestion deficiente de secretos.
- Formacion y simulacros: generacion de ejercicios de mesa (tabletop exercises) y material didactico para equipos de seguridad, con escenarios adaptados al sector y al stack tecnologico del cliente.
- Investigacion academica en seguridad: experimentacion controlada con un modelo de gran escala en formato MXFP8 para estudiar el efecto de la manipulacion directa de pesos sobre comportamientos de riesgo.
- Despliegue en infraestructura con memoria limitada: al usar pesos MXFP8, permite servir un modelo de 1,14 billones de parametros con aproximadamente la mitad de memoria que un equivalente en BF16, lo que facilita su integracion en clusters con GPUs de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos MXFP8 (~8 bits por parametro), el peso del modelo ronda los 1.140 GB, por lo que se necesita un minimo de ~1,2 TB de memoria agregada solo para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: para servir el modelo completo se requieren multiples aceleradores de 80 GB (H100 SXM, A100 80GB) o superiores; un nodo de 8x H100 80GB (640 GB) no es suficiente para los pesos completos y requeriria al menos 2 nodos o GPUs con mayor memoria (H200 141GB, B200).
- Cabe en consumer GPU: no. Ninguna GPU de consumo (RTX 4090 24GB, RTX 5090 32GB) puede alojar los pesos completos; solo seria viable con cuantizaciones agresivas adicionales (no publicadas) o mediante offload a CPU/RAM, con latencia muy alta.
- Opciones de despliegue: transformers (libreria declarada); soporte de vLLM, llama.cpp, Ollama o TGI no confirmado en la informacion disponible. Dado el formato MXFP8, se requiere hardware con soporte nativo (H100/H200/B200) o kernels especificos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-DERISKED-MXFP8 | 1,14 B (MoE) | 1M tokens | `amazon-ergo` (gated) | Hugging Face, acceso restringido |
| Amazon-FMR/Ergo-mxfp8 (base) | no disponible | no disponible | `amazon-ergo` | Hugging Face |
| Alternativas de ~1B parametros MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar rendimiento con modelos de la misma categoria; la comparativa se limita a la relacion con su modelo base.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia `amazon-ergo`: licencia personalizada del modelo base; es imprescindible revisar los terminos antes de cualquier uso comercial, ya que puede imponer restricciones de redistribucion o de uso en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; no hay datos publicados sobre tasas de alucinacion ni sobre el efecto del ajuste `derisked` en este aspecto.
- Sesgos conocidos: no se documentan en la informacion disponible; al no conocerse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, idioma o dominio.
- Limitaciones de idioma: los idiomas soportados no estan declarados; el rendimiento fuera del ingles (si es el idioma principal) es incierto.
- Contexto de 1M tokens: aunque la etiqueta lo declara, no hay documentacion sobre la degradacion del rendimiento en la parte final de la ventana ni sobre el coste de cache KV a esa longitud.
- Uso en ciberseguridad: a pesar del ajuste `derisked`, un modelo orientado a red-team puede generar contenido sensible; debe desplegarse en entornos aislados y con supervision humana.
- Formato MXFP8: requiere hardware y kernels compatibles; el soporte en stacks de inferencia populares (vLLM, TGI) no esta confirmado y puede limitar el despliegue.
- Madurez: creado el 2026-12-02 y con 0 descargas en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/Ergo-DERISKED-MXFP8
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Organizacion Blackfrost-Research: https://huggingface.co/Blackfrost-Research
- Estandar OCP MX (MXFP8): https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
