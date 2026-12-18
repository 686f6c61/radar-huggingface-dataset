# appliedCL/interseek-35m

## Resumen

InterSeek 35M es un modelo de predicción de interacciones proteína-proteína (PPI) desarrollado por appliedCL, consistente en un ajuste fino supervisado de ESM-2 35M (`facebook/esm2_t12_35M_UR50D`) al que se ha añadido una cabeza de interacción de pares de cadenas. El modelo recibe dos secuencias de aminoácidos y devuelve una puntuación binaria (mediante sigmoide) que indica la probabilidad de que ambas proteínas interactúen.

Con 33,5 millones de parámetros, 12 capas transformer, dimensión oculta de 480 y 20 cabezas de atención, está diseñado para ser ligero y ejecutable en CPU o GPU de consumo. Su relevancia radica en que permite cribar pares de proteínas a escala genómica sin necesidad de infraestructura pesada, integrándose en pipelines bioinformáticos de análisis de interactomas.

El checkpoint seleccionado corresponde a la actualización 4.064 de 10.160 y fue elegido por AUROC de validación sobre 59.260 pares Intra0, tras entrenamiento sobre 129.976 pares Bernett/HIPPIE Intra1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 transformer (12 capas, hidden 480, 20 cabezas) + cabeza de interacción chain-pair de 128 unidades con dropout 0,1 |
| Parametros totales | 33.521.567 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens empaquetados; hasta dos ventanas seleccionadas por orden de secuencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión automática seleccionable) |
| Idiomas soportados | no aplica (secuencias de aminoácidos en alfabeto proteico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` con metadatos de entrenamiento |

## Arquitectura y entrenamiento

El backbone es ESM-2 de 12 capas con dimensión oculta 480 y 20 cabezas de atención, preentrenado por Meta sobre secuencias de proteínas (Lin et al., Science 2023). Sobre él se añade una cabeza de interacción de pares de cadenas de 128 unidades con dropout 0,1. La cabeza combina la representación CLS con la diferencia absoluta y el producto elemento a elemento de las representaciones medias de cada cadena. El modelo puntúa cada par en ambos órdenes de secuencia, agrupa las puntuaciones de las ventanas seleccionadas por orden, las promedia y aplica una sigmoide.

El ajuste fino es supervisado con modelado de lenguaje enmascarado (MLM) sobre 129.976 pares de la partición Bernett/HIPPIE Intra1, con 59.260 pares Intra0 para validación. El checkpoint final (actualización 4.064 de 10.160) se seleccionó por AUROC de validación. El límite de secuencia es de 1.024 tokens empaquetados con hasta dos ventanas por orden, lo que implica que regiones de proteínas largas pueden no observarse.

## Capacidades

- Predicción binaria de interacción proteína-proteína a partir de pares de secuencias de aminoácidos.
- Puntuación simétrica: evalúa el par en ambos órdenes de secuencia y promedia.
- Manejo de secuencias largas mediante ventanas seleccionadas (hasta dos por orden, 1.024 tokens empaquetados).
- Inferencia en CPU o GPU con selección automática de dispositivo y precisión.
- Integración con el paquete `interseek` (versión 0.4.0) que incluye `predict.py` para procesar CSV de pares.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es un modelo especializado de scoring.

## Casos de uso

- Cribado de interactomas a gran escala: dado un catálogo de proteínas de un organismo, el modelo puntúa todos los pares candidatos en CPU o GPU de consumo, priorizando los de mayor score para validación experimental posterior.
- Priorización en estudios de biología de sistemas: integrar las puntuaciones como característica en redes de interacción para enriquecer análisis de módulos funcionales o vías.
- Filtrado previo a ensayos de laboratorio: reducir el espacio de pares a testar en experimentos de co-inmunoprecipitación o yeast two-hybrid, ahorrando coste experimental.
- Análisis de variantes: comparar la puntuación de un par wild-type frente a mutantes para detectar variantes que alteran la interacción, útil en interpretación de variantes de significado incierto.
- Anotación funcional de proteínas no caracterizadas: inferir función putativa a partir de las interacciones predichas con proteínas conocidas.
- Pipelines bioinformáticos reproducibles: al ser MIT y ligero (33,5 M parámetros, repo de 0,1 GB), se puede empaquetar en contenedores y ejecutar en lote sobre ficheros CSV con `predict.py`.
- Docencia y prototipado: coste computacional bajo permite experimentar con PPI en entornos sin GPU dedicada.

## Benchmarks y rendimiento

| Conjunto de evaluación | Pares | AUROC | Average precision (AP) |
|---|---:|---:|---:|
| Bernett human Intra2 | 52.048 | 0,7060 | 0,7001 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,5 M parámetros ≈ 134 MB de pesos) y aún menor en fp16/bf16; ejecutable en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) para procesamiento por lotes; no requiere GPU para uso puntual.
- Cabe en GPU consumer y en CPU; el README muestra ejemplo con `--device cpu`.
- Opciones de despliegue: paquete `interseek` (v0.4.0) con `predict.py`; carga directa vía `huggingface_hub` + `safetensors` + `transformers` (4.46 a 5.x). No se documenta soporte para vLLM, Ollama, llama.cpp ni TGI (no son aplicables a este tipo de modelo de scoring).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| InterSeek 35M | 33,5 M | 1.024 tokens (2 ventanas/orden) | PPI binaria | MIT | Hugging Face |
| ESM-2 35M base (`facebook/esm2_t12_35M_UR50D`) | ~35 M | 1.024 tokens | MLM de proteínas (no PPI) | MIT | Hugging Face |
| ESM-2 650M | ~650 M | 1.024 tokens | MLM de proteínas | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros modelos específicos de PPI en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son salidas de sigmoide no calibradas; no deben interpretarse como probabilidades de unión física real.
- El benchmark usa pares positivos y negativos muestreados y no establece unión experimental.
- El modelo evalúa un número acotado de ventanas de secuencia, por lo que regiones de proteínas largas pueden quedar sin observar.
- Los resultados provienen de una única semilla de entrenamiento y no establecen mejora frente a métodos emparejados.
- No es un checkpoint ESM de MLM independiente: es un modelo InterSeek personalizado con cabeza de interacción.
- Licencia MIT permite uso comercial, pero el autor advierte de la falta de calibración y validación experimental.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appliedCL/interseek-35m
- Modelo base ESM-2 35M: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Repositorio del paquete: https://github.com/appliedCL/interseek
- Paper ESM-2 (Lin et al., Science 2023): https://doi.org/10.1126/science.ade2574
- Benchmark Bernett et al.: https://doi.org/10.1093/bib/bbae076
- Secuencias corregidas (Figshare v4): https://doi.org/10.6084/m9.figshare.21591618.v4
