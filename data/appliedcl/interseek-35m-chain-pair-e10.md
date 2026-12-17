# appliedCL/interseek-35m-chain-pair-e10

## Resumen

InterSeek 35M es un modelo de predicción binaria de interacciones proteína-proteína (PPI) desarrollado por appliedCL. Se trata de un ajuste fino supervisado de ESM-2 35M (`facebook/esm2_t12_35M_UR50D`) al que se le añade una cabeza de interacción de tipo chain-pair de 128 unidades, entrenada sobre pares de proteínas del conjunto Bernett/HIPPIE. El modelo recibe las secuencias de aminoácidos de dos proteínas y devuelve una puntuación sigmoide que indica la probabilidad estimada de interacción.

Con 33,5 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo ligero pensado para ejecutarse en CPU o GPU de consumo. Su relevancia radica en que permite cribar pares de proteínas a escala genómica sin necesidad de infraestructura pesada, algo útil en bioinformática, descubrimiento de fármacos y análisis de interactomas. El checkpoint seleccionado corresponde a la actualización 4.064 de 10.160, elegido por AUROC de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (12 capas, hidden size 480, 20 cabezas de atención) con cabeza de interacción chain-pair de 128 unidades y dropout 0,1 |
| Parametros totales | 33.521.567 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens empaquetados, hasta dos ventanas seleccionadas por orden de secuencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión automática seleccionable en inferencia) |
| Idiomas soportados | no disponible (modelo de secuencias de aminoácidos, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) con `config.json` asociado |

## Arquitectura y entrenamiento

El modelo parte del backbone ESM-2 de 12 capas con dimensión oculta 480 y 20 cabezas de atención, preentrenado por Meta (Lin et al., 2023) mediante modelado de lenguaje enmascarado sobre secuencias de proteínas. Sobre ese backbone, appliedCL añade una cabeza de interacción chain-pair que combina la representación CLS con la diferencia absoluta y el producto elemento a elemento de las representaciones medias de cada cadena. Las puntuaciones de las ventanas seleccionadas se agrupan por orden, se promedian entre ambos órdenes de la pareja y se pasan por una sigmoide.

El ajuste fino se realizó de forma supervisada con modelado de lenguaje enmascarado sobre 129.976 pares de entrenamiento del conjunto Bernett/HIPPIE Intra1, con 59.260 pares de validación Intra0. El protocolo de entrenamiento, la revisión del modelo base y la procedencia del checkpoint quedan registrados en `config.json`. No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado con la tarea auxiliar de MLM.

## Capacidades

- Predicción binaria de interacción proteína-proteína a partir de secuencias de aminoácidos.
- Puntuación en ambos órdenes de la pareja (A-B y B-A) con agregación posterior.
- Manejo de proteínas largas mediante empaquetado de hasta 1.024 tokens y selección de hasta dos ventanas por orden.
- Inferencia en CPU o GPU con selección automática de dispositivo y precisión.
- Integración con el paquete `interseek` (versión 0.4.0) mediante `PairModel`, `PairBatcher` y `predict`.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre; es un modelo especializado de scoring.

## Casos de uso

- Cribado de interactomas a gran escala: el modelo puede puntuar cientos de miles de pares proteína-proteína en CPU o GPU de consumo gracias a sus 33,5 M de parámetros, permitiendo priorizar candidatos antes de validación experimental.
- Priorización en descubrimiento de fármacos: dado un conjunto de proteínas diana y ligandos proteicos, el modelo ordena los pares por puntuación sigmoide para centrar los ensayos de laboratorio en las hipótesis más prometedoras.
- Análisis de redes de interacción en datos de proteómica: integrado en pipelines de bioinformática, puede anotar pares detectados por espectrometría de masas o co-inmunoprecipitación con una probabilidad estimada de interacción física.
- Filtrado previo en estudios de mutagénesis: al evaluar variantes de una proteína frente a su pareja conocida, el modelo permite detectar mutaciones que alteran la puntuación de interacción y priorizar experimentos.
- Docencia y prototipado en bioinformática: su licencia MIT y su tamaño reducido lo hacen adecuado para demostraciones reproducibles de PPI con el paquete `interseek` en entornos sin GPU.
- Validación cruzada de predicciones estructurales: como señal complementaria a métodos de docking o AlphaFold-Multimer, la puntuación del modelo puede usarse para descartar pares con baja probabilidad antes de ejecutar predicciones estructurales costosas.
- Análisis de especificidad de anticuerpos o receptores: evaluando pares antígeno-anticuerpo o ligando-receptor con ventanas seleccionadas, se obtiene una señal rápida de interacción potencial.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Pares | AUROC | Average precision (AP) |
|---|---:|---:|---:|
| Bernett human Intra2 | 52.048 | 0,7060 | 0,7001 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,5 M de parámetros equivalen a ~134 MB de pesos); en fp16/bf16, en torno a 70 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs integradas modestas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU. El ejemplo de la model card usa `--device cpu`.
- Opciones de despliegue: paquete `interseek` (0.4.0) con PyTorch 2.3-2.x y Transformers 4.46-5.x; descarga vía `huggingface_hub` y carga con `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| InterSeek 35M (este) | 33,5 M | 1.024 tokens empaquetados | PPI binaria | MIT | Hugging Face |
| ESM-2 35M (`facebook/esm2_t12_35M_UR50D`) | ~35 M | 1.024 tokens | MLM de proteínas (base) | MIT | Hugging Face |
| ESM-2 150M | ~150 M | 1.024 tokens | MLM de proteínas (base) | MIT | Hugging Face |
| ESM-2 650M | ~650 M | 1.024 tokens | MLM de proteínas (base) | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos específicos de PPI en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones no son probabilidades calibradas de unión física; el propio autor advierte que no debe interpretarse la sigmoide como probabilidad calibrada.
- El benchmark utiliza pares positivos y negativos muestreados y no establece unión experimental.
- El modelo evalúa un número acotado de ventanas de secuencia, por lo que regiones de proteínas largas pueden no ser observadas.
- Los resultados provienen de una única semilla de entrenamiento y no establecen una mejora sobre métodos emparejados.
- No es un checkpoint autónomo de ESM para modelado de lenguaje enmascarado: requiere la cabeza y el paquete `interseek` para funcionar.
- Riesgo de sesgo derivado del conjunto de entrenamiento (Bernett/HIPPIE Intra1, mayoritariamente humano); el rendimiento en otras especies o tipos de interacción no está caracterizado.
- Alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en pares con baja homología con el conjunto de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones adicionales, manteniendo la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appliedCL/interseek-35m-chain-pair-e10
- Modelo base ESM-2 35M: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Repositorio del paquete InterSeek: https://github.com/appliedCL/interseek
- Artículo ESM-2 (Lin et al., Science 2023): https://doi.org/10.1126/science.ade2574
- Benchmark Bernett et al.: https://doi.org/10.1093/bib/bbae076
- Secuencias corregidas (Figshare v4): https://doi.org/10.6084/m9.figshare.21591618.v4
