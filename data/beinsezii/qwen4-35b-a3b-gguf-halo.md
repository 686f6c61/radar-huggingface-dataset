# Beinsezii/Qwen4-35B-A3B-GGUF-HALO

## Resumen

Beinsezii/Qwen4-35B-A3B-GGUF-HALO es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Beinsezii. Se trata de una receta de cuantizacion hibrida optimizada especificamente para calidad y velocidad en sistemas con memoria unificada de gran capacidad, en concreto el AMD Strix Halo con 128 GiB de RAM, aunque el autor senala que tambien puede resultar beneficiosa en plataformas similares como DGX Spark. No es un modelo entrenado desde cero, sino una distribucion de pesos ya cuantizados del modelo Qwen4-35B-A3B.

La propuesta tecnica del repositorio es dejar determinadas capas sensibles en BF16 en lugar de cuantizarlas, combinando el resto con tipos de tensor mas agresivos mediante una receta basada en imatrix. El autor indica que el resultado es practicamente identico a la cuantizacion Q8_0 publicada por unsloth, pero conservando esas capas criticas en precision completa, un comportamiento que, segun la model card, aun no es el predeterminado en las herramientas de cuantizacion estandar de llama.cpp.

El modelo base subyacente, Qwen4-35B-A3B, es un modelo de Qwen con nomenclatura MoE (35B totales, 3B activos segun el nombre), aunque el dato real de safetensors del repositorio refleja 56.376.690.560 parametros totales. La licencia es MIT y el repositorio ocupa 122,2 GB. La informacion publica disponible sobre arquitectura, contexto y datos de entrenamiento del modelo base es muy limitada en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (deducida de la nomenclatura A3B del modelo base; detalles no disponibles) |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF hibrido con capas en BF16 y resto en tipos mixtos (receta imatrix, ver tensor_types.txt) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de lo que sugiere su nombre: un transformer con mezcla de expertos (MoE) de aproximadamente 35B parametros totales y 3B activos por token. El dato de safetensors del repositorio (56,4B parametros) no coincide con la cifra del nombre, lo que puede deberse a como se contabilizan los parametros del modelo base o a la inclusion de tensores adicionales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este repositorio no reside en el entrenamiento, sino en la receta de cuantizacion. El autor emplea una matriz de importancia (imatrix) para decidir los tipos de tensor y mantiene ciertas capas delicadas en BF16, mientras el resto se cuantiza de forma mas agresiva. Segun la model card, esto produce un resultado practicamente identico a la cuantizacion Q8_0 de unsloth, pero con esas capas criticas en precision completa, un enfoque que el autor describe como similar al de ggml-org/Qwen4-35B-A3B-GGUF y que requiere un PR de llama.cpp (ggml-org/llama.cpp#33685) para convertirse en comportamiento por defecto.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica uso previsto para dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que los pesos pueden servirse mediante infraestructuras de inferencia estandar compatibles con GGUF.
- Inferencia en CPU y GPU con llama.cpp: al ser formato GGUF, es desplegable en llama.cpp y herramientas derivadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con memoria unificada: la receta esta pensada para sistemas como AMD Strix Halo con 128 GiB, donde el modelo cabe en RAM compartida entre CPU y GPU; se usaria con llama.cpp para inferencia local de un MoE de gran tamano sin GPU dedicada de gama alta.
- Prototipado de asistentes conversacionales en local: gracias al tag conversacional y al formato GGUF, permite montar un chatbot multi-turno en una maquina de sobremesa con suficiente RAM, sin depender de la nube.
- Evaluacion de calidad de cuantizaciones: al mantener capas sensibles en BF16, sirve como referencia para comparar la perdida de calidad frente a Q8_0 de unsloth o las cuantizaciones de ggml-org en tareas de generacion y razonamiento.
- Inferencia en DGX Spark y plataformas similares: el autor menciona explicitamente estos sistemas como objetivo secundario, por lo que encaja en entornos de desarrollo con aceleradores de memoria unificada.
- Servicio de endpoints compatibles: el tag endpoints_compatible permite integrarlo en backends de inferencia que acepten GGUF para exponer una API de chat o completado.
- Base para ajuste fino o destilacion posterior: al ser un modelo abierto con licencia MIT, puede servir como punto de partida para experimentos que requieran redistribucion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 122,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; en sistemas de memoria unificada como Strix Halo con 128 GiB encaja con margen ajustado.
- GPU recomendadas: el autor apunta a AMD Strix Halo (memoria unificada de 128 GiB) y NVIDIA DGX Spark; no se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; requiere plataformas de memoria unificada o multiples GPU.
- Opciones de despliegue: llama.cpp es el runtime natural para GGUF; el tag endpoints_compatible sugiere compatibilidad con backends de endpoints estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Beinsezii/Qwen4-35B-A3B-GGUF-HALO | 56,4B (35B nominales, 3B activos) | no disponible | GGUF hibrido BF16/mixto | MIT | Optimizado para Strix Halo 128 GiB |
| unsloth/Qwen4-35B-A3B-GGUF (Q8_0) | 35B (3B activos) | no disponible | GGUF Q8_0 | MIT (heredada) | Referencia de calidad segun el autor |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | GGUF mixto | MIT (heredada) | Enfoque similar de capas sensibles en BF16 |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todas las limitaciones del modelo base Qwen4-35B-A3B, cuyos detalles no estan disponibles en la informacion proporcionada.
- La receta de cuantizacion no es el comportamiento por defecto de llama.cpp hasta que se fusione el PR ggml-org/llama.cpp#33685; la reproducibilidad depende de esa version concreta.
- El tamano del repositorio (122,2 GB) exige hardware con memoria unificada o multiples GPU; no es viable en equipos de consumo convencionales.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de redistribuir en produccion.
- El autor califica el resultado como "practicamente identico" a Q8_0, sin benchmarks publicados que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-GGUF-HALO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de tipos de tensor: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-GGUF-HALO/blob/main/tensor_types.txt
- Cuantizacion de referencia unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizacion de referencia ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33685
