# hikkian/Qwen4-35B-A3B-UD-IQ4_XS-Shura-Tartib-GGUF

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-Shura-Tartib-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B (Qwen) reempaquetada por el usuario hikkian mediante una tecnica de reordenacion de expertos denominada Shura Tartib (S2-PACK). No se trata de un modelo nuevo ni de un reentrenamiento: los pesos se copian byte a byte desde la cuantizacion Unsloth UD-IQ4_XS, pero se permutan los 256 expertos enrutados de cada una de las 40 capas MoE en orden [hot | cold] segun su frecuencia de activacion. El objetivo es permitir que un PC de consumo con 16 GB de VRAM y 32 GB de RAM ejecute el modelo completo de 20,52 GB sin perdida de calidad (KL identica al baseline).

El modelo base Qwen4-35B-A3B es un transformer MoE con 35 000 millones de parametros totales y 3000 millones activos (top-8 de 256 expertos por capa), desarrollado por el equipo Qwen. Esta variante GGUF esta pensada para el motor shura.cpp, un fork de llama.cpp del mismo autor que implementa colocacion horizontal sin duplicados (D-1) y gestion de memoria mediante mmap y MADV_DONTNEED.

La relevancia actual radica en que demuestra una via alternativa al offloading clasico por capas: en lugar de enviar capas enteras a CPU/RAM, mantiene en VRAM los expertos mas frecuentes de todas las capas y deja el resto en PageCache reclamable del SSD, reduciendo la RAM no reclamable a 1,1-1,5 GiB. El estado es experimental (diciembre de 2026) y el motor aun presenta timeouts en sesiones de agente multi-turno largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP (multi-token prediction) |
| Parametros totales | 35 000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3000 millones (top-8 de 256 expertos enrutados por capa) |
| Longitud de contexto | 128k (segun configuracion de prueba del autor) |
| Tipos de cuantizacion | GGUF IQ4_XS (UD-IQ4_XS de Unsloth); tabla engram Q8_0 y proyector vision F16 disponibles por separado |
| Idiomas soportados | no disponible (el autor mide en, ru y code en sus pruebas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards, 911 tensores: 881 core + 30 MTP blk.40.*) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 40 capas MoE, 256 expertos enrutados por capa y top-8 activos, lo que da 3000 millones de parametros activos sobre 35 000 millones totales. Incluye prediccion multi-token (MTP) con cabezas adicionales en blk.40.*, incorporadas en la actualizacion oficial de Qwen4/Unsloth del 7 de diciembre de 2026. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esos datos pertenecen a la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion de esta ficha no esta en el entrenamiento sino en el reempaquetado. Shura Tartib explota que la seleccion de expertos sigue una distribucion de Zipf marcada por dominio: un conjunto estatico global del 50 % de expertos mas calientes (128 de 256 por capa) cubre el 92,61 % de las llamadas en ruso, el 89,88 % en ingles y el 90,36 % en codigo (medido sobre 8192 tokens por slice en las 40 capas); el top-25 % cubre entre el 68,8 % y el 74,5 %. El reempaquetado permuta los expertos y routers en orden [hot | cold] byte a byte, sin recuantizar, y se combina con la colocacion horizontal D-1 de shura.cpp: los expertos calientes residen solo en VRAM en las 40 capas y los frios quedan respaldados por mmap de solo lectura en PageCache reclamable, con MADV_DONTNEED y POSIX_FADV_DONTNEED para liberar copias en RAM. El resultado declarado es cero escrituras a SSD y paridad KL exacta con el baseline UD-IQ4_XS.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B, con modo de pensamiento segun la configuracion del modelo original (etiquetas think).
- Generacion de codigo: el autor mide KL especificamente sobre el dominio code (96,25 % de coincidencia top-1 con la referencia Q8_0).
- Capacidades multilingues del modelo base; las pruebas del autor cubren ingles, ruso y codigo.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en esta ficha).
- Razonamiento multi-paso y uso como agente: el autor reporta una prueba inicial de 17 tareas agenticas con 14 de 16 prechecks no-judge superados (87,5 %) y cero cuelgues del motor.
- Prediccion multi-token (MTP) con ventana configurable (SHURA_MTP_WINDOW=32768 en las pruebas).
- Vision: el proyector mmproj-F16.gguf no se incluye en este repo y debe obtenerse del modelo base o de Unsloth; con el, el modelo admite entrada de imagenes.
- Tabla n-gram engram de 20B (--ple) disponible por separado para decodificacion asistida.

## Casos de uso

- Inferencia local en PC de consumo: ejecutar un MoE de 35B en una GPU de 16 GB (Radeon RX 7800 XT verificada) manteniendo los expertos calientes en VRAM y el resto en PageCache, con 59,5-67,6 tok/s declarados. Adecuado porque evita el offloading por capas que penaliza la mitad superior de la red.
- Asistente de codigo en estacion de trabajo: con contexto de 128k y buen comportamiento medido en dominio code (KL 0,04239 frente a referencia), sirve para autocompletado, refactorizacion y explicacion de repositorios dentro de un IDE local.
- Procesamiento de documentos largos en ingles o ruso: la ventana de 128k y las pruebas de KL en ambos idiomas permiten resumir y extraer informacion de contratos o informes sin enviar datos a la nube.
- Agentes multi-turno con tool calling: el modelo base soporta function calling; el autor valida 24 de 24 turnos de chat estables (2,75-4,37 s por turno) y una porcion agentica inicial, aunque con la advertencia de timeouts en sesiones largas por la ruta --tartib.
- Despliegue en entornos con RAM limitada: con solo 1,1-1,5 GiB de RAM no reclamable, cabe en maquinas de 32 GB compartidas con otros servicios, algo inviable con el baseline por capas (6,66 GiB).
- Laboratorio de investigacion sobre enrutamiento MoE: la permutacion [hot | cold] y las metricas de concentracion Zipf por idioma permiten estudiar politicas de cache de expertos y comparar estrategias de offloading.
- Servicio de traduccion o atencion al cliente bilingue ingles-ruso: los datos de KL y velocidad cubren explicitamente ambos idiomas, con latencia p99 de 45,3 ms en decodificacion bajo estres de memoria.

## Benchmarks y rendimiento

Calidad frente a logits de referencia Q8_0 (llama-perplexity --kl-divergence, -c 1024, 32 chunks, top-64):

| Configuracion | KL en (top-1) | KL ru (top-1) | KL code (top-1) |
|---|---|---|---|
| Unsloth UD-IQ4_XS (baseline) | 0,06398 ± 0,00104 (88,74 %) | 0,07285 ± 0,00094 (85,33 %) | 0,04249 ± 0,00111 (96,12 %) |
| Shura Tartib (S2-PACK) | 0,06399 ± 0,00103 (88,57 %) | 0,07264 ± 0,00095 (85,41 %) | 0,04239 ± 0,00112 (96,25 %) |

Velocidad y huella de memoria (Ryzen 5 5600, RX 7800 XT 16 GB, 32 GB DDR4, Linux con zram):

| Modo | Contexto / profundidad | Decode | Prefill | RAM no reclamable | VRAM libre minima |
|---|---|---:|---:|---:|---:|
| Layer-split baseline (IQ3_XXS, mmproj) | 128k / 28k | 38,7 tok/s | 1127 tok/s | 6,66 GiB | 1,84 GiB |
| S2 sin ordenar (UD-IQ4_XS, MTP n=1, mmproj) | 128k / 28k (ub 2048) | 43,36 tok/s | 874,6 tok/s | 1,26 GiB | ~2,4 GiB |
| Shura Tartib (S2-PACK, QSA_ROWS, MTP n=3, mmproj) | 128k / 28k | 59,5-67,6 tok/s | no disponible en el extracto | 1,1-1,5 GiB | no disponible en el extracto |

Prueba de estres con cgroup de 7G (MemorySwapMax=0, 9,83 GiB de page steals forzados): 57,40 tok/s en ruso (p99 45,3 ms) y 53,62 tok/s en code (p99 42,6 ms), con cero pausas superiores a 250 ms. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB verificados con el modelo completo de 20,52 GB gracias a la colocacion horizontal; se reservan ~1,5 GiB para el escritorio en las pruebas del autor.
- RAM: 32 GB DDR4 suficientes; solo 1,1-1,5 GiB no reclamables, el resto en PageCache reclamable.
- GPU verificada: Radeon RX 7800 XT (gfx1101) con el motor shura.cpp. No hay datos de rendimiento en GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- CPU: Ryzen 5 5600 en las pruebas; el diseno reduce la dependencia de ejecucion en CPU frente al layer-split, pero no se publican requisitos minimos de CPU.
- Almacenamiento: SSD con los shards GGUF mapeados en solo lectura; cero escrituras durante inferencia.
- Despliegue: motor shura.cpp (fork de llama.cpp del autor, version v1.1.1 en las pruebas). Compatibilidad con llama.cpp estandar, Ollama, vLLM o TGI: no disponible; el reordenamiento de expertos requiere presumiblemente el motor shura.cpp.
- Latencia: 2,75-4,37 s por turno en chat multi-turno; prefill de 874,6 tok/s en el modo S2 sin ordenar.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Shura Tartib IQ4_XS) | 35B | 3B | 128k | Apache-2.0 | GGUF 20,52 GB, requiere shura.cpp, estado experimental |
| Qwen4-35B-A3B UD-IQ4_XS (Unsloth) | 35B | 3B | 128k | Apache-2.0 | Mismo tamano; offloading por capas, 38,7-43,36 tok/s y 6,66 GiB de RAM no reclamable en las pruebas |
| Qwen4-35B-A3B (modelo base, BF16) | 35B | 3B | 128k | Apache-2.0 | Pesos completos; requiere hardware muy superior al de consumo |

No se dispone de datos de benchmarks estandar ni de comparaciones con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental (10 de diciembre de 2026): la ruta del motor --tartib ha mostrado timeouts en sesiones de agente multi-turno largas que la ruta estandar no presenta; la evaluacion completa de 121 tareas esta pendiente.
- Las cifras de velocidad estan medidas en una unica maquina (Ryzen 5 5600, RX 7800 XT, 32 GB DDR4) y no deben extrapolarse sin validacion propia.
- El reempaquetado depende de shura.cpp; no hay evidencia de que funcione con llama.cpp estandar u otros motores, lo que limita la portabilidad.
- La tabla engram Q8_0 (--ple) y el proyector de vision mmproj-F16.gguf no se incluyen en este repositorio y deben descargarse por separado; sin ellos se pierden la decodificacion asistida y la vision.
- Riesgo de alucinacion y sesgos del modelo base: no disponible en la informacion proporcionada; deben consultarse en la model card de Qwen/Qwen4-35B-A3B.
- Cobertura idiomatica: las pruebas del autor solo cubren ingles, ruso y codigo; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental y los timeouts documentados desaconsejan produccion sin pruebas propias.
- El rendimiento bajo presion de memoria depende de PageCache de Linux; en sistemas sin zram o con gestores de memoria distintos los resultados pueden degradarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hikkian/Qwen4-35B-A3B-UD-IQ4_XS-Shura-Tartib-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor shura.cpp: https://github.com/hikkian/shura.cpp
