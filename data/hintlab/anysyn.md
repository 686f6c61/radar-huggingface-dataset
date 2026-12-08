# HINTLab/AnySyn

## Resumen

AnySyn es un modelo generativo multimodal desarrollado por HINTLab (ELLIS Institute Finland y Aalto University, en colaboración con Shanghai Jiao Tong University, University of Helsinki, The Second Xiangya Hospital y ShanghaiTech University) orientado a imagen médica, concretamente a resonancia magnética (MRI) cerebral. El modelo aprende una distribución conjunta de todas las modalidades a partir de datos parcialmente observados: dada cualquier combinación de modalidades de entrada, incluido el conjunto vacío, genera las restantes. Esto resuelve un problema clásico en imagen médica, donde es raro disponer de muestras con todas las modalidades completas.

Técnicamente, AnySyn se construye sobre el backbone y el autoencoder de MAISI-v2 (NV-Generate-MR-Brain), un modelo de difusión para generación de MRI, y lo extiende para convertirlo en un generador "any-to-any" multimodal sin necesidad de reentrenar desde cero. El repositorio publica tres conjuntos de pesos correspondientes a tres configuraciones de modalidades: MR-RATE (T1w, T2w, FLAIR, SWI), BraTS (T1w, T1ce, T2w, FLAIR) y la combinación de ambos (T1w, T2w, FLAIR, SWI, T1ce).

Es relevante porque propone un enfoque que aprovecha backbones preentrenados unimodales para aprender distribuciones conjuntas a partir de datasets incompletos, algo habitual en entornos clínicos. No obstante, se trata de un modelo de investigación con cero descargas y sin pipeline declarado en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión generativo multimodal sobre backbone MAISI-v2 (NV-Generate-MR-Brain) con autoencoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de imagen médica) |
| Licencia | CC BY 4.0 (pesos); código Apache-2.0 |
| Formato de pesos | no disponible (se distribuyen carpetas por configuración: `mrrate/`, `brats/`, `mrrate_brats/`) |

## Arquitectura y entrenamiento

AnySyn se basa en un modelo de difusión generativo para MRI cerebral. Reutiliza el backbone y el autoencoder de MAISI-v2 (NV-Generate-MR-Brain), descargados de su release oficial, y los adapta para aprender una distribución conjunta de múltiples modalidades a partir de muestras parcialmente observadas. La distinción clave que introduce el trabajo es entre una modalidad *ausente* en una muestra concreta y una modalidad *no disponible* en todo el dataset: el modelo aprende de varios datasets incompletos y combina la información para cubrir el espacio conjunto de modalidades.

El repositorio publica tres configuraciones entrenadas: MR-RATE (T1w, T2w, FLAIR, SWI), BraTS (T1w, T1ce, T2w, FLAIR) y la unión MR-RATE + BraTS (T1w, T2w, FLAIR, SWI, T1ce). El número de tokens de entrenamiento, la composición exacta del dataset y si se emplearon técnicas de alineación adicionales no están detallados en la información disponible. El código de entrenamiento, muestreo y evaluación está en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de imágenes de resonancia magnética cerebral en múltiples modalidades (T1w, T1ce, T2w, FLAIR, SWI según configuración).
- Generación "any-to-any": dada cualquier combinación de modalidades de entrada, incluido el conjunto vacío, sintetiza las restantes.
- Aprendizaje de la distribución conjunta a partir de datasets con modalidades parcialmente observadas.
- Aprovechamiento de un backbone preentrenado unimodal (MAISI-v2) para evitar entrenamiento desde cero.
- Síntesis condicionada por subconjuntos de modalidades (traducción entre modalidades, por ejemplo T1w a FLAIR).
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de imagen médica.

## Casos de uso

- Síntesis de modalidades faltantes en estudios clínicos: cuando un paciente solo tiene T1w y T2w, el modelo puede generar FLAIR y SWI para completar el protocolo y facilitar la lectura radiológica.
- Armonización entre protocolos y equipos: la configuración MR-RATE + BraTS permite generar modalidades de un dataset a partir de las de otro, útil para homogeneizar cohortes multicéntricas antes de entrenar modelos de segmentación.
- Aumento de datos para entrenamiento: generar modalidades ausentes en datasets incompletos para equilibrar cohortes y mejorar el entrenamiento de modelos de segmentación o clasificación de lesiones.
- Preprocesado para pipelines de segmentación tumoral: en BraTS, sintetizar T1ce o FLAIR cuando falten para alimentar modelos que esperan las cuatro modalidades.
- Investigación en imagen médica generativa: servir como baseline reproducible para estudiar generación multimodal condicionada y evaluación de calidad de síntesis.
- Validación de protocolos de adquisición reducidos: evaluar si un protocolo con menos secuencias, completado por síntesis, mantiene la utilidad diagnóstica, reduciendo tiempo de escáner.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un modelo de difusión sobre backbone MAISI-v2, se espera un consumo de VRAM propio de modelos de difusión 3D de imagen médica, pero no se confirma ningún valor.
- GPU recomendadas: no disponible. Por el tipo de modelo (difusión 3D sobre volúmenes de MRI), es previsible que requiera GPU de datacenter (A100, H100) para volúmenes completos, pero no se especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el proyecto distribuye código de muestreo en GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnySyn | Difusión multimodal MRI | T1w, T1ce, T2w, FLAIR, SWI | Any-to-any desde datos parciales sobre MAISI-v2 | CC BY 4.0 (pesos) | Pesos en HF, código en GitHub |
| MAISI-v2 (NV-Generate-MR-Brain) | Difusión MRI | MRI cerebral | Generación unimodal; backbone base de AnySyn | no disponible en esta ficha | Release oficial de NVIDIA |
| Alternativas unimodales de síntesis MRI | Difusión/GAN | Pares de modalidades | Traducción entre dos modalidades | variable | variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y sin pipeline declarado en Hugging Face: madurez y soporte limitados.
- Específico de MRI cerebral: no generaliza a otras modalidades de imagen ni a texto.
- Los pesos dependen del backbone y autoencoder de MAISI-v2, que deben descargarse por separado de su release oficial; la reproducibilidad depende de esa disponibilidad externa.
- No se documentan métricas de calidad de síntesis ni evaluación clínica en la información disponible; no debe usarse con fines diagnósticos sin validación.
- Riesgo de artefactos o síntesis no fieles en casos patológicos poco representados en los datos de entrenamiento.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el código es Apache-2.0 y el backbone base puede tener condiciones propias que deben verificarse.
- No se especifican sesgos demográficos ni composición de los datasets de entrenamiento (MR-RATE, BraTS), lo que limita evaluar su comportamiento en poblaciones distintas.

## Enlaces

- Hugging Face: https://huggingface.co/HINTLab/AnySyn
- Paper (arXiv): https://arxiv.org/abs/2612.10851
- Página del proyecto: https://hintlab.github.io/AnySyn/
- Código (GitHub): https://github.com/HINTLab/AnySyn
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
