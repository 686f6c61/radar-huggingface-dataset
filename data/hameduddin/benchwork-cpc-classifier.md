# hameduddin/benchwork-cpc-classifier

## Resumen

Benchwork CPC Classifier es un modelo de clasificacion de texto especializado en asignar subclases del esquema Cooperative Patent Classification (CPC) a reivindicaciones independientes de patentes de utilidad concedidas por la USPTO. Lo desarrolla el usuario hameduddin y se construye mediante fine-tuning del encoder `sentence-transformers/all-MiniLM-L12-v2` sobre reivindicaciones independientes (first independent claim) de patentes estadounidenses.

El modelo resuelve un problema concreto de flujo de trabajo en propiedad intelectual: proponer rapidamente las 620 subclases CPC activas mas probables para una reivindicacion, con probabilidades calibradas y conjuntos de prediccion conformal. Su relevancia practica radica en que combina dos caracteristicas poco habituales en clasificadores legales: calibracion estadistica con cobertura conformal del 95% y ejecucion local en CPU (60-80 ms por reivindicacion en Apple Silicon) sin depender de servicios externos.

Tecnicamente es un modelo de clasificacion multi-etiqueta de 620 clases basado en un transformer encoder de 12 capas (MiniLM-L12), distribuido en formato safetensors para PyTorch, ONNX y Core ML, con licencia Apache-2.0 tanto en codigo como en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de sentence-transformers/all-MiniLM-L12-v2) con cabeza de clasificacion de 620 subclases CPC |
| Parametros totales | No disponible (el modelo base all-MiniLM-L12-v2 tiene aproximadamente 33 millones de parametros; el dato exacto del fine-tuning no se indica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo base MiniLM-L12-v2 tiene una ventana de 512 tokens; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors, ONNX y Core ML `.mlmodelc`; no se listan cuantizaciones explicitas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX, Core ML (`CPCSubclass.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo parte del encoder `sentence-transformers/all-MiniLM-L12-v2`, un transformer de 12 capas orientado a representaciones semanticas de frases, y le anade una cabeza de clasificacion para 620 subclases CPC activas en la USPTO. El entrenamiento se realiza sobre la primera reivindicacion independiente de patentes de utilidad concedidas (utility patent grants), es decir, sobre texto legal-tecnico en ingles con vocabulario altamente especializado.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en tareas de clasificacion). Si se indica que se aplica calibracion de probabilidades y conjuntos de prediccion conformal, con umbrales concretos: `listThresholdPpm = 50,443` y `reliableTop3Ppm = 358,125`, y una cobertura conformal calibrada del 95%. La evaluacion se realizo sobre `N = 70,607` concesiones de test, desglosada por seccion, clase y subclase.

Como innovacion practica destaca el diseno dual de ejecucion: un pipeline Python con PyTorch y exportacion a ONNX mediante `scripts/export_onnx.py`, y un runtime nativo en SwiftPM y Core ML (`BenchworkCPCClassifier`) pensado para ejecucion local determinista en CPU (`MLComputeUnits.cpuOnly`) en Apple Silicon.

## Capacidades

- Clasificacion de texto en 620 subclases CPC para reivindicaciones de patentes en ingles.
- Prediccion multi-etiqueta con probabilidades calibradas, lo que permite ordenar las subclases candidatas por confianza.
- Conjuntos de prediccion conformal con cobertura calibrada del 95%, utiles para medir incertidumbre de forma estadisticamente garantizada.
- Indicador de fiabilidad del top-3 (`is_reliable_top3` / `isReliableTop3`) basado en un umbral calibrado.
- Inferencia local rapida en CPU (60-80 ms por reivindicacion en Apple Silicon) con resultados deterministas.
- Exportacion a ONNX y a Core ML para integracion en aplicaciones nativas Swift.
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es un clasificador puro.

## Casos de uso

- Triage de solicitudes de patente en un despacho: al recibir una reivindicacion independiente, el clasificador devuelve las subclases CPC mas probables en menos de 100 ms en CPU local, acelerando la asignacion manual del examinador o del agente de patentes.
- Automatizacion de workflows de presentacion ante la USPTO: el modelo puede preclasificar reivindicaciones y generar un conjunto conformal al 95% para que el sistema marque los casos con alta incertidumbre y los derive a revision humana.
- Analisis de paisajes de patentes (patent landscape): procesar grandes volumenes de concesiones y agruparlas por subclase CPC para estudios de tendencias tecnologicas, sin depender de APIs de clasificacion externas.
- Integracion en aplicaciones nativas de macOS o iOS: gracias al runtime Swift/Core ML, un gestor documental legal puede incrustar la clasificacion de reivindicaciones sin conexion a red.
- Pre-filtrado en pipelines de busqueda de prior art: el modelo propone subclases candidatas para acotar la consulta frente a una base de patentes antes de aplicar busqueda semantica o por palabras clave.
- Validacion interna de clasificaciones existentes: comparar la propuesta del modelo (con su conjunto conformal) frente a la clasificacion oficial y senalar discrepancias para revision, usando los umbrales `listThresholdPpm` y `reliableTop3Ppm` como criterios de calidad.
- Investigacion en NLP juridico: servir como baseline reproducible con licencia Apache-2.0 y datos publicos de la USPTO para experimentos de clasificacion jerarquica de texto legal.

## Benchmarks y rendimiento

| Metrica | Resultado | Ambito |
|---|---|---|
| Top-3 accuracy | 94.5% | CPC reclassificado actual, ambito `any` subclass |
| Top-3 accuracy | 91.4% | CPC at-issue |
| Cobertura conformal calibrada | 95.2% | Conjuntos al 95% |
| Latencia | 60-80 ms por reivindicacion | CPU Apple Silicon (`MLComputeUnits.cpuOnly`) |

No se han publicado resultados adicionales de benchmarks comparativos (por ejemplo, frente a otros clasificadores CPC) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; por el tamano del encoder base (MiniLM-L12, del orden de 33 millones de parametros) la inferencia cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se indican; el modelo se disena y evalua para inferencia en CPU (`MLComputeUnits.cpuOnly`), y en la practica podria ejecutarse en cualquier GPU con PyTorch.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna, aunque el diseno prioriza CPU.
- Opciones de despliegue: PyTorch (Python), ONNX, Core ML (`CPCSubclass.mlmodelc`) mediante SwiftPM con `BenchworkCPCClassifier`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador encoder).
- Latencia y throughput: aproximadamente 60-80 ms por reivindicacion en CPU de Apple Silicon; throughput no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. El modelo base `sentence-transformers/all-MiniLM-L12-v2` se menciona solo como punto de partida del fine-tuning, no como alternativa de la misma tarea.

## Limitaciones y advertencias

- Sesgos: al entrenarse solo con concesiones de utilidad de la USPTO en ingles, el modelo no esta calibrado para solicitudes de diseno, plantas, patentes fuera de EE. UU. ni otros idiomas.
- Riesgo de alucinacion: menor que en modelos generativos, pero el modelo puede asignar subclases incorrectas con confianza alta; los umbrales calibrados y el conjunto conformal son el mecanismo previsto para detectarlo.
- Restriccion de contexto/idioma: solo ingles y sin datos publicados sobre la ventana efectiva aplicada a reivindicaciones largas (el encoder base trabaja tipicamente a 512 tokens).
- Licencia: Apache-2.0 permite uso comercial, pero la model card incluye un aviso explicito de que las predicciones son estimaciones estadisticas de asistencia al flujo de trabajo y no constituyen clasificacion oficial de oficina de patentes ni asesoramiento legal.
- Estado del repositorio: el modelo tiene 0 descargas y 0 likes en Hugging Face, con fecha de creacion de diciembre de 2026, y los pesos se describen como "staged locally under weights/" y gitignored, lo que conviene verificar antes de asumir su disponibilidad en el hub.
- Produccion: es un clasificador experimental sin garantia de mantenimiento; para usos legales criticos debe combinarse con revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hameduddin/benchwork-cpc-classifier
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Documentacion referenciada en la model card: `docs/MODEL-CARD.md`, `THIRD-PARTY-NOTICES.md` y `CONTRIBUTING.md` (rutas dentro del repositorio)
- No se han encontrado otros enlaces (paper, blog, demo) en la informacion disponible.
