# mkieffer/pEEG-v6-44M-DeCo-Trinity

## Resumen

pEEG-v6-44M-DeCo-Trinity es un modelo fundacional auto-supervisado para electroencefalografía (EEG) de scalp, desarrollado por mkieffer en el marco del proyecto pEEG (thepiglab). Resuelve el problema de obtener representaciones generalizables de señales EEG multicanal sin necesidad de etiquetas, de modo que un simple clasificador lineal (sonda congelada) pueda resolver tareas clínicas y de neurociencia muy diversas: detección de crisis epilépticas, estadificación del sueño, decodificación de imaginación motora, potenciales evocados P300, SSVEP, carga cognitiva o afecto.

La arquitectura pertenece a la familia PEEGFlow: un backbone transformer (`d_model=512`, `depth=8`, `n_heads=8`, parches de 100 muestras) con decodificador asimétrico DeCo 0.5x, frecuencia de flujo (L_FreqFM) y un ajuste por RLVR (Flow-GRPO) combinado mediante un "Trinity 3-Way Soup". El checkpoint total es de 43,16 M de parámetros (43,03 M en el encoder de inferencia), con un tamaño de repo de 0,3 GB.

Su relevancia actual radica en dos factores: por un lado, el modelo reporta un 56,33 % de media macro en 14 tareas de validación estricta, superando a checkpoints de hasta 314,5 M de parámetros del mismo linaje; por otro, distribuye bundles cuantizados i8 y q4_0 verificados para Rust nativo y WebAssembly, lo que permite ejecutar el encoder en el navegador con tan solo 20,7 MB en q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow DeCo 0.5x (decodificador asimetrico) + L_FreqFM + Flow-GRPO RLVR (Trinity 3-Way Soup); backbone transformer `arch=peeg_flow`, `d_model=512`, `depth=8`, `n_heads=8`, `patch_samples=100` |
| Parametros totales | 43,16 M (checkpoint); 43,03 M en el encoder de inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 10 s a 200 Hz en el ejemplo: T=2000 muestras) |
| Tipos de cuantizacion | i8 (int8) y q4_0 (4 bits), con bundles bit-exactos para Rust/WASM; el checkpoint principal es FP32/BF16 en PyTorch |
| Idiomas soportados | no disponible (modelo de senal EEG, no de texto) |
| Licencia | peeg-responsible-use (licencia de uso responsable, `license: other`) |
| Formato de pesos | `ckpt.pt` (PyTorch), `.npz` (bundles Rust/WASM i8 y q4_0), `config.json` |

## Arquitectura y entrenamiento

El modelo se basa en un backbone transformer de 8 capas con dimensión oculta 512 y 8 cabezas de atención, que tokeniza la señal EEG en parches de 100 muestras. Sobre ese tronco se monta un decodificador asimétrico DeCo 0.5x: se adelgaza únicamente el decodificador de forma de onda, reduciendo sus FLOPs un 73 % sin pérdida en el encoder, lo que recorta el checkpoint un 14,1 % y la latencia de la ODE de 12 pasos en Rust CPU entre un 13 % y un 16 %. La familia incorpora además L_FreqFM (frecuencia de flujo) y un ajuste por RLVR con Flow-GRPO, combinados en un "Trinity 3-Way Soup" (mezcla de pesos de tres variantes).

El preentrenamiento es auto-supervisado sobre el corpus pEEG v6.2 Track C (Commercial-78 Clean Corpus), que comprende 20.787 horas de EEG. La evaluación se realiza con sondas lineales congeladas (TorchProbe, regresión logística L2, 3 cabezas sobre `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`) exclusivamente sobre particiones de validación sujeto-disjuntas; las particiones de test permanecen selladas bajo un protocolo de cero fuga. La entrada es EEG de scalp a 200 Hz con filtro paso banda 0,3–75 Hz, notch de red, normalización `uV/100` y recorte a `[-20, 20]`, admitiendo entre 2 y 128+ canales en montajes 10-20, 10-10 o bipolares mediante `ElectrodePE6D`.

## Capacidades

- Extracción de características (feature-extraction) de señales EEG multicanal en modo zero-shot sobre cualquier montaje 10-20, 10-10 o bipolar.
- Clasificación de eventos epilépticos y detección de crisis (TUEV, Siena).
- Estadificación y análisis del sueño (HMC, Sleep-EDF).
- Decodificación de imaginación motora (BCIC-IV-2a, BCIC-2a NA, PhysioNet-MI, PhysMI NA).
- Detección de potenciales evocados P300 (ERP-BCI) y respuesta visual de estado estacionario (SSVEP-Nakanishi).
- Estimación de carga cognitiva (EEGMAT) y reconocimiento de afecto (FACED).
- Detección de habla interna (Inner Speech) y monitorización en UCI (HMS-6).
- Generación mediante ODE de 12 pasos (bundle generativo).
- Inferencia nativa en Rust y en navegador vía WebAssembly con cuantización i8 y q4_0.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplicable (modelo de señal, no de lenguaje).

## Casos de uso

- Monitorización de crisis epilépticas en UCI: el modelo obtiene 95,66 de AUROC en Siena con una sonda lineal congelada, por lo que puede integrarse en un pipeline de vigilancia continua que extrae embeddings cada 10 s y los pasa a un clasificador ligero.
- Estadificación automática del sueño: con 76,24 de BAcc en HMC y 74,86 en Sleep-EDF, permite construir un sistema de hipnograma a partir de registros nocturnos multicanal sin reentrenar el encoder.
- Interfaces cerebro-computadora para imaginación motora: sus 43,82 de BAcc en BCIC-IV-2a y 46,95 en PhysioNet-MI lo hacen útil como extractor de características en tiempo real dentro de un decodificador BCI, reduciendo el coste de calibración por sujeto.
- Detección de P300 en paradigmas de atención: 75,25 de AUROC en ERP-BCI posibilita sistemas de deletreo o evaluación cognitiva basados en potenciales evocados.
- Decodificación SSVEP para control sin manos: 55,00 de BAcc en SSVEP-Nakanishi lo habilita como base para interfaces de selección de comandos por mirada.
- Evaluación de carga mental en entornos de trabajo: 89,31 de AUROC en EEGMAT permite estimar carga cognitiva en tareas de monitorización o conducción.
- Aplicaciones web de neurociencia: los bundles q4_0 de 20,7 MB (encoder) y 39,6 MB (generativo) permiten ejecutar el modelo en el navegador vía WebAssembly sin servidor, útil para demos, docencia o procesamiento local con privacidad de datos.
- Investigación en afecto y estados internos: 30,06 de BAcc en FACED y 26,10 en Inner Speech sirven como línea base para estudiar representaciones de emoción y habla interna.

## Benchmarks y rendimiento

Resultados estrictos sobre particiones de validación (VAL) sujeto-disjuntas, con sondas lineales congeladas. Las deltas se miden frente al ancla `pEEG v2_big` (53,06 % de media).

| Benchmark | Metrica | pEEG-v6-44M-DeCo-Trinity | v2_big (ancla) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 54,32 | 56,78 | -2,46 pp |
| TUEV (eventos) | BAcc (%) | 57,56 | 54,62 | +2,94 pp |
| Siena (crisis) | AUROC (%) | 95,66 | 97,86 | -2,21 pp |
| HMC (sueno) | BAcc (%) | 76,24 | 75,14 | +1,10 pp |
| Sleep-EDF | BAcc (%) | 74,86 | 74,13 | +0,73 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 43,82 | 38,28 | +5,54 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 31,35 | 28,40 | +2,94 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 46,95 | 45,62 | +1,33 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 32,20 | 34,10 | -1,89 pp |
| FACED (afecto) | BAcc (%) | 30,06 | 25,88 | +4,18 pp |
| ERP-BCI (P300) | AUROC (%) | 75,25 | 59,54 | +15,70 pp |
| EEGMAT (carga) | AUROC (%) | 89,31 | 90,34 | -1,02 pp |
| SSVEP-Nakanishi | BAcc (%) | 55,00 | 35,56 | +19,44 pp |
| Inner Speech | BAcc (%) | 26,10 | 26,54 | -0,44 pp |
| Media 14 tareas | Macro mean | 56,33 % | 53,06 % | +3,28 pp (9/14 victorias) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 164,7 MB en `ckpt.pt`, por lo que cabe holgadamente en cualquier GPU con 1 GB o más; en BF16 el encoder de 43 M ronda los 170 MB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se recomienda A100, H100, RTX 4090 o RTX 3090. El ejemplo de la model card usa autocast BF16 en CUDA.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3050, etc.).
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder`; Rust nativo con los bundles `.npz`; WebAssembly en navegador con los bundles i8 y q4_0. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de señal).
- Latencia y throughput: la ODE de 12 pasos en Rust CPU reduce su latencia un 13-16 % respecto a la variante de 51 M; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v6-44M-DeCo-Trinity | 43,16 M | EEG 200 Hz, 2-128+ canales | 56,33 % media 14 tareas (VAL) | peeg-responsible-use | Hugging Face + Rust/WASM |
| pEEG v2_big | 51,1 M | EEG 200 Hz | 53,06 % media 14 tareas (VAL) | no disponible en esta ficha | Hugging Face (linaje pEEG) |
| pEEG v6 hasta 314,5 M | hasta 314,5 M | EEG 200 Hz | inferior al campeon de 43,2 M segun la model card | no disponible en esta ficha | Hugging Face (linaje pEEG) |

No se dispone de datos de benchmarks de otros modelos fundacionales de EEG (por ejemplo, de familias externas) en la informacion proporcionada, por lo que la comparativa se limita al linaje pEEG.

## Limitaciones y advertencias

- Modelo de investigación e ingeniería: no es un dispositivo médico y no debe usarse para diagnóstico o decisión clínica sin validación regulatoria.
- Las particiones de test permanecen selladas; todas las cifras publicadas son de validación, no de test.
- Riesgo de sesgo por composición del corpus: el preentrenamiento usa el corpus Commercial-78 Clean, y el rendimiento puede degradarse en poblaciones, montajes o equipos no representados.
- Rendimiento desigual entre tareas: Inner Speech (26,10), FACED (30,06) y BCIC-2a NA (31,35) están cerca del azar, por lo que no son adecuadas para producción sin ajuste adicional.
- Dependencia del montaje y del preprocesado: requiere 200 Hz, filtro 0,3-75 Hz, notch de red y normalización `uV/100` con recorte a `[-20, 20]`; desviarse de este pipeline puede invalidar las representaciones.
- Licencia `peeg-responsible-use`: es una licencia de uso responsable, no una licencia open source estándar; es imprescindible revisar `LICENSE` antes de cualquier uso comercial.
- Sin datos de idioma ni capacidades de texto: no es un modelo de lenguaje y no admite tool calling ni razonamiento multi-paso.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.
- Las etiquetas think no aparecen en la model card; no se documenta modo de razonamiento explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v6-44M-DeCo-Trinity
- Repositorio de código: https://github.com/thepiglab/pEEG
- Licencia: https://huggingface.co/mkieffer/pEEG-v6-44M-DeCo-Trinity/blob/main/LICENSE
- Configuración: https://huggingface.co/mkieffer/pEEG-v6-44M-DeCo-Trinity/blob/main/config.json
- Resultados de validación: https://huggingface.co/mkieffer/pEEG-v6-44M-DeCo-Trinity/blob/main/bench_val_only.json
