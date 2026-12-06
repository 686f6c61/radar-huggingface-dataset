# nchapman/d3-edge-W4A16-HGPTQ

## Resumen

d3-edge-W4A16-HGPTQ es una version cuantizada a 4 bits del modelo vllm-sr/d3-edge, el miembro mas pequeno (0,6B parametros) de la familia Decision 3.0 de vLLM Semantic Router. Se trata de un modelo multimodal orientado a clasificacion y enrutamiento semantico de una sola pasada (single-pass), disenado para desplegarse en entornos edge y escenarios de latencia ultra-baja. La cuantizacion la ha realizado el usuario nchapman mediante GPTQ con transformada de Hadamard (HGPTQ), en formato W4A16 y compatible con compressed-tensors.

El modelo resuelve un problema muy concreto: decidir, clasificar o enrutar peticiones sin generar texto (zero-decode), exponiendo endpoints como `/v1/decisions` y `/v1/systemone` a traves del runtime warp34. Frente al modelo base en BF16 (1,11 GiB), esta version ocupa 0,65 GiB en disco, lo que supone una reduccion de 1,71x en VRAM y permite ejecutarlo en GPUs de 2 GB o mas.

Su relevancia actual radica en que preserva la cabeza de decision en BF16 exacto mientras cuantiza el backbone y el codificador visual a 4 bits calibrados, manteniendo un 100,00% de acuerdo top-1 en decisiones y una similitud coseno de logits de 0,9952 respecto al modelo de 16 bits. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5, tag `qwen3_5`) con cabeza de decision separada |
| Parametros totales | 594.321.600 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 GPTQ con transformada de Hadamard (HGPTQ), formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone y vision encoder en 4 bits; `readout.safetensors` en BF16 exacto) |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-edge es un transformer multimodal de 0,6B parametros construido sobre la arquitectura Qwen3.5 (tag `qwen3_5` en Hugging Face), con un codificador visual y una cabeza de lectura (readout) que produce probabilidades calibradas para tareas de clasificacion y enrutamiento. La variante aqui descrita no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento.

La cuantizacion emplea GPTQ con transformada de Hadamard (HGPTQ) en esquema W4A16: pesos a 4 bits calibrados y activaciones a 16 bits. La innovacion clave es que solo se cuantizan el backbone y el codificador visual, mientras que `readout.safetensors` se conserva en BF16 exacto para no degradar la calibracion de las probabilidades de salida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion zero-shot y enrutamiento semantico de peticiones en una sola pasada, sin generacion de texto (zero-decode).
- Inferencia multimodal: incluye codificador visual para procesar entradas de imagen ademas de texto.
- Endpoints especializados `/v1/decisions` y `/v1/systemone` a traves del runtime warp34.
- Cabeza de decision calibrada que devuelve probabilidades (logits con similitud coseno de 0,9952 frente al modelo BF16).
- Acuerdo top-1 del 100,00% con el modelo base de 16 bits en las evaluaciones reportadas.
- Integracion con el ecosistema transformers y compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Enrutamiento de peticiones en un router semantico: el modelo clasifica cada consulta entrante y la dirige al modelo o servicio adecuado, aprovechando su naturaleza zero-decode para minimizar latencia.
- Despliegue en dispositivos edge con GPUs de 2 GB: al ocupar 0,65 GiB, cabe en hardware de gama baja donde un modelo BF16 de 1,11 GiB no seria viable.
- Filtrado y moderacion de contenido en tiempo real: la clasificacion de una sola pasada permite etiquetar peticiones sin coste de generacion.
- Clasificacion de imagenes y texto combinados: el codificador visual cuantizado permite tareas de decision sobre entradas multimodales.
- Puerta de acceso (gate) en pipelines de agentes: decidir si una peticion requiere un modelo grande o puede resolverse con uno pequeno, reduciendo coste computacional.
- Servicio de baja latencia en produccion: el runtime warp34 y los endpoints dedicados permiten integrar el modelo como microservicio de decision con throughput alto y sin decodificacion autoregresiva.
- Clasificacion zero-shot de documentos o tickets: asignar categorias predefinidas sin entrenamiento especifico, gracias al pipeline `zero-shot-classification`.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Reduccion de VRAM frente a BF16 | 1,71x (0,65 GiB vs. 1,11 GiB) |
| Acuerdo top-1 con el modelo BF16 | 100,00% |
| Similitud coseno de logits de readout | 0,9952 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GiB para los pesos cuantizados; con overhead de runtime, viable en GPUs de 2 GB o mas.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; el modelo esta optimizado para entornos edge y GPUs de gama baja.
- Cabe en GPUs de consumo: si, incluidas tarjetas de 2 GB o superiores (el autor indica "2 GB+ GPUs").
- Opciones de despliegue: runtime warp34 (`warp34 serve nchapman/d3-edge-W4A16-HGPTQ`), compatible con transformers y con el formato compressed-tensors; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque el diseno zero-decode y la orientacion a latencia ultra-baja sugieren tiempos de respuesta muy reducidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-edge-W4A16-HGPTQ | 0,6B | no disponible | W4A16 HGPTQ | Apache 2.0 | Hugging Face (88 descargas) |
| vllm-sr/d3-edge (base) | 0,6B | no disponible | BF16 | no disponible | Hugging Face |
| Otras variantes de la coleccion Decision Models (W4A16-HGPTQ) | no disponible | no disponible | W4A16 HGPTQ | no disponible | Coleccion de nchapman en Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria mas alla del acuerdo con el modelo base.

## Limitaciones y advertencias

- Modelo especializado en clasificacion y enrutamiento; no esta pensado para generacion de texto libre ni para tareas generativas complejas.
- La cuantizacion a 4 bits, aunque preserva el 100% de acuerdo top-1 en las pruebas reportadas, puede degradar casos limite no cubiertos por la calibracion.
- No se documentan los idiomas soportados; el rendimiento multilingue es incierto.
- No se dispone de informacion sobre sesgos del modelo base ni sobre evaluaciones de robustez o seguridad.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la calibracion de probabilidades puede desviarse en distribuciones fuera del dominio de calibracion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base vllm-sr/d3-edge, que no se detalla en la informacion disponible.
- El modelo depende del runtime warp34 para aprovechar sus endpoints especializados; fuera de ese ecosistema las capacidades pueden ser mas limitadas.
- Longitud de contexto no disponible, lo que impide garantizar el manejo de entradas largas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/d3-edge-W4A16-HGPTQ
- Modelo base: https://huggingface.co/vllm-sr/d3-edge
- Runtime warp34: https://github.com/nchapman/warp34
- Repositorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Coleccion Decision Models (W4A16-HGPTQ): https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
