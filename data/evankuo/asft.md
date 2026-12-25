# evankuo/ASFT

## Resumen

ASFT (Android-Optimized Streaming Format for Tensors) es un formato de contenedor de pesos para modelos generativos de gran tamano pensado para ejecutarse en telefonos Android. Lo desarrolla el usuario de Hugging Face `evankuo` y su repositorio no contiene un modelo entrenado desde cero, sino los pesos cuantizados de MiniMax-H3 (y variantes derivadas como pi-H3 1.5 o Ref2VA) en formato INT4 W4A8, empaquetados para streaming capa por capa en un unico fichero `.asft`.

El problema que resuelve es que un modelo de 33B como MiniMax-H3 en INT4 ocupa aproximadamente 14,5 GB, lo que excede el presupuesto de RAM de un telefono y provoca que el LMKD (Low Memory Killer) de Android mate el proceso. ASFT organiza cada bloque DiT (ponderaciones, escalas de grupo, escalas SmoothQuant y SVDQuant rank-32 `lora_down`/`lora_up`) en un blob contiguo alineado a 4 KB, se transmite secuencialmente desde almacenamiento UFS y se expulsa de memoria en cuanto termina su ejecucion, manteniendo un RSS pico de aproximadamente dos capas mas las activaciones.

Es relevante porque un solo fichero alimenta cuatro backends heterogeneos en el mismo SoC: CPU ARM64 con `SDOT`, GPU Adreno por OpenCL, GPU Adreno por Vulkan 1.3 y NPU Hexagon V73 via QNN HTP. En un Snapdragon 8 Gen 2 (QCS8550) reduce el tiempo de generacion de video de 1h 36m 58s a 41m 19s, un 2,35x de mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: el repo empaqueta pesos MiniMax-H3 (DiT de video) en formato de contenedor `.asft` v2; el modelo base usa bloques DiT con `qkv_proj`, `out_proj`, `mlp.fc1` y `mlp.fc2` |
| Parametros totales | 33B en MiniMax-H3 / pi-H3 1.5 (50 capas, segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo es de generacion de video, no de texto) |
| Tipos de cuantizacion | INT4 W4A8 (pesos de 4 bits + activaciones de 8 bits); escalas FP16 por grupo (`half[K/256, N]`); SVDQuant con rango 32 y SmoothQuant |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.asft` v2 (contenedor propietario alineado a 4 KB); incluye conversor desde SafeTensors INT4 W4A8 |

## Arquitectura y entrenamiento

No hay detalles de entrenamiento en la informacion disponible: el repositorio no publica datos sobre tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO). MiniMax-H3 es un modelo DiT de generacion de video de 33B parametros; esta ficha describe el repositorio `evankuo/ASFT`, que redistribuye esos pesos cuantizados y la herramienta de conversion, no el modelo base.

La innovacion destacable es el propio contenedor: cabecera fija de 4 KB con estructura C (`ASFT0002`, dimensiones, `layers_offset`, `layer_stride` constante y `toc_offset`), sin parseo JSON; blobs por capa contiguos con alineacion de 4 KB y `layer_stride` constante; disposicion SoA pretranpuesta (`q_packed` en `uint4[K/32, N]`, `w_scale` en `half[K/256, N]`, `lora_up` en `half[32, N]`) y nibbles con desplazamiento binario `+8` para desempaquetado en una sola instruccion. El fichero integra tambien embeddings globales, AdaLN, normas y el decodificador RGB `SolH3DWDHead`, de modo que la generacion end-to-end no necesita ningun `.safetensors` adicional en tiempo de ejecucion.

## Capacidades

- Ejeccion capa por capa con `MADV_SEQUENTIAL` y `MADV_DONTNEED`/`posix_fadvise`, manteniendo un RSS pico constante de aproximadamente dos capas mas activaciones.
- Transmision a velocidad de almacenamiento UFS (unos 892 MB/s segun la model card).
- Ejecucion heterogenea desde un unico fichero en CPU ARM64 (`vdotq_s32` SDOT / `i8mm`), Adreno OpenCL (FP16 `mad()`, 439 GFLOPS), Adreno Vulkan 1.3 (INT8 `OpSDotAccSat`/dp4a, 443 GFLOPS) y NPU Hexagon V73 con QNN HTP (4 grafos HMX con `TileM=512`, cache de 3,2 MB, 4,41 TOPS y `cos = 0.999802` frente a FP32).
- Modo tri-motor: reparto simultaneo entre NPU, Vulkan y ARM64 con un 10 % de CPU libre.
- Generacion de video text-a-video con 50 capas, 2 o 4 pasos de sampling DWD, y variante `Ref2VA AnyFlow2` para generacion guiada por referencia; decodificacion RGB integrada.
- El repositorio incluye el conversor `converter/convert_to_asft.py` para transformar SafeTensors INT4 W4A8 y adaptadores LoRA a `.asft` v2.
- No se declara soporte de tool calling, agentes, vision general ni entrada de audio en la informacion disponible.

## Casos de uso

- Generacion de video local en Android: ejecutar MiniMax-H3 33B en un Snapdragon 8 Gen 2 a `1376x768` o `512x320` sin superar el presupuesto de RAM, gracias al streaming por capas y a la seccion de decodificador integrada en el mismo fichero.
- Aplicaciones de creacion multimedia offline: un editor de video movil puede generar clips de 22 fotogramas sin conexion, ya que no hace falta descargar pesos adicionales ni mantener el modelo residente.
- Portar modelos INT4 ya existentes a movil: `convert_to_asft.py` convierte un SafeTensors W4A8 y sus adaptadores LoRA en un `.asft` equivalente, habilitando el mismo backend heterogeneo sin reentrenamiento.
- Inferencia acelerada en NPU: el backend QNN HTP con `TileM=512` y LUT de 16 entradas permite descargar capas de atencion y MLP a la NPU con `cos = 0.999802` frente a FP32, adecuado para aplicaciones que requieren maxima velocidad de generacion.
- Investigacion sobre formatos de pesos moviles: comparar el rendimiento de SafeTensors, GGUF y ASFT bajo restricciones de memoria movil sirve como banco de pruebas para estudiar alineamiento, coalescencia y gestion de paginas.
- Evaluacion de cuantizacion W4A8 con SVDQuant en dispositivos de consumo: el repositorio expone las escalas SmoothQuant y las matrices `lora_down`/`lora_up` del rango 32, utiles para analizar la perdida de calidad por cuantizacion en modelos DiT de 33B.
- Integracion en pipelines de CI para validar conversiones: el conversion script permanente en el repo permite generar `.asft` y comprobar que la salida coincide con SafeTensors de referencia antes de empaquetar la aplicacion Android.

## Benchmarks y rendimiento

Resultados verificados por el autor en Qualcomm QCS8550 (Snapdragon 8 Gen 2), generacion end-to-end MiniMax-H3 / pi-H3 1.5 (33B, 50 capas, 2 pasos DWD), video `1376x768` de 22 fotogramas:

| Formato y runtime | Tiempo por capa DiT (bloques 1–46) | Total `1376x768` 22f | Mejora |
|---|---|---|---|
| INT4 `.safetensors` (CPU/OpenCL baseline) | 58,2 s / capa | 1h 36m 58s | 1,00x |
| `.asft` OpenCL W4A16 (680 MHz) | 39,0 s / capa | 1h 05m 05s | 1,49x |
| `.asft` Vulkan 1.3 W4A8 + ARM64 SDOT | 28,3 s / capa | 1h 00m 56s | 1,59x |
| `.asft` Tri-motor (Hexagon V73 NPU + Vulkan W4A8 + ARM64 SDOT, 10 % de CPU libre) | 15,5 s / capa | 41m 19s | 2,35x |

A `512x320` y 22 fotogramas, el tri-motor `.asft` tarda 1,85–2,38 s por capa y completa la generacion completa en dos pasos con 50 capas mas el decodificador RGB en 6m 25s. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) porque el repositorio no publica evaluaciones de calidad del modelo base.

## Requisitos de hardware

- VRAM o RAM pico: aproximadamente dos capas mas activaciones, gracias al streaming con expulsion inmediata. Un modelo completo en INT4 de 14,5 GB no puede residir en RAM Android, por eso ASFT exige solo unos pocos cientos de MB.
- Almacenamiento: 35,9 GB para el repositorio completo; los ficheros `.asft` individuales se transmiten a unos 892 MB/s desde UFS.
- Dispositivo probado: Qualcomm QCS8550 (Snapdragon 8 Gen 2) con Hexagon V73.
- GPU compatibles: Adreno con OpenCL (medido a 439 GFLOPS de FP16) o Vulkan 1.3 con soporte de `OpSDotAccSat` (443 GFLOPS). No se publican datos para Mali.
- NPU: Qualcomm Hexagon V73 con backend QNN HTP; no se declaran otros fabricantes.
- Compatibilidad con GPU de PC (A100, H100, RTX 4090): no disponible; el formato no esta validado en esas plataformas.
- Opciones de despliegue: motor de ejecucion y aplicacion Android en `scsonic/android-tela`. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, dado que el fichero es un contenedor propio y el modelo destino no es un LLM de texto.
- Latencia y throughput: entre 1,85 y 2,38 s por capa a `512x320` y 15,5 s por capa a `1376x768` en modo tri-motor sobre QCS8550.

## Comparativa con modelos similares

| Aspecto | `.safetensors` | `.gguf` | `.asft` v2 |
|---|---|---|---|
| Blobs por capa alineados a 4 KB | No (tensores dispersos) | No (monolitico) | Si (streaming de zancada constante) |
| RAM pico en modelos de 33B | Modelo completo (OOM) | mmap completo o parcial | Aproximadamente 2 capas + activaciones |
| Disposicion SoA pretranpuesta `[K/32, N]` | No (row-major `[N, K]`) | No (bloques AoS `Q4_K`) | Si (cargas GPU coalescidas de 128 bits) |
| Desempaquetado de nibbles | Unpack con signo | Subescalas complejas | Desplazamiento `+8` en una instruccion |
| Sobrecarga de cabecera | Parseo JSON | Metadatos KV variables | Cero (struct C de 4 KB fijo y TOC binaria) |
| Backends desde un solo fichero | No | CPU/GPU | ARM64 SDOT + OpenCL + Vulkan 1.3 + QNN HTP |

No se dispone de datos de comparacion frente a otros modelos generativos de video del mismo tamano (por ejemplo, variantes de Qwen-Image mencionadas en las etiquetas) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado sino un formato y pesos cuantizados; las cifras de rendimiento proceden de pruebas del autor en un unico SoC (QCS8550) y no han sido replicadas de forma independiente.
- Al ser una cuantizacion INT4 W4A8, se espera cierta perdida de calidad frente al modelo en FP16; la model card solo reporta similitud coseno en el backend NPU (`cos = 0.999802` frente a FP32), sin evaluaciones perceptuales del video generado.
- Los resultados positivos solo estan verificados en Hexagon V73 con QNN; en otros NPU o con Adreno/Mali por OpenCL el rendimiento puede caer entre 3 y 10 veces por accesos no coalescidos, segun la model card.
- El formato es propietario y requiere el motor `android-tela` o implementar un lector propio del struct C; no es compatible directo con ecosistemas como vLLM, llama.cpp u Ollama.
- Las etiquetas del repo mencionan `qwen-image` y `vulkan`, pero no hay ficheros de Qwen-Image en el inventario publicado; no se puede confirmar ese uso desde la informacion disponible.
- Licencia Apache-2.0 del repositorio: permite uso comercial y modificacion, pero conviene verificar la licencia del modelo base MiniMax-H3 antes de redistribuir derivados, algo que no se detalla en la model card.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia externa de estabilidad en produccion ni de reproduccion independiente.
- El pipeline de Hugging Face no esta declarado y los idiomas soportados no estan disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/evankuo/ASFT
- Motor de ejecucion y aplicacion Android: https://github.com/scsonic/android-tela
