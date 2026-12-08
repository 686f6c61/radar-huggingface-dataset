# galinilin/La-Proteina-uncond-notri-safetensors

## Resumen

La-Proteina es un modelo generativo de proteinas desarrollado por NVIDIA (Geffner, Didi et al., presentado en ICLR 2026) que genera de forma conjunta secuencia y estructura atomica completa mediante un modelo de flujo parcialmente latente. La arquitectura separa el esqueleto (backbone), que se modela de forma explicita, del resto de atomos, que viven en latentes por residuo decodificados por un autoencoder emparejado. Este repositorio concreto, publicado por el usuario galinilin, no es un modelo nuevo sino una conversion de formato: los mismos pesos del checkpoint oficial `nvidia/NV-La-Proteina-Ucond-v1` (variante incondicional `LD1_ucond_notri_512`, hasta 500 residuos) reempaquetados como safetensors limpios, sin estado de optimizador ni dependencias de OmegaConf.

La relevancia practica es de infraestructura: los `.ckpt` originales de NVIDIA (2,93 GB y 4,10 GB) no cargan con `weights_only=True` en torch ≥ 2.6 porque arrastran clases de OmegaConf y `typing.Any`. Esta conversion reduce 7,03 GB de pickles a 2,68 GB de pesos puros, verifica tensor a tensor la equivalencia y demuestra salidas bit-identicas en coordenadas frente al original. El modelo tiene 414,58 M de parametros en el denoiser (que incluye el autoencoder) y 256,18 M en el autoencoder aislado, con un total de 1.222 y 765 tensores respectivamente.

Es relevante ahora porque elimina una friccion real de despliegue en pipelines de diseno de proteinas: carga en 1,8 s frente a 20,1 s de los pickles, y permite cuantizacion directa en fp16, bf16, int8 y nf4 con deriva estructural medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de flujo parcialmente latente (flow matching) con autoencoder emparejado; backbone explicito y resto de atomos en latentes por residuo |
| Parametros totales | 414.581.248 (denoiser + autoencoder); 256.178.432 (autoencoder aislado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; genera hasta 500 residuos (`LD1_ucond_notri_512`) |
| Tipos de cuantizacion | fp32 (original), fp16, bf16, int8 weight-only (torchao), nf4 (bitsandbytes) |
| Idiomas soportados | no disponible (modelo de proteinas, no de lenguaje) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (1.222 y 765 tensores), con `bundle.json` de configuracion y procedencia |

## Arquitectura y entrenamiento

La-Proteina emplea un modelo de flujo (flow matching) parcialmente latente: el esqueleto proteico se representa de forma explicita y el resto de la estructura atomica se comprime en latentes por residuo que un autoencoder emparejado decodifica a coordenadas. El denoiser se construye con las clases `Proteina` y `AutoEncoder` del repositorio upstream `NVIDIA-BioNeMo/la-proteina` (Apache-2.0). La variante aqui publicada es la incondicional `LD1_ucond_notri_512`, que genera hasta 500 residuos sin condicionamiento externo.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o composicion en la informacion proporcionada. Lo que si documenta esta conversion es el proceso de verificacion: cada tensor de ambos ficheros se leyo de vuelta y se comparo con los pickles originales (1.222 y 765 tensores identicos, sin claves faltantes ni extra), y en una T4 con la misma semilla y la receta de 400 pasos a longitudes 100 y 200 las coordenadas resultaron bit-identicas (diferencia absoluta maxima 0,0 A) y los tipos de residuo coinciden exactamente. El autoencoder dentro de `LD1_ucond_notri_512` es bit-identico a `AE1_ucond_512`. Se descartaron `optimizer_states`, `lr_schedulers`, `callbacks` y `loops`.

## Capacidades

- Generacion conjunta de secuencia y estructura atomica completa de proteinas (coordenadas `[n, 37, 3]` y tipos de residuo `[n]`).
- Generacion incondicional de proteinas de hasta 500 residuos.
- Muestreo por flow matching con receta de 400 pasos y `self_cond: true`.
- Determinismo: dos ejecuciones separadas en fp32 producen ficheros PDB byte-identicos.
- Compatibilidad con cuantizacion en memoria (fp16, bf16, int8, nf4) con deriva estructural medida.
- No soporta tool calling, function calling, agentes ni capacidades multilingues: es un modelo de proteinas, no de lenguaje.

## Casos de uso

- **Diseno de proteinas de novo in silico**: generar candidatos estructurales de hasta 500 residuos sin condicionamiento, usando la receta de 400 pasos, para cribados posteriores con herramientas de plegado y docking.
- **Generacion de librerias de proteinas sinteticas**: producir lotes (`nsamples` por llamada) de proteinas con estructura atomica completa para enriquecer datasets de entrenamiento de otros modelos o para experimentos de biologia sintetica.
- **Prototipado en hardware consumer**: con nf4 el modelo ocupa 207 MiB de estado y un pico de 0,86 GiB a 100 residuos, lo que permite iterar en una GPU de gama media o incluso en una T4 de Colab.
- **Validacion de pipelines de plegado**: usar las proteinas generadas, con CA-CA de 3,816 A y Rg de 13,00 A, como entradas controladas para probar herramientas de prediccion de estructura y detectar regresiones.
- **Investigacion en generacion condicional frente a incondicional**: servir como linea base incondicional (`LD1_ucond_notri_512`) contra la que comparar variantes condicionadas del mismo modelo.
- **Despliegue en produccion con fp16**: cargar en 1,8 s con fp16 (791 MiB, 34,7 s para 8 proteinas de 100 residuos, 1,7x mas rapido que fp32) en servicios que necesiten generar estructuras bajo demanda con baja latencia de arranque.
- **Reproducibilidad de experimentos**: dado que fp32 produce PDB byte-identicos entre ejecuciones, sirve para publicar resultados reproducibles sin depender de los pickles originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de proteinas). La model card aporta mediciones de inferencia y calidad estructural en una T4 (8 proteinas por longitud, 400 pasos, semilla 5):

| Variante | Estado en disco | 8 x 100 residuos | Pico (100 / 200) | Deriva (100 / 200) | CA-CA (100) | Rg (100) | Contactos cercanos por residuo (100 / 200) |
|---|---|---|---|---|---|---|---|
| fp32 | 1582 MiB | 59,6 s | 2,17 / 4,01 GiB | — | 3,816 A | 13,00 A | 0,014 / 0,022 |
| fp16 | 791 MiB | 34,7 s | 1,36 / 2,96 GiB | 0,003 / 0,010 A | 3,816 A | 12,97 A | 0,015 / 0,021 |
| bf16 | 791 MiB | 81,2 s | 1,36 / 2,96 GiB | 0,042 / 0,788 A | 3,819 A | 12,95 A | 0,019 / 0,021 |
| int8 (torchao) | 404 MiB | 73,2 s | 1,03 / 2,87 GiB | 0,149 / 1,100 A | 3,821 A | 13,02 A | 0,014 / 0,014 |
| nf4 (bitsandbytes) | 207 MiB | 42,1 s | 0,86 / 2,70 GiB | 2,577 / 3,344 A | 3,815 A | 12,87 A | 0,024 / 0,032 |

La deriva es el RMSD de CA con la misma semilla frente a fp32. fp16 es practicamente gratis: mitad de tamano y pico, 1,7x mas rapido y misma proteina a 0,003 A. nf4 reduce el fichero al 13 % con distribuciones aun alineadas, a costa de un aumento pequeno de contactos cercanos.

## Requisitos de hardware

- **VRAM estimada**: 2,17 GiB de pico a 100 residuos y 4,01 GiB a 200 en fp32; 1,36 / 2,96 GiB en fp16 y bf16; 1,03 / 2,87 GiB en int8; 0,86 / 2,70 GiB en nf4.
- **GPU recomendadas**: cualquier GPU con al menos ~3 GiB libres para fp16 a 100 residuos; una T4 es suficiente para todas las variantes medidas. Para 200 residuos en fp32 se necesitan ~4 GiB.
- **Consumer GPU**: si, cabe en GPUs de gama media y en una T4 de Colab; nf4 permite incluso entornos muy limitados de VRAM.
- **Opciones de despliegue**: PyTorch nativo con las clases del repositorio upstream (`proteinfoundation.proteina.Proteina` y `proteinfoundation.partial_autoencoder.autoencoder.AutoEncoder`); cuantizacion con torchao (int8) y bitsandbytes (nf4); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- **Latencia y throughput**: 59,6 s para 8 proteinas de 100 residuos en fp32; 34,7 s en fp16; 81,2 s en bf16; 73,2 s en int8; 42,1 s en nf4. Carga de pesos en 1,8 s desde safetensors frente a 20,1 s desde los pickles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion documentada es contra los propios checkpoints originales de NVIDIA:

| Criterio | Este repositorio (safetensors) | `nvidia/NV-La-Proteina-Ucond-v1` (pickles `.ckpt`) |
|---|---|---|
| Formato | safetensors + `bundle.json` | Lightning `.ckpt` (pickles) |
| Tamano | 2,68 GB de pesos | 7,03 GB (incluye estado de optimizador) |
| Carga | 1,8 s | 20,1 s |
| Compatibilidad torch ≥ 2.6 | si (`weights_only=True`) | no |
| Salidas | bit-identicas en coordenadas y tipos de residuo | referencia |
| Licencia | nvidia-open-model-license | nvidia-open-model-license |

## Limitaciones y advertencias

- **Modelo incondicional**: no acepta condicionamiento (secuencia, estructura o funcion objetivo); para generacion condicionada hay que usar otras variantes de La-Proteina.
- **Limite de 500 residuos**: la variante `LD1_ucond_notri_512` no genera proteinas mas largas.
- **Licencia**: nvidia-open-model-license; revisar los terminos antes de uso comercial, ya que no es una licencia permisiva tipo Apache o MIT.
- **Dependencia del runtime upstream**: este repositorio solo reemplaza el formato de checkpoint; las clases `Proteina` y `AutoEncoder` viven en `NVIDIA-BioNeMo/la-proteina` (Apache-2.0) y hay que respetar dos detalles de configuracion: `local_latents.dim` se toma del autoencoder y el autoencoder debe adjuntarse al modelo tras la construccion.
- **Deriva con cuantizacion agresiva**: nf4 presenta una deriva de 2,577 A a 100 residuos y 3,344 A a 200, y un aumento de contactos cercanos (0,024 / 0,032 frente a 0,014 / 0,022 en fp32); no recomendable si se necesita fidelidad estructural estricta.
- **Repositorio no oficial**: es una conversion de un tercero (galinilin), no una publicacion de NVIDIA; la procedencia esta documentada en `bundle.json` con hashes, pero conviene verificar antes de produccion.
- **Sin datos de sesgo ni alucinacion**: al no ser un modelo de lenguaje, no aplican sesgos linguisticos, pero tampoco hay evaluacion publicada de calidad biologica de las proteinas generadas.
- **Sin informacion de entrenamiento**: no se dispone de datos sobre dataset, tokens ni proceso de RLHF/DPO en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/galinilin/La-Proteina-uncond-notri-safetensors
- Modelo base oficial: https://huggingface.co/nvidia/NV-La-Proteina-Ucond-v1
- Repositorio upstream (codigo, Apache-2.0): https://github.com/NVIDIA-BioNeMo/la-proteina
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper: Geffner, Didi et al., "La-Proteina", ICLR 2026 (referenciado en la model card; sin URL directa en la informacion disponible)
