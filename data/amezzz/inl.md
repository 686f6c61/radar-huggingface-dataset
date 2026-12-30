# amezzz/InL

## Resumen

InL (Input Linear Layer) es un conjunto de checkpoints de inferencia, publicados por Bocheng Li y Linli Xu (Universidad de Ciencia y Tecnologia de China y State Key Laboratory of Cognitive Intelligence), que elimina la necesidad de classifier-free guidance (CFG) en Diffusion Transformers. Se trata de una capa linear ligera entrenada sobre backbones congelados (SiT-B/2, SiT-L/2, DiT-XL/2, SiT-XL/2, REPA-SiT-XL/2 y FLUX.2-klein-base-4B) que sustituye el paso de guiado por una transformacion en la entrada del bloque de caracteristicas.

El repositorio no redistribuye pesos de los backbones base: solo contiene los tensores `W` y `w_tmod` (EMA, en float32) de la capa InL. Para cada backbone, esto reduce el coste de inferencia al evitar el doble pase NFE que exige el CFG, logrando FIDs sin guiado competitivos en ImageNet 256x256 y resultados zero-shot en MS-COCO val2017 con FLUX.2-klein-4B.

Es relevante porque el guiado sin clasificador es uno de los cuellos de botella computacionales en pipelines de difusion de produccion: duplica las evaluaciones por paso. InL lo reemplaza por una capa de entre 0,89M y 11,80M de parametros, con licencia MIT sobre los pesos InL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InL: capa linear entrenada sobre backbones Diffusion Transformers congelados (DiT, SiT, REPA-SiT, FLUX.2-klein) |
| Parametros totales | 0,89M a 11,80M segun backbone (sit_b2: 0,89M; sit_l2: 1,44M; dit_xl2: 1,77M; sit_xl2: 1,77M; repa_sit_xl2: 1,77M; flux2_klein_4b: 11,80M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT (para los pesos InL; los backbones base mantienen sus licencias originales) |
| Formato de pesos | `.pt` (checkpoints PyTorch compatibles con `torch.load(..., weights_only=True)`); diccionario con dos claves `config` y `ema_inl` |

## Arquitectura y entrenamiento

InL es una capa linear aplicada en un bloque de caracteristicas intermedio (bloque 9 para SiT-B/2, 19 para SiT-L/2, 20 para FLUX.2-klein-base-4B, 22 para DiT-XL/2, SiT-XL/2 y REPA-SiT-XL/2) del backbone congelado. La capa aprende a reorientar la representacion de entrada de modo que la muestra generada se acerque a la distribucion condicional sin recurrir al guiado clasificador: el objetivo es emular el efecto del CFG mediante una transformacion lineal + modulacion temporal (`W` y `w_tmod`, almacenados como EMA tensores en float32).

Cada checkpoint incluye un hiperparametro por defecto $\alpha$ (0,85 en DiT-XL/2 y SiT-XL/2, 0,90 en REPA-SiT-XL/2, 1,00 en SiT-B/2 y SiT-L/2, y 0,35/0,50/0,65 en FLUX.2-klein-4B) que controla la intensidad de la modulacion. Los backbones base no se entrenan ni se redistribuyen; el entrenamiento se limita a la capa InL, dando tamanos de fichero entre 3,55 MB y 47,21 MB. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF/DPO (no aplica en modelos de difusion), ni el coste computacional total del entrenamiento de la capa.

## Capacidades

- Generacion de imagenes sin guiado clasificador (unguided) en difusion transformers: DiT, SiT, REPA-SiT y FLUX.2-klein.
- Reduccion de NFE: elimina el doble pase que exige CFG, manteniendo FID competitivo.
- Evaluacion zero-shot en FLUX.2-klein-4B sobre MS-COCO val2017 (5.000 prompts, 512x512, 32 pasos Euler = 32 NFE).
- Compatibilidad con schedulers DDPM (DiT-XL/2) y SDE (SiT y REPA).
- Modulacion con un hiperparametro $\alpha$ ajustable para intercambiar FID y generacion (GenEval 0,530-0,537 y DPG-Bench 80,71-81,03 segun $\alpha$).
- Integracion con `diffusers` para el backbone FLUX.2-klein-4B y con scripts propios (`sample.py`, `scripts/eval_repa.sh`).
- No soporta tool calling, agentes, vision ni idiomas: es una capa para generacion de imagenes.

## Casos de uso

- Generacion de imagenes sin CFG en produccion: usar `dit_xl2_inl.pt` con DiT-XL/2 y muestreo DDPM de 250 pasos, eliminando el doble pase NFE de CFG y reduciendo el coste por imagen a la mitad aproximadamente.
- Generacion en modelos FLUX.2 con presupuesto bajo de NFE: `flux2_klein_4b_inl.pt` permite 32 pasos Euler (32 NFE) zero-shot en MS-COCO, adecuado para pipelines con latencia estricta.
- Evaluacion academica reproducible de diffusion transformers: con los seis checkpoints se evaluan backbones como SiT-B/2, SiT-L/2, REPA-SiT-XL/2 y DiT-XL/2 sin guiado, con hashes SHA-256 por archivo.
- Fine-tuning ligero y prototipado: dado que InL es una capa de 0,89M-11,80M parametros sobre backbone congelado, puede aplicarse como alternativa a tuneo de gran escala en modelos de difusion.
- Pipelines de investigacion en generacion de imagenes condicional: el parametro $\alpha$ permite barrer calidad/fidelidad (por ejemplo, 0,35/0,50/0,65 en FLUX.2-klein) sin reentrenar.
- Benchmarking de nuevos backbones de difusion (DiT/SiT/REPA) respecto a la referencia FID sin guiado, reutilizando la capa InL en el bloque de caracteristicas correspondiente.
- Reduccion de latencia en despliegues con `diffusers` sobre FLUX.2-klein-base-4B: la capa se carga desde el checkpoint InL y sustituye a CFG en el bucle de denoising.

## Benchmarks y rendimiento

Resultados publicados en la informacion disponible:

| Checkpoint | Backbone | FID sin guia (paper) | FD DINOv2 |
|---|---|---|---|
| sit_b2_inl.pt | SiT-B/2 | 12,21 (28,06) | 381,4 |
| sit_l2_inl.pt | SiT-L/2 | 5,05 (13,66) | 157,3 |
| dit_xl2_inl.pt | DiT-XL/2 | 1,76 (9,36) | 64,0 |
| sit_xl2_inl.pt | SiT-XL/2 | 1,90 (8,54) | 80,4 |
| repa_sit_xl2_inl.pt | REPA-SiT-XL/2 | 1,32 (5,80) | 46,5 |
| flux2_klein_4b_inl.pt | FLUX.2-klein-base-4B (alpha=0,35) | 18,16 (23,20) | 232,4 |

Evaluacion en ImageNet 256x256 con 50.000 muestras, 250 pasos (250 NFE), DDPM en DiT-XL/2, SDE en SiT y REPA. Entre parentesis se indica el FID sin guiado del backbone base segun el paper.

En MS-COCO val2017 con FLUX.2-klein-base-4B (5.000 prompts, 512x512, 32 pasos Euler):

| Alpha | COCO FID | FD DINOv2 | GenEval | DPG-Bench |
|---|---|---|---|---|
| 0,50 | 19,10 | 229,5 | 0,530 | 80,71 |
| 0,65 | 20,35 | 235,7 | 0,537 | 81,03 |

## Requisitos de hardware

- Los checkpoints InL ocupan entre 3,55 MB y 47,21 MB; el requisito dominante es el del backbone base congelado.
- No se publican cifras de VRAM en la informacion disponible; orientativamente, DiT-XL/2 y SiT-XL/2 en 256x256 suelen requerir GPUs con al menos 16-24 GB de VRAM en bf16 para inferencia por lotes, y FLUX.2-klein-base-4B (4B parametros) es mas exigente.
- GPUs recomendadas: A100/H100 para evaluacion completa (50K muestras, 250 NFE), RTX 4090 o similares para experimentacion con lotes pequenos; no hay datos oficiales.
- El script de evaluacion de REPA usa `NGPUS=4` como valor por defecto, indicando despliegue multi-GPU.
- Opciones de despliegue proporcionadas: scripts oficiales `DiT/sample.py`, `SiT/sample.py`, `FLUX2/sample.py` y `scripts/eval_repa.sh`; para FLUX.2 se carga el backbone via `diffusers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a diffusion transformers en este repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparacion con backbones base sin guiado (segun los propios datos del paper) y con la alternativa de usar CFG estandar:

| Modelo / metodo | Parametros de la capa | FID sin guia (ImageNet 256) | NFE adicionales por CFG | Licencia |
|---|---|---|---|---|
| InL sobre REPA-SiT-XL/2 | 1,77M | 1,32 | no (evita el doble pase) | MIT (capa) |
| InL sobre DiT-XL/2 | 1,77M | 1,76 | no | MIT (capa) |
| Backbone base sin guia (REPA-SiT-XL/2) | 0 | 5,80 | no | upstream |
| Backbone base sin guia (SiT-XL/2) | 0 | 8,54 | no | upstream |
| Backbone base sin guia (SiT-B/2) | 0 | 28,06 | no | upstream |
| FLUX.2-klein-base-4B sin guia | 0 | 23,20 (COCO) | no | upstream |
| InL sobre FLUX.2-klein-4B (alpha=0,35) | 11,80M | 18,16 (COCO) | no | MIT (capa) |

No se dispone de comparativa directa con otros metodos de eliminacion de CFG (como destilacion o guiado aprendido) en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos InL no incluyen backbones: el usuario debe descargar DiT-XL/2, SiT-B/2, SiT-L/2, SiT-XL/2, REPA-SiT-XL/2 o FLUX.2-klein-base-4B desde sus fuentes originales y respetar sus licencias, que pueden ser distintas de MIT.
- La capa InL es especifica de cada backbone y bloque de caracteristicas: un checkpoint no es intercambiable entre backbones.
- El hiperparametro $\alpha$ debe seleccionarse por backbone; no se documenta una regla general de ajuste.
- Riesgos de sesgo y alucinacion: no aplica en el sentido de LLM, pero los backbones heredan los sesgos y calidad de sus datasets de entrenamiento originales (no detallados).
- No se documentan sesgos conocidos, restricciones por idioma ni metricas de seguridad en la informacion disponible.
- Evaluacion limitada a dominios academicos (ImageNet 256x256 y MS-COCO val2017); no se publican resultados en otros conjuntos ni con lotes grandes en produccion.
- El checkpoint FLUX.2-klein-4B se evalua zero-shot; los resultados de GenEval y DPG-Bench solo se reportan para $\alpha=0,50$ y 0,65.
- Licencia MIT solo cubre los checkpoints InL y la model card; no habilita el uso comercial de backbones con licencias restrictivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amezzz/InL
- Paper: https://arxiv.org/abs/2612.44509
- Project page: https://bc-li.github.io/InL/
- Codigo: https://github.com/bc-li/InL
- Backbones SiT: https://huggingface.co/nyu-visionx/SiT-collections
- Backbone FLUX.2-klein-base-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
