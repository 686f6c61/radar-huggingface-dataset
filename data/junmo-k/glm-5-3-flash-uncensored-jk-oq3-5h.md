# junmo-k/GLM-5.3-Flash-UNCENSORED-JK-oQ3.5h

## Resumen

GLM-5.3-Flash-UNCENSORED-JK-oQ3.5h es una cuantizacion mixta de precision para Apple Silicon del modelo multimodal GLM-5.3-Flash en su variante sin censura de dealignai, publicada por el usuario junmo-k. Se trata de una reencodificacion de los expertos MoE en formato trellis oQh (oMLX) a partir de la fuente FP8, manteniendo intactos el resto de componentes: torre de vision, cabecera MTP, atencion, embeddings y `lm_head`.

El modelo conserva la arquitectura hibrida de GLM-5.3-Flash (`glm5_next`): atencion lineal combinada con MLA dispersa, hyper-connections, indice DSA y cabecera MTP para decodificacion especulativa. Ocupa 143,9 GiB en disco (frente a 158,2 GiB de la version JK v4) y reduce la NLL en datos retenidos un 1,40 % agregado respecto a JK v4, con la mayor ganancia concentrada en codigo.

Su relevancia radica en hacer viable un MoE de gran tamano en equipos Apple Silicon de 256 GB mediante cuantizacion trellis por experto guiada por estadisticas de segundo orden de las entradas realmente enrutadas, algo poco comun en el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (`glm5_next`): atencion lineal + MLA dispersa, hyper-connections, indice DSA, cabecera MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis oQh (`t3p5`, `t4`, `t6`) en expertos MoE; affine 4/6/8 en atencion, MLPs densos, `lm_head`, embeddings e indice DSA; BF16 en torre de vision |
| Idiomas soportados | en, ko, zh |
| Licencia | MIT |
| Formato de pesos | MLX (oQh formato 2, requiere oMLX >= 0.8.6rc2) |
| Tamano en disco | 143,9 GiB |
| Modalidad | image-text-to-text (vision incluida) |
| Modelo base | dealignai/GLM-5.3-Flash-UNCENSORED-FP8 (rev `d5822b06`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `glm5_next`, un transformer MoE con 42 capas MoE, atencion lineal hibrida con MLA dispersa, hyper-connections, un indice DSA (Deep Sparse Attention) y una cabecera MTP (Multi-Token Prediction) para decodificacion especulativa. Incluye torre de vision, por lo que el pipeline es image-text-to-text. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo original.

La innovacion de esta ficha concreta es el metodo de cuantizacion: los pesos de los expertos se decodifican desde la fuente FP8 (no desde JK v4) y cada experto se cuantiza con busqueda trellis usando la matriz de Gram de las entradas realmente enrutadas a ese experto. Esas entradas provienen de las ventanas de calibracion GPTQ de JK v4 (1.024 ventanas x 512 tokens), propagadas capa a capa a traves de JK v4, de modo que cada capa ve la distribucion producida por las capas cuantizadas superiores. Los expertos compartidos usan la Gram de todos los tokens que entran en el bloque MoE. Solo entran estadisticas de segundo orden agregadas; no se almacena texto en los pesos. En las 18 capas donde JK v4 tenia `gate_proj`/`up_proj` en 4 bits se aplica trellis `t4`; en las otras 24 capas se aplica `t3p5` (con `down_proj` movido a `t3p5` porque en oQh `gate_up` y `down` deben compartir codigo); los expertos compartidos usan `t6`.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con torre de vision en BF16.
- Razonamiento y generacion de codigo, con mejora medida en NLL sobre codigo Python de la biblioteca estandar.
- Soporte multilingue en ingles, coreano y chino.
- Decodificacion especulativa mediante cabecera MTP.
- Modo de pensamiento con etiquetas think (el template de chat es el de GLM-5.3-Flash base; `clear_thinking` por defecto en `false`).
- Variante sin censura (abliterated) que elimina los rechazos de seguridad del modelo original.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo cabe en un Mac con 256 GB de memoria unificada (M5 Ultra probado) gracias a sus 143,9 GiB en disco y un pico de memoria MLX de 141,6 GiB durante evaluacion, permitiendo ejecutar un MoE multimodal sin GPU dedicada.
- Analisis de documentos con imagenes en local: la torre de vision en BF16 permite procesar capturas, diagramas o PDF renderizados junto con texto en un flujo image-text-to-text completamente offline.
- Generacion y autocompletado de codigo en entornos aislados: la ganancia de NLL en codigo (-3,5 % relativo frente a JK v4) y el soporte de contexto largo de la arquitectura lo hacen adecuado para asistentes de codigo sin conexion en equipos de desarrollo con Apple Silicon.
- Investigacion sobre cuantizacion trellis: el checkpoint sirve como referencia reproducible del metodo oQh (Gram por experto, propagacion capa a capa) para estudiar el impacto de la cuantizacion en modelos MoE grandes.
- Procesamiento de texto en coreano y chino: el modelo mantiene calidad comparable a JK v4 en coreano (-0,4 % relativo) y soporta chino, util para pipelines multilingues en esos idiomas.
- Evaluacion de modelos sin censura en entornos controlados: para investigadores que necesitan estudiar comportamientos de modelos abliterated con fines de seguridad o alineamiento, con la advertencia de responsabilidad legal.
- Prototipado de agentes con decodificacion especulativa: la cabecera MTP permite acelerar la generacion en tareas de varios pasos, aunque las mediciones de velocidad estan pendientes de publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente una evaluacion de NLL en datos retenidos (110.592 tokens objetivo de codigo, JSON y coreano) comparando con JK v4 en el mismo build de oMLX (`cfb5c536`, MLX 0.32.5):

| Conjunto | Cambio relativo de NLL vs JK v4 | Cota superior unilateral 95 % |
|---|---|---|
| Agregado | -1,396 % | -1,002 % |
| Codigo | -3,516 % | -2,569 % |
| JSON | +0,166 % | +0,356 % |
| Coreano | -0,413 % | +0,094 % |
| Cohorte nueva (todos los bundles) | -2,079 % | -1,484 % |

El autor advierte que la ganancia en codigo proviene sobre todo de seis archivos de la biblioteca estandar de CPython, probablemente presentes en el pretraining, por lo que mide recuerdo de codigo familiar mas que capacidad general de programacion. Las mediciones de velocidad de decodificacion, aceptacion de MTP y contexto largo estan pendientes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 143,9 GiB en disco; pico de memoria MLX de 141,6 GiB durante evaluacion (JK v4: 154,9 GiB).
- Hardware probado: Apple Silicon M5 Ultra con 256 GB de memoria unificada.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en GPUs de datacenter convencionales de 80 GB; requiere memoria unificada de al menos ~160 GB en Apple Silicon.
- Runtime: oMLX con soporte de formato oQh 2 (probado en main `cfb5c536`, 0.8.6rc2, con MLX 0.32.5). Las versiones anteriores de oMLX no pueden cargar el checkpoint.
- Soporte en `mlx-lm` / `mlx-vlm` estandar: no verificado.
- vLLM, llama.cpp, Ollama, TGI: no disponible (el formato oQh es especifico de oMLX).
- Latencia y throughput: no disponible (mediciones en curso segun el autor).

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-UNCENSORED-JK-oQ3.5h | 143,9 GiB | Trellis oQh (t3p5/t4/t6) + affine | no disponible | MIT | Hugging Face, requiere oMLX oQh 2 |
| GLM-5.3-Flash-UNCENSORED-JK-oQ3.5e (JK v4) | 158,2 GiB | Affine 3/4/6/8 | no disponible | MIT | Hugging Face, oMLX |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 | no disponible | FP8 | no disponible | no disponible | Hugging Face |
| zai-org/GLM-5.3-Flash | no disponible | BF16 (original) | no disponible | no disponible | Hugging Face |

La comparativa se limita a la familia GLM-5.3-Flash porque no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: hereda la eliminacion de rechazos de seguridad de dealignai y puede producir contenido que el modelo original rechazaria; el usuario es responsable de su uso y del cumplimiento legal.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la unica metrica disponible es NLL en datos retenidos.
- El empeoramiento leve en JSON (+0,166 % de NLL) y la mezcla en coreano indican que la cuantizacion trellis no es uniformemente mejor que JK v4 fuera de codigo.
- La ganancia en codigo esta sesgada por archivos de CPython probablemente vistos en pretraining; no debe interpretarse como mejora general de programacion.
- Requiere un runtime muy especifico (oMLX con oQh 2) y hardware Apple Silicon de 256 GB; no es desplegable en infraestructura GPU convencional.
- Idiomas limitados a ingles, coreano y chino; el espanol no esta listado como idioma soportado.
- El solapamiento de 32 tokens entre la cohorte antigua de evaluacion y las ventanas de calibracion no fue auditado, lo que introduce incertidumbre en esa parte de las metricas.
- No afiliado a Z.AI ni a dealignai.
- La licencia MIT se aplica a esta ficha, pero el modelo base FP8 no declara licencia en la informacion disponible; conviene verificar los terminos de la cadena de modelos antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/junmo-k/GLM-5.3-Flash-UNCENSORED-JK-oQ3.5h
- Version anterior JK v4: https://huggingface.co/junmo-k/GLM-5.3-Flash-UNCENSORED-JK-oQ3.5e
- Modelo base FP8: https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime oMLX: https://github.com/jundot/omlx
