# Dgalaxy/cellgemma-pbmc-native-k200

## Resumen

CellGemma-PBMC-Native-K200 es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el modelo base `google/cellgemma-e4b` de Google DeepMind, orientado a la prediccion de respuestas transcripcionales a perturbaciones farmacologicas en celulas mononucleares de sangre periferica (PBMC). Lo publica el usuario Dgalaxy como un piloto exploratorio y, de forma explicita, como resultado negativo: el adaptador mejora el rendimiento zero-shot del modelo base, pero no supera a una linea base trivial de frecuencias por tipo celular.

El adaptador se entrena sobre el dataset Open Problems Single-Cell Perturbations (PBMC), con 146 compuestos y 6 tipos celulares, usando un split con farmacos retenidos. La innovacion metodologica no esta en la arquitectura (el modelo base no se modifica) sino en el formato nativo de prompt/target con listas de genes recortadas a K=200 y en la evaluacion rigurosa con bootstrapping pareado frente a baselines.

Su relevancia es doble: por un lado, demuestra que el ajuste fino de un modelo biologico especializado puede recuperar el condicionamiento por tipo celular; por otro, evidencia que con n=20 y cuantizacion 4-bit no se observa generalizacion especifica al farmaco. Es un caso de estudio util sobre como disenar y reportar evaluaciones honestas en IA para biologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base `google/cellgemma-e4b`) |
| Parametros totales | no disponible (adaptador LoRA con r=16, alpha=32; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt nativo recortado a K=200 genes) |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA) para entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (dominio biologico; entrada/salida basada en listas de genes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 16 y alpha 32 aplicado sobre el modelo base `google/cellgemma-e4b`, que no se modifica ni se redistribuye. El entrenamiento se realizo con QLoRA en 4 bits NF4, learning rate 2e-4, schedule coseno, 165 pasos (aproximadamente 2.5 epocas) y unas 6.3 horas de tiempo de pared incluyendo evaluaciones, sobre una configuracion de 2x T4 (16 GB) de Kaggle.

Los datos provienen de Open Problems Single-Cell Perturbations (PBMC): 146 compuestos, 6 tipos celulares, una dosis por farmaco. El split retiene farmacos (seed=42, 15% de validacion): 125 farmacos de entrenamiento (525 filas) y 21 de validacion (89 filas). Los targets se construyen como pseudobulk de counts crudos por (tipo celular, farmaco) mas controles DMSO, normalizados por tamano de libreria (1e4) y transformados con log1p sobre 13.690 genes que mapean a tokens unicos del modelo base. Los targets nativos son los 100 genes con mayor valor absoluto de la senal residual firmada, con un `mean_shift` calculado solo sobre farmacos de entrenamiento. Respecto a la model card original, se recortaron las listas de contexto (`Source:` y `Mean Global prediction:`) de 1.000 a 200 genes para ajustarse al hardware.

## Capacidades

- Prediccion de perfiles de expresion genica diferencial ante perturbaciones farmacologicas en PBMC.
- Generacion de listas de genes ordenadas por magnitud de cambio (top-100) con signo (up/down).
- Condicionamiento por tipo celular: el adaptador recupera informacion de contexto celular (lo demuestra la mejora frente a zero-shot).
- Procesamiento de prompts en formato nativo con listas de genes como tokens (hasta K=200 en esta version).
- Evaluacion comparativa frente a baselines estadisticos (frecuencia por tipo celular, 1-NN Tanimoto).
- No se documentan capacidades de tool calling, agentes, vision, audio ni thinking mode.

## Casos de uso

- Investigacion en farmacogenomica: usar el adaptador para generar hipotesis sobre que genes se sobreexpresan o reprimen ante un farmaco candidato en PBMC, siempre como senal exploratoria y no como sustituto de validacion experimental.
- Reproduccion de resultados negativos: el repositorio sirve como plantilla metodologica para evaluar adaptadores biologicos con bootstrapping pareado y baselines triviales, evitando conclusiones infladas.
- Benchmarking de modelos de celula unica: comparar el rendimiento de CellGemma frente a metodos clasicos (frecuencia por tipo celular, similitud quimica Tanimoto) en tareas de prediccion de respuesta.
- Docencia y formacion: caso practico de QLoRA en 4 bits sobre hardware consumer (2x T4) con un dataset biologico real y evaluacion estadistica rigurosa.
- Desarrollo de pipelines de evaluacion: reutilizar el codigo del repositorio GitHub para montar evaluaciones con intervalos de confianza bootstrap en tareas de recuperacion de genes.
- Analisis de sensibilidad a la construccion de targets: el estudio post-hoc con z-scores moderados (s0 en p50/p75/p90) permite estudiar como la normalizacion de varianza cambia el regimen del benchmark.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de validacion con farmacos retenidos (n=20 filas disjuntas y n=89 filas totales de validacion). Metrica principal: solapamiento top-100 de genes.

| Setup | Target | Split / n | Top-100 overlap | Sign agreement |
|---|---|---|---|---|
| Native zero-shot (4-bit) | Residual crudo por counts | No emparejado (n=9) | 3.7% | no disponible |
| Native QLoRA (K=200, 2.5 ep) | Residual crudo por counts | Val disjunta (n=20) | 30.0% | 60.1% |
| Frecuencia por tipo celular | Residual crudo por counts | Val disjunta (n=20) | 35.7% | 59.8% |
| Frecuencia por tipo celular | Residual crudo por counts | Val completa (n=89) | 32.9% | 61.9% |
| Tanimoto 1-NN (Morgan r=2) | Residual crudo por counts | Val disjunta (n=20) | 23.1% | 54.8% |
| Frecuencia por tipo celular | Residual centrado por tipo celular | Val completa (n=89) | 34.5% | 64.5% |
| v1 custom prompt (QLoRA) | de_train (signed -log10 p) | Split aleatorio (n=5-10) | 1.3% | no disponible |
| v2 custom prompt (QLoRA) | de_train (signed -log10 p) | Farmaco retenido (n=20) | 6.35% | no disponible |

Diferencia pareada adaptador menos baseline de frecuencia: -5.60% (IC 95% bootstrap de 10.000 remuestreos: [-10.15%, -0.75%], n=20); el adaptador gana en 5 de 20 filas.

## Requisitos de hardware

- Entrenamiento realizado en 2x T4 (16 GB) de Kaggle con QLoRA 4-bit NF4, lo que confirma viabilidad en GPU consumer de gama media.
- Inferencia del adaptador: requiere cargar el modelo base `google/cellgemma-e4b`; la VRAM depende del modelo base y de la cuantizacion elegida (no disponible el detalle exacto).
- GPU recomendadas para inferencia: T4, RTX 3090, RTX 4090, A100 o H100 segun el formato del modelo base; el adaptador en si ocupa aproximadamente 1 GB de repositorio.
- Cabe en GPU consumer (T4 16 GB confirmado para entrenamiento 4-bit; inferencia 4-bit presumiblemente tambien, aunque no se detalla).
- Opciones de despliegue: PEFT sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dgalaxy/cellgemma-pbmc-native-k200 | Adaptador LoRA sobre CellGemma-E4B | no disponible (K=200 genes) | Prediccion de respuesta a farmacos en PBMC | Apache 2.0 | Hugging Face + GitHub |
| google/cellgemma-e4b | no disponible | no disponible | Modelo biologico base (single-cell) | Apache 2.0 | Hugging Face |
| Baseline frecuencia por tipo celular | 0 (estadistico) | n/a | Prediccion por frecuencia historica | n/a | Implementacion propia |
| Tanimoto 1-NN (Morgan r=2) | 0 (quimica) | n/a | Similitud molecular | n/a | Implementacion propia |

No se dispone de otros adaptadores publicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo: el adaptador no supera a la linea base de frecuencia por tipo celular (diferencia -5.60%, IC 95% [-10.15%, -0.75%]).
- Tamano de evaluacion muy reducido (n=20 filas disjuntas), lo que limita la potencia estadistica y la generalizacion de las conclusiones.
- Entrenado con cuantizacion 4-bit y contexto recortado (K=200 frente a 1.000 de la model card original), lo que puede degradar el rendimiento respecto a bf16 nativo.
- La construccion de targets es una reconstruccion independiente del formato de la model card y puede diferir de la definicion interna de DEG.
- No apto para diagnostico clinico, atencion al paciente ni decisiones medicas (advertencia explicita del autor).
- Riesgo de alucinacion en la generacion de listas de genes; el sign agreement del 60.1% indica errores frecuentes en la direccion del cambio.
- El estudio post-hoc con z-scores moderados se selecciono tras ver el resultado no moderado, lo que introduce sesgo de seleccion; los autores lo advierten.
- Sin datos de sesgos demograficos ni de comportamiento multilingue (dominio biologico, no conversacional).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dominio de aplicacion requieren validacion adicional antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Dgalaxy/cellgemma-pbmc-native-k200
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Repositorio de codigo y reproducibilidad: https://github.com/Dhinakarg/cellgemma-pbmc-native-k200
- Dataset Open Problems Single-Cell Perturbations (PBMC): no disponible en la informacion proporcionada
- Paper o blog del adaptador: no disponible en la informacion proporcionada
