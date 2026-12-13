# mkieffer/pEEG-v6-6M-Edge

## Resumen

pEEG-v6-6M-Edge es un modelo fundacional para electroencefalografía (EEG) de scalp desarrollado por mkieffer (thepiglab), diseñado para extraer representaciones útiles de señales EEG continuas a 200 Hz. Se trata de un modelo de la familia PEEGFlow, que combina predicción x-prediction con entrenamiento por refuerzo verificable (RLVR) mediante Flow-GRPO sobre un proceso de flow matching continuo (OT-CFM). Con 6,46 millones de parámetros, se posiciona como el modelo de la gama "Edge" de la generación v6, pensado para ejecución en navegador y dispositivos de borde.

El modelo resuelve el problema de obtener un extractor de características EEG genérico y multparadigma que funcione de forma zero-shot sobre montajes de electrodos arbitrarios (10-20, 10-10 o bipolares) y entre 2 y 128 canales, sin reentrenamiento. Su relevancia actual radica en que supera a anclas de mayor tamaño de la generación anterior (v2_big, 51,1M) en la media estricta de 14 tareas (54,90 % frente a 53,06 %), con 7 de 14 victorias, y en que se distribuye junto con bundles int8 bit-exactos para Rust y WebAssembly que permiten inferencia sin servidor.

La licencia es de uso responsable propia (peeg-responsible-use) y el autor lo declara explícitamente como modelo de investigación e ingeniería, no como dispositivo médico. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB pese a que la model card describe ficheros de hasta 24,7 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow JiT x-prediction + EEG-Flow-GRPO RLVR (OT-CFM continuo a 200 Hz); `arch=peeg_flow`, `d_model=192`, `depth=6`, `n_heads=6`, `patch_samples=100` |
| Parametros totales | 6,46 M (checkpoint completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada definida por ventana temporal, p. ej. 2000 muestras = 10 s a 200 Hz) |
| Tipos de cuantizacion | int8 (bundles `i8` bit-exactos para Rust/WASM); checkpoint PyTorch en precisión original |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | peeg-responsible-use (license: other) |
| Formato de pesos | `ckpt.pt` (PyTorch), `config.json`, bundles `.npz` int8 para Rust/WASM (`peeg_v6_6m_edge_i8.npz`, `peeg_v6_6m_edge_gen_i8.npz`) |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia PEEGFlow, un transformer con `d_model=192`, 6 capas y 6 cabezas de atención que opera sobre parches de 100 muestras de señal EEG continua muestreada a 200 Hz. El modelo emplea predicción x-prediction (predicción de la señal limpia en lugar del ruido) dentro de un esquema de flow matching de transporte óptimo continuo (OT-CFM). La entrada se normaliza con filtro paso banda de 0,3–75 Hz, notch de red eléctrica, escalado `uV / 100` y recorte a `[-20, 20]`, y los electrodos se codifican mediante `ElectrodePE6D`, lo que permite montajes arbitrarios de 2 a 128 o más canales.

El entrenamiento se realizó en dos fases sobre el corpus Commercial-78 (20.787 horas, 78 almacenes sin NC/SA, 14.086 sujetos con protocolo de cero fuga entre sujetos): primero `w2_6m_edge_flow_20kh` y después `w2_rlvr_6m_edge`, aplicando RLVR con Flow-GRPO. La innovación destacable es la combinación de flow matching generativo (un ODE de 12 pasos para la variante generativa) con refuerzo verificable, además de la distribución de bundles int8 bit-exactos que replican la inferencia en Rust y WebAssembly. La evaluación se hace con sondas lineales congeladas (regresión logística L2, `TorchProbe`, 3 cabezas sobre `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`).

## Capacidades

- Extracción de características EEG: produce embeddings agrupados (`pooled`, `[B, 192]`) y por canal (`per_channel`, `[B, C, 192]`).
- Soporte zero-shot de montajes arbitrarios 10-20, 10-10 y bipolares, de 2 a 128 o más canales, mediante codificación posicional de electrodos.
- Procesamiento de señal continua a 200 Hz con ventanas temporales configurables (el ejemplo de la model card usa 10 s = 2000 muestras).
- Transferencia multparadigma: epilepsia, sueño, interfaces cerebro-computadora (imaginación motora, P300, SSVEP), carga cognitiva, afecto y habla interna.
- Generación de señal EEG mediante ODE de 12 pasos (bundle generativo int8 separado).
- Inferencia en CPU sin servidor vía Rust/WebAssembly con bundles int8 bit-exactos.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de señales, no de lenguaje.

## Casos de uso

- Detección de crisis epilépticas: con un AUROC de 96,54 % en Siena, el modelo puede servir como extractor de características para un clasificador de crisis en monitorización continua, alimentando una sonda lineal o una cabeza ligera sobre los embeddings `pooled`.
- Clasificación de sueño: con 75,41 % de BAcc en HMC y 73,47 % en Sleep-EDF, es adecuado para estadificación automática de sueño en dispositivos domésticos o wearables, donde el bajo coste computacional del modelo de 6,5 M permite ejecución local.
- Interfaces cerebro-computadora: los embeddings por canal permiten construir clasificadores de imaginación motora (42,34 % en BCIC-IV-2a) y de P300 (72,24 % AUROC en ERP-BCI) para sistemas de comunicación asistida.
- Decodificación de SSVEP en navegador: con 48,61 % de BAcc en SSVEP-Nakanishi y el bundle WASM de 4,8 MB, se puede desplegar un demodulador de frecuencias en el navegador del usuario sin enviar señal a un servidor.
- Investigación en neurociencia: extracción de representaciones para análisis exploratorio de cohortes EEG heterogéneas, aprovechando la transferencia entre paradigmas y la independencia de montaje.
- Monitorización de carga cognitiva: con 88,56 % de AUROC en EEGMAT, puede integrarse en sistemas de seguimiento de carga mental en entornos de trabajo o conducción.
- Procesamiento en el borde y privacidad: el bundle int8 de 4,8 MB (encoder) y 9,4 MB (generativo) permite inferencia en dispositivos con recursos limitados, manteniendo los datos EEG en el dispositivo.
- Generación sintética de EEG: el ODE generativo de 12 pasos puede emplearse para aumento de datos o simulación de señales en pipelines de investigación.

## Benchmarks y rendimiento

Evaluación estricta sobre splits `VAL` retenidos (los `TEST` permanecen sellados), con sondas lineales congeladas. Las deltas se miden frente al ancla `pEEG v2_big` (53,06 %).

| Benchmark | Metrica | pEEG-v6-6M-Edge (VAL) | v2_big (VAL) | Delta vs v2_big |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 52,29 | 56,78 | -4,50 pp |
| TUEV (eventos) | BAcc (%) | 54,56 | 54,62 | -0,06 pp |
| Siena (crisis) | AUROC (%) | 96,54 | 97,86 | -1,33 pp |
| HMC (sueño) | BAcc (%) | 75,41 | 75,14 | +0,26 pp |
| Sleep-EDF | BAcc (%) | 73,47 | 74,13 | -0,66 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 42,34 | 38,28 | +4,06 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 32,09 | 28,40 | +3,69 pp |
| PhysioNet-MI (64 ch) | BAcc (%) | 46,30 | 45,62 | +0,68 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 33,12 | 34,10 | -0,98 pp |
| FACED (afecto) | BAcc (%) | 27,39 | 25,88 | +1,51 pp |
| ERP-BCI (P300) | AUROC (%) | 72,24 | 59,54 | +12,69 pp |
| EEGMAT (carga) | AUROC (%) | 88,56 | 90,34 | -1,78 pp |
| SSVEP-Nakanishi | BAcc (%) | 48,61 | 35,56 | +13,06 pp |
| Inner Speech | BAcc (%) | 25,66 | 26,54 | -0,88 pp |
| Media 14 tareas | Macro mean | 54,90 % | 53,06 % | +1,84 pp (7/14 victorias) |

Rendimiento declarado: 2,96x de throughput en GPU (2,14 ms en CUDA).

## Requisitos de hardware

- VRAM estimada: muy baja; el checkpoint completo son 24,7 MB en `ckpt.pt`, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso 2 GB de VRAM) y en CPU.
- GPU recomendadas: cualquier GPU CUDA moderna; el autor reporta 2,14 ms por inferencia en CUDA. No se especifican modelos concretos (A100, H100, RTX 4090), pero por tamaño no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; también en CPU y en navegador.
- Opciones de despliegue: PyTorch mediante `eegfm.eval.run.load_encoder` (repositorio thepiglab/pEEG), y runtime Rust/WebAssembly `eegfm_rt` con bundles int8. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de señales).
- Latencia y throughput: 2,14 ms en CUDA y factor 2,96x de throughput GPU según la model card; latencia en WASM/CPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Media 14 tareas (VAL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v6-6M-Edge | 6,46 M | ventana temporal configurable, 2–128+ canales | 54,90 % | peeg-responsible-use | Hugging Face + Rust/WASM |
| pEEG v2_big | 51,1 M | no disponible | 53,06 % | no disponible | ancla archivada de la misma familia |
| pEEG v2_smol | 6,5 M | no disponible | 53,24 % (inferido de +1,66 pp) | no disponible | misma familia |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, otros modelos fundacionales EEG) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara explícitamente como modelo de investigación e ingeniería; no debe usarse para diagnóstico o decisión clínica sin validación independiente.
- Los resultados son sobre splits `VAL`; los `TEST` permanecen sellados, por lo que no hay validación externa publicada en la información disponible.
- Rendimiento desigual por tarea: pierde frente a v2_big en HMS-6 (-4,50 pp), EEGMAT (-1,78 pp) y Siena (-1,33 pp), y las tareas de habla interna (25,66 %) y afecto (27,39 %) están cerca del azar.
- Riesgo de sobreajuste a la distribución del corpus Commercial-78 (20.787 h, 78 almacenes); el comportamiento fuera de esa distribución no está caracterizado.
- Licencia restrictiva de uso responsable: es necesario revisar `LICENSE` antes de cualquier uso comercial; los términos concretos no se detallan en la información disponible.
- Idiomas no aplicables; el modelo no procesa texto ni lenguaje natural.
- El repositorio figura con 0 descargas y 0 likes y tamaño 0,0 GB, lo que puede indicar que los artefactos no están completamente disponibles o que la métrica no se ha actualizado.
- La inferencia WASM depende de bundles int8 bit-exactos; desviaciones de cuantización fuera de esos bundles no están garantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-v6-6M-Edge
- Repositorio de código: https://github.com/thepiglab/pEEG
- Licencia: fichero `LICENSE` en el repositorio de Hugging Face (términos peeg-responsible-use)
- Paper, blog o demo: no disponible en la información proporcionada.
