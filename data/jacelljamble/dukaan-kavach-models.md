# JacellJamble/dukaan-kavach-models

## Resumen

Dukaan Kavach models es un conjunto de tres modelos tabulares y de clasificación de texto muy pequenos, empaquetados en formato joblib y entrenados con scikit-learn 1.9.0, que dan soporte a la aplicacion Dukaan Kavach, un sistema de cobertura automatica de ingresos para comercios con Paytm Soundbox en Mumbai (proyecto del hackathon Paytm Build for India). El repositorio lo publica el usuario JacellJamble bajo licencia MIT y contiene dos modelos de prediccion meteorologica por distrito (lluvia extrema y calor extremo) y un clasificador de titulares de noticias multilingue.

El problema que resuelven es la activacion de seguros parametricos: los nowcasters estiman la probabilidad de que al dia siguiente se supere un umbral meteorologico oficial de pago (115,6 mm de lluvia, umbral IMD de lluvia muy intensa, o 40 grados de temperatura aparente maxima), y el clasificador de noticias detecta eventos de disrupcion (lluvia, inundacion, calor, bandh, corte de luz) en titulares en ingles, hindi y marathi. Son modelos ligeros, de inferencia en CPU y sin dependencias de GPU, pensados para servir como respaldo determinista cuando un LLM no esta disponible.

Su relevancia es acotada pero ilustrativa: muestran un patron de ingenieria realista para productos de seguros parametricos, con separacion temporal estricta entre entrenamiento y prueba (sin fuga de futuro) y con un diseno de seguridad explicito en el que las detecciones del clasificador de noticias nunca disparan un pago por si solas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos clasicos de scikit-learn (TF-IDF + regresion logistica para texto; clasificadores tabulares para meteorologia, algoritmo concreto no disponible) |
| Parametros totales | No disponible (modelos de machine learning clasico, no redes neuronales; el tamano del repo es 0,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entradas tabulares de features agregadas y titulares individuales) |
| Tipos de cuantizacion | No aplica (pesos en joblib, sin cuantizacion) |
| Idiomas soportados | Ingles (en), hindi (hi), marathi (mr) |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El repositorio agrupa tres artefactos serializados con joblib. Los dos nowcasters meteorologicos (`rain_nowcaster.joblib` y `heat_nowcaster.joblib`) se entrenaron sobre 41.640 dias-distrito de datos diarios reales de Open-Meteo / ERA5 (2003-2021) para 6 distritos de Mumbai. Las features incluyen la lluvia del dia, acumulados de lluvia a 3, 7 y 14 dias, temperatura maxima, minima y aparente con sus medias a 3 y 7 dias, rango diario y estacion del ano. La particion es temporal: entrenamiento hasta 2021 y prueba desde 2022 en adelante, lo que elimina la fuga de informacion futura.

El clasificador de noticias (`news_classifier.joblib`) se entreno con 1113 titulares reales procedentes de GDELT y Google News RSS, con etiquetas generadas por Llama en Groq y destiladas en un pipeline de TF-IDF mas regresion logistica. Las clases son none, rain, flood, heat, bandh y power. No se menciona uso de RLHF ni de tecnicas de ajuste fino adicionales; el entrenamiento es supervisado clasico sobre etiquetas destiladas de un LLM.

## Capacidades

- Prediccion de probabilidad de lluvia muy intensa al dia siguiente por distrito (umbral de 115,6 mm, criterio IMD de pago).
- Prediccion de probabilidad de temperatura aparente maxima igual o superior a 40 grados al dia siguiente por distrito.
- Clasificacion de titulares de noticias en seis categorias de disrupcion (none, rain, flood, heat, bandh, power).
- Procesamiento multilingue de titulares en ingles, hindi y marathi.
- Inferencia en CPU con carga directa mediante joblib y `huggingface_hub.hf_hub_download`.
- Integracion como respaldo (fallback) de un agente basado en LLM cuando este no esta disponible, con la confianza limitada a 0,7 para forzar revision humana.
- No soporta tool calling, agentes multi-paso, vision, audio ni generacion de texto libre.

## Casos de uso

- Activacion de seguros parametricos por lluvia: el nowcaster de lluvia estima la probabilidad de superar el umbral oficial de 115,6 mm en cada distrito, de modo que la plataforma puede preavisar al comercio y preparar la liquidacion del dia de pago.
- Cobertura por ola de calor: el nowcaster de calor calcula la probabilidad de temperatura aparente maxima igual o superior a 40 grados, permitiendo comunicar riesgo a comercios con exposicion a ventas en la calle.
- Panel operativo por distrito: las tarjetas de distrito del panel de operaciones muestran la probabilidad de pago del dia siguiente, lo que permite priorizar la revision manual en las zonas con mayor riesgo relativo.
- Monitorizacion de noticias de disrupcion: el clasificador procesa titulares de GDELT y Google News RSS y etiqueta eventos de lluvia, inundacion, calor, bandh o corte de luz que pueden afectar a la actividad comercial.
- Respaldo de un agente LLM: cuando el LLM no esta disponible, el agente de noticias recurre al clasificador con confianza limitada a 0,7, de forma que toda deteccion pasa a revision humana y nunca dispara un pago automaticamente.
- Filtrado y enrutado de alertas en un pipeline de seguros: los titulares clasificados se usan para enrutar casos a revisores humanos o para correlacionar con las predicciones meteorologicas antes de abrir un siniestro.
- Analisis retrospectivo de riesgo climatico: con las features historicas de 2003-2021 y la particion temporal, el equipo puede evaluar la calibracion de las probabilidades frente a eventos reales desde 2022.

## Benchmarks y rendimiento

| Modelo | Tarea | Metrica | Resultado | Referencia |
|---|---|---|---|---|
| `rain_nowcaster.joblib` | P(lluvia >= 115,6 mm) | ROC-AUC | 0,8851 | PR-AUC 0,0183 frente a tasa base 0,00257 (prueba 2022 en adelante, 28 dias de activacion) |
| `heat_nowcaster.joblib` | P(temperatura aparente maxima >= 40 grados) | ROC-AUC | 0,9664 | PR-AUC 0,5767 frente a tasa base 0,04385 |
| `news_classifier.joblib` | Clasificacion de titulares | F1 disruption-vs-none | 0,7674 | Macro F1 0,6412 sobre 279 titulares reservados |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; los modelos son de scikit-learn y se ejecutan en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y los artefactos joblib son de tamano reducido.
- Opciones de despliegue: carga directa con `joblib.load` y `huggingface_hub.hf_hub_download` dentro de un servicio Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dukaan Kavach models | Clasificadores scikit-learn (tabulares y texto) | No disponible (ML clasico) | No aplica | ROC-AUC 0,8851 (lluvia), 0,9664 (calor); F1 0,7674 (noticias) | MIT | Hugging Face (0 descargas, 0 likes) |
| Modelos meteorologicos operativos (p. ej. predicciones IMD o ECMWF) | Sistemas numericos de prediccion | No disponible | No aplica | No disponible | No disponible | Publicos |
| Clasificadores de texto genericos multilingues | Redes neuronales preentrenadas | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No hay en la informacion proporcionada modelos comparables directamente con las mismas tareas y metricas; la comparativa anterior es orientativa y los datos de las alternativas no estan disponibles.

## Limitaciones y advertencias

- Modelos de eventos raros: la lluvia muy intensa ocurre aproximadamente un dia por distrito y ano, por lo que las probabilidades son muy pequenas y deben interpretarse como riesgo relativo, no como probabilidad absoluta.
- El PR-AUC del nowcaster de lluvia (0,0183) es bajo en terminos absolutos, aunque muy superior a la tasa base (0,00257); la precision en la clase positiva es limitada.
- Las etiquetas del clasificador de noticias provienen de un LLM (Llama en Groq), no de anotadores humanos, lo que introduce sesgos y errores de etiquetado.
- Las decisiones de pago no usan estos modelos: se basan en el umbral meteorologico oficial. Los modelos son solo orientativos.
- En el producto mas amplio, las ventas de los comercios son simuladas; estos tres modelos no usan datos de ventas.
- La cobertura geografica se limita a 6 distritos de Mumbai y a los datos de 2003-2021 para entrenamiento.
- El soporte multilingue del clasificador de noticias se limita a ingles, hindi y marathi.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacellJamble/dukaan-kavach-models
- Aplicacion en vivo: https://dukaan-kavach.vercel.app
- Fuente de datos meteorologicos: Open-Meteo / ERA5 (no se proporciona URL concreta)
- Fuente de noticias: GDELT y Google News RSS (no se proporciona URL concreta)
