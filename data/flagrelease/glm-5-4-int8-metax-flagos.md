# FlagRelease/GLM-5.4-INT8-metax-FlagOS

## Resumen

FlagRelease/GLM-5.4-INT8-metax-FlagOS es la adaptación cuantizada a 8 bits (INT8, esquema W8A8) del modelo Zhipu GLM-5.4, publicada por la comunidad FlagOS de Zhongzhi para su ejecución sobre aceleradores MetaX C550. El modelo original es el buque insignia de Zhipu y el primero en adoptar la arquitectura Loop Transformer recurrente: repite dos rondas de cómputo sobre las 28 capas centrales de la red para aumentar la profundidad computacional efectiva sin incrementar el número de parámetros. Con unos 754.000 millones de parámetros, Zhipu declara que GLM-5.4 alcanza la capacidad intelectual de un modelo de escala 2-3T.

El repositorio distribuye únicamente los pesos en formato safetensors cuantizados con `compressed-tensors` (8 bits) y una guía de despliegue basada en Docker sobre cuatro nodos de ocho GPU MetaX C550 cada uno (32 GPU en total), con vLLM como motor de inferencia. Es relevante ahora porque demuestra una adaptación "Day 0" a hardware no NVIDIA (MetaX, Hygon, Moore Threads y Huawei Ascend) dentro de la pila unificada FlagOS, lo que interesa a equipos que evalúan alternativas de cómputo doméstico para despliegues privados a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer recurrente (dos rondas de cómputo sobre las 28 capas centrales) |
| Parametros totales | 753.985.860.610 (~754B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (W8A8, 8-bit, `compressed-tensors`) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLM-5.4 emplea una arquitectura Loop Transformer: el modelo ejecuta dos pasadas de cálculo recurrente sobre las 28 capas intermedias de la red, lo que extiende la profundidad computacional efectiva sin añadir parámetros. Zhipu afirma que este diseño permite a un modelo de ~750B alcanzar el rendimiento de un modelo de 2-3T. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta ficha corresponde a una versión cuantizada a INT8 (W8A8) y adaptada por la comunidad FlagOS a la pila MetaX (MACA 3.7.1.5, driver 3.8.1), con imagen Docker preconfigurada que incluye vLLM 0.32.0 y soporte de comunicación RDMA entre nodos. La adaptación se limita a portar los pesos y el runtime, no a reentrenar el modelo. La model card menciona validación de consistencia frente a la pila nativa en benchmarks públicos, pero no detalla resultados numéricos.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Generación de código con un foco declarado en "coding generalizado": programación visual, recreación visual y tareas de horizonte largo.
- Comprensión visual integrada, que Zhipu combina con la generación de código para ampliar el alcance de las tareas.
- Capacidad de llamar herramientas profesionales para completar tareas complejas: creación de vídeo, desarrollo de juegos, modelado 3D y diseño mecánico.
- Razonamiento multi-paso orientado a agentes (tareas de largo horizonte evaluadas en el benchmark interno de 200 casos de Zhipu).
- Multilingüe limitado a chino e inglés según los metadatos del repositorio.
- No se documenta en la información disponible soporte explícito de tool calling, modo thinking ni audio; la model card solo alude a la llamada de herramientas profesionales en el contexto del benchmark de código.

## Casos de uso

- Generación de código asistida en producción: el modelo puede integrarse en pipelines de desarrollo para autocompletado, refactorización y generación de pruebas, aprovechando su capacidad declarada en programación visual y tareas de horizonte largo.
- Creación de contenido visual programático: generación de escenas, animaciones o vídeos mediante código y llamada a herramientas, adecuado por la combinación de visión y generación de código que Zhipu destaca.
- Desarrollo de videojuegos y prototipado rápido: el modelo puede escribir lógica de juego y llamar a herramientas de modelado para producir activos básicos en un flujo multi-paso.
- Modelado 3D y diseño mecánico asistido: tareas de ingeniería donde el modelo traduce requisitos en código o scripts que invocan herramientas CAD.
- Despliegue privado a gran escala en hardware no NVIDIA: la imagen FlagOS-Metax permite levantar el modelo en clústeres MetaX C550 con vLLM y comunicación RDMA, orientado a empresas que operan cómputo doméstico.
- Evaluación comparativa de pilas de software: el repositorio sirve para validar la consistencia de FlagOS frente a la pila nativa en benchmarks públicos, útil para equipos que deciden su stack de inferencia.
- Servicio de inferencia multi-nodo con API compatible: el arranque en cuatro nodos con API en el rango 0 y puertos 8000/29500 permite exponer el modelo como servicio interno para aplicaciones en chino e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un benchmark interno de Zhipu con 200 casos prácticos de código en el que GLM-5.4 obtiene "resultados destacados" en programación visual, recreación visual y tareas de horizonte largo, pero no se proporcionan cifras. Tampoco se publican métricas de latencia o throughput para esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 767,7 GB en safetensors INT8; para inferencia con vLLM se necesita al menos ese volumen repartido entre las GPU, más espacio para caché KV y activaciones.
- Configuración de referencia de la model card: 4 hosts × 8 GPU MetaX C550 (32 GPU en total), Ubuntu 22.04.5, driver MetaX 3.8.1, MACA 3.7.1.5, Docker Engine 29.1.3.
- No cabe en GPU de consumo: el tamaño de pesos (~768 GB) exige un clúster multi-nodo; no es viable en RTX 4090 ni en una única GPU profesional.
- Red entre nodos: se requiere RDMA con dispositivos InfiniBand expuestos a cada contenedor y direccionamiento `MASTER_ADDR`/`NODE_IP` consistente.
- Opciones de despliegue: imagen Docker FlagOS-Metax con vLLM 0.32.0; la model card no documenta soporte para llama.cpp, Ollama, TGI ni SGLang (el tag de imagen indica `sglangnone`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-INT8-metax-FlagOS | ~754B (INT8) | no disponible | Apache 2.0 | Hugging Face (FlagRelease) |
| GLM-5.4 (versión original de Zhipu) | ~750B | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| Modelos de escala 2-3T citados por Zhipu | 2-3T | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas concretas; la única referencia de la model card es la afirmación de Zhipu de que GLM-5.4 iguala la capacidad de modelos de 2-3T con ~750B de parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado principalmente en chino e inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no cuantificado; como modelo generativo de gran escala, es esperable en tareas de código y razonamiento de horizonte largo, pero no hay datos publicados.
- Cobertura lingüística limitada a zh y en según los metadatos del Hub.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base GLM-5.4 de Zhipu, que no se detallan en esta ficha.
- La cuantización INT8 (W8A8) puede introducir degradación de precisión frente a los pesos originales; la model card no publica métricas de esa pérdida.
- El despliegue está acoplado a la pila MetaX/FlagOS y a una imagen Docker concreta; no se documentan alternativas para NVIDIA u otras plataformas en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 24 de diciembre de 2026, por lo que su madurez en producción no está contrastada.
- La configuración requiere 32 GPU MetaX C550 y RDMA entre nodos; el coste de infraestructura es elevado y no apto para entornos pequeños.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/GLM-5.4-INT8-metax-FlagOS
- Imagen Docker FlagOS-Metax: `harbor.baai.ac.cn/flagrelease-public/glm5.4-metax001-gems5.5.0-tree0.7.0-cxnone-plugin0.3.0-vllm0.32.0-sglangnone-sglangflnone-cp312-pt210-maca39-x64-3.8.1:202612240344`
- Descarga vía ModelScope: `modelscope download --model FlagRelease/GLM-5.4-INT8-metax-FlagOS`
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs o repositorios.
