# galinilin/La-Proteina-uncond-notri-safetensors

## Resumen

La-Proteina es un modelo generativo de diseno de proteinas desarrollado por NVIDIA (Geffner, Didi et al., 2025) que genera de forma conjunta secuencias y estructuras atomicas completas mediante un modelo de flujo parcialmente latente. La arquitectura combina un backbone modelado de forma explicita con latentes por residuo que un autoencoder emparejado decodifica, lo que permite generar proteinas de hasta 500 residuos en modo incondicional. El modelo se distribuye originalmente como dos checkpoints de PyTorch Lightning (`.ckpt`) con estado de optimizador incluido, lo que complica su carga con versiones recientes de PyTorch.

Este repositorio de Hugging Face, publicado por el usuario `galinilin`, no es un modelo nuevo sino una conversion de los pesos originales de `nvidia/NV-La-Proteina-Ucond-v1` a formato safetensors, eliminando el estado de optimizador y los schedulers. Los tensores se copiaron uno a uno desde los pickles originales y se verifico que las salidas son identicas bit a bit a las del checkpoint original en una GPU T4. La relevancia practica es directa: reduce el peso en disco de 7,03 GB a 2,68 GB y el tiempo de carga de 20,1 s a 1,8 s, sin modificar ni cuantizar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de flujo parcialmente latente (flow matching) con backbone explicito y autoencoder de latentes por residuo |
| Parametros totales | 414.581.248 (denoiser + autoencoder en `LD1_ucond_notri_512.safetensors`); 256.178.432 (autoencoder solo en `AE1_ucond_512.safetensors`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; genera proteinas de hasta 500 residuos (`LD1_ucond_notri_512`) |
| Tipos de cuantizacion | fp32 (pesos almacenados), fp16 y bf16 (cast en memoria), int8 weight-only (torchao), nf4 (bitsandbytes) |
| Idiomas soportados | no disponible (modelo de proteinas, no de lenguaje) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (1.222 tensores en el denoiser, 765 en el autoencoder) |

## Arquitectura y entrenamiento

La-Proteina genera secuencia y estructura atomica de forma conjunta con un modelo de flujo parcialmente latente. El backbone de la proteina se modela de forma explicita, mientras que el resto de la estructura vive en latentes por residuo que un autoencoder emparejado decodifica a atomos. El denoiser (`nn.*`) y el autoencoder (`fm.autoencoder.*`) se empaquetan en el mismo fichero safetensors; el autoencoder incluido en `LD1_ucond_notri_512` es bit-identico al de `AE1_ucond_512`, por lo que para generacion incondicional el par publicado es en realidad un unico modelo.

El muestreo sigue la receta del repositorio upstream (`configs/inference_ucond_notri.yaml`): 400 pasos de integracion con `self_cond: true`. El modelo devuelve coordenadas por muestra con forma `[n, 37, 3]` (37 atomos por residuo) y tipos de residuo `[n]`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable es el esquema de latentes parciales: modelar explicitamente solo el backbone reduce el coste de generacion manteniendo la coherencia atomica completa tras la decodificacion.

## Capacidades

- Generacion incondicional de proteinas completas (secuencia y estructura atomica) de hasta 500 residuos.
- Generacion de coordenadas atomicas por residuo (37 atomos) y tipos de residuo en una sola pasada del modelo de flujo.
- Muestreo determinista: dos ejecuciones independientes en fp32 producen ficheros PDB identicos byte a byte con la misma semilla.
- Ejecucion en precision reducida: fp16, bf16, int8 weight-only y nf4 con degradacion controlada de la distribucion generada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Diseno de novo de proteinas incondicional: generar candidatos estructurales de 100 a 500 residuos sin condicionamiento externo, utiles como punto de partida en campanas de diseno computacional.
- Generacion de librerias estructurales para cribado: producir lotes de proteinas diversas con `nsamples` alto y filtrar por metricas geometricas (radio de giro, contactos cercanos) antes de pasar a metodos de docking o simulacion.
- Validacion de pipelines de diseno: usar el modelo como referencia determinista (misma semilla, mismo PDB) para comprobar que un pipeline de analisis estructural reproduce resultados.
- Investigacion en modelos de flujo para biomoleculas: el esquema de latentes parciales y el codigo upstream (Apache-2.0) sirven como base para experimentos de flow matching aplicado a proteinas.
- Despliegue en hardware modesto: con nf4 el modelo ocupa 207 MiB de pesos y 0,86 GiB de pico a 100 residuos, lo que permite ejecutar generacion en GPUs de consumo como una T4 o inferiores.
- Integracion en flujos de evaluacion de estructuras: cargar los safetensors en 1,8 s frente a 20,1 s de los pickles facilita iterar rapidamente en notebooks o scripts de evaluacion.
- Generacion de datos sinteticos para entrenamiento: producir proteinas con distribuciones controladas (CA-CA de 3,816 A, Rg de 13,00 A a 100 residuos en fp32) para aumentar datasets de estructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del repositorio si publica metricas de fidelidad y precision en una T4 (8 proteinas por longitud, 400 pasos, semilla 5):

| Variante | Estado almacenado | 8 x 100 residuos | Pico (100 / 200) | Deriva (100 / 200) | CA-CA (100) | Rg (100) | Contactos cercanos por residuo (100 / 200) |
|---|---|---|---|---|---|---|---|
| fp32 (estos ficheros) | 1582 MiB | 59,6 s | 2,17 / 4,01 GiB | — | 3,816 A | 13,00 A | 0,014 / 0,022 |
| fp16, cast en memoria | 791 MiB | 34,7 s | 1,36 / 2,96 GiB | 0,003 / 0,010 A | 3,816 A | 12,97 A | 0,015 / 0,021 |
| bf16, cast en memoria | 791 MiB | 81,2 s | 1,36 / 2,96 GiB | 0,042 / 0,788 A | 3,819 A | 12,95 A | 0,019 / 0,021 |
| int8 weight-only (torchao) | 404 MiB | 73,2 s | 1,03 / 2,87 GiB | 0,149 / 1,100 A | 3,821 A | 13,02 A | 0,014 / 0,014 |
| nf4 (bitsandbytes) | 207 MiB | 42,1 s | 0,86 / 2,70 GiB | 2,577 / 3,344 A | 3,815 A | 12,87 A | 0,024 / 0,032 |

La deriva es el RMSD de CA con la misma semilla frente a fp32; en una trayectoria de difusion la divergencia es esperable, por lo que las columnas de distribucion son las relevantes. fp16 reduce el tamano y el pico a la mitad, es 1,7 veces mas rapido y reproduce la misma proteina con 0,003 A de diferencia.

## Requisitos de hardware

- VRAM en fp32: pico de 2,17 GiB a 100 residuos y 4,01 GiB a 200 residuos.
- VRAM en fp16 o bf16: pico de 1,36 GiB a 100 residuos y 2,96 GiB a 200 residuos.
- VRAM en int8 weight-only: pico de 1,03 GiB a 100 residuos y 2,87 GiB a 200 residuos.
- VRAM en nf4: pico de 0,86 GiB a 100 residuos y 2,70 GiB a 200 residuos.
- GPU recomendadas: el autor valida en una NVIDIA T4; por consumo de memoria cabe en cualquier GPU de consumo con al menos 4 GiB en fp32 o 3 GiB en fp16/bf16. Para longitudes cercanas a 500 residuos se recomienda margen adicional (no se publican picos a 500 residuos).
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI. El despliegue se hace con PyTorch y las clases del repositorio upstream (`proteinfoundation.proteina.Proteina` y `proteinfoundation.partial_autoencoder.autoencoder.AutoEncoder`), cargando los safetensors con `safetensors.torch.load_file`.
- Latencia: 59,6 s para 8 proteinas de 100 residuos en fp32 y 34,7 s en fp16 sobre T4 (400 pasos de integracion). Carga de pesos: 1,8 s desde safetensors frente a 20,1 s desde los pickles.

## Comparativa con modelos similares

| Modelo | Parametros | Longitud maxima | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| La-Proteina (este repo) | 414,6 M (denoiser + AE) | 500 residuos | Incondicional | nvidia-open-model-license | safetensors en Hugging Face |
| NV-La-Proteina-Ucond-v1 (original) | 414,6 M | 500 residuos | Incondicional | nvidia-open-model-license | `.ckpt` pickles de PyTorch Lightning |
| AE1_ucond_512 (autoencoder aislado) | 256,2 M | 500 residuos | Codifica/decodifica latentes | nvidia-open-model-license | safetensors en este repo |

No se dispone de informacion sobre otros modelos comparables de generacion incondicional de proteinas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `nvidia-open-model-license` no es Apache-2.0: el codigo upstream si es Apache-2.0, pero los pesos tienen terminos propios que deben revisarse antes de uso comercial.
- El modelo es incondicional: no acepta prompts, condiciones estructurales ni especificaciones funcionales; no puede dirigirse hacia una funcion o familia proteica concreta.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto y no soporta tool calling ni agentes.
- Riesgo de artefactos estructurales: la cuantizacion nf4 incrementa los contactos cercanos por residuo (0,024 frente a 0,014 en fp32 a 100 residuos) y decodifica ligeramente menos atomos; para produccion se recomienda fp16 o fp32.
- La generacion requiere 400 pasos de integracion, lo que implica latencias de decenas de segundos por lote pequeno incluso en GPU.
- El repositorio solo reemplaza el formato del checkpoint, no el runtime: es obligatorio usar las clases del repositorio upstream y aplicar dos ajustes manuales en la configuracion (fijar `local_latents.dim` desde el autoencoder y adjuntar el autoencoder tras construir el modelo). Omitirlos produce errores de carga.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de calidad biologica de las proteinas generadas.
- El modelo se publica como base para investigacion; no hay garantia de que las proteinas generadas sean plegables o funcionales sin validacion experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/galinilin/La-Proteina-uncond-notri-safetensors
- Modelo base original: https://huggingface.co/nvidia/NV-La-Proteina-Ucond-v1
- Codigo upstream (Apache-2.0): https://github.com/NVIDIA-BioNeMo/la-proteina
- Paper (arXiv:2507.09466): https://arxiv.org/abs/2507.09466
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
