# gatheluck/asis-imagenet1k-linear-probes

## Resumen

`gatheluck/asis-imagenet1k-linear-probes` es una coleccion de 20 clasificadores lineales de ImageNet-1K entrenados sobre codificadores congelados (frozen encoders) de distintos metodos de vision por computador. No es un modelo generativo ni un modelo base: es un artefacto de evaluacion que empaqueta las cabezas de clasificacion (linear probes) asociadas a cada codificador del estudio "Revisiting Vision Model Baselines in the Deep Learning Era", publicado por el autor gatheluck.

El repositorio resuelve un problema practico de reproducibilidad: permite descargar unicamente las cabezas necesarias junto con un fichero `heads.json` que mapea cada clave a su ruta, dimension de caracteristicas, transformacion aplicada y hash SHA-256 de verificacion. Cada cabeza enlaza a la revision exacta del codificador correspondiente, de modo que se puede reconstruir la evaluacion completa sin ambiguedades de versionado.

La relevancia actual es metodologica: facilita comparar de forma homogenea metodos historicos de representacion visual (desde VAE y Context Prediction hasta I-JEPA, pasando por SimCLR, MoCo, BYOL, SwAV, MAE o iBOT) bajo un protocolo de linear probing estandarizado sobre ImageNet-1K. El repo ocupa 0,2 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (linear probes) sobre codificadores congelados de distintos metodos de vision |
| Parametros totales | no disponible (depende de cada cabeza; anchos de caracteristicas entre 50 y 9.216) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX documentadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors, con metadatos en `heads.json` |

## Arquitectura y entrenamiento

Cada entrada del repositorio es un clasificador lineal (una capa `F.linear` con peso y sesgo) que proyecta el vector de caracteristicas de un codificador congelado a 1.000 logits en el orden de clases de ImageNet-1K. Segun el metodo, la cabeza aplica una transformacion previa sobre las caracteristicas: identidad en la mayoria, normalizacion L2 en RotNet y batch normalization en MAE. Los anchos de caracteristicas varian entre 50 (VAE) y 9.216 (Jigsaw++), lo que refleja la diversidad de disenos de representacion de los metodos cubiertos.

Los codificadores subyacentes abarcan familias muy distintas: metodos generativos (VAE, Colorization), pretext tasks clasicas (Context Prediction, Jigsaw, RotNet, Jigsaw++), aprendizaje contrastivo (InstDisc, MoCo v1/v2/v3, SimCLR/v2, SwAV, SeLa), metodos sin negativos (BYOL, SimSiam, Barlow Twins) y enfoques masked o predictivos (MAE, iBOT, I-JEPA). Los resultados registrados provienen de la Figura 2 (v45) del estudio original y no se remidieron sobre el conjunto de validacion completo durante la exportacion. Para 19 cabezas se verifico que la puntuacion guardada coincide con el registro de evaluacion; RotNet usa una regla de seleccion distinta (checkpoint de la epoca 100, con 16,050% top-1 y 34,834% top-5 en validacion).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K a partir de caracteristicas preextraidas por un codificador congelado.
- Evaluacion estandarizada de representaciones visuales mediante linear probing.
- Verificacion de integridad de pesos mediante hash SHA-256 incluido en `heads.json`.
- Seleccion granular: descarga solo de las cabezas necesarias, no del paquete completo.
- Compatibilidad con PyTorch y safetensors; inferencia en CPU o GPU sin dependencias pesadas.
- Transformaciones de caracteristicas configurables por cabeza (identidad, L2, batch norm).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados academicos: cargar la cabeza y el codificador en la revision exacta enlazada para replicar el top-1 reportado en el estudio sin reentrenar nada.
- Comparacion de metodos de representacion visual: evaluar en un mismo protocolo de linear probing metodos historicos (MoCo v1, SimCLR, BYOL) frente a modernos (MAE, iBOT, I-JEPA) usando las cabezas ya entrenadas.
- Benchmarking de nuevos codificadores: sustituir el codificador por uno propio, extraer caracteristicas y entrenar una cabeza lineal comparable para situar el nuevo modelo en la escala del estudio.
- Docencia e investigacion: ilustrar como evoluciono la calidad de las representaciones visuales desde pretext tasks hasta masked image modeling con ejemplos ejecutables y ligeros.
- Auditoria de pipelines de evaluacion: usar los hashes y las notas de validacion del repositorio para comprobar que las features reproducen las registradas.
- Prototipado rapido de clasificadores: reutilizar una cabeza concreta como clasificador de 1.000 clases cuando ya se dispone del codificador correspondiente y no se quiere entrenar desde cero.

## Benchmarks y rendimiento

Resultados top-1 registrados en el estudio original (Figura 2, v45), con el protocolo de evaluacion propio de cada metodo:

| Codificador congelado | Clave de cabeza | Ancho | Transformacion | Top-1 (%) |
|---|---|---|---|---|
| VAE | `vae` | 50 | identity | 2,826 |
| Context Prediction | `context_prediction` | 4.096 | identity | 16,838 |
| Colorization | `colorization` | 512 | identity | 11,914 |
| Jigsaw | `jigsaw_puzzle` | 8.192 | identity | 4,744 |
| RotNet | `rotation_prediction` | 256 | l2 | 16,050 |
| Jigsaw++ | `jigsaw_puzzle_pp` | 9.216 | identity | 24,650 |
| InstDisc | `inst_disc` | 2.048 | identity | 36,084 |
| MoCo v1 | `mocov1` | 2.048 | identity | 59,002 |
| SimCLR | `simclrv1` | 2.048 | identity | 68,972 |
| MoCo v2 | `mocov2` | 2.048 | identity | 65,030 |
| SimCLRv2 | `simclrv2` | 2.048 | identity | 70,544 |
| SwAV | `swav` | 2.048 | identity | 73,734 |
| SeLa | `sela` | 2.048 | identity | 56,372 |
| BYOL | `byol` | 2.048 | identity | 74,018 |
| SimSiam | `simsiam` | 2.048 | identity | 68,122 |
| Barlow Twins | `barlow_twins` | 2.048 | identity | 70,254 |
| MoCo v3 | `mocov3` | 768 | identity | 76,472 |
| MAE | `mae` | 1.024 | batch_norm | 72,142 |
| iBOT | `ibot` | 1.536 | identity | 77,702 |
| I-JEPA | `ijepa` | 1.280 | identity | 71,594 |

## Requisitos de hardware

- Las cabezas lineales son minusculas: el repo completo ocupa 0,2 GB y cada cabeza individual pesa del orden de kilobytes a pocos megabytes segun el ancho.
- VRAM estimada para la cabeza: practicamente despreciable; la inferencia puede ejecutarse en CPU sin problema.
- El coste real de computo recae en el codificador congelado, no incluido en este repositorio; habra que atender a los requisitos de cada codificador enlazado.
- GPU recomendadas: cualquiera para las cabezas; para los codificadores, las indicadas en sus repositorios respectivos (desde GPUs consumer hasta A100/H100 segun el metodo).
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Despliegue: PyTorch con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; dominados por el coste de extraccion de caracteristicas del codificador.

## Comparativa con modelos similares

| Artefacto | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/asis-imagenet1k-linear-probes | Coleccion de 20 linear probes | No disponible (cabezas lineales) | No aplica | Top-1 entre 2,826% y 77,702% | MIT | Hugging Face |
| Cabezas de linear probing del paper original de cada metodo | Linear probes individuales | No disponible | No aplica | Variable por metodo | Segun cada repo | Repos de cada autor |
| Codificadores completos (p. ej. iBOT, MAE, I-JEPA) | Modelos de vision preentrenados | Millones a cientos de millones | No aplica | Top-1 de fine-tuning superior al linear probe | Segun cada repo | Hugging Face |
| Modelos de vision con clasificador integrado (p. ej. ViT clasico) | Vision transformer supervisado | Decenas a cientos de millones | No aplica | Top-1 de referencia en ImageNet-1K | Variable | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo ni un modelo base utilizable de forma autonoma: sin el codificador correspondiente no produce predicciones.
- Los resultados no se remidieron sobre el conjunto de validacion completo durante la exportacion; proceden de registros archivados del estudio.
- RotNet usa una regla de seleccion de checkpoint distinta al resto y su `best_acc` guardado mide precision de entrenamiento (15,152%), no de validacion.
- El protocolo de evaluacion no es homogeneo entre metodos: cada uno usa su propio esquema, lo que limita comparaciones estrictas entre filas.
- Sesgos y alucinaciones: no aplica en el sentido linguistico, pero los clasificadores heredan los sesgos de las clases y datos de ImageNet-1K.
- Licencia MIT permite uso comercial del artefacto, pero los codificadores enlazados pueden tener licencias propias que hay que revisar por separado.
- No hay soporte multilingue, tool calling ni razonamiento multi-paso; el uso esta acotado a clasificacion de imagenes y evaluacion de representaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/asis-imagenet1k-linear-probes
- Estudio "Revisiting Vision Model Baselines in the Deep Learning Era": https://gatheluck.github.io/VisionModelBaselines/
- Codificador VAE: https://huggingface.co/gatheluck/asis-vae-imagenet1k
- Codificador Context Prediction: https://huggingface.co/gatheluck/asis-context-prediction-imagenet1k
- Codificador Colorization: https://huggingface.co/gatheluck/asis-colorization-imagenet1k
- Codificador Jigsaw: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-imagenet1k
- Codificador RotNet: https://huggingface.co/gatheluck/asis-rotation-prediction-imagenet1k
- Codificador Jigsaw++: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-pp-imagenet1k
- Codificador InstDisc: https://huggingface.co/gatheluck/asis-inst-disc-imagenet1k
- Codificador MoCo v1: https://huggingface.co/gatheluck/asis-mocov1-imagenet1k
- Codificador SimCLR: https://huggingface.co/gatheluck/asis-simclrv1-imagenet1k
- Codificador MoCo v2: https://huggingface.co/gatheluck/asis-mocov2-imagenet1k
- Codificador SimCLRv2: https://huggingface.co/gatheluck/asis-simclrv2-imagenet1k
- Codificador SwAV: https://huggingface.co/gatheluck/asis-swav-imagenet1k
- Codificador SeLa: https://huggingface.co/gatheluck/asis-sela-imagenet1k
- Codificador BYOL: https://huggingface.co/gatheluck/asis-byol-imagenet1k
- Codificador SimSiam: https://huggingface.co/gatheluck/asis-simsiam-imagenet1k
- Codificador Barlow Twins: https://huggingface.co/gatheluck/asis-barlow-twins-imagenet1k
- Codificador MoCo v3: https://huggingface.co/gatheluck/asis-mocov3-imagenet1k
- Codificador MAE: https://huggingface.co/gatheluck/asis-mae-imagenet1k
- Codificador iBOT: https://huggingface.co/gatheluck/asis-ibot-imagenet1k
- Codificador I-JEPA: https://huggingface.co/gatheluck/asis-ijepa-imagenet1k
