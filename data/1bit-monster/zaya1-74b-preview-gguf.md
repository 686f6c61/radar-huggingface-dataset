# 1bit-MONSTER/ZAYA1-74B-preview-GGUF

## Resumen

ZAYA1-74B-preview-GGUF es una conversion a formato GGUF del modelo Zyphra/ZAYA1-74B-preview, realizada por el proyecto 1bit-MONSTER. Se trata de un modelo de 74.793.442.644 parametros (74,8B) con arquitectura MoE y 60 capas que alternan atencion de ventana deslizante (ventana de 4.097 tokens, rope theta 1e4) y atencion completa (rope theta 1e7). La conversion busca hacer viable la inferencia del modelo base en hardware de consumo, algo imposible en su version original en FP32, que requiere aproximadamente 300 GB de memoria.

El artefacto publicado es un unico archivo `ZAYA1-74B-preview-Q4_K_M.gguf` de 45,7 GB, generado convirtiendo a Q8_0 con `--remote` y recuantizando a Q4_K_M. Incluye la plantilla de chat del modelo. El modelo hereda la licencia Apache 2.0 del modelo base y esta etiquetado como conversacional y compatible con endpoints.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 74,8B en GPU con unos 46 GB de memoria visible, con un rendimiento medido de 35,4 tokens/s en decodificacion y 505,8 tokens/s en prefill sobre una Radeon 8060S (Vulkan). No obstante, requiere un fork especifico de llama.cpp, ya que el llama.cpp upstream no soporta la arquitectura ZAYA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 60 capas; alterna atencion de ventana deslizante (4.097 tokens, rope theta 1e4) y atencion completa (rope theta 1e7) |
| Parametros totales | 74.793.442.644 (74,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la prueba de servido documentada (el modelo base no especifica longitud maxima en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (unica publicada); conversion intermedia a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZAYA1-74B-preview emplea una arquitectura MoE de 60 capas que combina dos regimenes de atencion: capas con atencion de ventana deslizante de 4.097 tokens (rope theta 1e4) y capas con atencion completa (rope theta 1e7). Esta alternancia reduce el coste computacional en contexto largo manteniendo acceso global en capas seleccionadas. La model card de la conversion menciona tambien una convolucion agrupada cuyos pesos el convertidor escribe en orden tap-major, lo que sugiere un bloque hibrido con componentes convolucionales ademas de atencion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones como decodificacion especulativa o atencion lineal. La validacion publicada se limita a una prueba de servido end-to-end en Strix Halo (`--device hrx --ctx-size 8192`) que pasa correctamente, con respuestas coherentes en codigo, prosa y datos factuales de una linea usando la plantilla de chat propia del modelo. No existe comprobacion de referencia contra transformers, dado que una ejecucion en FP32 de 74B requiere unos 300 GB de memoria.

## Capacidades

- Generacion de texto conversacional con la plantilla de chat incluida en el GGUF.
- Generacion de codigo y prosa, segun la validacion documentada del autor.
- Respuestas factuales de una linea (verificado en la prueba de servido).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del Hub aparece vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).

## Casos de uso

- Servido local de un modelo de 74,8B en hardware de consumo: con unos 46 GB de memoria GPU visible y el archivo Q4_K_M de 45,7 GB, el modelo puede ejecutarse en una estacion con GPU integrada de gran ancho de banda (Strix Halo / Radeon 8060S) mediante el motor 1bit, ofreciendo 35,4 tok/s de decodificacion, suficiente para asistencia interactiva.
- Asistencia conversacional en local: la plantilla de chat incluida y las respuestas coherentes verificadas en codigo y prosa permiten desplegar un asistente privado sin salida de datos a la nube, con contexto de 8.192 tokens.
- Generacion de codigo en entornos aislados: la validacion documentada incluye respuestas de codigo coherentes; puede integrarse en un flujo de desarrollo local donde no se permita enviar codigo a APIs externas.
- Prototipado e investigacion de arquitecturas MoE hibridas: el modelo combina atencion deslizante y completa con convolucion agrupada, por lo que sirve para estudiar el comportamiento de estas arquitecturas en tareas de lenguaje.
- Evaluacion comparativa de cuantizaciones: al ser una conversion Q4_K_M de un modelo de 74,8B, es util para medir la degradacion de calidad frente al modelo base en FP32/BF16, aunque el autor advierte que no hay referencia misma-top-1 medida.
- Despliegue en pipelines compatibles con endpoints: la etiqueta `endpoints_compatible` permite integrarlo en infraestructuras que consumen modelos GGUF via API compatible con OpenAI.
- Razonamiento de contexto medio (hasta 8.192 tokens): la alternancia de ventana deslizante y atencion completa esta disenada para contexto largo, aunque la prueba documentada se limita a 8.192 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de `llama-bench` en Vulkan sobre Radeon 8060S:

| Metrica | Valor | Entorno |
|---|---|---|
| Prefill (pp512) | 505,8 tok/s | Vulkan, Radeon 8060S |
| Decodificacion (tg128) | 35,4 tok/s | Vulkan, Radeon 8060S |
| Prueba de servido end-to-end | Pass | Strix Halo, `--device hrx --ctx-size 8192` |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 46 GB de memoria GPU visible con la cuantizacion Q4_K_M (45,7 GB de archivo).
- GPU recomendadas: Radeon 8060S (Strix Halo) validada; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en configuraciones con al menos 46 GB de memoria GPU visible (por ejemplo, Strix Halo con memoria unificada). No cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: motor 1bit (`1bit serve -m ZAYA1-74B-preview-Q4_K_M.gguf --device hrx --ctx-size 8192`); fork de llama.cpp de 1bit-MONSTER (rama `1bit/hrx-vulkan-patched`). El llama.cpp upstream no tiene soporte para ZAYA.
- Latencia y throughput: 505,8 tok/s en prefill y 35,4 tok/s en decodificacion sobre Radeon 8060S con Vulkan.
- Requisito critico: los GGUF deben provenir del convertidor del proyecto 1bit, que escribe los pesos de la convolucion agrupada en orden tap-major, tal como espera el grafo.
- Referencia en precision completa: una ejecucion FP32 de 74B necesita unos 300 GB de memoria, lo que impide validar contra transformers en equipos convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1-74B-preview-GGUF (1bit-MONSTER) | 74,8B (MoE) | 8.192 tokens validados | GGUF Q4_K_M | Apache 2.0 | Hugging Face, 912 descargas |
| Zyphra/ZAYA1-74B-preview (base) | 74,8B (MoE) | no disponible | pesos originales (no GGUF) | Apache 2.0 | Hugging Face |
| Otros GGUF de 70B+ en llama.cpp upstream | ~70B | variable | GGUF | variable | amplia, pero sin soporte ZAYA |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de ZAYA1-74B-preview frente a alternativas de la misma categoria. La comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (`1bit/hrx-vulkan-patched`) y el motor 1bit; no funciona con llama.cpp upstream ni, presumiblemente, con Ollama, vLLM o TGI sin portar la arquitectura ZAYA.
- Los GGUF deben generarse con el convertidor del proyecto 1bit (orden tap-major en la convolucion agrupada); conversiones de terceros pueden producir pesos incorrectos.
- No existe verificacion de referencia contra transformers ni medicion de misma-top-1, receta o escalera de calidad: la puerta de publicacion fue eximida (`gate-waived`) porque una referencia en precision completa necesita unos 148 GB que la maquina de compilacion no puede alojar.
- No hay ruta Loom para el bloque ZAYA1 en el pin actual del proyecto (seguimiento en engine#3741).
- La cuantizacion Q4_K_M introduce perdida de calidad no cuantificada frente al modelo base.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial con atribucion.
- El contexto validado es de 8.192 tokens; no se documenta la longitud maxima real del modelo.
- La model card no reporta datos de entrenamiento, por lo que no se puede evaluar la composicion del dataset ni posibles sesgos de origen.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/1bit-MONSTER/ZAYA1-74B-preview-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-74B-preview
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- PR de soporte de ventana deslizante: https://github.com/1bit-MONSTER/llama.cpp/pull/11
- Auditoria de publicacion (engine#3723): https://github.com/1bit-MONSTER/engine/issues/3723
- Seguimiento del port Loom (engine#3741): https://github.com/1bit-MONSTER/engine/issues/3741
- Familias 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
