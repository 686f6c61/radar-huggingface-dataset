# mfazrinizar/ViMesaNet

## Resumen

ViMesaNet es un backbone de visión jerárquico construido sobre la capa Mesa de MesaNet, desarrollado por M. Fazri Nizar (usuario mfazrinizar en Hugging Face). El modelo aborda la segmentación few-shot en imagen médica: su variante ViMesaNet-IC añade una lectura de regresión ridge del conjunto de soporte etiquetado en cada etapa del tronco ViMesaNet-S, lo que permite segmentar una clase de órgano a partir de una única exploración etiquetada.

El repositorio publica tres backbones preentrenados en ImageNet-1k durante 300 épocas (ViMesaNet-T, -S y -B, sin capa clasificadora) y 135 modelos ViMesaNet-IC entrenados mediante episodios autosupervisados de supervóxeles sobre CHAOS T2-SPIR (RM abdominal), Synapse/BTCV (TC abdominal) y MS-CMRSeg 2019 bSSFP (RM cardiaca). La relevancia actual reside en el enfoque de aprendizaje en contexto (in-context learning) aplicado a segmentación médica: adaptación al soporte sin reentrenamiento de pesos.

La arquitectura combina una capa Mesa con lectura de regresión ridge, orientada a few-shot segmentation y segmentación médica, con soporte de PyTorch y pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de visión jerárquico basado en la capa Mesa de MesaNet; variante IC con lectura de regresión ridge por etapa |
| Parámetros totales | No disponible (variantes T, S y B; el repositorio ocupa 9,5 GB en total con 138 ficheros de pesos) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada no especificada en la información disponible) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de visión; idiomas no disponibles) |
| Licencia | Apache 2.0 (Copyright 2027 M. Fazri Nizar) |
| Formato de pesos | safetensors (cada fichero incluye la configuración del modelo; reconstrucción con `load_model`) |

## Arquitectura y entrenamiento

ViMesaNet es un backbone de visión jerárquico construido sobre la capa Mesa de MesaNet. La variante ViMesaNet-IC incorpora en cada etapa del tronco ViMesaNet-S una lectura de regresión ridge del conjunto de soporte etiquetado, lo que constituye el mecanismo de adaptación en contexto para segmentación few-shot.

Los backbones se entrenaron en ImageNet-1k durante 300 épocas, sin capa clasificadora. Los modelos ViMesaNet-IC se entrenaron con episodios autosupervisados de supervóxeles sobre tres conjuntos: CHAOS T2-SPIR (RM abdominal), Synapse multi-órgano de BTCV (TC abdominal) y MS-CMRSeg 2019 bSSFP (RM cardiaca). Se publican 135 modelos: nueve configuraciones, tres semillas (2104, 2105 y 2106) y cinco folds (0-4), con pesos de media móvil. El fichero `MANIFEST.json` documenta tamaño, SHA-256, configuración, semilla, fold, pasos de entrenamiento y hardware de entrenamiento de cada fichero. No se indica en la información disponible el uso de RLHF o DPO (no aplicable a un modelo de visión).

## Capacidades

- Segmentación few-shot de imágenes médicas: segmenta una clase de órgano a partir de una única exploración etiquetada (soporte).
- Adaptación en contexto mediante regresión ridge sobre el soporte etiquetado en cada etapa del tronco.
- Backbone de visión preentrenado en ImageNet-1k (variantes T, S y B) sin capa clasificadora.
- Segmentación en tres modalidades: RM abdominal (CHAOS T2-SPIR), TC abdominal (Synapse/BTCV) y RM cardiaca (MS-CMRSeg 2019 bSSFP).
- Configuraciones específicas por escenario: setting 1, setting 2 lenient y setting 2 strict (con subvariantes `lower` para riñones y `upper` para hígado y bazo).
- Compatibilidad con PyTorch y pesos en safetensors; carga autocontenida mediante `load_model`, que reconstruye el modelo a partir del propio fichero.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión-a-texto ni audio.

## Casos de uso

- Segmentación few-shot de órganos en RM abdominal: con una sola exploración etiquetada (soporte), ViMesaNet-IC segmenta la clase de órgano objetivo en nuevas exploraciones CHAOS, lo que es adecuado cuando no hay datos etiquetados suficientes para reentrenar.
- Segmentación en TC abdominal multi-órgano: las configuraciones `sabs_s1`, `sabs_lenient`, `sabs_strict_lower` y `sabs_strict_upper` cubren hígado, bazo y riñones sobre Synapse/BTCV.
- Segmentación cardiaca en RM bSSFP: la configuración `cmr` está entrenada sobre MS-CMRSeg 2019 para segmentar estructuras cardiacas.
- Extracción de características visuales: los backbones ViMesaNet-T/S/B preentrenados en ImageNet-1k sirven como tronco para tareas posteriores de visión sin clasificador acoplado.
- Investigación en aprendizaje en contexto: el mecanismo de regresión ridge por etapa permite estudiar adaptación few-shot sin actualización de pesos, útil para experimentos reproducibles con las 135 variantes publicadas (semillas y folds).
- Validación de pipelines de segmentación médica: el repositorio incluye instrucciones para adaptación al soporte, fusión de fases y umbralización, así como para puntuar un benchmark, lo que facilita la evaluación sistemática.
- Benchmarking reproducible: `MANIFEST.json` registra pasos de entrenamiento y hardware por fichero, lo que permite auditorías y comparaciones controladas entre configuraciones, semillas y folds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,5 GB e incluye 138 ficheros de pesos (tres backbones y 135 modelos IC), por lo que el tamaño por fichero individual no se detalla en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PyTorch mediante el paquete del repositorio (`pip install -e ".[hub]"`) y la utilidad `vimesanet-weights download`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| ViMesaNet-IC (mfazrinizar) | Backbone jerárquico con capa Mesa y regresión ridge in-context | No disponible | Apache 2.0 | Hugging Face y GitHub | No disponible |
| Alternativas de segmentación few-shot médica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los modelos están destinados exclusivamente a investigación en segmentación few-shot; no son un dispositivo médico y no deben usarse para diagnóstico ni tratamiento.
- El repositorio no contiene imágenes, etiquetas ni predicciones de CHAOS, Synapse/BTCV ni MS-CMRSeg 2019, que permanecen bajo los términos de sus proveedores.
- Riesgo de alucinación y sesgos: no evaluados en la documentación disponible.
- La segmentación se limita a las modalidades y clases cubiertas por las configuraciones publicadas (RM abdominal, TC abdominal, RM cardiaca; hígado, bazo, riñones y estructuras cardiacas en los conjuntos correspondientes).
- No se documentan tipos de cuantización ni requisitos de hardware, lo que dificulta planificar despliegues en producción.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia médica del autor restringe explícitamente el uso clínico.
- El modelo tiene 0 descargas y 1 like en Hugging Face, por lo que no existe evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mfazrinizar/ViMesaNet
- Repositorio de código: https://github.com/mfazrinizar/ViMesaNet
- Dataset ImageNet-1k referenciado: https://huggingface.co/datasets/ILSVRC/imagenet-1k
