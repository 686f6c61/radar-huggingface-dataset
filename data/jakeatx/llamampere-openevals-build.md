# jakeatx/llamampere-openevals-build

## Resumen

`jakeatx/llamampere-openevals-build` no es un modelo de lenguaje en sentido estricto, sino un paquete de runtime precompilado: distribuye el binario `llama-server` y las bibliotecas compartidas (`bin/*.so*`) extraidos de llamAmpere v0.9.6.3 (un fork de llama.cpp), compilados de forma nativa para GPU Blackwell con arquitectura `sm_120a` y CUDA 12.8.93. El repo lo publica el usuario jakeatx con licencia MIT y un tamano de 0,2 GB (tarball de 225 MB).

Su relevancia es acotada pero tecnica: incorpora dos parches especificos para Blackwell que no estan en la etiqueta v0.9.6.3, orientados a evitar un bug de generacion de codigo de `ptxas 12.8.93` en `sm_120a` y a corregir una inversion de orden de liberacion en un pool LIFO de `mmq.cu` cuando se activa FP4 nativo. El sufijo `openevals` indica que el build se preparo para un entorno de evaluacion concreto, no que el paquete contenga pesos de un modelo.

No hay pesos, tokenizador, configuracion de arquitectura ni datos de entrenamiento en la informacion proporcionada; todos los campos propios de un modelo deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un runtime precompilado (binario `llama-server` y bibliotecas `.so`), no un modelo con pesos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo GGUF que se cargue en el runtime) |
| Tipos de cuantizacion | no disponible en la model card; el codigo menciona soporte de FP4 nativo (`use_native_fp4`) en `ggml-cuda/mmq.cu` |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | No incluye pesos. El artefacto es un tarball `llamampere-v0.9.6.3-linux-x86_64-cuda128-sm120-openevals.tgz` (225 MB) con binarios y `.so` |

## Arquitectura y entrenamiento

El paquete no entrena ni define un modelo. Se basa en llamAmpere v0.9.6.3, fork de llama.cpp sobre el commit base `5441bb79e50e897de6ece115d5dce69819080bca`, compilado nativamente para `sm_120a` con CUDA 12.8.93 sobre Ubuntu 22.04 y GCC 11.4.0, con `max GLIBC_2.34`, `RUNPATH=$ORIGIN` y enlazado dinamico contra `libcudart.so.12`, `libcublas.so.12` y `libcublasLt.so.12`. El autor lo declara compatible con la imagen `ghcr.io/ggml-org/llama.cpp:full-cuda-b13119`.

Los cambios sobre la etiqueta v0.9.6.3 son dos. Primero, se protegen 43 sitios de PTX inline `cp.async.*.L2::cache_hint` repartidos en 31 ficheros bajo `#if defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1200`, para esquivar un bug de `ptxas 12.8.93` en `sm_120a` que emite `LDGSTS.E.BYPASS.128 [R+UR0], desc[UR1]`. Segundo, se corrige una inversion de orden de liberacion en un pool LIFO en `ggml/src/ggml-cuda/mmq.cu:690-691`, que se disparaba al activarse FP4 nativo (`use_native_fp4`) en Blackwell `sm_120`. No hay informacion sobre datasets, tokens de entrenamiento ni tecnicas de alineacion, porque no hay modelo entrenado en el repositorio.

## Capacidades

- Servidor de inferencia HTTP (`llama-server`) para modelos en formato GGUF, con las capacidades que aporte el modelo cargado y no el paquete en si.
- Ejecucion en GPU Blackwell mediante CUDA 12.8 y kernels compilados para `sm_120a`.
- Soporte de FP4 nativo en las rutas de multiplicacion matricial cuantizada de `ggml-cuda`, con el parche de liberacion de memoria incluido.
- Distribucion autocontenida: `RUNPATH=$ORIGIN` permite resolver las `.so` junto al binario sin variables de entorno adicionales.
- Verificacion de integridad mediante SHA-256 publicado.
- Generacion de texto, razonamiento, codigo, vision, tool calling, agentes, modo thinking o capacidades multilingues: no disponibles, ya que dependen exclusivamente del modelo GGUF que se sirva con este runtime.

## Casos de uso

- Despliegue en GPU Blackwell: usar el tarball para arrancar `llama-server` en tarjetas `sm_120` sin compilar llama.cpp desde fuente con CUDA 12.8, evitando el bug de `ptxas` documentado por el autor.
- Reproducibilidad de evaluaciones: el sufijo `openevals` y el SHA-256 fijo permiten fijar una version exacta del runtime en pipelines de evaluacion comparativa de modelos GGUF.
- Entornos contenedorizados: la compatibilidad declarada con `ghcr.io/ggml-org/llama.cpp:full-cuda-b13119` y `max GLIBC_2.34` facilita integrar el binario en imagenes Ubuntu 22.04 sin recompilacion.
- Inferencia con cuantizacion FP4: cargar modelos GGUF en FP4 aprovechando la ruta `use_native_fp4` corregida en `mmq.cu` para reducir huella de VRAM en Blackwell.
- Servicio local de API compatible con OpenAI: `llama-server` expone un endpoint HTTP que se puede consumir desde aplicaciones propias en la misma maquina o red interna.
- Pruebas de regresion de kernels CUDA: usar el parche de los 43 sitios `cp.async` como referencia para validar builds propios en `sm_120a`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no contener pesos, el paquete no tiene metricas de calidad propias; cualquier cifra de rendimiento dependeria del modelo GGUF cargado, del que no se aporta informacion. Tampoco se publican datos de latencia o throughput.

## Requisitos de hardware

- GPU: obligatoriamente Blackwell con arquitectura `sm_120` (el binario esta compilado para `sm_120a`); no funcionara en Ampere, Ada ni generaciones anteriores.
- VRAM: no disponible; depende del modelo GGUF y de la cuantizacion elegida al cargarlo.
- CUDA: 12.8.93, con `libcudart.so.12`, `libcublas.so.12` y `libcublasLt.so.12` presentes en el sistema.
- Sistema: Linux x86_64, Ubuntu 22.04 como referencia de compilacion, GLIBC maxima 2.34, GCC 11.4.0.
- Despliegue: `llama-server` incluido en el tarball; otras opciones como vLLM, Ollama o TGI no estan disponibles en este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto es un build de runtime y no un modelo, por lo que no hay comparacion directa en parametros, contexto o rendimiento. Como referencia de categoria, se podria comparar con las imagenes oficiales de llama.cpp (`ghcr.io/ggml-org/llama.cpp:full-cuda-b13119`), pero no hay datos de rendimiento en la informacion proporcionada para establecer una comparacion cifrada.

| Aspecto | llamampere-openevals-build | Imagen oficial llama.cpp CUDA | Alternativas comparables |
|---|---|---|---|
| Tipo | Runtime precompilado (tarball) | Imagen de contenedor | no disponible |
| Arquitectura objetivo | `sm_120a` (Blackwell) | Generica CUDA | no disponible |
| CUDA | 12.8.93 | No especificada en la informacion | no disponible |
| Licencia | MIT | No especificada en la informacion | no disponible |
| Benchmarks | No disponibles | No disponibles | no disponible |

## Limitaciones y advertencias

- No es un modelo: no hay pesos, tokenizador ni configuracion. Cualquier expectativa de "descargar y usar un LLM" es incorrecta.
- El binario esta compilado para `sm_120a`; ejecutarlo en GPUs no Blackwell provocara fallos o no arrancara.
- Depende de CUDA 12.8 y de bibliotecas del sistema con GLIBC no superior a 2.34; distribuciones mas antiguas o mas nuevas pueden requerir ajustes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni evidencia de uso en produccion.
- Los parches descritos son especificos de una version de `ptxas` (12.8.93); actualizar el toolkit CUDA puede invalidar su necesidad o introducir nuevas incompatibilidades.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma porque no hay modelo; esos riesgos recaen en el GGUF que se cargue.
- La licencia MIT cubre el paquete distribuido, pero no necesariamente los pesos que se usen con el; hay que verificar la licencia del modelo concreto por separado.
- El enlace web encontrado en la busqueda (documentacion de facturas Lightning, BOLT 11) no guarda relacion con este repositorio y no debe considerarse documentacion del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/jakeatx/llamampere-openevals-build
- Release de llamAmpere v0.9.6.3: https://github.com/JakeATX/llamAmpere/releases/tag/v0.9.6.3
- Imagen de contenedor referenciada: ghcr.io/ggml-org/llama.cpp:full-cuda-b13119
- Enlace sin relacion con el proyecto (resultado de busqueda no pertinente): https://docs.lightning.engineering/the-lightning-network/payment-lifecycle/understanding-lightning-invoices
