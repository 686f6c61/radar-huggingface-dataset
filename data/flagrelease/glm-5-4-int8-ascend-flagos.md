# FlagRelease/GLM-5.4-INT8-ascend-FlagOS

## Resumen

GLM-5.4-INT8-ascend-FlagOS es la adaptación cuantizada a INT8 (W8A8) del modelo GLM-5.4 de Zhipu, publicada por la comunidad FlagOS de Zhongzhi para su despliegue sobre aceleradores Huawei Ascend 910C. Se distribuye como checkpoint en formato `compressed-tensors` junto con una imagen de contenedor FlagOS-Ascend que integra SGLang, FlagGems y FlagTree, de modo que el modelo pueda servirse en infraestructura NPU doméstica sin recompilar el stack de inferencia.

El modelo base GLM-5.4 es el buque insignia de Zhipu y el primero en emplear una arquitectura Loop Transformer recurrente: repite dos rondas de cómputo sobre las 28 capas centrales de la red para aumentar la profundidad computacional efectiva sin incrementar el número de parámetros. Según la documentación del autor, con 750B de parámetros alcanza capacidad comparable a modelos de 2-3 billones de parámetros, con un foco explícito en generación de código y comprensión visual.

Su relevancia radica en que ofrece una vía de despliegue lista para producción sobre Ascend 910C (32 NPUs lógicos en dos hosts, 64 GiB de HBM por NPU lógico) con licencia Apache 2.0 y soporte de chino e inglés, lo que lo convierte en una opción para entornos con requisitos de soberanía tecnológica o cómputo nacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer recurrente (dos rondas de cómputo sobre las 28 capas centrales) |
| Parametros totales | 750B (modelo base GLM-5.4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (formato compressed-tensors) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), incluye pesos de visión y NextN |

## Arquitectura y entrenamiento

GLM-5.4 introduce la arquitectura Loop Transformer, en la que las 28 capas intermedias del modelo ejecutan dos rondas de cómputo recurrente. Este diseño incrementa la profundidad efectiva de la red sin añadir parámetros, lo que permite que un modelo de 750B aspire a un rendimiento de la clase de 2-3T. El checkpoint distribuido en este repositorio incluye además pesos de visión y pesos NextN (decodificación especulativa), según se indica en la documentación de la imagen de despliegue.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card describe una validación de consistencia entre el stack FlagOS y los stacks nativos mediante benchmarks públicos, pero no detalla los conjuntos de datos de entrenamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Generación de código, con énfasis declarado en programación visual (visual programming), recreación visual y tareas de horizonte largo.
- Comprensión visual: el checkpoint incluye pesos de visión y el modelo base se describe con capacidades de entendimiento de imagen.
- Capacidad de escribir código y llamar herramientas profesionales para tareas complejas: creación de vídeo, desarrollo de juegos, modelado 3D y diseño mecánico.
- Decodificación especulativa mediante pesos NextN incluidos en el checkpoint.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de desarrollo asistido, con especial ventaja en programación visual y tareas de horizonte largo, donde el Loop Transformer aporta profundidad computacional adicional.
- Creación de contenido visual y vídeo: la combinación de comprensión visual y generación de código permite construir herramientas que generan vídeo o escenas 3D a partir de descripciones.
- Desarrollo de videojuegos: el modelo puede escribir código de juego, generar activos y llamar herramientas profesionales para prototipado rápido.
- Modelado 3D y diseño mecánico asistido: el modelo puede generar scripts de CAD o código de modelado a partir de requisitos en lenguaje natural, gracias a su enfoque en programación visual.
- Despliegue empresarial en infraestructura Ascend: la imagen FlagOS-Ascend preconfigurada permite servir el modelo en clústeres de Ascend 910C con SGLang, reduciendo el tiempo de puesta en producción a minutos.
- Servicios de inferencia a gran escala con cómputo nacional: el formato W8A8 y la integración con FlagGems y FlagTree optimizan el rendimiento sobre NPU Huawei, adecuado para entornos con requisitos de soberanía tecnológica.
- Atención al cliente multilingüe (chino/inglés): el modelo puede gestionar conversaciones multi-turno, aunque la longitud de contexto no está documentada en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona una validación de consistencia entre el stack FlagOS y los stacks nativos en benchmarks públicos, y cita un benchmark propio de Zhipu de 200 casos de codificación en escenarios reales, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM/HBM estimada para inferencia: el despliegue de referencia utiliza 2 hosts Ascend 910C con 16 NPUs lógicos por host y 64 GiB de HBM por NPU lógico (32 NPUs lógicos en total, 2 TiB de HBM agregada).
- GPU/NPU recomendadas: Huawei Ascend 910C (A3), en configuración de dos hosts con conectividad HCCL entre nodos.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint está adaptado específicamente para Ascend y no se documenta soporte en GPUs consumer.
- Opciones de despliegue: imagen Docker FlagOS-Ascend con SGLang 0.5.24, sglang-fl 0.1.0, FlagGems y FlagTree 0.7.1+ascend3.5; comunicación mediante HCCL AIV, DeepEP y FlashComm2.
- Requisitos de entorno: openEuler 22.03 LTS-SP4 (aarch64), driver 26.0.rc1, CANN 9.1.0 A3, PyTorch 2.10.0+cpu con torch-npu 2.10.0.post6, Python 3.12.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-INT8-ascend-FlagOS | 750B (base) | no disponible | Apache 2.0 | Hugging Face / ModelScope |
| GLM-5.4 (base, Zhipu) | 750B | no disponible | no disponible en la información | no disponible en la información |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo generativo de gran escala, presenta riesgo inherente de alucinación, especialmente en tareas de código y datos factuales.
- Limitaciones de idioma: solo se declaran chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base GLM-5.4 puede tener condiciones adicionales no reflejadas en este repositorio; conviene verificar la licencia del modelo original de Zhipu.
- Requisitos de infraestructura: el despliegue exige dos hosts Ascend 910C con conectividad HCCL operativa, contenedores privilegiados con networking e IPC del host, y un entorno aislado y confiable; la API escucha en todas las interfaces, por lo que debe restringirse el acceso.
- El checkpoint no incluye los pesos en la imagen de contenedor: es necesario descargar el checkpoint W8A8 compatible por separado.
- La cuantización INT8 W8A8 puede introducir degradación de precisión respecto al modelo en punto flotante; no se documentan métricas de dicha degradación.
- El tamaño del repositorio (767.7 GB) implica requisitos significativos de almacenamiento y ancho de banda para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/GLM-5.4-INT8-ascend-FlagOS
- ModelScope (descarga del checkpoint): `modelscope download --model FlagRelease/GLM-5.4-INT8-ascend-FlagOS`
- Registro de imágenes FlagOS: harbor.baai.ac.cn/flagrelease-public
- Documentación de Zhipu sobre GLM-5.4: no disponible en la información proporcionada
- Paper o blog técnico del modelo base: no disponible en la información proporcionada
