# aerostratospheric/gir-open-tier-suite

## Resumen

GIR Open-Tier Suite es un conjunto de tres cabezales de clasificación y regresión entrenados con scikit-learn y empaquetados en formato `.joblib`, publicados por Aerostratospheric (Midwest Stratospheric Data Systems). No es un modelo de lenguaje ni una red neuronal profunda: son estimadores tabulares clásicos que operan sobre características agregadas de fuentes públicas de datos de peligros geoesféricos (alertas de la NWS, magnitudes máximas del USGS, totales de alertas y avisos del archivo UOGW, e indicadores públicos de vuelo).

El paquete resuelve tres tareas concretas: asignar una banda de estado abierto (de GREEN a RED) a partir de contadores públicos, estimar la intensidad de anomalía mediante regresión sobre recuentos de alertas, avisos e información, y realizar un cribado multiclase de severidad de la NWS. Está pensado como material de investigación y de elaboración de informes breves para entornos STEM y socios de datos abiertos, no como producto operativo ni de seguridad vital.

Su relevancia es acotada pero clara: ofrece una línea base reproducible y de código abierto (licencia MIT) para pipelines de datos geoespaciales tabulares, con trazabilidad explícita de la procedencia y la frescura de los datos. El repositorio ocupa 0,0 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimadores tabulares de scikit-learn (cabezales `.joblib`); no es una red neuronal |
| Parametros totales | No disponible (no se reportan hiperparametros ni numero de arboles/coeficientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (formato `.joblib`, no cuantizable como pesos de red neuronal) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT para el empaquetado; los productos de terceros (EO publico, agencias) conservan sus terminos originales |
| Formato de pesos | `.joblib` (scikit-learn) |

## Arquitectura y entrenamiento

El paquete contiene tres cabezales independientes cargados con `joblib`: `open_status` (clasificación multiclase GREEN→RED), `anomaly_intensity` (regresión a partir de recuentos de alertas, avisos e información) y `nws_severity` (cribado multiclase de severidad de la NWS). Las características de entrada son agregados estadísticos de fuentes públicas: número de alertas de la NWS, magnitud máxima del USGS, totales de alertas y avisos del archivo UOGW e indicadores públicos de vuelo activos. El orden exacto de características por cabezal se documenta en `metrics.json`, en la clave `heads[<nombre>].features`.

Los pesos se entrenaron por última vez el 18 de septiembre de 2026 sobre instantáneas ampliadas del archivo de anomalías UOGW (40 instantáneas). El paquete del Hub se volvió a publicar el 23 de septiembre de 2026 sin reentrenamiento ese día. No se documenta en la información disponible el algoritmo concreto de cada cabezal (por ejemplo, random forest, gradient boosting o regresión logística), el número de muestras de entrenamiento, la composición del conjunto de datos ni si se aplicó validación cruzada o ajuste de hiperparámetros. Tampoco se menciona ninguna innovación técnica destacable más allá del propio empaquetado y de la separación en cabezales.

## Capacidades

- Clasificación multiclase de estado abierto en bandas GREEN→RED a partir de contadores públicos de peligros.
- Regresión de intensidad de anomalía sobre recuentos de alertas, avisos e información.
- Cribado multiclase de severidad de la NWS.
- Procesamiento de características tabulares agregadas de fuentes públicas (NWS, USGS, UOGW).
- Carga directa desde el Hub con `huggingface_hub.snapshot_download` y `joblib.load`.
- Integración con el ecosistema scikit-learn (pipelines, validación, serialización).
- No soporta tool calling, ni razonamiento multi-paso, ni agentes, ni visión, ni audio, ni generación de texto libre.

## Casos de uso

- Cuadros de mando de datos abiertos: el cabezal `open_status` puede alimentar un panel que traduzca contadores públicos de alertas NWS y magnitudes USGS en una banda GREEN→RED comprensible para audiencias no técnicas, sin exponer lógica operativa restringida.
- Investigación académica en ciencias atmosféricas: el cabezal `anomaly_intensity` permite obtener una estimación cuantitativa de intensidad a partir de series de recuentos del archivo UOGW, útil como variable dependiente o de control en estudios de series temporales.
- Cribado previo de severidad meteorológica: `nws_severity` puede actuar como filtro de primera pasada en pipelines que ingieren alertas NWS antes de un análisis más costoso, reduciendo el volumen a revisar.
- Docencia y talleres de aprendizaje automático aplicado: al ser estimadores scikit-learn con licencia MIT y datos públicos, el paquete sirve como ejemplo reproducible de clasificación tabular multiclase y regresión sobre características agregadas.
- Integración en pipelines de datos geoespaciales: los cabezales se cargan con `joblib` y se insertan en flujos existentes de scikit-learn, lo que permite reentrenar o recalibrar con nuevas instantáneas del archivo sin cambiar de infraestructura.
- Elaboración de informes breves para socios de datos abiertos: los tres cabezales combinados permiten generar resúmenes estructurados (estado, intensidad y severidad) a partir de fuentes públicas, con trazabilidad documentada en `FRESHNESS.md` y `metrics.json`.
- Monitorización de frescura de ingestas: el propio paquete documenta dependencias de datos (por ejemplo, una ingesta de radiación caducada desde el 16 de septiembre de 2026), lo que lo hace útil como caso práctico de control de calidad de datos en pipelines abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `metrics.json` para las puntuaciones de holdout y las listas de características, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; son estimadores tabulares de scikit-learn y se ejecutan en CPU.
- GPU recomendadas: no aplica ni se especifica ninguna.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y las dependencias son `scikit-learn`, `joblib` y `huggingface_hub`.
- Opciones de despliegue: carga directa con `joblib.load` tras `snapshot_download`; integrable en servicios Python, tareas programadas o pipelines de scikit-learn. No se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp) porque no son aplicables a este formato.
- Latencia y throughput: no disponibles; al tratarse de inferencia tabular sobre un número reducido de características, se espera un coste de cómputo bajo, pero no se aportan mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (estimadores tabulares de scikit-learn para peligros geoesféricos) ni datos de rendimiento que permitan establecer una comparación cuantitativa. Como referencia interna del mismo autor se menciona el paquete `aerostratospheric/uogw-scientific-suite`, pero no se aportan especificaciones que permitan compararlos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural; solo consume características tabulares en el orden definido en `metrics.json`.
- Ámbito estrictamente abierto: los indicadores provienen solo de fuentes públicas y no representan DEFCON, FPCON ni estado de mando operativo; la propia model card insiste en que no debe usarse como producto de seguridad vital ni de designación de objetivos.
- Frescura de datos: los pesos se entrenaron el 18 de septiembre de 2026 y el paquete se republicó el 23 de septiembre de 2026 sin reentrenamiento; además, se documenta una ingesta de radiación caducada desde el 16 de septiembre de 2026 que no debe tratarse como dato en vivo.
- Riesgo de deriva: al depender de contadores agregados de fuentes externas (NWS, USGS, UOGW), cambios en la frecuencia o el formato de esas fuentes pueden degradar la calibración de los cabezales.
- Sesgos: no se documentan análisis de sesgo ni de equidad; el entrenamiento se basa en instantáneas del archivo UOGW (40 instantáneas) y en datos de agencias estadounidenses, lo que limita la representatividad geográfica.
- Idioma: solo inglés (`en`).
- Licencia: MIT para el empaquetado, pero los productos de terceros (EO público y productos de agencias) mantienen sus términos originales, que deben revisarse antes de un uso comercial.
- Producción: no se aportan métricas de holdout en la información disponible ni pruebas de robustez; cualquier uso en producción requiere validación propia con `metrics.json` y datos actualizados.
- Sin soporte comunitario: 0 descargas y 0 valoraciones en el momento de la consulta, lo que implica ausencia de evidencia externa de uso o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerostratospheric/gir-open-tier-suite
- Dataset GIR: https://huggingface.co/datasets/aerostratospheric/gir
- Dataset UOGW: https://huggingface.co/datasets/aerostratospheric/uogw
- Suite científica UOGW: https://huggingface.co/aerostratospheric/uogw-scientific-suite
- Índice de modelos abiertos: https://huggingface.co/aerostratospheric/msds-open-models
- Página GIR en vivo: https://midwestsds.com/aerostratospheric-defense-gir.html
- Sitio del autor: https://midwestsds.com
- Knowledge base (UOGW / xDataHub): https://midwestsds.com/contact/knowledgebase.php?article=93
- Knowledge base (marco de vuelos): https://midwestsds.com/contact/knowledgebase.php?article=94
- Data Hub: https://www.midwestsds.com/msds-data-hub.html
- Archivo de vuelos: https://www.midwestsds.com/flights.html
- Contacto: launchcontrol@midwestsds.com
