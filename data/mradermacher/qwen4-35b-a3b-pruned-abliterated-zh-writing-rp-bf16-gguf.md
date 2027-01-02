# mradermacher/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16. Se trata de una variante modificada de la familia Qwen4, con un total de 43.987.044.224 parámetros en los pesos (aproximadamente 44.000 millones), etiquetada en el nombre como 35B-A3B, lo que indica una arquitectura de mezcla de expertos (MoE) con unos 35.000 millones de parámetros totales y unos 3.000 millones activos por token.

El modelo base apunta a un caso de uso muy específico: escritura en chino (ZH) y role-playing (RP), según indican los sufijos "ZH-Writing-RP" del identificador. Los sufijos "Pruned-Abliterated" sugieren que la variante ha sido podada y ha recibido una ablación de componentes o capacidades, práctica habitual en modelos de role-play para eliminar comportamientos de rechazo o alineamiento restrictivo.

La relevancia de esta publicación es doble: por un lado, ofrece versiones cuantizadas listas para consumir en entornos con memoria limitada (desde Q2_K hasta Q8_0, además de x-f16), y por otro documenta un ejercicio de re-cuantización sobre un modelo derivado comunitario. El repositorio es de creación reciente (2 de enero de 2027) con 0 descargas y 1 like en el momento de la consulta, por lo que la adopción y validación son todavía nulas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere mezcla de expertos, MoE, 35B-A3B) |
| Parametros totales | 43.987.044.224 en pesos (según metadatos del Hub); el nombre indica ~35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3.000 millones activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponibles (el nombre indica escritura en chino, ZH) |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivos estáticos; el modelo base se distribuye en BF16) |

## Arquitectura y entrenamiento

No hay información detallada en los metadatos disponibles sobre la arquitectura interna del modelo base. El identificador "Qwen4-35B-A3B" sugiere una arquitectura de mezcla de expertos de la familia Qwen, con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque esto es una inferencia a partir del nombre y no un dato confirmado en la información consultada. Los metadatos del Hub indican 43.987.044.224 parámetros en los tensores de pesos, cifra que no coincide exactamente con los 35B implícitos en el nombre, posiblemente por los tensores adicionales de la variante modificada.

El modelo es una re-derivación comunitaria: el autor FangZhangTNS ha publicado el BF16 base y mradermacher ha generado las cuantizaciones estáticas en GGUF mediante su pipeline habitual (se observan metadatos como `quantize_version: 2`, `convert_type: hf` y `output_tensor_quantised: 1`). Los sufijos "Pruned-Abliterated" indican que el modelo ha sido podado y modificado mediante ablación, técnica empleada frecuentemente en modelos de role-play para eliminar direcciones de activación asociadas a rechazo. No se dispone de información sobre dataset de entrenamiento, número de tokens, procesos de RLHF o DPO, ni innovaciones técnicas del modelo base.

## Capacidades

- Generación de texto conversacional en modo chat (el repositorio incluye la etiqueta `conversational` y `endpoints_compatible`).
- Escritura en chino: el sufijo ZH del identificador apunta a especialización o ajuste para generación de texto en chino.
- Role-play (RP): el sufijo RP indica ajuste para conversación de personajes y juego de rol conversacional.
- Compatibilidad con endpoints de inferencia (la etiqueta `endpoints_compatible` sugiere uso con la API de Hugging Face y motores OpenAI-compatible).
- Disponibilidad en múltiples niveles de cuantización GGUF, apta para ejecución local con llama.cpp, Ollama y motores equivalentes.
- No se dispone de evidencia de soporte de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Role-play conversacional en chino: el modelo está explícitamente ajustado para RP (sufijo RP) y escritura en chino (sufijo ZH), por lo que encaja en aplicaciones de chatbots de personajes, juegos de texto y narrativa interactiva en ese idioma.
- Escritura creativa asistida en chino: generación de relatos, guiones o continuaciones narrativas donde la pérdida de filtros de seguridad (abliterated) permite tramas sin restricciones temáticas, si bien conviene verificar calidad y coherencia con pruebas propias.
- Despliegue local en estaciones de trabajo: al ofrecer cuantizaciones desde Q2_K hasta Q8_0 y x-f16, permite elegir un equilibrio entre calidad y uso de memoria en GPUs de consumo, mediante llama.cpp u Ollama.
- Integración en pipelines OpenAI-compatible: con `endpoints_compatible` y formato GGUF, puede servirse mediante motores tipo llama.cpp server o vLLM (con soporte GGUF) para consumir chat completions desde aplicaciones existentes.
- Evaluación de técnicas de ablación y poda: el repositorio sirve como artefacto para investigadores que quieran comparar el comportamiento de una variante podada y abliterada frente al modelo Qwen original, verificando degradaciones en razonamiento, código o coherencia.
- Prototipado de asistentes narrativos multijugador: en aplicaciones de ficción interactiva con varios personajes, la variante ablacionada evita rechazos que interrumpan la trama, siempre que se documente el riesgo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (43.987.044.224 parámetros; cálculo orientativo, no verificado en la información disponible):
  - Q2_K: aproximadamente 16-18 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 20-24 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: aproximadamente 25-28 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 31-35 GB.
  - Q6_K: aproximadamente 36-40 GB.
  - Q8_0: aproximadamente 47-50 GB.
  - x-f16: aproximadamente 88 GB.
- Al ser una MoE con alrededor de 3.000 millones de parámetros activos, un cálculo realista de la memoria necesaria para el runtime de llama.cpp podría requerir margen adicional sobre las cifras anteriores; conviene medir en el hardware objetivo.
- GPUs recomendadas: para Q4_K_M o superiores, tarjetas de 24 GB o más (RTX 4090, A6000) o varias GPU; para Q2_K/Q3_K, tarjetas de 16-24 GB (RTX 4080, 3090). Para Q8_0 y x-f16, configuraciones de 48-96 GB (A100 80GB, H100, Mac Studio ultrarueda).
- Cabe en GPU de consumo (RTX 4090 de 24 GB) con cuantizaciones agresivas (Q2_K, IQ4_XS, Q3_K_S), a costa de degradación de calidad.
- Opciones de despliegue: llama.cpp (incluido llama.cpp server), Ollama (mediante Modelfile), motores compatibles con GGUF; no se dispone de confirmación de soporte en vLLM o TGI para esta arquitectura concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16 (base) | ~44.000 M en pesos (nombre: 35B-A3B) | no disponible | no disponible | no disponible | Hugging Face (BF16) |
| mradermacher/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16-GGUF (esta ficha) | ~44.000 M en pesos | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| Modelos Qwen de la familia base comparables | no disponible en la información consultada | no disponible | no disponible | no disponible | no disponible |

Los datos disponibles no permiten construir una comparativa cuantitativa con alternativas fiables; se recomienda evaluar el modelo frente al Qwen base de referencia únicamente con mediciones propias.

## Limitaciones y advertencias

- Ausencia total de benchmarks y documentación técnica: la model card es mínima y no detalla arquitectura, dataset ni evaluaciones.
- Licencia no disponible: no puede confirmarse el uso comercial ni las obligaciones de atribución; debe verificarse la licencia del modelo base (FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16) antes de cualquier despliegue.
- El sufijo "Abliterated" indica que se han eliminado mecanismos de rechazo y alineamiento de seguridad: alto riesgo de respuestas inapropiadas, dañinas o no conformes en producción; requiere moderación externa.
- El sufijo "Pruned" indica reducción de componentes respecto al modelo original: pueden existir degradaciones en razonamiento, código, matemáticas y coherencia de contexto no documentadas.
- Sesgos conocidos: no disponibles, pero un modelo ajustado para escritura en chino y role-play puede presentar sesgos culturales y estilísticos hacia ese dominio.
- Riesgo de alucinación: no evaluado; los modelos de role-play tienden a priorizar la coherencia narrativa sobre la precisión factual.
- Longitud de contexto desconocida: no puede garantizarse el manejo de ventanas largas; las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar la atención en contextos extensos.
- Cuantizaciones muy bajas (Q2_K, IQ4_XS) reducen la calidad de forma notable; en producción conviene Q4_K_M o superior.
- Repositorio recién creado con 0 descargas: no hay evidencia comunitaria de calidad ni de estabilidad.
- No se dispone de información sobre idiomas soportados más allá de la referencia al chino en el nombre.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16-GGUF
- Modelo base BF16: https://huggingface.co/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-BF16
- Perfil del autor: https://huggingface.co/mradermacher
