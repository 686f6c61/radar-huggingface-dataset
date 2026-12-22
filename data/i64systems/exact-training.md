# i64systems/exact-training

## Resumen

Exact training es un repositorio de Integer Compute Systems (ICS) que contiene las reglas aritméticas, el código de referencia en C y las implementaciones para Metal y CUDA necesarias para que un paso de entrenamiento produzca exactamente los mismos bits en distintas plataformas hardware. No es un modelo de lenguaje en sí, sino un conjunto de artefactos de entrenamiento reproducible: el README documenta que dos pasos de Adam sobre los 98.295.808 escalas de bloque de Muse Glimmer 1.5 30B INT4 de Meta terminan con los mismos valores en un Apple M4, una A10, una L40S, una A100 y una CPU x86, con el mismo SHA-256 en cada etapa registrada.

El problema que resuelve es la no determinación de la suma en coma flotante: el orden de las operaciones depende del dispositivo, de modo que dos ejecuciones del mismo paso pueden divergir. La propuesta fija el orden mediante 32 sumas parciales con `fma`, un árbol de reducción fijo, un único redondeo por operación, gestión explícita de subnormales y un hash por etapa que permite localizar la primera divergencia. El repositorio incluye además una ejecución pequeña reproducible en segundos (11.200 pesos, 100 pasos) y una ejecución de 30B con pesos INT4 congelados y solo las escalas entrenables.

La relevancia actual es la reproducibilidad bit a bit en entrenamiento distribuido y entre proveedores de GPU, un requisito creciente para auditoría de modelos, depuración de divergencias y validación de implementaciones. El repositorio está publicado con licencia Apache 2.0 y su tamaño es de 0,0 GB, es decir, contiene código, documentación y registros, no pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de aritmética y código de entrenamiento determinista (referencia en C, kernels Metal y CUDA, build WebAssembly) |
| Parametros totales | No disponible (no es un modelo; el run de 30B entrena 98.295.808 escalas de bloque sobre 52 capas de Muse Glimmer 1.5 30B INT4) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las secuencias de entrenamiento del run de 30B son de 8 tokens; el gradiente más largo comparado con la referencia tiene 177 tokens) |
| Tipos de cuantizacion | No disponible (el run de 30B opera sobre pesos INT4 con códigos congelados y escalas por grupo de 256 pesos) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; el run de 30B descarga safetensors de Muse Glimmer 1.5 30B INT4) |

## Arquitectura y entrenamiento

El núcleo técnico es un conjunto de reglas aritméticas documentadas en `LAW.md` que cubren forward, backward y optimizador. La suma se organiza en 32 sumas parciales: el término k se acumula siempre en la suma parcial k mod 32 mediante una `fma`, y un árbol fijo combina las 32. Un dispositivo puede repartir el trabajo como quiera siempre que no divida ninguna suma parcial. Cada operación tiene un único redondeo, `fma` se usa solo donde las reglas lo indican, los compiladores no pueden contraer ni reordenar operaciones, y `exp` se implementa como una secuencia fija de operaciones en lugar de usar la del sistema.

Los subnormales se conservan de forma explícita: la GPU de Apple los convierte a cero, por lo que los kernels Metal usan sus unidades de coma flotante solo cuando el resultado es seguro normal y recurren a aritmética entera en el resto. Sin esta protección, 50.772 de 1.048.576 casos aleatorios de `fma` daban resultados distintos en el M4. Cada etapa (logits, gradiente, estado del optimizador y pesos) se hashea en cada paso, de modo que una ejecución divergente identifica la primera etapa que difiere.

En el run de 30B, la GPU calcula logits y gradiente una secuencia cada vez, mientras que la suma sobre el batch, Adam y los hashes se ejecutan en la CPU host. El gradiente atraviesa siempre las 52 capas; los códigos INT4 permanecen congelados y lo que se entrena es la escala de cada grupo de 256 pesos. En el run pequeño, todas las etapas se ejecutan en GPU salvo dos potencias en Adam y los hashes. El repositorio incluye `ref/` con la referencia en C y `test/direction_real.py` para comparar el gradiente con PyTorch en binary64.

## Capacidades

- Entrenamiento determinista bit a bit: el mismo paso produce los mismos bits en Apple M4, A10, L40S, A100 y CPU x86.
- Ejecución de referencia en C, sin CUDA toolkit ni Python, sobre Linux, WSL2 o macOS.
- Kernels Metal para Apple Silicon y kernels CUDA para NVIDIA.
- Build en WebAssembly que ejecuta el mismo código C en el navegador sobre CPU, en unos 20 segundos.
- Verificación por hashes SHA-256 de logits, gradiente, estado del optimizador y pesos en cada paso.
- Ejecución pequeña reproducible (`sh run.sh`): entrena 11.200 pesos durante 100 pasos y compara su log con `rl/seed1.log`; la última línea esperada es `run bf5b44bf59e5cd72b8379a641881b9e2c93a8cd6a7d82a0dd4568ea7bdbb1053`.
- Ejecución de 30B con pesos INT4 congelados y escalas entrenables, con log de referencia en `receipts/30b.log` y hash de escalas tras el segundo paso `a3bbef926e80bc18a6961d73989dea4c1a4d43f213cee15b408552177ad97a3b`.
- Continuación de checkpoints entre dispositivos: el primer paso en M4 continuado en A10, L40S y A100 coincide con la ejecución que permaneció en M4.
- Reparto de un paso entre dispositivos: una secuencia en M4 y otra en GPU NVIDIA suma el mismo gradiente que una sola máquina.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de inferencia.

## Casos de uso

- Auditoría de reproducibilidad de entrenamientos: un equipo puede ejecutar el run pequeño o el de 30B y comparar los SHA-256 por etapa con los registros publicados para verificar que su pila de hardware y compilador reproduce los mismos bits, lo que permite certificar ejecuciones o detectar cambios no intencionados en kernels.
- Depuración de divergencias numéricas en entrenamiento distribuido: al hashear logits, gradiente, estado del optimizador y pesos en cada paso, un fallo de convergencia entre nodos se localiza en la primera etapa que difiere, en lugar de investigarse tras miles de pasos.
- Validación de kernels CUDA o Metal propios: los casos de `fma` y las comparaciones de gradiente del repositorio sirven como banco de pruebas para comprobar si una implementación respeta las reglas de redondeo y el tratamiento de subnormales.
- Formación y divulgación sobre aritmética de coma flotante: la página WebAssembly ejecuta el mismo código C en el navegador en unos 20 segundos, lo que permite mostrar en clase o en un artículo cómo el orden de las sumas cambia los resultados sin necesidad de GPU.
- Entrenamiento de escalas en modelos cuantizados INT4: el patrón de códigos congelados y escalas por grupo de 256 pesos entrenables es aplicable a ajuste de modelos cuantizados, con la garantía de que el resultado es reproducible entre proveedores de GPU.
- Integración en pipelines de CI: `sh run.sh` requiere solo un compilador de C y unos 10 segundos, por lo que puede ejecutarse en cada commit para detectar regresiones que rompan la reproducibilidad bit a bit.
- Comparación entre implementaciones: `test/direction_real.py` compara el gradiente con PyTorch en binary64 capa a capa; el error relativo máximo en las 416 matrices de pesos fue de 3.1e-6 con los códigos de activación propios, frente a diferencias de hasta 1.6e-2 cuando PyTorch redondea los códigos por su cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. El repositorio publica resultados de reproducibilidad y tiempos de ejecución, que se recogen a continuación.

| Prueba | Entrena | Dispositivos | Resultado |
|---|---|---|---|
| Dos pasos de Adam, batch de 2 secuencias de 8 tokens | 98.295.808 escalas, 52 capas | M4, A10, L40S, A100, CPU x86 | todas las etapas iguales |
| Un gradiente, 32 tokens | ninguno, solo gradiente | los cuatro anteriores, RTX 3090, RTX 3090 Ti, CPU | iguales |
| Primer paso en M4 continuado en cada tarjeta NVIDIA | capa 26, 1.890.304 escalas | M4 a A10, L40S y A100 | igual a la ejecución que permaneció en M4 |
| Un paso repartido, una secuencia en M4 y otra en NVIDIA | capa 26 | M4 con cada una de las tres | la suma coincide con el gradiente de un solo dispositivo |

| Ejecución | Tiempo | Hardware |
|---|---|---|
| Run pequeño (`sh run.sh`) | unos 10 s | compilador de C, Linux, WSL2 o macOS |
| Run de 30B, dos pasos más evaluación | 472 s | Apple M4 |
| Run de 30B, dos pasos más evaluación | 67 s | A100 |
| Run de 30B, dos pasos más evaluación | 267 s | 4 núcleos x86 con el código de referencia |
| Run de 30B | 1 min | tarjeta NVIDIA |
| Run de 30B | 8 min | Apple M4 |
| Run de 30B | 5 min | CPU x86 de 4 núcleos |
| Página en navegador | unos 20 s | WebAssembly sobre CPU |

## Comparativa con modelos similares

| Proyecto | Alcance | Hardware | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Exact training (ICS) | Reglas aritméticas, referencia en C, kernels Metal y CUDA, runs de 11.200 pesos y de 30B INT4 | M4, A10, L40S, A100, RTX 3090, RTX 3090 Ti, CPU x86 | Bits iguales por etapa en todas las pruebas; gradiente frente a PyTorch binary64 con error relativo máximo 3.1e-6 | apache-2.0 | Hugging Face, GitHub y Space en navegador |
| Mojolearn | Entrenamiento de un modelo de lenguaje de 162M parámetros durante 5.000 pasos por rutas distintas | Apple, NVIDIA y AMD, con un segmento compartido entre dos proveedores | Bits iguales en cada paso según el proyecto | no disponible | GitHub |
| OPEN-1B (Gensyn) | Entrenamiento reproducible a escala de 1B, según el paper arXiv:2609.17380 | no disponible | no disponible | no disponible | arXiv |

## Limitaciones y advertencias

- No demuestra que el modelo resultante sea mejor: los dos pasos sobre 16 tokens solo prueban la aritmética. La pérdida del primer batch bajó de 5.86 a 1.81 porque los pasos se ajustaron a esos tokens, y no se midió nada sobre texto reservado.
- Secuencias cortas: los pasos de entrenamiento de 30B usaron 8 tokens por secuencia y el gradiente más largo comparado con la referencia tiene 177 tokens.
- Pocas máquinas: una de cada tipo, solo NVIDIA y Apple. Las GPU de AMD e Intel no están probadas.
- La velocidad no está optimizada: 472 s en M4, 67 s en A100 y 267 s en cuatro núcleos x86 para dos pasos y la evaluación posterior.
- Igual no significa correcto: el gradiente es exacto para esta aritmética, pero otra implementación obtendrá otro. Con los códigos de activación propios, el error relativo máximo frente a PyTorch binary64 en las 416 matrices de pesos fue de 3.1e-6; cuando PyTorch redondea los códigos por su cuenta, algunas capas difieren hasta 1.6e-2 y ni siquiera sus propias versiones binary32 y binary64 coinciden entre sí.
- El repositorio no contiene pesos ni modelo entrenado: su tamaño es de 0,0 GB y el run de 30B exige descargar 14,4 GB de pesos de Muse Glimmer 1.5 30B INT4 y disponer de 24 GB de memoria.
- El build en navegador ejecuta el código C como WebAssembly sobre CPU y no dice nada sobre GPU.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; los pesos de Muse Glimmer 1.5 30B INT4 se rigen por la licencia de Meta, no por la de este repositorio.
- No hay información sobre sesgos, alucinación ni cobertura de idiomas porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/i64systems/exact-training
- Demo en navegador (Space): https://huggingface.co/spaces/i64systems/exact-training
- Modelo de referencia con pesos: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Revisión de pesos usada en el run de 30B: a40eef960bfbb0afd41ced4ba1fc168f46d968bf
- Mojolearn: https://github.com/mojolearn/mojolearn
- OPEN-1B (Gensyn): https://arxiv.org/abs/2609.17380
- Segundo paper citado en las etiquetas: arXiv:2502.19405 (sin URL directa en la información proporcionada)
- Documentación interna del repositorio: `LAW.md`, `RECEIPTS.md`, `rl/seed1.log`, `receipts/30b.log`, `ref/`, `test/direction_real.py`
