# IsoCell/Macro

## Resumen

Macro es un conjunto de 13 checkpoints de rango 64 orientados a la predicción de respuestas transcripcionales tras un knockdown génico en células individuales (single-cell perturbation prediction). Lo desarrolla IsoCell y se publica en Hugging Face bajo licencia MIT, con el código fuente, los splits de evaluación y las instrucciones de reproducción mantenidos en el repositorio de GitHub MedgeAI/Macro.

No es un modelo de lenguaje: es un modelo biológico especializado que, a partir de perfiles de control, embeddings de conocimiento y evidencia de entrenamiento, estima cómo cambia la transcripción cuando se silencia un gen. Su relevancia radica en que cubre varios regímenes experimentales distintos (predicción supervisada en HepG2, transferencia entre líneas celulares, perturbaciones estrictamente no vistas y transferencia de una sola fuente) mediante checkpoints separados con sus configuraciones JSON correspondientes.

El repositorio ocupa 0,8 GB y los pesos se distribuyen en formato safetensors con estado de PyTorch. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de rango 64 en PyTorch; arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no de lenguaje) |
| Licencia | MIT (aplicable a los derechos que los contribuyentes de Macro pueden conceder; los materiales upstream conservan sus términos) |
| Formato de pesos | safetensors (state dictionary de PyTorch, acompañado de configuración JSON por checkpoint) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de red, número de capas, mecanismo de atención o diseño de los módulos). Lo único documentado es que se trata de 13 checkpoints de rango 64, cada uno con su configuración JSON asociada, y que el estado de pesos está en formato safetensors de PyTorch.

Los checkpoints se organizan por tarea experimental:

| Tarea | Directorio bajo `weights/` | Criterio de selección |
|---|---|---|
| Predicción supervisada en HepG2 | `supervised-hepg2-{42,7,2025}` | Mejor AUPRC de validación |
| Transferencia entre líneas celulares | `holdout-{hepg2,jurkat,k562,rpe1}` | 1.200 pasos |
| Perturbaciones estrictamente no vistas | `strict128` | 3.000 pasos |
| Transferencia de una sola fuente | `jurkat-to-k562`, `k562-to-jurkat` | 3.000 pasos |
| Calibración emparejada | `calibration-{0,7,2025}` | 3.000 pasos |

En el caso de `strict128`, la evidencia directa sobre el mismo target se enmascara y las predicciones se apoyan en una referencia de cinco vecinos. Los paneles de targets, el historial disponible, las rejillas de lectura y las reglas de predicción downstream varían entre experimentos, por lo que los checkpoints no son intercambiables sin ajustar la configuración. No se especifica el número de tokens de entrenamiento ni la composición del dataset; la documentación indica que las pantallas crudas y los embeddings de terceros están excluidos de la distribución.

## Capacidades

- Predicción de respuestas transcripcionales a knockdown génico en células individuales.
- Predicción supervisada en una línea celular concreta (HepG2) con selección por AUPRC de validación.
- Transferencia entre líneas celulares: checkpoints específicos para dejar fuera HepG2, Jurkat, K562 o RPE1.
- Generalización a perturbaciones estrictamente no vistas (`strict128`), con enmascaramiento de evidencia directa sobre el mismo target y predicción mediante referencia de cinco vecinos.
- Transferencia de una sola fuente entre Jurkat y K562 en ambos sentidos.
- Calibración emparejada mediante checkpoints dedicados (`calibration-{0,7,2025}`).
- Verificación offline con entradas sintéticas mediante `verify.py` y comprobación de integridad con `SHA256SUMS`.
- No se documentan capacidades de generación de texto, código, visión, tool calling ni agentes, por tratarse de un modelo biológico especializado.

## Casos de uso

- Priorización de experimentos de knockdown: dado un perfil de control y un gen candidato, Macro estima la respuesta transcripcional esperada y permite ordenar qué perturbaciones merecen validación experimental, reduciendo el número de ensayos necesarios.
- Predicción supervisada en HepG2: usar los checkpoints `supervised-hepg2-{42,7,2025}` seleccionados por AUPRC de validación para estimar respuestas en esta línea celular cuando se dispone de evidencia histórica del mismo panel de targets.
- Transferencia entre líneas celulares: emplear los checkpoints `holdout-{hepg2,jurkat,k562,rpe1}` para evaluar cómo generaliza el modelo a una línea no incluida en el entrenamiento, escenario habitual cuando se quiere extrapolar a un tipo celular con datos limitados.
- Detección de perturbaciones fuera de distribución: el checkpoint `strict128` sirve para medir el comportamiento del modelo cuando el target no ha sido visto y solo se cuenta con una referencia de cinco vecinos, útil para estimar el riesgo de generalización antes de aplicar el modelo a genes nuevos.
- Transferencia de una sola fuente: los checkpoints `jurkat-to-k562` y `k562-to-jurkat` permiten entrenar con una línea y predecir en la otra, reduciendo el coste de generar datos en la línea de destino.
- Calibración de probabilidades: los checkpoints `calibration-{0,7,2025}` permiten ajustar la confianza de las predicciones antes de integrarlas en un pipeline de decisión, algo necesario si las salidas se combinan con otras fuentes de evidencia.
- Reproducción y auditoría de resultados: el repositorio GitHub incluye splits de evaluación e instrucciones de reproducción, de modo que un grupo de investigación puede verificar las cifras publicadas con los mismos datos y configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que la selección de los checkpoints supervisados en HepG2 se realiza por mejor AUPRC de validación, sin proporcionar los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,8 GB, pero no se indica el tamaño de cada checkpoint ni el pico de memoria durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si la inferencia requiere CUDA o puede ejecutarse en CPU.
- Opciones de despliegue: no se documentan servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama. El flujo previsto es PyTorch con los state dictionaries en safetensors, las configuraciones JSON y los scripts del repositorio MedgeAI/Macro (`requirements.txt`, `verify.py`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción de perturbaciones en single-cell ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Las predicciones son de investigación y no han sido validadas para decisiones clínicas; la model card lo advierte de forma explícita.
- Los checkpoints no son intercambiables: los paneles de targets, el historial disponible, las rejillas de lectura y las reglas de predicción downstream difieren entre experimentos, y cada checkpoint debe usarse con su configuración JSON correspondiente.
- La predicción real requiere perfiles de control, embeddings de conocimiento y la evidencia de entrenamiento correcta; el test offline de `verify.py` usa entradas sintéticas y no valida la calidad predictiva.
- Las pantallas crudas y los embeddings de terceros están excluidos de la distribución, por lo que la reproducibilidad completa depende de materiales externos sujetos a sus propios términos.
- La licencia MIT cubre únicamente los derechos que los contribuyentes de Macro pueden conceder; los materiales upstream conservan sus condiciones, lo que puede afectar al uso comercial de datos derivados.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto o idioma, al no ser un modelo de lenguaje.
- No se especifican los parámetros del modelo ni los volúmenes de entrenamiento, lo que dificulta estimar el coste de reentrenamiento o ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/IsoCell/Macro
- Repositorio GitHub: https://github.com/MedgeAI/Macro
- Guía de entradas y distribución: https://github.com/MedgeAI/Macro/blob/main/DISTRIBUTION.md
- Licencia: https://github.com/MedgeAI/Macro/blob/main/LICENSE
