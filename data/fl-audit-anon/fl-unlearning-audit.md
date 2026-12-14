# fl-audit-anon/fl-unlearning-audit

## Resumen

`fl-audit-anon/fl-unlearning-audit` no es un modelo generativo al uso, sino un archivo de reproducibilidad (code and run records) asociado al manuscrito *Auditing Federated Unlearning in Medical Imaging: Known-Answer Controls for Membership Evidence and a Parameter-Space Diagnostic*. El repositorio contiene el codigo, los registros de ejecucion, las tablas, las figuras y los pesos necesarios para reproducir todos los numeros del articulo, centrado en auditar tecnicas de *federated unlearning* (olvido federado) en imagen medica.

El objeto de estudio tecnico es un ViT-B/16 (`vit_base_patch16_224` de `timm`) adaptado con LoRA y entrenado de forma federada mediante FedAvg sobre seis conjuntos de datos medicos (PathMNIST, DermaMNIST, BloodMNIST, OrganAMNIST, CAMELYON17-WILDS e ISIC 2019). El repositorio aporta 18 federaciones auditadas (seis datasets, tres semillas), barridos de sensibilidad del presupuesto de reparacion, controles conocidos (known-answer) y diagnosticos en el espacio de parametros.

Es relevante para investigadores en privacidad diferencial, *machine unlearning* y aprendizaje federado aplicado a salud, porque proporciona artefactos reproducibles (registros JSON, cache de puntuaciones por muestra, actualizaciones por ronda) para verificar afirmaciones de borrado y medir la evidencia de pertenencia mediante ataques de inferencia de membresia. No es un modelo para desplegar en produccion ni para inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (`vit_base_patch16_224`) con adaptadores LoRA, entrenamiento federado FedAvg |
| Parametros totales | no disponible (el backbone ViT-B/16 ronda los 86 M, pero el repositorio no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas declaradas) |
| Licencia | no disponible (existe un fichero `LICENSE` en el repo sin contenido declarado en la informacion) |
| Formato de pesos | checkpoints PyTorch (`.pt`), distribuidos en `mediforget_weights_core.zip` y `mediforget_weights_rounds.zip` |

## Arquitectura y entrenamiento

La arquitectura base es un ViT-B/16 preentrenado descargado por `timm` desde el Hub, al que se inyectan adaptadores LoRA (`fedmed_core/`). El entrenamiento es federado con FedAvg (`mediforget/train.py`), particionando cada dataset entre clientes: en ISIC 2019 los tres clientes corresponden a las colecciones de origen `bcn`, `ham10000` y `msk`, segun `data/clinical/isic2019/institution_mapping.json`. Se realizan 18 federaciones auditadas (seis datasets × tres semillas) y se generan checkpoints por ronda.

El repositorio implementa un pipeline completo de *unlearning* y auditoria: procedimientos de olvido y etapa de reparacion (`unlearning/`), un registro por cliente `C_k` (`contribution/tracing.py`), evaluacion de inferencia de membresia y medidas en el espacio de parametros (`verification/evaluator.py`), y scripts de auditoria (`audit/`) que incluyen controles conocidos, linea base FedEraser con calibracion, referencias emparejadas, control positivo de los ataques y una regla de borrado proyectivo. Tambien hay un barrido de sensibilidad (`scripts/run_sensitivity_grid.py`) sobre presupuesto de reparacion y ratio de borrado. El codigo se ejecuto con Python 3.13 sobre una NVIDIA RTX 5000 Ada. No se detalla en la informacion el volumen de tokens ni la composicion exacta de los datasets mas alla de los seis conjuntos citados.

## Capacidades

- Clasificacion de imagenes medicas mediante ViT-B/16 con LoRA (no es un modelo generativo ni conversacional).
- Entrenamiento federado reproducible con FedAvg y registro por cliente.
- Procedimientos de *machine unlearning* y etapa de reparacion posteriores al olvido.
- Auditoria de privacidad: ataques de inferencia de membresia (incluida la base y variantes tipo LiRA) y control positivo de los ataques.
- Diagnostico en el espacio de parametros para medir la evidencia de borrado.
- Controles conocidos (known-answer) sobre DermaMNIST e ISIC 2019 para validar la metodologia.
- Reproduccion completa de tablas, figuras y manuscrito a partir de registros almacenados, sin GPU ni pesos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados de investigacion: ejecutar los scripts de `mediforget/audit/` para regenerar tablas y figuras del manuscrito sin GPU, util para revisores y replicaciones.
- Auditoria de privacidad en modelos medicos federados: usar `verification/evaluator.py` para medir la evidencia de pertenencia de muestras concretas y cuantificar el exito de un ataque de inferencia de membresia.
- Validacion de tecnicas de unlearning: comparar el modelo original, el olvidado y el reparado con las referencias emparejadas para verificar que el borrado elimina la influencia del cliente retirado.
- Investigacion en aprendizaje federado sanitario: reutilizar `fedlib/` y `mediforget/train.py` para reproducir particiones por institucion (por ejemplo, las tres colecciones de ISIC 2019) y estudiar el efecto de la heterogeneidad entre clientes.
- Desarrollo de metodologias de control known-answer: emplear `runs_known/` y `runs_known_c30/` como plantilla para disenar federaciones con respuesta conocida y calibrar detectores de fuga.
- Estudio de compromisos privacidad-utilidad: usar el barrido de sensibilidad (`run_sensitivity_grid.py`) para analizar como varia la utilidad del modelo segun el presupuesto de reparacion y el ratio de borrado.
- Formacion y docencia: servir de ejemplo ejecutable de un pipeline completo de unlearning federado con evaluacion de membresia, adecuado para cursos de privacidad en ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio genera tablas y figuras del manuscrito, pero los valores numericos concretos no se incluyen en la model card proporcionada.

## Requisitos de hardware

- Entrenamiento y evaluacion: una NVIDIA RTX 5000 Ada fue suficiente para ejecutar todo el pipeline, segun la model card.
- Reproduccion de tablas y figuras (paso A): no requiere GPU, ni pesos, ni datasets; solo Python 3.13 y las dependencias de `requirements.txt`.
- Pesos: el repositorio ocupa 5,0 GB; el codigo solo son 36 MB, por lo que conviene descargar con `--exclude "*.zip"` si solo se necesita el codigo.
- Inferencia sobre ViT-B/16 con LoRA: cabe en GPUs de consumo (por ejemplo, RTX 4090 o inferiores), aunque la informacion no aporta cifras de VRAM ni de latencia.
- Despliegue: no se documentan opciones tipo vLLM, llama.cpp, Ollama o TGI; el codigo es PyTorch con `timm` y `wilds`/`medmnist`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fl-unlearning-audit (este) | Repositorio de auditoria + ViT-B/16 con LoRA | no disponible | no aplica | no disponible | Hugging Face, 5,0 GB |
| FedEraser (linea base incluida) | Metodo de unlearning federado | depende del backbone | no aplica | no disponible | Implementado en `audit/runs_federaser/` |
| ViT-B/16 original (`timm`) | Vision Transformer | ~86 M | no aplica | Apache 2.0 (segun `timm`) | Hub de Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: no genera texto, no razona y no soporta conversacion ni tool calling; su uso previsto es la investigacion en unlearning federado.
- La licencia no esta declarada en la informacion; antes de cualquier uso comercial o redistribucion debe revisarse el fichero `LICENSE` del repositorio.
- Los datasets no se incluyen; es necesario descargar MedMNIST v2, CAMELYON17-WILDS e ISIC 2019 por separado y respetar sus condiciones de uso.
- El autor figura como anonimo (`fl-audit-anon`), lo que dificulta la trazabilidad y la atribucion del trabajo.
- El repositorio no declara resultados de benchmarks ni metricas de rendimiento en la model card; cualquier cifra debe extraerse ejecutando los scripts.
- Al tratarse de datos medicos, los modelos entrenados pueden incorporar sesgos de las poblaciones de origen (`bcn`, `ham10000`, `msk` en ISIC 2019) y no deben usarse para diagnostico clinico.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los diagnosticos de privacidad pueden dar falsos positivos o negativos segun el ataque y el tamano de muestra; el repositorio incluye controles positivos precisamente para mitigar este riesgo.
- La reproducibilidad depende de versiones concretas de Python 3.13, `timm`, `wilds` y `medmnist`; cambios en estas dependencias pueden alterar los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fl-audit-anon/fl-unlearning-audit
- MedMNIST v2: https://medmnist.com
- CAMELYON17-WILDS: https://wilds.stanford.edu
- ISIC 2019 Challenge: https://challenge.isic-archive.com/landing/2019/
- `timm` (backbone ViT-B/16): https://github.com/huggingface/pytorch-image-models
