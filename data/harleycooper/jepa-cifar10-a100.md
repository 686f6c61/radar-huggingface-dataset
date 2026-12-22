# HarleyCooper/jepa-cifar10-a100

## Resumen

`HarleyCooper/jepa-cifar10-a100` es un repositorio de checkpoints y métricas de sondas lineales (linear probes) de experimentos de aprendizaje auto-supervisado con arquitecturas JEPA (Joint-Embedding Predictive Architecture) sobre el conjunto de datos CIFAR-10. Lo publica el usuario HarleyCooper como artefacto reproducible de su proyecto `HarleyCoops/Jepa`, con resultados de tres configuraciones: I-JEPA, LeJEPA y un backbone `facebook/ijepa_vith16_1k` congelado.

El repositorio no contiene un modelo de lenguaje ni un modelo generativo listo para inferencia de usuario final: contiene pesos de encoders visuales tipo Vision Transformer entrenados o evaluados sobre CIFAR-10, junto con ficheros JSON de métricas de sonda lineal. Su relevancia es experimental y de investigación: documenta de forma verificable el rendimiento de variantes JEPA entrenadas desde cero frente a un backbone preentrenado en ImageNet-1K, con tiempos de ejecución medidos en NVIDIA A100-SXM4-80GB.

El tamaño del repositorio es de 0,3 GB y la licencia declarada es MIT. No se proporciona información sobre idiomas, pipeline de inferencia ni arquitectura detallada más allá de las descripciones de los backbones en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con objetivos de aprendizaje auto-supervisado JEPA (I-JEPA y LeJEPA); backbone ViT-S/4 (width 384, depth 12) en los modelos entrenados y ViT-H/16 en el backbone congelado |
| Parametros totales | No disponible para los modelos entrenados; 631,7 M para `facebook/ijepa_vith16_1k` (congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión) |
| Licencia | MIT (repositorio); el backbone `facebook/ijepa_vith16_1k` está bajo CC-BY-NC-4.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`) y métricas en JSON |

## Arquitectura y entrenamiento

Los modelos entrenados usan un backbone ViT-S/4 con anchura 384 y profundidad 12. En el caso de I-JEPA se añade un predictor estrecho de profundidad 6; en LeJEPA se emplea un único encoder compartido con un término de regularización `SIGReg` y `lambda = 0.05`. El entrenamiento se realizó sobre CIFAR-10 (50.000 imágenes de entrenamiento, 10.000 de test) durante 39.000 pasos en una NVIDIA A100-SXM4-80GB.

Los tiempos medidos en A100 son de 2.828,1 s (47,1 min) para I-JEPA, con 0 lotes de fallback sobre 39.000, y de 5.837,5 s (97,3 min) para LeJEPA. La pérdida evolucionó de 1,1642 a 0,3097 en I-JEPA y de 5,3446 a 0,1569 en LeJEPA. El backbone `facebook/ijepa_vith16_1k` se evaluó congelado (0 pasos de entrenamiento) en 430,4 s (7,2 min).

## Capacidades

- Extracción de representaciones visuales auto-supervisadas mediante encoders ViT entrenados con objetivos JEPA.
- Evaluación mediante sonda lineal (linear probe) sobre CIFAR-10: clasificación de imágenes en 10 clases.
- Reproducción de experimentos: el repositorio incluye checkpoints y métricas JSON por configuración.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni capacidades de audio o vídeo.

## Casos de uso

- Investigación en aprendizaje auto-supervisado: reproducir y comparar los resultados de I-JEPA y LeJEPA sobre CIFAR-10 usando los checkpoints y JSON incluidos, para validar variantes del objetivo de entrenamiento.
- Evaluación de sondas lineales: utilizar las métricas de precisión de sonda lineal (0,6676 para I-JEPA, 0,5767 para LeJEPA, 0,9437 para el backbone congelado) como referencia para calibrar nuevos experimentos.
- Estudio de la brecha entre preentrenamiento en ImageNet-1K y entrenamiento desde cero en CIFAR-10: el repositorio permite comparar directamente el backbone congelado de 631,7 M de parámetros frente a los ViT-S/4 entrenados durante 39.000 pasos.
- Reproducción de costes computacionales: los tiempos de ejecución medidos en A100 (47,1 min, 97,3 min y 7,2 min) sirven como referencia para planificar experimentos similares en hardware comparable.
- Desarrollo de pipelines de visión con encoders JEPA: los checkpoints ViT-S/4 pueden reutilizarse como extractores de características congelados para tareas de clasificación de imágenes de baja resolución (32x32).
- Docencia y formación: el repositorio documenta de forma explícita las configuraciones, hiperparámetros (`lambda = 0.05`, `SIGReg`) y resultados, lo que facilita su uso como material didáctico sobre JEPA y aprendizaje auto-supervisado.

## Benchmarks y rendimiento

Resultados de sonda lineal en CIFAR-10 (50.000 entrenamiento / 10.000 test) reportados en la model card:

| Metodo | Backbone | Pasos | Tiempo en A100 | Perdida (inicio -> fin) | Precision de sonda lineal | Baseline de sonda de pixeles |
|---|---|---:|---:|---|---:|---:|
| I-JEPA (correccion zero-fallback) | ViT-S/4 (width 384, depth 12) + predictor estrecho (depth 6) | 39.000 | 2.828,1 s (47,1 min) | 1,1642 -> 0,3097 | 0,6676 | 0,3121 |
| LeJEPA (`lambda = 0.05`, `SIGReg`) | ViT-S/4 (width 384, depth 12), encoder compartido | 39.000 | 5.837,5 s (97,3 min) | 5,3446 -> 0,1569 | 0,5767 | 0,3200 |
| `facebook/ijepa_vith16_1k` (congelado) | ViT-H/16 (631,7 M, preentrenado en ImageNet-1K, CC-BY-NC-4.0) | 0 | 430,4 s (7,2 min) | n/a | 0,9437 | 0,3194 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El entrenamiento y la evaluación se realizaron en una NVIDIA A100-SXM4-80GB; el backbone congelado ViT-H/16 con 631,7 M de parámetros requiere memoria proporcional a su tamaño en FP32/FP16, pero no se documenta la cifra exacta.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (única hardware documentada en la model card).
- Compatibilidad con GPU de consumo: no documentada. Los ViT-S/4 entrenados (anchura 384, profundidad 12) son de menor tamaño que el ViT-H/16 y previsiblemente caben en GPU de consumo, pero no se proporciona confirmación ni cifras.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; solo se reportan tiempos totales de entrenamiento y evaluación en A100 (47,1 min, 97,3 min y 7,2 min).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CIFAR-10 (sonda lineal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HarleyCooper/jepa-cifar10-a100` (I-JEPA ViT-S/4) | No disponible | No aplica | 0,6676 | MIT | Hugging Face |
| `HarleyCooper/jepa-cifar10-a100` (LeJEPA ViT-S/4) | No disponible | No aplica | 0,5767 | MIT | Hugging Face |
| `facebook/ijepa_vith16_1k` (congelado) | 631,7 M | No aplica | 0,9437 | CC-BY-NC-4.0 | Hugging Face |
| Baseline de sonda de pixeles | No aplica | No aplica | 0,3121 - 0,3200 | No aplica | Incluido en el repositorio |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje ni un modelo generativo: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- El backbone `facebook/ijepa_vith16_1k` está bajo licencia CC-BY-NC-4.0, que restringe el uso comercial, aunque el repositorio en su conjunto declare MIT. Es necesario verificar la compatibilidad de licencias antes de un uso comercial.
- Los modelos I-JEPA y LeJEPA entrenados desde cero alcanzan precisiones de sonda lineal de 0,6676 y 0,5767, muy inferiores a la del backbone preentrenado en ImageNet-1K (0,9437); no son adecuados como extractores de características de propósito general sin un preentrenamiento adicional.
- El entrenamiento se realizó únicamente sobre CIFAR-10 (imágenes de 32x32 y 10 clases), por lo que la generalización a otras resoluciones o dominios no está documentada.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma, al no tratarse de un modelo de lenguaje.
- No se proporcionan detalles sobre la arquitectura exacta de los modelos entrenados (número de parámetros totales, configuración del predictor más allá de la profundidad) ni sobre el pipeline de inferencia.
- El número de descargas y likes es 0, lo que indica que el repositorio no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HarleyCooper/jepa-cifar10-a100
- Proyecto referenciado en la model card: `HarleyCoops/Jepa` (no se proporciona URL directa)
- Backbone congelado referenciado: `facebook/ijepa_vith16_1k` (no se proporciona URL directa)
- Dataset referenciado: `uoft-cs/cifar10` (no se proporciona URL directa)
