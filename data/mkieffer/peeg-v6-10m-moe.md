# mkieffer/pEEG-v6-10M-MoE

## Resumen

pEEG-v6-10M-MoE es un modelo fundacional de electroencefalografía (EEG) desarrollado por el autor independiente mkieffer (thepiglab) dentro de la familia pEEG, en su generación v6 y en el nivel de tamaño "Small". No procesa texto ni imágenes: es un extractor de características para series temporales de EEG de cuero cabelludo muestreadas a 200 Hz, entrenado de forma auto-supervisada sobre un corpus clínico de 20.787 horas. Su relevancia radica en que alcanza un 55,23 % de media macro en un conjunto estricto de 14 tareas clínicas de validación con solo 9,87 millones de parámetros en el checkpoint, superando en 2,17 puntos porcentuales a un modelo ancla de 51,1 millones de parámetros.

La arquitectura es una variante híbrida denominada PEEGFlow BiGDN con atención residual por bloques (Block AttnRes) y una capa de mezcla de expertos dispersa (SparseSwiGLUMoE, configuración 1S+2/8R) con predicción x al estilo JiT. El modelo se distribuye junto con bundles cuantizados a int8 compilados para Rust y WebAssembly, lo que permite inferencia en CPU sin dependencia de PyTorch ni de GPU.

El modelo se publica bajo una licencia de uso responsable propia (peeg-responsible-use) y se declara explícitamente como modelo de investigación e ingeniería, no como dispositivo médico. Es relevante ahora porque demuestra que un modelo de 10 millones de parámetros puede competir con alternativas cinco veces mayores en tareas clínicas de EEG, y porque su empaquetado WASM facilita el despliegue en entornos de borde y navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEEGFlow BiGDN + Block AttnRes + SparseSwiGLUMoE (1S+2/8R, JiT x-prediction) |
| Parametros totales | 9,87 M (checkpoint); 10,1 M nominales en la tier Small MoE |
| Parametros activos | no disponible (la model card no desglosa los parámetros activos de los expertos) |
| Longitud de contexto | no disponible (ventana de entrada de ejemplo: 2000 muestras = 10 s a 200 Hz; el número máximo de canales es 2–128+) |
| Tipos de cuantizacion | int8 (bundles i8 para Rust/WASM); checkpoint PyTorch en precisión completa |
| Idiomas soportados | no aplica (modelo de series temporales de EEG, no de lenguaje) |
| Licencia | peeg-responsible-use (licencia de uso responsable propia, etiquetada como "other") |
| Formato de pesos | ckpt.pt (PyTorch), npz (bundles int8 Rust/WASM) |

## Arquitectura y entrenamiento

El modelo sigue la familia PEEGFlow: un backbone BiGDN (recurrencia lineal de tiempo lineal) con dimensiones d_model=192, profundidad de 6 capas, 6 cabezas de atención y parches de 100 muestras. Incorpora Block AttnRes (atención residual por bloques) y una capa de mezcla de expertos dispersa SparseSwiGLUMoE con configuración 1S+2/8R, es decir, un experto compartido más dos expertos enrutados de un total de ocho, con predicción x al estilo JiT. La entrada se normaliza a 200 Hz con filtro paso banda de 0,3–75 Hz, notch de red eléctrica, escalado uV/100 y recorte a [-20, 20]. El modelo acepta montajes referenciales 10-20, 10-10 y bipolares de 2 a 128+ canales mediante un codificador de posición de electrodos denominado ElectrodePE6D, lo que permite inferencia zero-shot con montajes arbitrarios.

El preentrenamiento se realizó en la Wave-2 de pEEG v6 (w2_10m_moe_flow_20kh) sobre el corpus "Commercial-78 Clean Corpus" de 20.787 horas, sin datos de las categorías -NC ni -SA, con un conjunto de retención de 14.086 sujetos y protocolo de cero fuga entre sujetos. Se empleó el optimizador NorMuon. La model card no detalla el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplicables en un modelo de representación). Los splits de test permanecen sellados; todas las métricas publicadas corresponden a validación.

## Capacidades

- Extracción de características de EEG: produce representaciones pooled (pooled, 192 dimensiones) y por canal (per_channel, C × 192) a partir de ventanas de señal.
- Soporte de montajes arbitrarios: acepta configuraciones 10-20, 10-10 y bipolares de 2 a 128+ canales de forma zero-shot mediante ElectrodePE6D.
- Clasificación clínica mediante sondas lineales congeladas: eventos (TUEV), crisis epilépticas (Siena), sueño (HMC, Sleep-EDF), UCI (HMS-6), imaginación motora (BCIC-IV-2a, PhysioNet-MI), afecto (FACED), P300 (ERP-BCI), carga cognitiva (EEGMAT), SSVEP e inner speech.
- Generación: incluye un bundle generativo de ODE de 12 pasos (peeg_v6_10m_moe_gen_i8.npz), lo que indica capacidad de modelado generativo de la señal, no solo de representación.
- Inferencia en CPU: bundles int8 bit-exactos para Rust y WebAssembly, sin necesidad de GPU ni de PyTorch.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Monitorización de crisis epilépticas: el modelo obtiene 94,59 % de AUROC en Siena con sondas lineales congeladas; integraría un pipeline que extrae embeddings por ventana y alimenta un clasificador ligero para alertas en UCI o telemetría domiciliaria.
- Detección de eventos EEG en vídeo-EEG: con 60,55 % de BAcc en TUEV, sirve como extractor de características previo a un clasificador de eventos (picos, ondas agudas) en laboratorios de epilepsia.
- Clasificación de estadios de sueño: 74,97 % de BAcc en HMC y 73,23 % en Sleep-EDF permiten usarlo como base para un pipeline de polisomnografía automatizada con montajes reducidos.
- Interfaces cerebro-computador (BCI): 72,80 % de AUROC en ERP-BCI (P300) y 47,22 % de BAcc en SSVEP-Nakanishi lo hacen adecuado para decodificar intención en sistemas de comunicación asistida.
- Imaginación motora para rehabilitación: 47,40 % de BAcc en PhysioNet-MI (64 canales) y 41,54 % en BCIC-IV-2a permiten prototipos de control de prótesis o exoesqueletos con calibración mínima.
- Estimación de carga cognitiva: 88,49 % de AUROC en EEGMAT lo habilita para evaluar esfuerzo mental en entornos de formación o conducción.
- Despliegue en el borde o en navegador: los bundles int8 de 9,0 MB (encoder) y 13,6 MB (generativo) permiten ejecutar inferencia en dispositivos sin GPU mediante Rust/WASM, por ejemplo en cascos EEG portátiles o aplicaciones web de investigación.
- Investigación en neurociencia: las representaciones congeladas sirven como features para estudios de afecto (FACED, 27,84 % de BAcc) o inner speech (26,10 %), donde el rendimiento es bajo y se usaría como línea base.

## Benchmarks y rendimiento

Resultados estrictos en validación (VAL) con sondas lineales congeladas (TorchProbe, regresión logística L2, máximo de 3 cabezas). Los splits de test permanecen sellados.

| Benchmark | Metrica | pEEG-v6-10M-MoE (VAL) | v2_big (VAL) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 54,97 | 56,78 | -1,81 pp |
| TUEV (eventos) | BAcc (%) | 60,55 | 54,62 | +5,93 pp |
| Siena (crisis) | AUROC (%) | 94,59 | 97,86 | -3,28 pp |
| HMC (sueño) | BAcc (%) | 74,97 | 75,14 | -0,18 pp |
| Sleep-EDF | BAcc (%) | 73,23 | 74,13 | -0,90 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 41,54 | 38,28 | +3,26 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 30,85 | 28,40 | +2,45 pp |
| PhysioNet-MI (64 ch) | BAcc (%) | 47,40 | 45,62 | +1,78 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 32,65 | 34,10 | -1,45 pp |
| FACED (afecto) | BAcc (%) | 27,84 | 25,88 | +1,96 pp |
| ERP-BCI (P300) | AUROC (%) | 72,80 | 59,54 | +13,26 pp |
| EEGMAT (carga) | AUROC (%) | 88,49 | 90,34 | -1,85 pp |
| SSVEP-Nakanishi | BAcc (%) | 47,22 | 35,56 | +11,67 pp |
| Inner Speech | BAcc (%) | 26,10 | 26,54 | -0,44 pp |
| Media 14 tareas | Macro mean | 55,23 % | 53,06 % | +2,17 pp (7/14 victorias) |

Rendimiento declarado: 1,23x de throughput en GPU (3,86 ms en CUDA). No se publican comparaciones con modelos externos a la familia pEEG.

## Requisitos de hardware

- VRAM estimada: el checkpoint PyTorch ocupa 37,8 MB, por lo que la inferencia en FP32 requiere menos de 1 GB de VRAM incluyendo activaciones para lotes pequeños; en bfloat16 el peso es aún menor.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. La model card reporta 3,86 ms por inferencia en CUDA.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna e incluso en iGPU.
- CPU: los bundles int8 de Rust/WASM (9,0 MB encoder, 13,6 MB generativo) permiten inferencia en CPU sin GPU, incluyendo entornos WebAssembly.
- Opciones de despliegue: PyTorch mediante la librería eegfm (load_encoder), runtime Rust eegfm_rt con bundles npz int8, y WebAssembly. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,86 ms en CUDA con 1,23x de throughput relativo; no se publican cifras de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Media 14 tareas (VAL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-v6-10M-MoE | 9,87 M | EEG 200 Hz, 2–128+ canales, ventanas de 10 s | 55,23 % | peeg-responsible-use | Hugging Face + Rust/WASM |
| pEEG v2_big (ancla de la familia) | 51,1 M | EEG, mismas tareas | 53,06 % | no disponible en la informacion | Referencia interna de la model card |
| pEEG v4f3 10M | 10 M | EEG, HMS-6 | 55,0 % en HMS-6 (frente a 54,97 % de v6) | no disponible en la informacion | Referencia interna de la model card |

No se dispone de comparaciones con modelos fundacionales de EEG externos a la familia pEEG (por ejemplo, de otros laboratorios) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: la model card lo declara explícitamente como modelo de investigación e ingeniería; no debe usarse para diagnóstico o decisión clínica sin validación regulatoria.
- Los splits de test están sellados y todas las métricas son de validación; el rendimiento en test podría diferir.
- Rendimiento bajo en varias tareas: inner speech (26,10 %), FACED (27,84 %), BCIC-2a NA (30,85 %) y PhysMI NA (32,65 %) están cerca o por debajo de niveles útiles, lo que limita su uso directo en esas aplicaciones.
- Dependencia de la normalización de entrada: requiere 200 Hz, filtro 0,3–75 Hz, notch de red, escalado uV/100 y recorte a [-20, 20]; desviaciones degradan las representaciones.
- Sesgos: el corpus es "Commercial-78" con 14.086 sujetos, pero la model card no detalla su composición demográfica ni geográfica; el sesgo poblacional es desconocido.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero el bundle generativo de ODE puede producir señales sintéticas no fisiológicas; no se documenta su fidelidad.
- Licencia restrictiva: peeg-responsible-use impone condiciones de uso responsable; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Idiomas: no aplica; el modelo no procesa texto.
- Sin datos de parámetros activos del MoE ni del número de tokens de preentrenamiento, lo que dificulta estimar el coste real de entrenamiento y la eficiencia del enrutado.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-v6-10M-MoE
- Repositorio de código: https://github.com/thepiglab/pEEG
- Archivos del repo: ckpt.pt, config.json, bench_val_only.json, LICENSE, peeg_v6_10m_moe_i8.npz, peeg_v6_10m_moe_gen_i8.npz
- No se han encontrado en la información proporcionada enlaces a papers, blogs o demos adicionales.
