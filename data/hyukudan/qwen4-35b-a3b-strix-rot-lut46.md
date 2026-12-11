# hyukudan/Qwen4-35B-A3B-strix-rot-lut46

## Resumen

Qwen4-35B-A3B-strix-rot-lut46 es un paquete de pesos auxiliares (sidecar) publicado por el usuario hyukudan para el motor de inferencia propio strix-halo-engine-lab, orientado a la GPU integrada AMD Radeon 8060S (arquitectura RDNA 3.5, target gfx1151) de los nodos Strix Halo. No es un modelo entrenado desde cero ni un checkpoint completo: son dos ficheros en formato rot-lut que sustituyen selectivamente determinadas matrices de un checkpoint base Qwen/Qwen4-35B-A3B (y de su variante con drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2), mientras el resto de tensores permanece en el checkpoint original.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), con 40 capas y 256 expertos enrutados por capa, ademas de un experto compartido y modulos de atencion de estado (ssm_out). El paquete reemplaza la cabeza de vocabulario, las matrices gate/up/down de los expertos enrutados y del experto compartido, y las proyecciones ssm_out por imagenes de 4 y 6 bits en el formato rot-lut, reduciendo el peso efectivo a unos 4,18 bits por parametro.

La relevancia de esta publicacion es acotada pero tecnica: demuestra una via de cuantizacion de muy bajo bit para hardware integrado AMD con ROCm/HIP, combinando rotacion Walsh-Hadamard, tablas de niveles no uniformes y escalas por grupo de 32 pesos, junto con decodificacion especulativa mediante un drafter DFlash2 de 5 capas tambien cuantizado. El estado declarado por el autor es experimental, tier TURBO y pre-merge, con la integracion de linea de comandos aun fuera de la rama principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); el paquete aplica formato rot-lut sobre matrices seleccionadas |
| Parametros totales | 35B (modelo base); el paquete contiene 33,10 B pesos en las matrices sustituidas |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | rot-lut 4-bit (8 niveles int8) y 6-bit (32 niveles int8); media de 4,1786 bits/peso en el pack objetivo y 4,1371 en el pack del drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .rotlut-pack (formato propietario del motor strix-halo-engine-lab); requiere checkpoint GGUF Q4_K y BF16 como fuente |
| Tamano del repo | 17,5 GB |
| Hardware objetivo | AMD Strix Halo, Radeon 8060S, gfx1151, ROCm/HIP |
| Motor de inferencia | strix-halo-engine-lab (binario strix-hip-decode-token) |
| Drafter especulativo | DFlash2 de 5 capas, 36 matrices de proyeccion en 4-bit |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: es un artefacto de cuantizacion post-entrenamiento. El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados por capa y un experto compartido, con modulos de atencion de estado (ssm_out) en 30 capas. Sobre ese checkpoint, el codificador de rot-lut aplica a cada bloque de entrada de 256 elementos una rotacion fija mediante matriz de Walsh-Hadamard, ajusta una tabla no uniforme de niveles int8 por matriz (8 niveles a 4 bits, 32 niveles a 6 bits) y asigna una micro-escala de cuarto de octava por grupo de 32 pesos mas una escala FP32 por fila de salida. La decodificacion evalua productos escalares enteros exactos en un orden de plegado FP32 fijo, de modo que los esquemas de fila unica, ventana y cohorte producen los mismos bits.

El pack objetivo (qwen4-bound-lut46) sustituye la cabeza de vocabulario output.weight, las 30.720 matrices de los bancos gate/up/down de los expertos enrutados (40 capas x 3 x 256 expertos) en 4 bits, y las 120 matrices del experto compartido mas 30 matrices ssm_out en 6 bits. El error relativo de pesos declarado por el codificador es de aproximadamente 0,67 % para las matrices de 4 bits y 0,047 % para las de 6 bits. El pack del drafter (qwen4-dflash2-lut4-36) cuantiza a 4 bits las 36 matrices de proyeccion del bloque DFlash2 de 5 capas (fc, q/k/v/o y gate/up/down), dejando los tensores candidate_selector en BF16. Cada pack lleva grabado el SHA-256 del checkpoint del que fue codificado y el cargador rechaza cualquier otro fichero. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, RLHF/DPO ni innovaciones del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva mediante el motor strix-hip-decode-token, con decodificacion greedy en las mediciones publicadas.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no verificados de forma independiente en esta publicacion).
- Decodificacion especulativa con drafter DFlash2 de 5 capas, que acelera la generacion aceptando candidatos del drafter.
- Cuantizacion de muy bajo bit (4,18 bits/peso efectivos) con productos escalares enteros exactos en hardware RDNA 3.5.
- Perfiles de ejecucion FAST, TURBO y EXACT; los packs con entradas de 4 bits solo se admiten bajo el perfil TURBO.
- Descubrimiento automatico de ficheros .rotlut-pack junto al directorio del drafter (solo en una rama no fusionada, bajo FAST y TURBO).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en nodos Strix Halo: desplegar Qwen4-35B-A3B en una GPU integrada Radeon 8060S reduciendo el peso de las matrices de expertos a 4,18 bits/peso, lo que permite mantener el modelo en memoria unificada sin GPU dedicada.
- Aceleracion de decodificacion con drafter especulativo: combinar el pack objetivo con el pack del drafter DFlash2 para generar 256 tokens con verificacion especulativa, adecuado en entornos de un solo nodo donde la latencia por token es critica.
- Experimentacion en cuantizacion de bajo bit sobre ROCm/HIP: servir como referencia reproducible del formato rot-lut (rotacion Walsh-Hadamard, tablas de niveles, micro-escalas) para investigadores que evaluen tecnicas de compresion en RDNA 3.5.
- Evaluacion de calidad de cuantizacion: comparar el error relativo de pesos (0,67 % a 4 bits, 0,047 % a 6 bits) frente a otras tecnicas y medir el impacto en la perplejidad del modelo base.
- Investigacion en decodificacion especulativa: usar el drafter cuantizado de 5 capas para estudiar la tasa de aceptacion de candidatos y el coste de verificacion en hardware integrado.
- Pruebas de integracion de motores propietarios: validar el binding de linea de comandos (--rot-lut-pack, --dflash-rot-lut) y el rechazo por SHA-256 en pipelines de CI del propio proyecto strix-halo-engine-lab.
- Reproduccion de mediciones: replicar las cifras publicadas (256 tokens, greedy, nodo Strix Halo, 2026-12-10) para auditar el rendimiento del motor antes de fusionar la rama Wave 5E.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de ejecucion del motor (nodo Strix Halo, Radeon 8060S, gfx1151, 2026-12-10, build pre-merge Wave 5E, decodificacion greedy, 256 tokens generados), sin cifras numericas de latencia o throughput en el extracto disponible, y sin resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- GPU: AMD Strix Halo con Radeon 8060S (gfx1151), un solo nodo. No hay soporte declarado para NVIDIA ni para otras GPU AMD.
- VRAM/memoria: el pack objetivo ocupa 17.348.063.264 B (16,2 GiB) y el del drafter 132.903.968 B (126,7 MiB). Ademas hay que sumar el checkpoint Q4_K y el BF16 fuente, que permanecen residentes; el autor advierte que el pack anade memoria, no la ahorra.
- Memoria unificada: al tratarse de una GPU integrada, la memoria es compartida con la CPU; el limite practico depende del nodo Strix Halo concreto.
- Despliegue: exclusivamente mediante strix-halo-engine-lab (binario strix-hip-decode-token) con ROCm/HIP. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Perfil: TURBO obligatorio para packs con entradas de 4 bits; el pack del drafter tambien funciona sin el pack objetivo en el perfil por defecto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-strix-rot-lut46 | 35B (3B activos) | no disponible | rot-lut 4/6-bit, 4,18 bits/peso | Apache 2.0 | Solo motor strix-halo-engine-lab, GPU Strix Halo |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | BF16/GGUF segun publicacion | Apache 2.0 (segun este repo) | Hugging Face, ecosistema estandar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B (3B activos) + drafter 5 capas | no disponible | safetensors BF16 | no disponible | Hugging Face, requiere motor compatible con DFlash2 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: tier TURBO, pre-merge. El binding de linea de comandos (--rot-lut-pack, --dflash-rot-lut) esta en la rama Wave 5E y no se ha fusionado a main.
- El pack objetivo cambia los bits del target y su veredicto de calidad gate v2 no se ha ejecutado; no hay validacion de calidad publicada.
- Dependencia estricta del checkpoint: el cargador rechaza cualquier fichero cuyo SHA-256 no coincida con el grabado. Hay que construir el GGUF BF16 con el conversor del proyecto y verificar el hash antes de usar.
- Los GGUF necesarios (BF16 y Q4_K) no se publican en el repo; hay que generarlos por separado.
- El pack anade memoria en lugar de ahorrarla: los tensores originales permanecen residentes junto al pack.
- El pack objetivo nunca se descubre automaticamente; debe nombrarse explicitamente en la linea de comandos.
- Sin soporte fuera de AMD Strix Halo y del motor propietario; no es portable a vLLM, llama.cpp ni otros runtimes.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones del checkpoint Qwen4-35B-A3B y del drafter DFlash2 antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyukudan/Qwen4-35B-A3B-strix-rot-lut46
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor strix-halo-engine-lab: https://github.com/hyukudan/strix-halo-engine-lab
- Especificacion del formato rot-lut: https://github.com/hyukudan/strix-halo-engine-lab/blob/main/docs/formats/rot-lut.md
- Conversor Qwen4: https://github.com/hyukudan/strix-halo-engine-lab/blob/main/tools/qwen4/convert.py
- Digests SHA-256: https://huggingface.co/hyukudan/Qwen4-35B-A3B-strix-rot-lut46/blob/main/SHA256SUMS.txt
