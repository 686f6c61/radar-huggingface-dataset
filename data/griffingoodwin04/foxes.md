# griffingoodwin04/FOXES

## Resumen

FOXES (Framework for Operational X-ray Emission Synthesis) es un modelo de aprendizaje profundo orientado a heliofísica que predice el flujo de rayos X blandos solares de disco completo y la contribución espacial por parches a partir de imágenes de siete canales del instrumento SDO/AIA. Lo desarrolla griffingoodwin04 en el marco de Heliolab, una iniciativa del Frontier Development Lab (FDL), una colaboración público-privada entre NASA, Trillium Technologies y socios comerciales como Google Cloud y NVIDIA.

El modelo aborda un problema operativo de meteorología espacial: estimar el flujo de rayos X a partir de observaciones en el ultravioleta extremo (EUV), lo que permite sintetizar proxies de las mediciones del satélite GOES y atribuir el flujo a regiones activas concretas. Se distribuye como un paquete de Python (`helio-foxes`) con checkpoints descargables por separado, herramientas de datos, código de entrenamiento y flujos de evaluación, e incluye un servidor MCP para integrarse con asistentes de IA.

La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo; el repositorio ocupa 4,1 GB e incluye pesos y utilidades. Está etiquetado con tareas de image-to-image y time-series-forecasting, lo que indica que opera sobre secuencias de imágenes solares más que sobre texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de imagen a imagen y predicción de series temporales; no se detalla en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta `en`; la documentación y el paquete están en inglés) |
| Licencia | MIT |
| Formato de pesos | No disponible (checkpoints descargables por separado; el repo ocupa 4,1 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni el número de parámetros. Las etiquetas del repositorio (`image-to-image`, `time-series-forecasting`) y la descripción funcional indican que FOXES toma como entrada imágenes de siete canales de SDO/AIA y produce como salida el flujo de rayos X blandos de disco completo junto con mapas de contribución espacial por parches. El paquete incluye código de entrenamiento y flujos de evaluación, y el conjunto de datos asociado es `griffingoodwin04/FOXES-Data`, con un tamaño declarado de entre 100 000 y 1 000 000 de elementos.

No se proporcionan datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card indica que se emplearon modelos de lenguaje grandes como herramienta de lluvia de ideas para discutir estrategias de entrenamiento, sin que ello afectara a las decisiones de investigación. La versión citada del software es v2.0.6 (año 2026).

## Capacidades

- Predicción del flujo de rayos X blandos solares de disco completo a partir de imágenes de siete canales SDO/AIA.
- Generación de mapas de contribución espacial por parches, es decir, atribución del flujo a regiones activas concretas.
- Predicción de series temporales (etiqueta `time-series-forecasting`), útil para curvas de luz.
- Trazado de mapas de flujo y curvas de luz mediante el servidor MCP.
- Integración con asistentes de IA a través de Model Context Protocol: el asistente puede solicitar predicciones, atribuir flujo a regiones activas y dibujar mapas y curvas, con todos los números obtenidos de la API `helio_foxes`.
- Cálculo de incertidumbre documentado en la guía del proyecto.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión genérica, tool calling fuera del MCP ni multilingüismo más allá del inglés.

## Casos de uso

- Monitorización operativa de meteorología espacial: FOXES permite estimar el flujo de rayos X blandos a partir de imágenes EUV de SDO/AIA, lo que sirve como proxy de las mediciones de GOES y puede alimentar alertas de actividad solar cuando no se dispone de datos SXR en tiempo real.
- Atribución de flujo a regiones activas: los mapas de contribución por parches permiten identificar qué regiones activas concretas generan el flujo observado, útil para el seguimiento y la caracterización de regiones activas en estudios de heliofísica.
- Predicción y análisis de series temporales: la capacidad de forecasting permite construir curvas de luz sintéticas y analizar la evolución temporal del flujo, aplicable a estudios de variabilidad solar.
- Integración en asistentes de IA para investigación: el servidor MCP permite que un asistente (Claude Code, Codex, Gemini CLI, Cursor, VS Code) consulte predicciones, atribuya flujo y dibuje mapas y curvas de luz mediante llamadas a la API `helio_foxes`, acelerando flujos de análisis exploratorio.
- Docencia y talleres: el proyecto incluye un cuaderno de taller (CORE workshop) y documentación Sphinx, adecuado para formación en heliofísica computacional y uso de modelos de IA en ciencias espaciales.
- Validación de metodologías de síntesis de emisión: al incluir código de entrenamiento y evaluación, el repositorio sirve como base reproducible para comparar estrategias de síntesis de rayos X a partir de EUV.
- Investigación sobre incertidumbre en predicciones solares: la documentación de cálculo de incertidumbre permite cuantificar la fiabilidad de las estimaciones de flujo en estudios científicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a una página de resultados del proyecto (`https://griffin-goodwin.github.io/FOXES/results.html`), pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo ni la memoria necesaria).
- GPU recomendadas: no disponible. El proyecto agradece recursos computacionales de Google Cloud y NVIDIA, pero no se detallan GPU concretas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete de Python `helio-foxes` (instalación con `pip install helio-foxes`), servidor MCP local en `http://127.0.0.1:8123/mcp/`, y despliegue mediante conda o uv. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisitos de entorno: CPython 3.11–3.14 en un entorno limpio; en Macs con Intel, Python 3.11 o 3.12. El servidor MCP requiere la variable de entorno `JSOC_EMAIL` para ejecutarse.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (predicción de flujo de rayos X solares a partir de imágenes EUV) ni datos de rendimiento que permitan establecer comparaciones.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta la fiabilidad de las predicciones ni la tasa de error; la documentación de incertidumbre existe pero sus valores no se detallan aquí.
- Limitaciones de contexto o idioma: el modelo opera sobre imágenes de SDO/AIA y datos de heliofísica; no se documentan limitaciones de ventana temporal ni de idioma más allá de que la documentación está en inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía. Se recomienda citar el software según el BibTeX proporcionado.
- Caveat para producción: los checkpoints se descargan por separado del paquete; el servidor MCP requiere configurar `JSOC_EMAIL`; el repositorio ocupa 4,1 GB, lo que implica requisitos de almacenamiento y ancho de banda.
- El proyecto es un producto de investigación de Heliolab/FDL y la model card indica que las opiniones expresadas son de los autores y no reflejan necesariamente las de NASA.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción sin pruebas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/griffingoodwin04/FOXES
- Dataset: https://huggingface.co/datasets/griffingoodwin04/FOXES-Data
- Documentación Sphinx: https://griffin-goodwin.github.io/FOXES/
- Resultados del modelo: https://griffin-goodwin.github.io/FOXES/results.html
- Cálculo de incertidumbre: https://griffin-goodwin.github.io/FOXES/uncertainties.html
- Guía de instalación y API: https://griffin-goodwin.github.io/FOXES/python_api.html
- Guía del servidor MCP: https://griffin-goodwin.github.io/FOXES/mcp.html
- Repositorio GitHub: https://github.com/griffin-goodwin/FOXES
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/griffingoodwin04/FOXES-model
- Taller (CORE workshop): https://github.com/griffin-goodwin/FOXES/blob/main/tutorials/FOXES_Workshop.ipynb
- Changelog: https://github.com/griffin-goodwin/FOXES/blob/main/CHANGELOG.md
- DOI: 10.57967/hf/8685
- Model Context Protocol: https://modelcontextprotocol.io
- Trillium Technologies: https://trillium.tech
- Heliolab: https://heliolab.ai
