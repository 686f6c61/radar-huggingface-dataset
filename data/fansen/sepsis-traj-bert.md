# fansen/Sepsis-Traj-BERT

## Resumen

Sepsis-Traj-BERT es un transformer de tipo encoder (estilo BERT) diseñado para predecir mortalidad intrahospitalaria en pacientes con sepsis a partir de trayectorias fisiológicas de las primeras 72 horas tras el ingreso. Lo desarrolla el usuario fansen y se publica bajo licencia MIT con pesos en PyTorch. El modelo procesa 15 canales fisiológicos muestreados cada 12 horas (6 pasos temporales x 15 canales = 90 tokens) y aplica una estratificación de riesgo en tres niveles calibrada por temperatura.

Arquitectonicamente es compacto: d_model 64, 4 cabezas de atención, 6 capas y FFN de 256, con RoPE y embeddings específicos para valores ausentes (etiqueta [MISS]) indexados por día. El repositorio incluye los pesos (`traj_bert_72h.pt`) y un fichero `scalars.json` con estadísticas agregadas de normalización (medianas, IQR y bordes OOV de 16 bins), sin datos de pacientes.

Su relevancia radica en que aborda un problema clínico de alto impacto (mortalidad por sepsis en UCI) con un modelo ligero y reproducible, validado externamente en varias cohortes (dos cohortes de UCI especializada, eICU con 26.756 casos y SICDB con 977), con AUROC de 0,866 en test interno y entre 0,699 y 0,775 en validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT con RoPE, pooling CLS y embeddings de valores ausentes indexados por día |
| Parametros totales | no disponible (config: d_model 64, n_layers 6, n_heads 4, ffn 256) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 90 tokens (6 pasos temporales x 15 canales fisiológicos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; etiquetas y documentación) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoints/traj_bert_72h.pt`, con claves `state_dict`, `config`, `auc_val`, `pos_weight`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 6 capas con atención multi-cabeza (4 cabezas), dimensión de modelo 64 y FFN de 256. Cada token representa la observación de uno de los 15 canales fisiológicos en uno de los 6 pasos temporales (cada 12 horas durante las primeras 72 horas). La posición se codifica con RoPE y con índices específicos de paso (daypos 0..5) y de canal (chpos 0..14). El modelo distingue tres tipos de celda: OBS (valor observado), MISS (valor ausente antes del límite de censura por admisión) y PAD (fuera del rango de entrenamiento). Los valores se estandarizan con `(x - median) / iqr` por canal y se proyectan mediante una capa value-MLP.

Se entrenó con 2.127 admisiones por sepsis de MIMIC-IV (bajo DUA de PhysioNet). El checkpoint incluye `pos_weight` para compensar el desbalance de clases. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (no aplica habitualmente en un modelo de clasificación). La predicción final es de mortalidad intrahospitalaria con calibración de temperatura y estratificación en tres niveles de riesgo mediante terciles específicos de cohorte.

## Capacidades

- Predicción de mortalidad intrahospitalaria a partir de trayectorias fisiológicas de 72 horas.
- Estratificación de riesgo en tres niveles (bajo, medio, alto) con calibración de temperatura.
- Manejo explícito de valores ausentes mediante tokens [MISS] y de valores fuera de rango mediante PAD.
- Procesamiento de series temporales multivariantes de 15 canales fisiológicos en 6 pasos de 12 horas.
- Salida probabilística calibrada (p_cal) apta para umbralización por terciles de cohorte.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es un modelo discriminativo de clasificación.
- Capacidad multilingüe: no aplica; el modelo opera sobre valores numéricos y etiquetas en inglés.

## Casos de uso

- Triaje de riesgo en UCI: el modelo puntúa las primeras 72 horas de datos fisiológicos de un paciente con sepsis y asigna un nivel de riesgo, permitiendo priorizar la atención de los pacientes en el estrato alto (mortalidad observada del 56,0 % al 80,1 % según cohorte).
- Sistemas de alerta temprana en historia clínica electrónica: integrado como módulo de scoring que consume 15 canales a intervalos de 12 horas y emite una probabilidad calibrada para activar alertas clínicas.
- Validación externa y auditoría de modelos: el repositorio incluye `scalars.json` con estadísticas agregadas y un script de calibración (`score_calibrated.py`), lo que permite reproducir la evaluación en cohortes propias (eICU, SICDB) sin datos de pacientes incluidos.
- Investigación en modelos clínicos ligeros: con d_model 64 y 6 capas, sirve como línea base reproducible para comparar arquitecturas de transformers sobre series temporales fisiológicas.
- Estratificación para ensayos clínicos: la estabilidad de asignación de estrato del 97,8 % al 99,7 % (margen conformal del 90 %) permite usar los niveles de riesgo para estratificar cohortes de estudio.
- Monitorización de pacientes críticos en tiempo casi real: al operar sobre 90 tokens, la inferencia es muy ligera y puede ejecutarse en CPU o GPU de gama baja dentro de un pipeline hospitalario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC (test interno) | 0,866 |
| AUROC (dos cohortes de UCI especializada) | 0,775 / 0,752 |
| AUROC (eICU, 26.756 casos) | 0,713 |
| AUROC (SICDB, 977 casos) | 0,699 |
| AUPRC | 0,552 - 0,926 |
| Mortalidad en estrato alto | 56,0 % - 80,1 % |
| Estabilidad de asignación de estrato | 97,8 % - 99,7 % (margen conformal del 90 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo de clasificación clínica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con d_model 64, 6 capas y FFN 256, el modelo es del orden de cientos de miles de parámetros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU (incluso integrada) es suficiente dada la escala del modelo.
- Cabe en GPU consumer: sí, en todas las gamas actuales (por ejemplo RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load` y la clase `BertTSM` de `eval_bert.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo discriminativo de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El modelo pertenece a la categoría de transformers para series temporales clínicas (predicción de mortalidad en sepsis), donde alternativas habituales serían modelos como LSTM/GRU sobre trayectorias fisiológicas o transformers genéricos de series temporales; sin embargo, no se dispone de datos de rendimiento de esas alternativas en la información proporcionada para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sepsis-Traj-BERT | no disponible (d_model 64, 6 capas) | 90 tokens | MIT | Hugging Face (fansen/Sepsis-Traj-BERT) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: entrenado únicamente con 2.127 admisiones de MIMIC-IV (una única institución), lo que puede introducir sesgos de población y de práctica clínica; el rendimiento cae de forma notable en validación externa (AUROC de 0,866 a 0,699-0,775).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de calibración deficiente fuera de la distribución de entrenamiento; el autor recomienda recalibrar la temperatura con una partición reservada de la cohorte de scoring.
- Limitaciones de contexto o idioma: el contexto está fijado a 90 tokens (6 pasos x 15 canales); no procesa texto libre ni otros idiomas distintos del inglés en sus etiquetas.
- Restricciones de licencia: licencia MIT, que permite uso comercial; sin embargo, el entrenamiento se realizó bajo el DUA de PhysioNet para MIMIC-IV, por lo que la redistribución de datos derivados de pacientes puede estar sujeta a restricciones adicionales.
- Caveats para producción: el repositorio no incluye datos de pacientes ni puntuaciones por paciente; la asignación de estratos depende de terciles específicos de cada cohorte, por lo que no es transferible sin recalibración; el tamaño del repo es de 0,0 GB y las descargas/likes son 0, lo que indica que es un artefacto de investigación sin adopción verificada.
- No es un dispositivo médico: no se documenta validación regulatoria ni uso clínico aprobado; cualquier uso en atención real requiere validación prospectiva y cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/fansen/Sepsis-Traj-BERT
- Repositorio de código (referenciado en la model card): https://github.com/liufan-creat/sepsis-diagnosis
- Paper: no disponible en la información proporcionada
- Demo: no disponible
