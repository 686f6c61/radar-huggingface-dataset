# DumAcc000111/llama.cpp-aws-m8g-graviton4-cpu

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una distribucion precompilada de llama.cpp para instancias AWS de la familia m8g/m8gd basadas en el procesador Graviton4 (microarquitectura Neoverse-V2). La publica el usuario DumAcc000111 y se compila a partir del commit `9a278b0` de la rama master del repositorio oficial ggml-org/llama.cpp, sobre Ubuntu 26.04 con glibc 2.43 y con la opcion `-DGGML_NATIVE=ON`, lo que activa las extensiones SVE2, i8mm y dotprod propias de Neoverse-V2.

El problema que resuelve es practico: compilar llama.cpp en arquitecturas ARM64 con soporte especifico para Graviton4 requiere ajustar flags de compilacion y dependencias que no siempre estan disponibles en los entornos de despliegue. Este paquete binario elimina ese paso y permite ejecutar inferencia en CPU sobre instancias m8g sin necesidad de GPU, algo relevante para cargas de trabajo con modelos cuantizados en entornos cloud orientados a coste y eficiencia energetica.

El repositorio tiene un tamano de 0.0 GB segun los metadatos y no registra descargas ni likes en el momento de la consulta. No es un modelo entrenado: no hay pesos, no hay parametros y no hay datos de entrenamiento. La ficha que sigue describe el contenido real del artefacto (herramientas, requisitos y alcance) y marca como "no disponible" todo aquello que no aplica o no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (distribucion binaria de llama.cpp para CPU ARM64 Neoverse-V2) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (depende del modelo GGUF que se cargue) |
| Tipos de cuantizacion | no aplica al artefacto; incluye la herramienta `llama-quantize` para generar cuantizaciones GGUF |
| Idiomas soportados | no aplica (depende del modelo GGUF que se cargue) |
| Licencia | MIT |
| Formato de pesos | no aplica; herramienta compatible con GGUF y scripts `convert_hf_to_gguf.py` y `convert_lora_to_gguf.py` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento: el artefacto es un conjunto de ejecutables y librerias compilados para AArch64 con optimizaciones especificas de Neoverse-V2. La compilacion usa `-DGGML_NATIVE=ON`, lo que habilita en el backend GGML las instrucciones SVE2 (vectorizacion escalable), i8mm (multiplicacion matricial de enteros de 8 bits, clave para cuantizaciones de baja precision) y dotprod (producto punto vectorial). El binario se enlaza con rpath `$ORIGIN`, de modo que las librerias se resuelven de forma relativa y el paquete puede ejecutarse desde cualquier directorio sin configurar `LD_LIBRARY_PATH`.

El paquete incluye `llama-server`, `llama-cli`, `llama-bench`, `llama-quantize`, `llama-gguf-split`, `llama-mtmd-cli`, `llama-perplexity`, `llama-tokenize` y `llama-gguf`, ademas de los scripts de conversion `convert_hf_to_gguf.py` y `convert_lora_to_gguf.py` y el paquete `gguf-py`. Esta compilado contra Ubuntu 26.04 (glibc 2.43) y requiere esa version o superior; no funciona en Graviton anteriores (m7g/m6g) porque el binario se genera con `-mcpu=neoverse-v2`.

## Capacidades

- Inferencia de modelos en formato GGUF sobre CPU ARM64, sin GPU, usando el backend GGML optimizado para Neoverse-V2.
- Servidor HTTP compatible con la API de llama.cpp mediante `llama-server`, apto para exponer un endpoint de chat o completions.
- Ejecucion por linea de comandos con `llama-cli` para pruebas interactivas y scripts.
- Medicion de rendimiento con `llama-bench` (tokens por segundo, latencia de prompt y de generacion).
- Cuantizacion de modelos con `llama-quantize` a distintos niveles GGUF (Q4, Q5, Q8, etc., segun soporte de la version compilada).
- Division y fusion de ficheros GGUF con `llama-gguf-split`.
- Evaluacion de perplejidad con `llama-perplexity`.
- Tokenizacion y manipulacion de metadatos GGUF con `llama-tokenize` y `llama-gguf`.
- Soporte multimodal a traves de `llama-mtmd-cli` (interfaz de linea de comandos para modelos multimodales en GGUF).
- Conversion de pesos de Hugging Face a GGUF y de adaptadores LoRA a GGUF mediante los scripts incluidos.

## Casos de uso

- Despliegue de inferencia en CPU sobre AWS Graviton4: en instancias m8g/m8gd sin GPU, se arranca `llama-server` con un GGUF cuantizado y se expone un endpoint compatible con la API de llama.cpp para integrarlo en servicios internos, aprovechando el coste por hora inferior de las instancias ARM frente a las x86 con GPU.
- Prototipado rapido en entornos ARM64: un equipo que desarrolla en instancias Graviton puede validar prompts, plantillas y parametros de muestreo con `llama-cli` sin compilar llama.cpp desde cero ni gestionar toolchains.
- Generacion de cuantizaciones en el propio nodo de destino: con `llama-quantize` y `convert_hf_to_gguf.py` se convierte un modelo de Hugging Face a GGUF y se cuantiza en la misma instancia m8g, evitando transferir pesos grandes entre regiones.
- Benchmarking de hardware: `llama-bench` permite medir tokens por segundo y latencia de prompt en Graviton4 con distintas cuantizaciones, util para decidir el tamano de instancia y el nivel de cuantizacion antes de pasar a produccion.
- Pipelines de evaluacion de calidad: `llama-perplexity` sirve para comparar el impacto de la cuantizacion sobre la perplejidad de un modelo concreto antes de desplegarlo.
- Servicio de inferencia por lotes en CPU: para tareas de clasificacion, resumen o extraccion sobre volumenes moderados, un despliegue CPU-only en m8g puede ser suficiente y evita el coste de GPU dedicada.
- Integracion en imagenes de contenedor: al usar rpath `$ORIGIN`, el paquete se puede copiar dentro de una imagen Docker basada en Ubuntu 26.04 y ejecutar sin configuracion adicional de librerias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de tokens por segundo, latencia ni comparaciones con otras plataformas; el rendimiento dependera del modelo GGUF cargado, del nivel de cuantizacion y del numero de vCPU de la instancia m8g/m8gd utilizada.

## Requisitos de hardware

- CPU: AWS Graviton4 (Neoverse-V2) en instancias m8g o m8gd. No funciona en m7g ni m6g por el flag `-mcpu=neoverse-v2`.
- Sistema operativo: Ubuntu 26.04 o superior, con glibc 2.43 o superior.
- Dependencias de sistema: `libgomp1`, `libssl3` y `libcurl4`, instalables con `sudo apt-get install -y libgomp1 libssl3 libcurl4`.
- VRAM: no aplica; la inferencia es exclusivamente en CPU y usa memoria RAM del sistema.
- GPU: no requerida ni utilizada.
- Memoria RAM: no especificada en la informacion disponible; dependera del tamano del modelo GGUF y de la cuantizacion elegida.
- Opciones de despliegue incluidas: `llama-server` (HTTP), `llama-cli` (linea de comandos), `llama-bench` (benchmark), `llama-mtmd-cli` (multimodal).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|
| llama.cpp-aws-m8g-graviton4-cpu (este repo) | Binarios precompilados de llama.cpp | AWS Graviton4, Ubuntu 26.04, glibc 2.43 | MIT | Hugging Face, 0 descargas |
| llama.cpp oficial (ggml-org/llama.cpp) | Codigo fuente y releases | Multiples plataformas, compilacion local | MIT | GitHub |
| Distribuciones precompiladas para x86 con AVX2/AVX-512 | Binarios de llama.cpp | CPU x86-64 | MIT | Repositorios de terceros |

La comparacion con modelos de lenguaje no procede porque este repositorio no contiene pesos. Frente al codigo fuente oficial, la ventaja es la compilacion ya optimizada para Neoverse-V2 y la ausencia de toolchain; la desventaja es la dependencia estricta de Ubuntu 26.04 y glibc 2.43, y la falta de mantenimiento visible (un unico commit, sin descargas ni likes).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos ni parametros; cualquier capacidad de generacion depende del GGUF que el usuario cargue por separado.
- Dependencia estricta de glibc 2.43 (Ubuntu 26.04) o superior; en distribuciones mas antiguas el binario no arrancara.
- Incompatible con Graviton m7g y m6g por la compilacion con `-mcpu=neoverse-v2`.
- Requiere instalar manualmente `libgomp1`, `libssl3` y `libcurl4`.
- El repositorio registra 0 descargas y 0 likes, y el commit base `9a278b0` puede quedar desactualizado respecto a master; no hay garantia de mantenimiento ni de actualizaciones de seguridad.
- Al ser binarios precompilados de un tercero, conviene verificar la procedencia y, si es posible, reconstruir desde el commit indicado antes de usarlos en produccion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no hay garantias implicitas.
- No se han publicado datos de rendimiento, por lo que el dimensionamiento de instancias debe hacerse con `llama-bench` en el entorno real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DumAcc000111/llama.cpp-aws-m8g-graviton4-cpu
- Repositorio oficial de llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit base de la compilacion: `9a278b0` (rama master de ggml-org/llama.cpp)
- Documentacion de instancias AWS Graviton: https://aws.amazon.com/ec2/graviton/
