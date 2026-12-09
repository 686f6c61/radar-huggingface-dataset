# AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp

## Resumen

Qwen3.8-Flash-Next-AX8860-llama.cpp es una conversión al formato GGUF del modelo Qwen/Qwen3.8-Flash-Next, publicada por AXERA-TECH para su ejecución sobre el acelerador NPU AX8860 mediante una bifurcación de llama.cpp con backend ggml-axera. El repositorio contiene únicamente los pesos cuantizados en FP8 repartidos en cuatro ficheros GGUF que suman aproximadamente 129 GB; los kernels de NPU, los binarios precompilados, las instrucciones de uso y los datos de rendimiento todavía no se han publicado según la propia model card.

El modelo base es Qwen3.8-Flash-Next, un modelo de la familia Qwen de Alibaba, aunque la información disponible en esta ficha no detalla su arquitectura, número de parámetros ni longitud de contexto. La relevancia de esta publicación es fundamentalmente de infraestructura: demuestra el empaquetado de un modelo de gran tamaño en FP8 para un stack de inferencia alternativo (llama.cpp con backend NPU propietario) en lugar de GPUs convencionales.

Se trata de un artefacto en estado embrionario: el repositorio se creó el 9 de diciembre de 2026, no acumula descargas ni interacciones, y el autor advierte explícitamente de que la página se actualizará cuando el resto del stack esté listo. No debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-Flash-Next; el artefacto es una conversión GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (ficheros GGUF etiquetados como fp8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF en 4 shards (3,0 GB + 54,4 GB + 45,0 GB + 26,8 GB; ~129 GB en total) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Qwen3.8-Flash-Next en los datos proporcionados: ni tipo de transformer, ni si emplea mezcla de expertos, ni número de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. El artefacto publicado es una conversión de pesos a GGUF en precisión FP8, no un modelo entrenado por AXERA-TECH.

La innovación técnica del repositorio no está en el modelo sino en el stack de ejecución: la conversión está pensada para el backend ggml-axera integrado en una bifurcación de llama.cpp mantenida por ZHEQIUSHUI, que permite descargar la inferencia sobre la NPU AX8860. Los kernels de NPU y los programas precompilados que harían funcionar esta ruta aún no están publicados, por lo que la arquitectura de ejecución completa no puede evaluarse.

## Capacidades

- No se documentan capacidades específicas del modelo base en la información disponible.
- No se confirma soporte de tool calling ni de function calling.
- No se confirma soporte de agentes ni de razonamiento multi-paso.
- No se confirma capacidad multilingüe ni lista de idiomas.
- No se confirma modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- La única capacidad verificable del artefacto es la de servir como pesos GGUF FP8 cargables por llama.cpp con backend AX8860, una vez disponibles los kernels.

## Casos de uso

- Evaluación de hardware NPU: cargar los shards en la AX8860 con la bifurcación de llama.cpp para medir latencia y throughput del backend ggml-axera frente a GPU, una vez el autor publique los binarios.
- Despliegue en entornos sin GPU: el formato GGUF y el backend NPU permiten plantear inferencia local de un modelo grande en hardware de aceleración específico, reduciendo dependencia de A100/H100.
- Investigación en cuantización FP8: los cuatro shards permiten estudiar el impacto de FP8 en la calidad de salida comparándolo con otras cuantizaciones del mismo modelo base.
- Integración en pipelines llama.cpp existentes: al ser GGUF estándar, puede probarse con el servidor de llama.cpp apuntando al primer shard, siempre que el backend soporte la arquitectura del modelo base.
- Reproducibilidad de conversiones: sirve como referencia para equipos que quieran replicar el proceso de conversión de Qwen3.8-Flash-Next a GGUF FP8 para otros aceleradores.
- Prototipado de asistentes conversacionales en edge: si el modelo base conserva sus capacidades de chat, el stack NPU podría habilitar asistentes locales de baja latencia en dispositivos con AX8860.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los datos de rendimiento se añadirán en una actualización futura.

## Requisitos de hardware

- Almacenamiento: los pesos ocupan aproximadamente 129 GB en disco (cuatro shards GGUF FP8).
- VRAM/RAM: no disponible; dependerá de la memoria de la NPU AX8860 y del offload que implemente el backend ggml-axera.
- GPU recomendadas: no aplica; el artefacto está orientado a la NPU AX8860 de AXERA.
- GPU de consumo: no disponible; el tamaño de los pesos (129 GB en FP8) excede la VRAM de cualquier GPU de consumo actual en carga completa.
- Opciones de despliegue: llama.cpp con la bifurcación de ZHEQIUSHUI y backend ggml-axera; vLLM, TGI, Ollama y otros motores no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto incompleto: faltan kernels de NPU, binarios precompilados, instrucciones de uso y métricas; no es desplegable tal cual.
- Licencia no especificada: no puede confirmarse el uso comercial; debe verificarse la licencia del modelo base Qwen/Qwen3.8-Flash-Next antes de cualquier uso en producción.
- Sin datos de benchmarks ni de calidad: se desconoce la degradación introducida por la cuantización FP8.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas del modelo base.
- Dependencia de una bifurcación no oficial de llama.cpp, con el riesgo de mantenimiento y compatibilidad que ello implica.
- Repositorio sin adopción (0 descargas, 0 likes) y creado recientemente; sin validación por parte de la comunidad.
- El tamaño total (~129 GB) impide su carga en hardware de consumo y exige planificación de almacenamiento y memoria.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Código (bifurcación de llama.cpp): https://github.com/ZHEQIUSHUI/llama.cpp
