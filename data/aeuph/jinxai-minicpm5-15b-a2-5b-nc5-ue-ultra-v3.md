# AEUPH/jinxai-minicpm5-15b-a2.5b-nc5-ue-ultra-v3

## Resumen

JINXAI MiniCPM5-15B-A2.5B (`NC5-UE-Ultra v3`) es una versión cuantizada y comprimida del modelo `openbmb/MiniCPM5-15B-A2.5B`, un transformer de arquitectura Mixture of Experts (MoE) con 15.000 millones de parámetros totales y 2.500 millones de parámetros activos por token. Lo publica el usuario AEUPH en Hugging Face bajo licencia Apache 2.0, y su rasgo diferencial es el método de compresión propietario JINXAI `NC5-UE-Ultra v3`, que reduce el peso de 27,95 GB en FP16 a 10,7 GB (2,61x de compresión), permitiendo que el modelo quepa en una única GPU NVIDIA A16 de 16 GB.

El modelo está pensado para escenarios de despliegue en hardware modesto donde no es viable servir un MoE de 15B en FP16. La model card reporta una fidelidad de pesos (coseno) de 0,996943 frente al modelo original en FP16, superior a la cuantización INT4 RTN (0,988276) y a la versión anterior `NC5-UE-Pro v2` (0,995495). La información pública disponible es muy limitada: no hay datos de entrenamiento, benchmarks, idiomas soportados ni pipeline declarado, por lo que esta ficha se limita a los datos verificables de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (clase `MiniCPM5MoEForCausalLM`, 100 % no-Qwen) |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JINXAI `NC5-UE-Ultra v3`: offset por media de fila (`OffQ 2606.07116`), 2 % de super-aristas FP16 sin recortar, bloque NF4 con grupo 32 (`MicroScopiQ 2411.05282`) y SVD residual de rango 16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 11,5 GB; la model card cita 10,7 GB para los pesos comprimidos) |

## Arquitectura y entrenamiento

El modelo base es `openbmb/MiniCPM5-15B-A2.5B`, un transformer MoE con 15B de parámetros totales y 2,5B activos por token, implementado en la clase `MiniCPM5MoEForCausalLM`. La model card no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo derivado no ha sido reentrenado: es una compresión posterior de los pesos del modelo original.

La innovación técnica de esta versión es el pipeline de compresión JINXAI `NC5-UE-Ultra v3`, aplicado sobre 13.183 matrices 2D de atención y de expertos MoE. Combina cuatro componentes: un offset por media de fila basado en `OffQ 2606.07116`, la preservación del 2 % de valores extremos en FP16 sin recortar (super-aristas), cuantización NF4 en bloques de grupo 32 según `MicroScopiQ 2411.05282`, y una corrección mediante SVD residual de rango 16. El resultado son 10,7 GB de pesos comprimidos frente a 27,95 GB en FP16, con una similitud coseno de 0,996943 respecto a los pesos originales.

## Capacidades

- Generación de texto autoregresiva mediante un transformer MoE de 15B con 2,5B de parámetros activos.
- Razonamiento y generación de código: capacidades heredadas del modelo base `MiniCPM5-15B-A2.5B`, aunque no se documentan resultados concretos en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Despliegue mediante pasarela compatible con la API de chat completions: la model card cita el endpoint `https://mcp.dubwarz.live/v1/chat/completions`.

## Casos de uso

- Inferencia en GPU de gama media con 16 GB de VRAM: el modelo comprimido ocupa 10,7 GB, por lo que puede cargarse completo en una NVIDIA A16 o en tarjetas consumer de 16 GB, algo imposible con los 27,95 GB del modelo en FP16. Es adecuado para laboratorios o equipos con presupuesto de hardware limitado.
- Prototipado de aplicaciones con arquitectura MoE: al mantener 2,5B de parámetros activos por token, el coste de cómputo por inferencia es menor que el de un modelo denso de 15B, lo que permite iterar más rápido en desarrollo.
- Evaluación de técnicas de compresión: el modelo sirve como caso de estudio reproducible de cuantización NF4 con corrección SVD residual y preservación de valores extremos, con métricas de fidelidad coseno publicadas.
- Despliegue en entornos con restricciones de memoria: al ser un único archivo de pesos de 10,7 GB, encaja en contenedores o instancias cloud con límites de VRAM de 16 GB, como la propia NVIDIA A16 usada por el autor.
- Integración vía API compatible con OpenAI: la pasarela citada en la model card permite consumir el modelo desde clientes estándar de chat completions sin gestionar la infraestructura.
- Experimentación académica con licencia permisiva: Apache 2.0 permite usar, modificar y redistribuir el modelo en investigación y en productos comerciales, siempre que se cumplan las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento reportada es la fidelidad de pesos frente al modelo original en FP16:

| Metodo | Fidelidad coseno vs FP16 |
|---|---|
| INT4 RTN | 0,988276 |
| JINXAI `NC5-UE-Pro v2` | 0,995495 |
| JINXAI `NC5-UE-Ultra v3` | 0,996943 |

## Requisitos de hardware

- VRAM estimada para inferencia: 10,7 GB de pesos comprimidos; con overhead de contexto y activaciones, el autor indica que cabe en una NVIDIA A16 de 15,3 GB útiles.
- GPU recomendadas: NVIDIA A16 (16 GB), usada por el autor para la compresión; cualquier GPU con 16 GB o más de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB de VRAM o más (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090). No cabe en tarjetas de 8 o 12 GB.
- Opciones de despliegue: la model card solo menciona una pasarela compatible con la API de chat completions (`https://mcp.dubwarz.live/v1/chat/completions`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no está especificado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JINXAI MiniCPM5-15B-A2.5B `NC5-UE-Ultra v3` | 15B totales / 2,5B activos | no disponible | Apache 2.0 | Hugging Face (AEUPH), 0 descargas |
| `openbmb/MiniCPM5-15B-A2.5B` (modelo base) | 15B totales / 2,5B activos | no disponible | no disponible en esta ficha | Hugging Face (openbmb) |
| JINXAI `NC5-UE-Pro v2` (versión anterior) | 15B totales / 2,5B activos | no disponible | no disponible en esta ficha | no disponible |

La comparativa se limita al modelo base y a la versión anterior del mismo pipeline de compresión, ya que no se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluación de sesgos del modelo base ni del comprimido.
- Riesgo de alucinación: no cuantificado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (22 de diciembre de 2026), lo que indica que no ha sido validado por la comunidad. La compresión se realizó sobre una NVIDIA A16 y no hay pruebas de que el formato de pesos sea compatible con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI). La fidelidad coseno de 0,996943 mide la similitud de pesos, no la calidad de las respuestas; una degradación en tareas de razonamiento o código no puede descartarse sin benchmarks. El endpoint de la pasarela citado en la model card es un servicio externo de terceros, sin garantías de disponibilidad ni de privacidad de los datos enviados.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-minicpm5-15b-a2.5b-nc5-ue-ultra-v3
- Modelo base: `openbmb/MiniCPM5-15B-A2.5B` (referenciado en la model card; sin URL directa en la información disponible)
- Pasarela API citada en la model card: https://mcp.dubwarz.live/v1/chat/completions
- Referencias técnicas citadas en la model card: `OffQ 2606.07116` y `MicroScopiQ 2411.05282` (sin URL en la información disponible)
