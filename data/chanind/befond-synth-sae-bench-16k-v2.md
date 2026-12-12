# chanind/befond-synth-sae-bench-16k-v2

## Resumen

BeFOND sobre SynthSAEBench-16k v2 es un conjunto de cinco autoencoders dispersos (sparse autoencoders, SAE) de semilla fija entrenados sobre las muestras del modelo sintetico SynthSAEBench-16k v2, publicado por `decoderesearch`. Lo desarrolla David Chanin junto a Hadi Vafaii y Tejas Rao, y se distribuye como artefacto de investigacion para la interpretabilidad mecanicista: no es un modelo generativo, sino una herramienta de descomposicion de activaciones en caracteristicas interpretables.

El artefacto implementa el metodo BeFOND descrito en el paper arXiv:2610.07389. A diferencia de un SAE clasico, BeFOND no aprende un encoder: los codigos binarios se obtienen por inferencia posterior sobre una energia libre variacional, y el decodificador y el prior se entrenan con actualizaciones de gradiente natural. Cada corrida usa una anchura de 4.096 caracteristicas latentes y se entrena sobre 199,6 millones de muestras.

Su relevancia es metodologica: sirve como referencia reproducible para comparar variantes de SAE sobre un banco sintetico con caracteristicas verdaderas conocidas, y como material del envio a OpenAudit. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder BeFOND (latentes binarios, sin encoder aprendido; decodificador y prior entrenados con gradiente natural) |
| Parametros totales | no disponible (anchura de 4.096 caracteristicas latentes; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (opera sobre muestras de activaciones, no sobre texto) |
| Tipos de cuantizacion | no disponible (pesos en BF16 durante el entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje de forma directa) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`), mas `config.json`, `metadata.json`, `normalization.pt`, `train_config.json` y `train_metrics.jsonl` |

## Arquitectura y entrenamiento

BeFOND es un SAE con latentes binarios y sin encoder aprendido. Los codigos se generan mediante inferencia posterior sobre una energia libre variacional, mientras que el decodificador y el prior se optimizan con actualizaciones de gradiente natural. El repositorio incluye cinco semillas (0 a 4) bajo `w4096/seed-N/`, todas con anchura 4.096. La normalizacion es `none`.

El entrenamiento sigue la receta de anchura 4.096 del paper de BeFOND sobre SynthSAEBench, con un cambio: el tope de norma del decodificador se fija en 4,5 en lugar del 4 del paper. Se usan 194.924 lotes de 1.024 muestras (199,6 millones de muestras) del flujo de muestreo propio de BeFOND, con backend de productos BF16 y gradiente natural rapido. La semilla N del modelo usa la semilla de datos N+1. Cada corrida tardo unos 70 minutos en una NVIDIA L40S (dos corridas compartieron GPU). El tope de 4,5 se eligio mediante un barrido de una semilla con topes 3,5, 3,75, 4, 4,25, 4,5 y 5 sobre v2, midiendo MCC contra las caracteristicas verdaderas del modelo sintetico; el autor advierte que ese es el propio metrico de evaluacion, por lo que el tope se ajusto sobre la eval.

## Capacidades

- Extraccion de caracteristicas interpretables a partir de activaciones del modelo sintetico SynthSAEBench-16k v2.
- Codificacion binaria de activaciones con latentes de 4.096 dimensiones.
- Evaluacion estandarizada con `eval_sae_on_synthetic_data` de SAE Lens sobre 1 millon de muestras.
- Calculo de metricas de calidad de reconstruccion y alineamiento: MCC, L0, F1 y varianza explicada.
- Reproducibilidad por semilla: cinco corridas independientes con configuracion y registro de entrenamiento completos.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No tiene capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar `model.pt` con `torch.load(..., weights_only=True)` y usar el script `befond_synth_sae.py` del envio a OpenAudit para descomponer activaciones del modelo sintetico en caracteristicas binarias y estudiar su alineamiento con las caracteristicas verdaderas.
- Comparacion de metodos de SAE: usar las cinco semillas como referencia de BeFOND frente a otros SAE (ReLU, TopK, JumpReLU) sobre el mismo banco sintetico, con MCC y varianza explicada como metricas comparables.
- Validacion de pipelines de evaluacion: al incluir `train_config.json`, `train_metrics.jsonl` y `metadata.json`, sirve para verificar que un pipeline de evaluacion reproduce los valores publicados (MCC medio 0,7851 ± 0,0054).
- Analisis de sensibilidad a hiperparametros: comparar los resultados con tope de norma 4,5 (MCC 0,7851) frente al tope 4 del paper (MCC 0,7758) para estudiar el efecto del ajuste del tope sobre el metrico de evaluacion.
- Estudio de estabilidad entre semillas: la desviacion tipica de MCC de 0,0054 entre cinco semillas permite cuantificar la varianza del metodo antes de fijar conclusiones en experimentos downstream.
- Docencia y divulgacion: el tamano reducido del repositorio (0,1 GB) y la licencia MIT facilitan su uso en cursos o talleres sobre SAE sin restricciones de redistribucion.
- Reproducibilidad de articulos: el enlace al repositorio de codigo `chanind/befond-synthsaebench-v2` permite regenerar las corridas con la misma configuracion documentada.

## Benchmarks y rendimiento

Resultados con `eval_sae_on_synthetic_data` de SAE Lens sobre 1 millon de muestras (MCC y unicidad leen solo el decodificador). Puntuados con semilla de torch 20261210, no con la semilla 0 de la eval de OpenAudit.

| Semilla | MCC | L0 | F1 | Varianza explicada |
|---|---|---|---|---|
| 0 | 0,7888 | 23,33 | 0,926 | 0,756 |
| 1 | 0,7846 | 23,20 | 0,920 | 0,756 |
| 2 | 0,7760 | 23,25 | 0,916 | 0,756 |
| 3 | 0,7892 | 23,56 | 0,922 | 0,757 |
| 4 | 0,7871 | 23,53 | 0,919 | 0,757 |
| Media ± sd | 0,7851 ± 0,0054 | 23,37 | 0,921 | 0,756 |

Con el tope de norma 4 del paper, las cinco semillas obtienen MCC 0,7758 ± 0,0026.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 0,1 GB y los pesos se cargan en memoria, por lo que el requisito es muy inferior a 1 GB en CPU o GPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una NVIDIA L40S por corrida (dos corridas compartieron GPU).
- Compatibilidad con GPU de consumo: previsiblemente cabe en cualquier GPU de consumo moderna por el tamano del artefacto, aunque no se documenta una prueba explicita.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) y el script `befond_synth_sae.py` del envio a OpenAudit; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un SAE.
- Latencia y throughput: no disponibles; cada corrida de entrenamiento tardo unos 70 minutos en una L40S.

## Comparativa con modelos similares

No se dispone de datos de otros SAE sobre SynthSAEBench-16k v2 en la informacion proporcionada. La unica comparacion interna disponible es la del propio artefacto frente a si mismo con otro tope de norma del decodificador:

| Variante | Anchura | MCC (5 semillas) | Licencia |
|---|---|---|---|
| BeFOND, tope 4,5 (este repositorio) | 4.096 | 0,7851 ± 0,0054 | MIT |
| BeFOND, tope 4 (receta del paper) | 4.096 | 0,7758 ± 0,0026 | MIT |
| Otros SAE sobre SynthSAEBench-16k v2 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts; solo descompone activaciones del modelo sintetico para el que fue entrenado.
- El tope de norma del decodificador (4,5) se ajusto sobre el mismo metrico de evaluacion (MCC), lo que puede inflar los resultados frente a una seleccion independiente.
- Los resultados publicados usan la semilla de torch 20261210, no la semilla 0 de la eval de OpenAudit; comparaciones directas entre ambas pueden no ser equivalentes.
- Solo hay cinco semillas y todas parten de la misma receta; la desviacion tipica de MCC de 0,0054 no cubre variacion de hiperparametros.
- El artefacto esta acoplado a una revision concreta del modelo sintetico (`2300093f8d8b62805a34fb88e8c92a1cae4c9d34`); cambios en ese modelo invalidan la evaluacion.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue porque el artefacto no opera sobre texto.
- La licencia MIT permite uso comercial y redistribucion, pero el autor no ofrece garantias ni soporte.
- No se publican requisitos de hardware, latencia ni throughput para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chanind/befond-synth-sae-bench-16k-v2
- Paper de BeFOND: https://arxiv.org/abs/2610.07389
- Repositorio de codigo y configuraciones: https://github.com/chanind/befond-synthsaebench-v2
- Modelo sintetico base: https://huggingface.co/decoderesearch/synth-sae-bench-16k-v2
