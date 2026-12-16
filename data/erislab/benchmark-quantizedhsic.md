# ERISLab/Benchmark-QuantizedHSIC

## Resumen

ERISLab/Benchmark-QuantizedHSIC es un repositorio de checkpoints en precision completa (PyTorch) publicado por el laboratorio ERISLab para el articulo "Benchmarking Post-Training Quantization for Transformer and Mamba Hyperspectral Classifiers", presentado en el workshop Computer Vision for Earth Observation (CV4EO) de WACV 2027. No es un modelo generativo ni un LLM: es un banco de 1.230 checkpoints (1,1 GB) de cinco clasificadores de imagenes hiperespectrales entrenados sobre seis escenas de teledeteccion, pensado para reproducir experimentos de cuantizacion post-entrenamiento (PTQ).

Los cinco modelos incluidos son SpectralFormer (`sf`), SpectralFormer-CT (`sfct`), MViT (`mvit`), MassFormer (`mf`) y Spectral-Spatial Mamba (`ssm`), todos ellos arquitecturas transformer o Mamba aplicadas a clasificacion pixel-a-pixel de cubos hiperespectrales. El repositorio cubre una rejilla principal de 5 modelos x 6 escenas x 5 semillas con 20 etiquetas por clase (150 checkpoints), barridos de presupuesto de etiquetas de 5, 10, 20 y 40 por clase (600 checkpoints), anchos de embedding de 16, 32 y 64 (360 checkpoints) y configuraciones de tiles espaciales de SS-Mamba de 15, 5, 3 y 1 (120 checkpoints).

Su relevancia es metodologica: el articulo evalua Half-Quadratic Quantization (HQQ) y optimum-quanto (Quanto) sobre estos checkpoints, y el repositorio no almacena pesos cuantizados, sino que reconstruye cada resultado cuantizado ejecutando `tools/eval.py` del repositorio de codigo. Sirve como referencia reproducible para investigar cuantizacion PTQ en modelos de teledeteccion con pocas etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer y Mamba para clasificacion hiperespectral (SpectralFormer, SpectralFormer-CT, MViT, MassFormer, Spectral-Spatial Mamba) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por pixel/token espectral; SS-Mamba usa 1, 9, 25 o 225 tokens segun tile) |
| Tipos de cuantizacion | HQQ y optimum-quanto (Quanto); pesos cuantizados reconstruidos en evaluacion, no almacenados |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`ckpt.pt`, diccionario con `state_dict` y `config` como `argparse.Namespace`) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco familias de clasificadores hiperespectrales. SpectralFormer y SpectralFormer-CT son transformers sobre la dimension espectral; MViT es una variante de vision transformer multiescala; MassFormer es un transformer especifico para datos hiperespectrales; y Spectral-Spatial Mamba (`ssm`) es un modelo de espacio de estados que combina informacion espectral y espacial mediante tiles de 15, 5, 3 o 1 pixeles (equivalentes a 1, 9, 25 y 225 tokens). No se proporcionan en la informacion disponible el numero de parametros, la profundidad, el numero de cabezas ni el detalle de las capas de cada familia.

El entrenamiento se realizo sobre seis escenas: Indian Pines (`Indian`), Pavia University (`Pavia`), Houston 2013 (`Houston`) y tres escenas CRISM de Marte: Utopia Planitia (`UP`), Nili Fossae (`NF`) y Holden Crater (`HC`). Cada combinacion modelo-escena se entreno con cinco semillas (0-4) y con presupuestos de etiquetas por clase de 5, 10, 20 y 40 en los barridos de la serie 60101-60104. El checkpoint guardado es el de mejor precision de validacion. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO (no aplica a clasificacion). La innovacion tecnica del trabajo es el benchmark de cuantizacion post-entrenamiento con HQQ y Quanto, junto con sondas de rango efectivo (`analysis/probes.sh`) para analizar el efecto de la cuantizacion.

## Capacidades

- Clasificacion de imagenes hiperespectrales pixel a pixel en escenas de teledeteccion terrestre y planetaria (CRISM/Marte).
- Clasificacion con regimen de pocas etiquetas: presupuestos de 5, 10, 20 y 40 etiquetas por clase.
- Evaluacion reproducible de cuantizacion post-entrenamiento con HQQ y optimum-quanto a distintos bits y tamanos de grupo (por ejemplo, HQQ a 4 bits con grupo 64).
- Analisis de rango efectivo de los pesos mediante sondas especificas (`analysis/probes.sh`).
- Modelado conjunto espectral-espacial en la variante SS-Mamba mediante tiles de distinto tamano.
- No soporta generacion de texto, tool calling, agentes, vision general, audio ni capacidades multilingues: es un conjunto de clasificadores especializados.

## Casos de uso

- Reproduccion de resultados de cuantizacion PTQ: ejecutar `tools/eval.py` con las configuraciones de `configs/quant/` para reconstruir las metricas de HQQ y Quanto sobre cada checkpoint y verificar los resultados del articulo.
- Investigacion en teledeteccion con pocas etiquetas: usar los checkpoints de las series 60101-60104 para comparar el efecto del presupuesto de etiquetas (5 a 40 por clase) en la precision de clasificacion de cultivos o cubierta terrestre en Indian Pines y Pavia University.
- Clasificacion de materiales en Marte: emplear los checkpoints entrenados en las escenas CRISM (Utopia Planitia, Nili Fossae, Holden Crater) como linea base para clasificacion mineralogica en datos de espectrometria de imagen.
- Estudio de eficiencia de arquitecturas: comparar SpectralFormer, MViT, MassFormer y SS-Mamba bajo el mismo protocolo y semillas para decidir que familia usar en un pipeline de teledeteccion con restricciones de computo.
- Analisis de robustez a la cuantizacion: evaluar con `analysis/probes.sh` el rango efectivo de los pesos antes y despues de cuantizar para identificar capas sensibles y disenar esquemas de cuantizacion mixta.
- Seleccion de configuracion de despliegue: usar los barridos de ancho de embedding (16, 32, 64) y de tiles espaciales de SS-Mamba (1 a 225 tokens) para elegir el compromiso entre precision y coste computacional en un sensor embarcado o en un servidor de procesamiento.
- Validacion de pipelines de evaluacion: los checkpoints incluyen el SHA-1 registrado en los CSV de ejecucion, lo que permite auditar la trazabilidad de cada resultado en un entorno de investigacion reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene los checkpoints y las instrucciones para reproducir las evaluaciones del articulo, pero las cifras de precision por modelo, escena y configuracion de cuantizacion no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los modelos son clasificadores pequenos (el repositorio completo de 1.230 checkpoints ocupa 1,1 GB, lo que sugiere checkpoints del orden de unos pocos MB cada uno), por lo que es previsible que quepan en GPU consumer, aunque no se confirma en la informacion disponible.
- GPU recomendadas: no disponible. La model card menciona que las sondas de rango efectivo (`analysis/probes.sh`) se ejecutan en GPU, sin especificar modelo.
- Cabe en GPU consumer: no disponible de forma explicita; por el tamano de los checkpoints es probable, pero no se confirma.
- Opciones de despliegue: PyTorch con el entorno del repositorio de codigo (`github.com/itsPronay/Benchmark-QuantizedHSIC`); evaluacion mediante `python -m tools.eval`; carga directa con `torch.load(..., weights_only=False)` y construccion del modelo con `qhsic.model_utils.build_model.build_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este repositorio ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio incluye cinco familias comparables entre si (SpectralFormer, SpectralFormer-CT, MViT, MassFormer y Spectral-Spatial Mamba), todas bajo la misma licencia Apache-2.0 y el mismo protocolo de evaluacion, pero sin cifras publicadas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectralFormer (`sf`) | no disponible | no disponible | no disponible | Apache-2.0 | incluido en el repo |
| SpectralFormer-CT (`sfct`) | no disponible | no disponible | no disponible | Apache-2.0 | incluido en el repo |
| MViT (`mvit`) | no disponible | no disponible | no disponible | Apache-2.0 | incluido en el repo |
| MassFormer (`mf`) | no disponible | no disponible | no disponible | Apache-2.0 | incluido en el repo |
| Spectral-Spatial Mamba (`ssm`) | no disponible | tiles de 1 a 225 tokens | no disponible | Apache-2.0 | incluido en el repo |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no debe evaluarse con criterios de LLM (contexto, idiomas, tool calling).
- Los pesos almacenados son de precision completa; no hay pesos cuantizados en el repositorio y cualquier resultado cuantizado debe reconstruirse ejecutando el codigo del repositorio.
- La carga de checkpoints requiere `weights_only=False` porque `config` es un `argparse.Namespace`, lo que implica riesgos de seguridad si se cargan ficheros de origen no confiable.
- El campo `config` puede registrar un serial anterior y, en SpectralFormer-CT, la clave de modelo `sf`; la correspondencia fiable esta en `docs/SERIALS.md` y el nombre del directorio.
- El repositorio incluye la entidad y el proyecto de W&B con los que se lanzo cada ejecucion, dato que puede exponer informacion interna si se publica sin revisar.
- Dominio muy restringido: solo clasificacion hiperespectral en seis escenas concretas; no hay garantia de generalizacion a otras escenas, sensores o resoluciones.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque no aplican; si se documenta que la evaluacion se limita a los presupuestos de etiquetas y configuraciones incluidas en el benchmark.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; el articulo esta asociado a un workshop de WACV 2027 y conviene citarlo segun el BibTeX proporcionado.
- No se especifican requisitos de hardware ni latencias, por lo que cualquier estimacion de despliegue en produccion debe medirse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/ERISLab/Benchmark-QuantizedHSIC
- Repositorio de codigo: https://github.com/itsPronay/Benchmark-QuantizedHSIC
- Registro de seriales: `docs/SERIALS.md` dentro del repositorio de codigo
- Articulo: Sarker, Pronay; Rios, Edwin Arkel; Lai, Bo-Cheng; Hu, Min-Chun. "Benchmarking Post-Training Quantization for Transformer and Mamba Hyperspectral Classifiers", Proceedings of the Winter Conference on Applications of Computer Vision (WACV) Workshops, 2027.
