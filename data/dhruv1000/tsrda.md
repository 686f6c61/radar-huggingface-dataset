# Dhruv1000/TSRDA

## Resumen

T-SRDA (Temporal Spatial-Reduction Dual Attention) es una red neuronal espaciotemporal diseñada para la clasificación de cultivos sobre series temporales de imágenes de satélite Sentinel-2. Lo desarrolla Dhruv1000, con fines experimental de un proyecto de investigación de segmentación semántica de la cobertura del suelo en el que el autor declara explícitamente qué resultados están verificados y cuáles no.

La arquitectura se divide en dos mitades separables: un codificador espacial por adquisición (tallo dilatado, pirámide espacial ASPP con tasas de dilatación 1, 2 y 4, y compuerta squeeze-and-excitation) y un codificador temporal SRDA por píxel y a lo largo del tiempo. El codificador temporal reduce el coste de la atención reduciendo la ruta de claves y valores con un factor R (R = 4, 8 cabezas, d = 256), manteniendo un campo receptivo temporal global con un coste de O(T²·D/R), y lo combina con bloques MLP aumentados con convoluciones para suavizar en el tiempo. El modelo se preentrena de forma auto-supervisada con enmascarado y se ajusta con pocas etiquetas, evaluándose frente a nueve métodos del artículo STCLN sobre los conjuntos MTLCC, PLANTEUR y PASTIS.

Su relevancia actual radica en que documenta de forma transparente las limitaciones de los resultados: el propio autor indica que T-SRDA no supera de forma decisiva a la mejor línea base, y que la mejora sustancial proviene del preentrenamiento con enmascarado. El repositorio ocupa 33,4 GB, con 0 descargas y 1 like en el momento de la recogida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red espaciotemporal híbrida: codificador espacial convolucional (tallo dilatado + ASPP con dilataciones 1, 2, 4 + squeeze-and-excitation) y codificador temporal de doble atención con reducción espacial (SRDA), 3 bloques con R = 4, 8 cabezas, d = 256 |
| Parametros totales | 6,02 M en el codificador temporal (total del modelo completo: no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (series temporales de adquisiciones; se menciona T = 32 en el análisis de FLOPs) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión por satélite, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | joblib y PyTorch (según las etiquetas del repositorio) |

## Arquitectura y entrenamiento

La mitad espacial del modelo transforma cada adquisición de Sentinel-2 en un mapa de 256 canales. El codificador espacial emplea un tallo convolucional dilatado, una pirámide espacial ASPP con tasas de dilatación 1, 2 y 4 y una compuerta squeeze-and-excitation. Las convoluciones atrósicas amplían el campo receptivo sin reducir la resolución espacial, aspecto importante para parcelas pequeñas.

La mitad temporal actúa por píxel sobre la secuencia de adquisiciones. A la self-attention estándar, de coste O(T²·D) por secuencia de píxel, se le añade una reducción de la ruta de claves y valores: una capa lineal punto a punto reduce cada paso de d a d/R, se concatenan R pasos consecutivos para volver al ancho d (obteniendo T/R tokens) y se aplica self-attention sobre esos tokens; después, las T consultas hacen cross-attention sobre las T/R claves y valores, de modo que cada adquisición alcanza a todas las demás con un coste de O(T²·D/R). El bloque incluye además un MLP aumentado con convolución (FC, GELU con Conv1d en profundidad paralela sobre el tiempo, FC) para mezclar canales y suavizar localmente. Se apilan tres bloques. La codificación posicional codifica el índice de la adquisición (0 … T−1), no la fecha del calendario, por lo que la red no ve huecos irregulares. El ahorro real de FLOPs del bloque de reducción temporal es de aproximadamente un 3 % de los FLOPs a T = 32 frente a un bloque de atención completa estándar, porque las proyecciones y el MLP dominan el cálculo.

El entrenamiento consta de una fase de preentrenamiento auto-supervisada con enmascarado sin etiquetas, a la que sigue un ajuste fino con etiquetas. El autor señala que el preentrenamiento es el efecto dominante: eliminarlo supone una caída de 0,1145 mIoU en MTLCC. No se indica en la información disponible el número de tokens o adquisiciones de entrenamiento, la composición del conjunto de datos ni si se empleó RLHF o DPO (no aplicables en un modelo de visión).

## Capacidades

- Segmentación semántica de cultivos y clasificación de cobertura del suelo sobre series temporales de Sentinel-2.
- Clasificación a nivel de píxel con resolución espacial completa mediante convoluciones atrósicas.
- Modelado temporal de adquisiciones consecutivas con campo receptivo temporal global en un solo bloque.
- Preentrenamiento auto-supervisado con enmascarado y ajuste fino con pocas etiquetas.
- Evaluación mediante métricas de segmentación: mIoU, F1, exactitud (accuracy) y kappa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no es un modelo de lenguaje).
- Capacidades especiales: modo de pensamiento, visión general, audio: no disponibles; solo existe la capacitud de visión específica de satélite descrita.

## Casos de uso

- Cartografía de cultivos a escala regional: el modelo clasifica cada píxel de una serie temporal de Sentinel-2, lo que permite generar mapas anuales de tipos de cultivo a partir de imágenes de acceso abierto y sin necesidad de una gran cantidad de etiquetas gracias a su preentrenamiento auto-supervisado.
- Estudio de parcelas pequeñas: el codificador espacial mantiene la resolución espacial completa con convoluciones atrósicas, lo que es adecuado para parcelas que se perderían en una red con mucho submuestreo.
- Monitorización agrícola con etiquetas escasas: el ajuste fino con pocas etiquetas (se evalúa la curva de 2 % a 100 % en PLANTEUR) sirve para escenarios donde etiquetar cultivos es caro.
- Investigación metodológica en teledetección: el repositorio incluye una evaluación explícita contra nueve métodos de STCLN en MTLCC, PLANTEUR y PASTIS, útil para reproducir y comparar baselines.
- Integración con encoders externos: el readout congelado de TESSERA aplicado a MTLCC eleva la puntuación de 0,6895 a 0,7406, lo que permite usar T-SRDA como módulo temporal sobre representaciones de un encoder de satélite externo.
- Validación de pipelines de preentrenamiento auto-supervisado: el proyecto documenta que eliminar el preentrenamiento cuesta 0,1145 mIoU, por lo que sirve como referencia para reproducir y comprobar cuánto aporta el preentrenamiento en tareas de series temporales de satélite.

## Benchmarks y rendimiento

| Experimento | T-SRDA | Baseline comparada |
|---|---|---|
| MTLCC (3 semillas de ajuste fino) | 0,6870 ± 0,0030 mIoU | 0,6814 STCLN_wp (lead de +0,0056, ~1,9 desviaciones estándar de semilla respecto a una ejecución de la línea base) |
| MTLCC con la tasa de aprendizaje de los autores de STCLN | 0,6953 | STCLN_wp 0,6953 (STCLN por encima de T-SRDA) |
| MTLCC con la pérdida de STCLN | 0,6711 | STCLN_wp por encima |
| MTLCC con pérdida dropout / ablación de preentrenamiento | cae 0,1145 mIoU al quitar el preentrenamiento | no disponible |
| PLANTEUR a 100 % de etiquetas (1 semilla) | 0,3735 | 0,3602 mejor línea base reproducida (STCLN sin preentrenamiento) |
| PASTIS (un protocolo, ambos preentrenados, 1 semilla) | 0,4181 mIoU de test | STCLN 0,4687 |
| PASTIS con TESSERA congelado | 0,6044 | 0,6046 sin T-SRDA |
| MTLCC con readout TESSERA (seleccionado en validación) | 0,7406 (0,6895 sin TESSERA; 0,7108 en el veredicto alternativo) | no disponible |

Nota: el autor indica que los cinco métodos restantes ejecutados están por debajo, pero tres métodos de STCLN no se ejecutaron. No se han publicado resultados de benchmarks sobre MMLU, HumanEval, GSM8K u otros, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. El codificador temporal tiene 6,02 M de parámetros, pero el repositorio completo ocupa 33,4 GB, lo que indica pesos y ficheros de proyecto de gran tamaño; no se desglosa la memoria de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa PyTorch y joblib; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión no autorregresivo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en MTLCC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-SRDA | 6,02 M (codificador temporal) | no disponible | 0,6870 ± 0,0030 | no disponible | Hugging Face (0 descargas, 1 like) |
| STCLN_wp | no disponible | no disponible | 0,6814 (0,6953 con su lr) | no disponible | no disponible |
| STCLN (sin preentrenamiento) | no disponible | no disponible | 0,3602 en PLANTEUR (100 % etiquetas) | no disponible | no disponible |
| TESSERA | no disponible | no disponible | 0,7406 con readout congelado sobre MTLCC | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor declara que T-SRDA no supera de forma decisiva a la línea base más fuerte: la ventaja en MTLCC es de 0,0056 mIoU, unas 1,9 desviaciones estándar de semilla respecto a una única ejecución de la línea base.
- Con la tasa de aprendizaje de los autores de STCLN, STCLN_wp obtiene 0,6953, por encima de T-SRDA, y T-SRDA baja a 0,6711 si se entrena con la pérdida de STCLN.
- En PASTIS, T-SRDA obtiene 0,4181 frente a 0,4687 de STCLN; el titular de 0,60 es atribuible a TESSERA (0,6046 sin T-SRDA y 0,6044 con T-SRDA).
- El hipótesis de que el bloque de reducción temporal es la causa del rendimiento no se ha probado: el intercambio frente a ventana o attention completa con el codificador preentrenado no se ha ejecutado.
- La reducción temporal no sale "gratis": con igual presupuesto desde cero, R = 1 vence a R = 4.
- Los resultados en PLANTEUR son de una única semilla.
- La codificación posicional usa el índice de adquisición y no la fecha del calendario, por lo que el modelo no percibe huecos irregulares entre adquisiciones.
- La referencia original de la adaptación del bloque PDAViT al eje temporal está pendiente de verificar.
- La licencia no está indicada, por lo que no se puede confirmar el uso comercial.
- Riesgo de alucinación: no aplica en el sentido textual; no se documentan sesgos en la información disponible.
- Los resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) no existen porque el modelo no es de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Dhruv1000/TSRDA
- Resumen de una página del proyecto: `PAPER/reports/00_OVERVIEW.md`
- Estado del trabajo en curso: `PAPER/reports/07_STATUS.md`
- Manuscrito (borrador de trabajo): `PAPER/main.pdf`
- Script de reconstrucción del entorno: `PROJECT/RESTORE/RESTORE.md`
- Brief para Claude Code: `PROJECT/CLAUDE.md`
- Historial de conversaciones: `PROJECT/HISTORY`
- Artículos referenciados en las etiquetas: arXiv:2506.20380 y arXiv:2607.03949
- Baselines de PASTIS: `BASELINES/pastis_r/README.md`
