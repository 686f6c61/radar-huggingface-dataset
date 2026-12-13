# mkieffer/pEEG-v6-314M-XL

## Resumen

pEEG-v6-314M-XL es un codificador fundacional (*encoder*) para electroencefalografía de cuero cabelludo (scalp EEG) desarrollado por Max Kieffer y colaboradores en The Pig Lab (autores Kieffer, Negoita y Kempa). No es un modelo generativo de lenguaje: se trata de un modelo de extracción de características auto-supervisado orientado a representaciones de series temporales fisiológicas, pensado para servir de *backbone* en tareas clínicas y afectivas de EEG (detección de crisis, análisis de sueño, interfaces cerebro-computador, carga cognitiva, entre otras).

Pertenece a la sexta generación (v6) de la familia pEEG y ocupa el tramo XL con 314,53 M de parámetros en el checkpoint (279,2 M en el codificador de inferencia). La arquitectura es un transformer tipo Fast-JEPA a 2 Hz, con dimensión de modelo 1280, 14 capas y 20 cabezas de atención, que procesa señales de 200 Hz mediante parches de 100 muestras. Su relevancia actual radica en que alcanza un 55,49 % de media estricta en 14 tareas de validación (mejora de +2,43 pp sobre el ancla v2_big, con 9 victorias de 14) y casi duplica el rendimiento de GPU de la generación anterior.

El modelo se publica bajo una licencia de uso responsable propia (`peeg-responsible-use`) y se distribuye como checkpoint PyTorch sancionado, sin redistribuir grabaciones clínicas en bruto. Está explícitamente etiquetado como modelo de investigación e ingeniería, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EEGV2 Fast-JEPA 2 Hz XL (transformer JEPA, d_model=1280, depth=14, n_heads=20, patch_samples=100) |
| Parametros totales | 314,53 M (checkpoint completo); 279,2 M en el codificador de inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas variables de 4-50 s a 200 Hz (entrada de ejemplo: 10 s x 200 Hz = 2000 muestras); ventana de contexto de atencion no especificada de forma explicita |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en bf16/fp32; no se documentan GGUF ni cuantizaciones int8/int4) |
| Idiomas soportados | no disponible (no aplica: modelo de senal EEG, no de texto) |
| Licencia | peeg-responsible-use (licencia de uso responsable propia; ver LICENSE) |
| Formato de pesos | PyTorch (`ckpt.pt`, 1199,9 MB) + `config.json`; no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

pEEG-v6-314M-XL es un codificador basado en la familia Fast-JEPA (Joint Embedding Predictive Architecture) adaptada a EEG. El modelo procesa la senal de scalp a 200 Hz (filtro paso banda 0,3-75 Hz con notch de red y normalizacion uV/100, recortada a [-20, 20]) segmentandola en parches de 100 muestras, lo que equivale a una representacion de trabajo a 2 Hz. El codificador tiene 1280 dimensiones, 14 capas y 20 cabezas de atencion, y emplea un esquema de embedding de electrodos `ElectrodePE6D` que permite montajes arbitrarios de 2 a 128+ canales en configuraciones 10-20, 10-10 o bipolar, lo que le confiere capacidad *zero-shot* ante distintas geometrias de electrodos.

El entrenamiento es auto-supervisado (sin etiquetas) sobre el corpus pEEG v6 Track C, denominado Commercial-78 Clean Corpus, con 20.787 horas de EEG procedente de 78 almacenes y cero registros `-NC`/`-SA`. Se utilizan ventanas multiescala variables de 4 a 50 s y un protocolo de retencion estricto con 14.086 sujetos y cero fuga de datos entre splits (los conjuntos TEST permanecen sellados). El checkpoint se inicializa desde v5a12 (Commercial-27), detalle relevante para la trazabilidad de procedencia antes de un despliegue comercial. La innovacion principal es la combinacion de Fast-JEPA con embeddings de electrodo 6D y ventanas multiescala, que permite un unico codificador para montajes y duraciones heterogeneas.

## Capacidades

- Extraccion de caracteristicas (feature extraction): produce embeddings `pooled` de 1280 dimensiones por ventana y `per_channel` de forma [B, C, 1280] para analisis a nivel de electrodo.
- Representacion de EEG clinico: deteccion de eventos epileptiformes (TUEV), crisis (Siena), estadificacion de sueño (HMC, Sleep-EDF) y monitorizacion de UCI (HMS-6).
- Interfaces cerebro-computador: imagineria motora (BCIC-IV-2a, PhysioNet-MI), P300/ERP (ERP-BCI) y SSVEP (Nakanishi).
- EEG afectivo y cognitivo: reconocimiento de emociones (FACED) y estimacion de carga de trabajo mental (EEGMAT).
- Habla interna (Inner Speech): clasificacion de representaciones de habla subvocal.
- Soporte de montajes arbitrarios zero-shot: 10-20, 10-10 y bipolar, de 2 a 128+ canales, sin reentrenamiento.
- No soporta tool calling, function calling, agentes, generacion de texto ni vision: es un codificador de representaciones, no un modelo generativo.
- Modo *thinking*: no disponible.

## Casos de uso

- Deteccion de crisis epilepticas en monitorizacion continua: el codificador alimenta una sonda lineal o un cabezal de clasificacion sobre embeddings `pooled` para puntuar ventanas de 10 s; su AUROC del 96,59 % en Siena lo hace adecuado como extractor en pipelines de alerta temprana en UCI.
- Estadificacion automatica del sueño: con ventanas de 4-50 s y embeddings de 1280 dimensiones, se puede entrenar un clasificador de fases (BAcc 74,95 % en HMC) integrable en dispositivos de polisomnografia domestica.
- Interfaces cerebro-computador no invasivas: para decodificacion de imagineria motora (BCIC-IV-2a) y SSVEP (48,61 % BAcc), el modelo sirve como front-end de caracteristicas que reduce la necesidad de calibracion por sujeto.
- Monitorizacion de carga cognitiva en entornos de trabajo: con AUROC del 89,00 % en EEGMAT, se puede desplegar como extractor en sistemas de seguimiento de fatiga o carga mental en cabinas, simuladores o puestos de control.
- Investigacion en neurociencia afectiva: los embeddings de FACED (29,89 % BAcc, +4,01 pp sobre v2_big) permiten estudiar correlatos EEG de emociones sin entrenar desde cero.
- Destilacion y ajuste fino a gran escala: al ser un backbone XL de 1280 dimensiones, es idoneo como profesor para destilar modelos mas pequenos o como inicializacion para fine-tuning en dominios clinicos especificos.
- Deteccion de potenciales evocados P300 en paradigmas BCI: con AUROC del 71,64 % en ERP-BCI (+12,09 pp sobre el ancla), resulta util en sistemas de deletreo o seleccion basados en P300.

## Benchmarks y rendimiento

Resultados estrictos sobre splits de validacion (VAL) con sondas lineales congeladas (regresion logistica L2, `TorchProbe`, 3 cabezas). Los splits TEST permanecen sellados.

| Benchmark | Metrica | pEEG-v6-314M-XL (VAL) | v2_big (VAL) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 55,21 | 56,78 | -1,58 pp |
| TUEV (eventos) | BAcc (%) | 58,61 | 54,62 | +3,99 pp |
| Siena (crisis) | AUROC (%) | 96,59 | 97,86 | -1,28 pp |
| HMC (sueño) | BAcc (%) | 74,95 | 75,14 | -0,20 pp |
| Sleep-EDF | BAcc (%) | 74,74 | 74,13 | +0,61 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 40,91 | 38,28 | +2,63 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 30,61 | 28,40 | +2,21 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 46,83 | 45,62 | +1,21 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 31,61 | 34,10 | -2,48 pp |
| FACED (afecto) | BAcc (%) | 29,89 | 25,88 | +4,01 pp |
| ERP-BCI (P300) | AUROC (%) | 71,64 | 59,54 | +12,09 pp |
| EEGMAT (carga) | AUROC (%) | 89,00 | 90,34 | -1,34 pp |
| SSVEP-Nakanishi | BAcc (%) | 48,61 | 35,56 | +13,06 pp |
| Inner Speech | BAcc (%) | 27,63 | 26,54 | +1,10 pp |
| Media 14 tareas | Macro mean | 55,49 % | 53,06 % | +2,43 pp (9/14 victorias) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1199,9 MB (aprox. 1,2 GB en fp32); en bf16 el codificador de 279,2 M ocupa aproximadamente 0,6 GB de pesos, con overhead adicional de activaciones segun lote y numero de canales.
- GPU recomendadas: cualquier GPU con soporte bf16; el modelo usa autocast bf16 en CUDA. Una RTX 4090 (24 GB) o A100/H100 son holgadas; tambien cabe en GPUs consumer de gama media (8-12 GB) para lotes pequenos.
- Cabe en GPU consumer: si, dado el tamano reducido del checkpoint (1,2 GB) y el codificador de 279,2 M.
- Opciones de despliegue: PyTorch nativo mediante la libreria `peeg` y `eegfm.eval.run.load_encoder`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de senal).
- Latencia y throughput: 3,56 ms por muestra de 19 canales x 10 s, con 1,96x de throughput frente a v2_big.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v6-314M-XL | 314,5 M (checkpoint) / 279,2 M (inferencia) | Ventanas 4-50 s, 2-128+ canales, 200 Hz | Media 14 tareas 55,49 % (VAL) | peeg-responsible-use | Hugging Face |
| pEEG v2_big (ancla) | no disponible | no disponible | Media 14 tareas 53,06 % (VAL) | no disponible | Referencia interna en la model card |
| Otros modelos EEG fundacionales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparativas con otras familias de modelos fundacionales de EEG (por ejemplo, LaBraM, EEGPT o BIOT); esos datos no estan disponibles.

## Limitaciones y advertencias

- No es un dispositivo medico: la model card lo etiqueta explicitamente como modelo de investigacion e ingenieria; no debe usarse para diagnostico clinico sin validacion regulatoria.
- Protocolo de evaluacion restringido: todos los resultados son sobre VAL; los splits TEST permanecen sellados, por lo que el rendimiento real en produccion no esta verificado de forma independiente.
- Rendimiento desigual entre tareas: pierde frente a v2_big en HMS-6 (-1,58 pp), Siena (-1,28 pp), EEGMAT (-1,34 pp) y PhysMI NA (-2,48 pp); el 55,49 % de media oculta esta variabilidad.
- Tareas con rendimiento bajo: Inner Speech (27,63 % BAcc) y FACED (29,89 % BAcc) estan cerca del azar en algunos regimenes; no son fiables para produccion sin ajuste fino.
- Procedencia y licencia: inicializado desde v5a12 (Commercial-27); la propia model card advierte de revisar la procedencia upstream antes de un despliegue comercial. La licencia `peeg-responsible-use` impone restricciones que deben revisarse en LICENSE.
- Sesgos: no se documentan analisis de sesgo por sujeto, edad, sexo o patologia; el corpus Commercial-78 puede no representar poblaciones clinicas diversas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos/negativos en las sondas downstream.
- Idioma: no aplica (modelo de senal); no se documentan limitaciones por idioma.
- Formato: solo se ofrece `ckpt.pt` en PyTorch; no hay safetensors, GGUF ni versiones cuantizadas, lo que limita el despliegue en entornos no PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-v6-314M-XL
- Repositorio de codigo: https://github.com/thepiglab/pEEG
- Licencia (referenciada en el repo del modelo): LICENSE en el repositorio de Hugging Face
- Cita: Kieffer, M., Negoita, S., Kempa, E. (2026). *pEEG: Scaling, Causal Physics, and Client-Side Generative Foundation Modeling for Scalp EEG*. https://github.com/thepiglab/pEEG
