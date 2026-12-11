# maximoffdev/IQA-Viewer

## Resumen

IQA-Viewer es una aplicación de escritorio (y versión web) para predecir y visualizar energías IQA (Interacting Quantum Atoms) y vectores de dipolo atómico y cargas QTAIM (Quantum Theory of Atoms in Molecules) mediante los modelos MIQA. Lo desarrolla el usuario maximoffdev y se distribuye bajo licencia MIT. No se trata de un modelo de lenguaje, sino de un paquete de software con binarios para Windows x64, macOS Apple Silicon y Linux x64, junto con una demo web alojada en Vercel.

El repositorio ocupa 0,8 GB, un tamaño coherente con binarios de escritorio empaquetados más los pesos de los modelos MIQA referenciados. La ficha de Hugging Face no incluye pipeline declarado, idiomas soportados ni resultados de benchmarks. La relevancia del proyecto es de nicho: automatiza el cálculo y la representación de magnitudes químicas cuánticas (energías de interacción atómica y descriptores QTAIM) que tradicionalmente requieren software de química computacional especializado.

Dado que la información pública es muy limitada, esta ficha documenta lo que consta explícitamente y marca como "no disponible" todo aquello que no se ha publicado. No debe confundirse con un modelo fundacional: es una herramienta de dominio científico con modelos predictivos asociados (MIQA) alojados en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los modelos MIQA subyacentes no se describen en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene binarios de aplicación: .exe, .dmg, .tar.gz) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de los modelos MIQA que alimentan la aplicación. Se sabe que la herramienta predice energías IQA y descriptores QTAIM (cargas atómicas y vectores de dipolo atómico), lo que sitúa el proyecto en el ámbito de la química cuántica computacional y el aprendizaje automático aplicado a propiedades moleculares. No consta el número de parámetros, la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de ajuste como RLHF o DPO (poco probables en este dominio).

El repositorio IQA-Viewer en sí no contiene pesos de modelo documentados, sino artefactos de distribución de la aplicación de escritorio para tres plataformas. La lógica de predicción reside en los modelos MIQA, alojados en un repositorio separado (maximoffdev/MIQA) cuyo contenido no se detalla en la información disponible. Cualquier afirmación sobre capas, atención o innovaciones de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Predicción de energías IQA (Interacting Quantum Atoms) a partir de estructuras moleculares.
- Predicción y visualización de cargas atómicas QTAIM.
- Predicción y visualización de vectores de dipolo atómico QTAIM.
- Visualización interactiva de resultados en entorno de escritorio (Windows, macOS, Linux) y en navegador web.
- Integración con los modelos MIQA para inferencia de propiedades químicas.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Análisis de interacciones intramoleculares: la herramienta permite obtener energías IQA entre pares de átomos para estudiar la naturaleza de enlaces y contactos no covalentes en una molécula, sin necesidad de ejecutar el cálculo cuántico completo de forma manual.
- Docencia de química cuántica: la visualización de cargas QTAIM y dipolos atómicos facilita explicar conceptos de la teoría de átomos en moléculas en asignaturas de química física.
- Triaje previo a cálculos DFT: usar las predicciones IQA como estimación rápida antes de lanzar cálculos de alto coste computacional, filtrando estructuras candidatas.
- Investigación en estructura electrónica: análisis de tendencias de carga atómica y polarización en series de moléculas relacionadas para estudiar efectos de sustituyentes.
- Integración en flujos de trabajo de quimioinformática: la versión web y los binarios de escritorio permiten incorporar la visualización en pipelines de análisis de resultados sin depender de software propietario.
- Reproducibilidad y publicación: generar figuras de dipolos atómicos y cargas QTAIM para artículos o informes técnicos con una herramienta de código abierto (MIT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los modelos MIQA no documentan tamaño ni cuantización).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: aplicación de escritorio nativa para Windows x64, macOS Apple Silicon y Linux x64; versión web en https://iqa-viewer-lemon.vercel.app/.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye herramientas comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de química computacional o predictores de propiedades QTAIM.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el entrenamiento ni las métricas de error de los modelos MIQA, por lo que no es posible evaluar su precisión ni su dominio de validez.
- Al ser un predictor de propiedades cuánticas, los resultados son aproximaciones; no deben sustituir cálculos ab initio en contextos donde se requiera exactitud rigurosa.
- No consta el conjunto de elementos químicos, tipos de enlace o tamaños moleculares soportados; el uso fuera del dominio de entrenamiento puede producir predicciones poco fiables.
- No hay información sobre sesgos, alucinación (en el sentido de predicciones erróneas) ni validación externa.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los modelos MIQA y de las dependencias empaquetadas en los binarios antes de redistribuir.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción o mantenimiento a largo plazo.
- El repositorio mezcla binarios de aplicación con la referencia a los modelos; no debe tratarse como un checkpoint reutilizable directamente en frameworks de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maximoffdev/IQA-Viewer
- Modelos MIQA: https://huggingface.co/maximoffdev/MIQA
- Código fuente: https://github.com/maximoffdev/MIQA
- Versión web: https://iqa-viewer-lemon.vercel.app/
