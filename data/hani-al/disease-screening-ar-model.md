# Hani-al/disease-screening-ar-model

## Resumen

El modelo `disease-screening-ar-model`, publicado por el usuario Hani-al en Hugging Face, se presenta como una aplicación de cribado de enfermedades en árabe orientada a un cuaderno de Google Colab. No obstante, la propia model card aclara explícitamente que el repositorio es una tarjeta de ejecución y documentación y que no contiene pesos de aprendizaje automático entrenados. Es decir, no se trata de un modelo de lenguaje o de visión con parámetros entrenados, sino de un paquete de recursos (cuaderno, enlaces a un dataset y a un Space) para un análisis exploratorio de datos.

El objetivo declarado del proyecto es realizar un análisis orientativo de síntomas y mediciones, no un diagnóstico clínico. El cuaderno lee un CSV real publicado en el dataset asociado, muestra una muestra, examina tipos, valores faltantes y duplicados, y genera estadísticas descriptivas. El autor advierte que los resultados son sintéticos y educativos, y no representan un rendimiento de producción.

Su relevancia actual es limitada desde el punto de vista de ingeniería de IA: resulta útil como ejemplo docente de flujo de trabajo con datos tabulares en árabe y como plantilla reproducible en Colab, pero no debe evaluarse como un modelo desplegable ni como una herramienta de cribado clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos de un modelo entrenado; es un cuaderno y documentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se distribuyen pesos; el material principal es un cuaderno `.ipynb` y enlaces a un dataset CSV) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal descrita en la información disponible. El repositorio se describe como una "tarjeta de ejecución y documentación" que acompaña a un cuaderno de Colab (`colab_disease-screening-ar.ipynb`). El cuaderno realiza un análisis exploratorio de un fichero CSV publicado en el dataset `Hani-al/disease-screening-ar-dataset`: lectura de datos, visualización de una muestra, inspección de tipos de columna, recuento de valores nulos y duplicados, y generación de estadísticas descriptivas.

No se documenta ningún proceso de entrenamiento, ajuste fino, RLHF, DPO ni composición de dataset de entrenamiento. El autor indica explícitamente que no existen pesos entrenados en el repositorio y que los resultados son sintéticos y educativos, no un rendimiento de producción.

## Capacidades

- Lectura y carga de un fichero CSV real desde el dataset asociado.
- Visualización de una muestra de los datos.
- Inspección de tipos de columna y detección de valores nulos.
- Detección de filas duplicadas.
- Generación de estadísticas descriptivas.
- Ejecución reproducible en Google Colab mediante un cuaderno `.ipynb`.
- Integración con un Space de demostración interactiva en Hugging Face Spaces.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni modo de pensamiento, al no existir un modelo entrenado subyacente.

## Casos de uso

- Docencia de análisis exploratorio de datos en árabe: el cuaderno sirve como plantilla para que estudiantes ejecuten en Colab la carga de un CSV, la inspección de tipos y el cálculo de estadísticas descriptivas sobre un dataset de cribado de enfermedades.
- Reproducibilidad de experimentos educativos: al enlazar el cuaderno, el dataset y el Space, permite a terceros replicar exactamente el flujo de análisis publicado por el autor.
- Prototipado de interfaces de cribado orientativo: el Space asociado puede usarse como maqueta para discutir cómo presentar síntomas y mediciones en árabe, siempre con el aviso de que no es diagnóstico.
- Auditoría de calidad de datos: las rutinas de detección de nulos y duplicados del cuaderno son reutilizables para evaluar la calidad de otros CSV tabulares en árabe.
- Formación en ética de IA sanitaria: el proyecto ejemplifica la distinción entre análisis orientativo y diagnóstico clínico, útil para discutir límites y advertencias en aplicaciones médicas.
- Base para pipelines de datos: los enlaces a los datos crudos (`datasets/.../tree/main/data`) permiten integrar el CSV en flujos de preprocesamiento propios antes de entrenar cualquier modelo supervisado.
- Referencia de documentación en Hugging Face: muestra cómo estructurar una model card con avisos explícitos sobre ausencia de pesos y resultados sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos de modelo que cargar.
- GPU recomendadas: no disponibles; el cuaderno está pensado para ejecutarse en Google Colab, por lo que basta una CPU o una GPU de Colab estándar para el análisis de CSV.
- Cabe en GPU de consumo: sí, en la práctica no requiere GPU; el análisis tabular descrito puede ejecutarse en CPU.
- Opciones de despliegue: Google Colab (cuaderno `.ipynb`) y Hugging Face Spaces (aplicación interactiva enlazada). No aplica vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de modelo.
- Latencia y throughput estimados: no disponibles; dependen del tamaño del CSV y del entorno de ejecución de Colab, no de un modelo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (cuadernos de análisis exploratorio de datos en árabe para cribado orientativo de enfermedades).

## Limitaciones y advertencias

- El repositorio no contiene pesos de aprendizaje automático entrenados; no es un modelo desplegable para inferencia.
- Los resultados del cuaderno son sintéticos y educativos, y no representan un rendimiento de producción, según el propio autor.
- El análisis es orientativo sobre síntomas y mediciones y no constituye diagnóstico clínico; no debe usarse para decisiones médicas.
- La licencia no está disponible, por lo que no puede asumirse permiso para uso comercial ni redistribución.
- Solo se declara soporte para árabe (`ar`); no hay información sobre otros idiomas.
- No hay datos sobre sesgos, alucinación, contexto máximo ni restricciones adicionales, al no existir un modelo entrenado.
- La fecha de creación indicada (2026-11-26) y la de actualización (2026-11-28) figuran tal cual en los metadatos; conviene verificarlas antes de citar el recurso.
- El proyecto depende de servicios externos (Colab, Hugging Face Spaces y datasets) cuya disponibilidad puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hani-al/disease-screening-ar-model
- Cuaderno de Colab: https://huggingface.co/Hani-al/disease-screening-ar-model/blob/main/colab_disease-screening-ar.ipynb
- Aplicación (Space): https://huggingface.co/spaces/Hani-al/disease-screening-ar
- Dataset: https://huggingface.co/datasets/Hani-al/disease-screening-ar-dataset
- Datos crudos: https://huggingface.co/datasets/Hani-al/disease-screening-ar-dataset/tree/main/data
